"""Imágenes grandes de los títulos principales (estilo portfolio A4) -> media/secciones/<id>.webp
Fuente: export de Figma en fuentes/fotos/_de_figma/<página>/00_*.png"""
import os, glob
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'fuentes', 'fotos', '_de_figma')
MAP = {  # título principal -> página del A4 cuya imagen grande se usa
    'nuclear': '2-1',     # corte del edificio del reactor CANDU (portfolio A4, página 2-1)
    'industria': '5',     # apertura "Aportes en la industria" del A4 (posible foto de stock)
    # 'viviendas': la arma tools/build_hero_viviendas.py (render + simulación, en color)
    # 'aire': la arma tools/build_hero_aire.py (colectivo + instantes de concentración, en color)
}
out = os.path.join(REPO, 'media', 'secciones'); os.makedirs(out, exist_ok=True)
for slot, pg in MAP.items():
    f = glob.glob(os.path.join(SRC, pg, '00_*.png'))[0]
    im = Image.open(f)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg
    im = im.convert('L')
    if im.width > 1920:
        im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
    p = os.path.join(out, slot + '.webp'); im.save(p, 'WEBP', quality=72, method=6)
    print(slot, im.size, os.path.getsize(p) // 1024, 'KB')
