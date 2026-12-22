from pathlib import Path
import shutil, zipfile
root=Path(r'C:\Users\GwT-8\Desktop\LMStudio-custom-runtimes')
stage=Path('work/stage');stage.mkdir(exist_ok=True)
for name in ['polystrata','qwen4-pack','terminal','site-packages']:
 shutil.copytree(root/name,stage/name,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for name in ['router.py','special-runtime.exe','polystrata-base.json','qwen4-memory-guard.json']:shutil.copy2(root/name,stage/name)
shutil.copytree(root/'templates/llama.cpp-win-x86_64-special-polystrata-avx2-2.86.1',stage/'template',dirs_exist_ok=True)
shutil.copy2('work/setup.py',stage/'setup.py')
# The embedded interpreter uses explicit import paths, including the server package.
s=(stage/'router.py').read_text()
s=s.replace("env['PYTHONPATH']=state['poly_terminal']", "env['PYTHONPATH']=state['poly_terminal']+os.pathsep+str(home/'site-packages')")
(stage/'router.py').write_text(s)
print('Staged payload')
