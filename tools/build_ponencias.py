"""Láminas de las ponencias para la vista previa en la web.
Cada media/ponencias/<id>.pdf -> media/ponencias/<id>/NN.webp (1600 px de ancho).
Uso: python3 tools/build_ponencias.py   (rehace solo las que falten o cuyo PDF sea más nuevo)"""
import os, glob, subprocess, tempfile, shutil
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(REPO, 'media', 'ponencias')
for pdf in sorted(glob.glob(os.path.join(D, '*.pdf'))):
    pid = os.path.splitext(os.path.basename(pdf))[0]; out = os.path.join(D, pid)
    hechas = glob.glob(os.path.join(out, '*.webp'))
    if hechas and min(os.path.getmtime(f) for f in hechas) > os.path.getmtime(pdf):
        print(pid, 'al día', len(hechas)); continue
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['pdftoppm', '-scale-to-x', '1600', '-scale-to-y', '-1', '-png', pdf, os.path.join(tmp, 'p')],
                       check=True, stderr=subprocess.DEVNULL)
        for k, f in enumerate(sorted(glob.glob(os.path.join(tmp, 'p-*.png'))), 1):
            Image.open(f).convert('RGB').save(os.path.join(out, '%02d.webp' % k), 'WEBP', quality=78, method=6)
    n = len(glob.glob(os.path.join(out, '*.webp')))
    print(pid, n, 'láminas', sum(os.path.getsize(f) for f in glob.glob(os.path.join(out, '*.webp'))) // 1024, 'KB')
