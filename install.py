import os,sys,json,shutil,pathlib,subprocess
root=pathlib.Path(__file__).resolve().parent
lm=pathlib.Path(os.environ['USERPROFILE'])/'.lmstudio'; back=lm/'extensions/backends'
base=next(iter(sorted(back.glob('llama.cpp-win-x86_64-nvidia-cuda12-avx2-*'),reverse=True)),None)
if not base:sys.exit('Install the LM Studio CUDA 12 llama.cpp runtime first.')
print('Enter the full path to each existing model GGUF:')
models={}
for name in ('bonsai','lingloop','polystrata'):
 p=pathlib.Path(input(name+': ').strip().strip('"'))
 if not p.is_file():sys.exit('Model not found: '+str(p))
 models[name]=str(p.resolve())
dest=pathlib.Path(input('Installation directory [D:\\LM_Engines\\LMStudio-custom]: ').strip().strip('"') or r'D:\LM_Engines\LMStudio-custom')
if dest.exists():sys.exit('Installation directory already exists; choose an unused directory.')
dest.mkdir(parents=True)
for name in ('prism','lingloop','polystrata','qwen4-pack','terminal','site-packages'):
 shutil.copytree(root/name,dest/name)
for name in ('router.py','special-runtime.exe','polystrata-base.json','qwen4-memory-guard.json'):
 shutil.copy2(root/name,dest/name)
# Use Python 3.14: site-packages include CPython 3.14 binary wheels.
py=sys.executable
if sys.version_info[:2]!=(3,14):sys.exit('Python 3.14 required; installation files remain at '+str(dest))
state={'models':models,'fallback':str(base/'llama-server.exe'),'fallback_libs':str(back/'vendor/win-llama-cuda12-vendor-v2'),'bonsai':str(dest/'prism/llama-server.exe'),'bonsai_libs':str(back/'vendor/win-llama-cuda12-vendor-v2'),'lingloop':str(dest/'lingloop/llama-server.exe'),'lingloop_libs':'','poly_python':py,'poly_terminal':str(dest/'terminal')}
(dest/'engines.json').write_text(json.dumps(state,indent=2),encoding='utf-8')
p=dest/'polystrata-base.json';d=json.loads(p.read_text());d.update(exe=str(dest/'polystrata/strata-poly.exe'),cwd=str(dest),tokenizer=str(dest/'qwen4-pack/tokenizer'),log=str(dest/'logs/poly-engine.log'),lib_dirs=[str(back/'vendor/win-llama-cuda13-vendor-v1')]);d['args']=[str(dest/'polystrata/profiles/qwen4exp-40x256.prof') if 'qwen4exp-40x256.prof' in x else x for x in d['args']];p.write_text(json.dumps(d,indent=2),encoding='utf-8')
# Python environment path is inherited by launcher and server subprocess.
router=dest/'router.py';s=router.read_text(encoding='utf-8');s=s.replace("import sys, os, json, pathlib, subprocess, re, time, threading, socket, http.client", "import sys, os, json, pathlib, subprocess, re, time, threading, socket, http.client\nsys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'site-packages'))\nos.environ['PYTHONPATH'] = str(pathlib.Path(__file__).resolve().parent / 'site-packages') + os.pathsep + os.environ.get('PYTHONPATH','')");s=s.replace("env['PYTHONPATH']=state['poly_terminal']", "env['PYTHONPATH']=state['poly_terminal']+os.pathsep+str(home/'site-packages')");router.write_text(s,encoding='utf-8')
for template in (root/'templates').iterdir():
 if not template.is_dir():continue
 target=back/template.name
 if target.exists():raise RuntimeError('Runtime already exists: '+str(target))
 shutil.copytree(base,target)
 for file in template.iterdir():shutil.copy2(file,target/file.name)
 shutil.copy2(dest/'special-runtime.exe',target/'special-runtime.exe')
 mode=template.name.split('-special-')[1].split('-avx2')[0]
 (target/'launcher.json').write_text(json.dumps({'home':str(dest),'python':py,'script':str(router),'mode':mode}),encoding='utf-8')
print('Installed. Restart LM Studio, then select Special models automatic selection in Settings > Runtime. Verify CUDA 13 runtime vendor files for PolyStrata.')
