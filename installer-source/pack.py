from pathlib import Path
import zipfile, shutil
stage=Path('work/stage')
for name in ['test_install.py','engines.json','installation.json']:
 (stage/name).unlink(missing_ok=True)
shutil.copy2(r'C:\Users\GwT-8\Desktop\LMStudio-custom-runtimes\polystrata-base.json',stage/'polystrata-base.json')
with zipfile.ZipFile('work/payload.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in stage.rglob('*'):
  if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc': z.write(p,p.relative_to(stage).as_posix())
print('Payload bytes:',Path('work/payload.zip').stat().st_size)
