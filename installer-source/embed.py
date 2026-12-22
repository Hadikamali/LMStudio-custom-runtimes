from pathlib import Path
import zipfile
stage=Path('work/stage')
with zipfile.ZipFile('work/python.zip') as z:z.extractall(stage/'python')
(stage/'python/python314._pth').write_text('python314.zip\n.\n..\n../site-packages\n../terminal\nimport site\n')
print('Embedded Python ready')
