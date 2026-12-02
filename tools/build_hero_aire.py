"""Imagen grande de "Calidad de aire" -> media/secciones/aire.webp (en color), según el boceto del usuario:
colectivo grande con líneas de corriente (izquierda, en grises) y cuatro instantes de la concentración
del aerosol (0, 4, 8 y 12 s) en una grilla 2×2 a la derecha.
Fuentes: fuentes/fotos/_de_figma/3/02_*.png (panel a) y 01_*.png (instantes), figuras del trabajo publicado."""
import os, glob
import numpy as np
from PIL import Image, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'fuentes', 'fotos', '_de_figma', '3')
W, H = 2400, 700                                    # 24:7, como .shero

def blanco(f):
    im = Image.open(glob.glob(os.path.join(SRC, f))[0]).convert('RGBA')
    bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); return bg.convert('RGB')

def escala(im, w=None, h=None):
    w = w or round(im.width * h / im.height); h = h or round(im.height * w / im.width)
    return im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))

out = Image.new('RGB', (W, H), 'white')
# izquierda: colectivo (vista lateral, panel a), grande y recortado por la izquierda
bus = escala(blanco('02_*.png').crop((60, 262, 786, 471)), h=int(H * 0.86))
xb = 1280 - bus.width                               # el frente queda a x = 1280
out.paste(bus, (xb, int(H * 0.04)))
# derecha: instantes 0, 4, 8 y 12 s (columna izquierda de la figura, con su rótulo), en 2×2
fig = blanco('01_*.png')
filas = [(0, 107), (105, 212), (211, 318), (317, 423)]
cw = 520; x0 = W - 2 * cw - 70; y0 = 20
for k, (a0, a1) in enumerate(filas):
    t = escala(fig.crop((0, a0, 332, a1)), w=cw)
    out.paste(t, (x0 + (k % 2) * (cw + 20), y0 + (k // 2) * (t.height + 10)))
p = os.path.join(REPO, 'media', 'secciones', 'aire.webp')
out = out.resize((1920, round(H * 1920 / W)), Image.LANCZOS)
out.save(p, 'WEBP', quality=80, method=6)
print('aire', out.size, os.path.getsize(p) // 1024, 'KB')
