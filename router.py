"""Model-specific LM Studio engine protocol adapter. Native engines stay ABI isolated.
PolyStrata runs behind a loopback proxy that normalizes /props for LM Studio.
Child processes inherit the launcher's Windows kill-on-close Job Object.
"""
import sys, os, json, pathlib, subprocess, re, time, threading, socket, http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
cfg_path=pathlib.Path(sys.argv[1]); cfg=json.loads(cfg_path.read_text(encoding='utf-8-sig'))
args=sys.argv[2:]; home=pathlib.Path(cfg['home']); state=json.loads((home/'engines.json').read_text(encoding='utf-8-sig'))
def opt(names, default=None):
    for i,a in enumerate(args):
        if a in names and i+1<len(args):return args[i+1]
        if any(a.startswith(n+'=') for n in names):return a.split('=',1)[1]
    return default
model=opt(['--model','-m'],''); mode=cfg['mode']
def same_model(v):
    try:return os.path.samefile(v,model)
    except OSError:return os.path.normcase(os.path.realpath(v))==os.path.normcase(os.path.realpath(model))
match=next((k for k,v in state['models'].items() if same_model(v)),None) if model else None
route=match if mode=='auto' else mode
if not model:route='fallback'
if route not in ('bonsai','lingloop','polystrata'):route='fallback'
logdir=home/'logs';logdir.mkdir(exist_ok=True)
def log(s):
    with (logdir/'router.log').open('a',encoding='utf-8') as f:f.write(time.strftime('%Y-%m-%d %H:%M:%S')+' '+s+'\n')
def safe_args(values):
    result=[];hide=False
    for a in values:
        result.append('[redacted]' if hide else a)
        hide=a in ('--api-key','--api-key-file')
    return result
