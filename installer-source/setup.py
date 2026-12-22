import json, pathlib, sys, shutil, os, uuid, subprocess

def install(home, lm, model):
    home, lm, model = map(pathlib.Path, (home, lm, model))
    back=lm/'extensions'/'backends'
    base=back/'llama.cpp-win-x86_64-nvidia-cuda12-avx2-2.86.1'
    vendor=back/'vendor'/'win-llama-cuda13-vendor-v1'
    if not base.is_dir(): raise RuntimeError('Required CUDA 12 runtime 2.86.1 is missing. Use the Download runtimes button, then retry.')
    if not list(vendor.glob('*.dll')): raise RuntimeError('CUDA 13 vendor DLLs are missing. Install the CUDA 13 llama.cpp runtime in LM Studio (Ctrl+Shift+R).')
    if not (base/'llama-server.exe').is_file(): raise RuntimeError('The CUDA 12 runtime is incomplete.')
    with model.open('rb') as f:
        if f.read(4)!=b'GGUF': raise RuntimeError('Select a valid Qwen4 GGUF model file.')
    target=back/'llama.cpp-win-x86_64-special-polystrata-avx2-2.86.1'
    if target.exists(): raise RuntimeError('PolyStrata runtime already exists. Remove its custom runtime folder before installing again: '+str(target))
    import numpy, psutil, yaml, regex, PIL, jinja2, requests
    import serve.server
    state={'models':{'polystrata':str(model.resolve())},'fallback':str(base/'llama-server.exe'),'fallback_libs':str(back/'vendor'/'win-llama-cuda12-vendor-v2'),'poly_python':str(home/'python'/'python.exe'),'poly_terminal':str(home/'terminal')}
    (home/'engines.json').write_text(json.dumps(state,indent=2))
    cfg=json.loads((home/'polystrata-base.json').read_text())
    cfg.update(exe=str(home/'polystrata'/'strata-poly.exe'),cwd=str(home),tokenizer=str(home/'qwen4-pack'/'tokenizer'),log=str(home/'logs'/'poly-engine.log'),lib_dirs=[str(vendor)])
    cfg['args']=[str(home/'polystrata'/'profiles'/'qwen4exp-40x256.prof') if 'qwen4exp-40x256.prof' in a else a for a in cfg['args']]
    (home/'polystrata-base.json').write_text(json.dumps(cfg,indent=2))
    stage=back/('.polystrata-stage-'+uuid.uuid4().hex)
    try:
        shutil.copytree(base,stage)
        for file in (home/'template').iterdir(): shutil.copy2(file,stage/file.name)
        shutil.copy2(home/'special-runtime.exe',stage/'special-runtime.exe')
        (stage/'launcher.json').write_text(json.dumps({'home':str(home),'python':state['poly_python'],'script':str(home/'router.py'),'mode':'polystrata'},indent=2))
        stage.rename(target)
    finally:
        if stage.exists(): shutil.rmtree(stage)
    (home/'installation.json').write_text(json.dumps({'runtime':str(target),'model':str(model),'lmstudio':str(lm)},indent=2))
    print('Installed successfully. Restart LM Studio. Select PolyStrata - Qwen4 35B (CUDA 13) for the selected Qwen4 model. Keep other models on the stock runtime. Logs: '+str(home/'logs'))
if __name__=='__main__':
    try: install(*sys.argv[1:])
    except Exception as e: print(str(e)); sys.exit(1)
