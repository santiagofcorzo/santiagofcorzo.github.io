"""Figuras de cada tema (export del A4 en fuentes/fotos/_de_figma/<página>/<n>_*.png)
-> media/temas/<trabajo>/<tema>_<k>.webp. Los temas se numeran desde 1 en el orden de build_page.py."""
import os, glob, shutil
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'fuentes', 'fotos', '_de_figma')
MAP = {
 'candu': {1: ['2-1-B/01', '2-1-B/02', '2-1-B/03', '2-1-C/04', '2-1-C/05'],
           2: ['2-1-C/01', '2-1-C/02', '2-1-C/03', '2-1-C/06', '2-1-C/07'],
           3: ['2-1-C/08', '2-1-C/09', '2-1-C/10', '2-1-C/11']},
 'atucha': {1: ['2-2-B/01', '2-2-B/02', '2-2-B/03', '2-2-B/04'],
            2: ['2-2-B/05', '2-2-B/06'],
            3: ['2-2-D/01', '2-2-D/02'],
            4: ['2-2-C/03', '2-2-C/01', '2-2-C/02', '2-2-C/04', '2-2-C/05', '2-2-C/06']},
 'carem': {1: ['2-3-B/09', '2-3-B/10'], 2: ['2-3-B/06', '2-3-B/07'], 3: ['2-3-B/01'],
           4: ['2-3-B/04', '2-3-B/05', '2-3-C/03', '2-3-C/02'], 5: ['2-3-B/11', '2-3-C/04'],
           6: ['2-3-B/08'], 7: ['2-3-B/03', '2-3-B/02'], 8: ['2-3-C/01']},
 'otros_nuclear': {1: ['2-5-A/01', '2-5-A/04', '2-5-A/05', '2-5-A/02'],
                   2: ['2-5-A/06', '2-5-A/07', '2-5-A/08', '2-5-A/10', '2-5-A/09'],
                   3: ['2-5-B/05', '2-5-B/09', '2-5-B/08', '2-5-B/06', '2-5-B/07'],
                   4: ['2-5-B/01', '2-5-B/02', '2-5-B/04', '2-5-B/03'],
                   5: ['2-5-C/01', '2-5-C/02']},
}
out = os.path.join(REPO, 'media', 'temas'); shutil.rmtree(out, ignore_errors=True)
tot = 0
for w, temas in MAP.items():
    os.makedirs(os.path.join(out, w))
    for t, refs in temas.items():
        for k, ref in enumerate(refs):
            pg, n = ref.split('/')
            f = glob.glob(os.path.join(SRC, pg, n + '_*.png'))[0]
            im = Image.open(f).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg.convert('RGB')
            if im.width > 1400:
                im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
            im.save(os.path.join(out, w, '%d_%d.webp' % (t, k)), 'WEBP', quality=80, method=6); tot += 1
print(tot, 'figuras')