log(f'route={route} model={model!r} args={safe_args(args)!r}')
if route!='polystrata':
    exe=state[route]; env=os.environ.copy()
    env['PATH']=str(pathlib.Path(exe).parent)+os.pathsep+state.get(route+'_libs','')+os.pathsep+env.get('PATH','')
    if route in ('bonsai','lingloop'):
        # LM Studio adds flags from its newer bundled llama.cpp. Keep only the
        # flags actually advertised by the selected fork, with their values.
        helptext=subprocess.run([exe,'--help'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env,text=True,encoding='utf-8',errors='replace',timeout=60).stdout
        supported=set(re.findall(r'(?<![\w-])--?[a-zA-Z][a-zA-Z0-9_-]*',helptext))
        filtered=[];i=0
        while i<len(args):
            a=args[i];name=a.split('=',1)[0]
            if a.startswith('-') and name not in supported:
                skipped=[a];i+=1
                while i<len(args) and (not args[i].startswith('-') or re.match(r'^-\d',args[i])):skipped.append(args[i]);i+=1
                log('unsupported flags skipped: '+repr(skipped));continue
            filtered.append(a);i+=1
        args=filtered
    log('launch '+repr([exe,*safe_args(args)]))
    sys.exit(subprocess.call([exe,*args],env=env))

key=opt(['--api-key']);port=int(opt(['--port'],'8080'));host=opt(['--host'],'127.0.0.1')
import psutil
guard=json.loads((home/'qwen4-memory-guard.json').read_text(encoding='utf-8-sig'))
available=psutil.virtual_memory().available
if available < guard['minimum_free_before_load_gib']*1024**3:
    message=f"Qwen4 load blocked by memory guard: {available/1024**3:.1f} GiB RAM available; {guard['minimum_free_before_load_gib']} GiB required. Model stays unloaded."
    log(message);sys.stderr.write(message+'\n');sys.exit(1)
ctx=int(opt(['--ctx-size','-c'],'2048'))
if ctx<=0:ctx=2048
with socket.socket() as s:s.bind(('127.0.0.1',0));up_port=s.getsockname()[1]
pcfg=json.loads((home/'polystrata-base.json').read_text(encoding='utf-8-sig'))
pcfg['args']=[*pcfg['args'],'--model',model,'--max-context',str(ctx)]
pcfg['model_name']=model;pcfg['port']=up_port
runfile=logdir/f'poly-config-{os.getpid()}.json';runfile.write_text(json.dumps(pcfg,indent=2),encoding='utf-8')
env=os.environ.copy();env['PYTHONPATH']=state['poly_terminal'];env['PYTHONUNBUFFERED']='1'
cmd=[state['poly_python'],'-m','serve.server','--engine','strata','--config',str(runfile),'--host','127.0.0.1','--port',str(up_port),'--offline']
out=(logdir/f'poly-server-{os.getpid()}.log').open('a',encoding='utf-8');child=subprocess.Popen(cmd,env=env,cwd=state['poly_terminal'],stdout=out,stderr=subprocess.STDOUT)
log('poly server '+repr(cmd))
def memory_guard():
    proc=psutil.Process(child.pid)
    while child.poll() is None:
        try:
            tree=[proc,*proc.children(recursive=True)]
            rss=sum(p.memory_info().rss for p in tree if p.is_running())
            free=psutil.virtual_memory().available
            if rss>guard['maximum_process_tree_rss_gib']*1024**3 or free<guard['minimum_system_available_gib']*1024**3:
                log(f'Qwen4 memory guard stopped engine: RSS={rss/1024**3:.2f} GiB available={free/1024**3:.2f} GiB')
                for p in reversed(tree):
                    try:p.kill()
                    except psutil.NoSuchProcess:pass
                return
        except psutil.NoSuchProcess:return
        time.sleep(0.25)
threading.Thread(target=memory_guard,daemon=True).start()
class Handler(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(self,*a):pass
    def send_json(self,status,obj):
        b=json.dumps(obj).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers()
        try:self.wfile.write(b)
        except (BrokenPipeError,ConnectionError):pass
    def proxy(self):
        if key and self.headers.get('Authorization')!='Bearer '+key:return self.send_json(401,{'error':{'message':'Invalid API key'}})
        path=urlsplit(self.path).path
        if child.poll() is not None:return self.send_json(503,{'error':{'message':f'PolyStrata exited ({child.returncode}); see {out.name}'}})
        data=self.rfile.read(int(self.headers.get('Content-Length','0'))) if self.command=='POST' else None
        c=http.client.HTTPConnection('127.0.0.1',up_port,timeout=3600)
        try:
            c.request(self.command,self.path,body=data,headers={'Content-Type':'application/json'});r=c.getresponse()
            if path=='/health':
                h=json.loads(r.read());return self.send_json(200 if h.get('loaded') else 503,{'status':'ok' if h.get('loaded') else 'loading model'})
            if path=='/props' and r.status==200:
                p=json.loads(r.read());p['model_path']=p['model_alias']=model
                p['modalities']={'vision':False,'video':False,'audio':False,**p.get('modalities',{})}
                for k,v in {'endpoint_slots':False,'endpoint_props':False,'endpoint_metrics':False,'ui':False,'ui_settings':{},'is_sleeping':False,'cors_proxy_enabled':False}.items():p.setdefault(k,v)
                return self.send_json(200,p)
            self.send_response(r.status)
            self.send_header('Content-Type',r.getheader('Content-Type','application/json'))
            # Closing the connection delimits both JSON and live SSE without
            # buffering the generated answer or copying upstream chunk framing.
            self.send_header('Connection','close');self.end_headers();self.close_connection=True
            while b:=r.read1(65536):self.wfile.write(b);self.wfile.flush()
        except (ConnectionError,OSError) as e:
            if path=='/health':return self.send_json(503,{'status':'loading model'})
            log('proxy error '+repr(e))
            try:self.send_json(502,{'error':{'message':str(e)}})
            except OSError:pass
        finally:c.close()
    do_GET=proxy;do_POST=proxy
srv=ThreadingHTTPServer((host,port),Handler);srv.daemon_threads=True
def watch():
    child.wait();log(f'PolyStrata stopped: {child.returncode}');os._exit(child.returncode or 1)
threading.Thread(target=watch,daemon=True).start()
try:srv.serve_forever()
finally:child.terminate();runfile.unlink(missing_ok=True)
