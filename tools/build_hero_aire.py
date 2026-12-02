"""Imagen grande de "Calidad de aire" -> media/secciones/aire.webp (en color), según el boceto del usuario:
colectivo grande con líneas de corriente (izquierda, en grises) y cuatro instantes de la concentración
del aerosol (0, 4, 8 y 12 s) apilados a la derecha.
Fuentes: fuentes/fotos/_de_figma/3/02_*.png (panel a) y 01_*.png (instantes), figuras del trabajo publicado."""
import os, glob
import numpy as np
from PIL import Image, ImageFilter
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'fuentes', 'fotos', '_de_figma', '3')
W, H = 2400, 1050                                   # 16:7, como .shero

def blanco(f):
    im = Image.open(glob.glob(os.path.join(SRC, f))[0]).convert('RGBA')
    bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); return bg.convert('RGB')

def escala(im, w=None, h=None):
    w = w or round(im.width * h / im.height); h = h or round(im.height * w / im.width)
    return im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))

out = Image.new('RGB', (W, H), 'white')
# izquierda: colectivo (vista lateral, panel a), grande y recortado por la izquierda
bus = escala(blanco('02_*.png').crop((60, 262, 786, 471)), h=int(H * 0.72))
xb = 1540 - bus.width                               # el frente queda a x = 1540
out.paste(bus, (xb, int(H * 0.08)))
# derecha: instantes 0, 4, 8 y 12 s (columna izquierda de la figura, con su rótulo)
fig = blanco('01_*.png')
filas = [(0, 107), (105, 212), (211, 318), (317, 423)]
cw = 640; y = 10; x = W - cw - 90
for y0, y1 in filas:
    t = escala(fig.crop((0, y0, 332, y1)), w=cw)
    out.paste(t, (x, y)); y += t.height + 2
p = os.path.join(REPO, 'media', 'secciones', 'aire.webp')
out = out.resize((1920, round(H * 1920 / W)), Image.LANCZOS)
out.save(p, 'WEBP', quality=80, method=6)
print('aire', out.size, os.path.getsize(p) // 1024, 'KB')
