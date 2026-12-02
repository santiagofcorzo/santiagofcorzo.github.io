"""Imagen grande de "Eficiencia energética en viviendas" -> media/secciones/viviendas.webp (en color).
Combina el render de la vivienda de la carátula de la ponencia MECOM 2026 (izquierda, en grises)
con el campo de radiación simulado sobre la misma vivienda (derecha), separados por un corte diagonal.
Fuentes: fuentes/radiacion/MECOM2026_Radiacion.pdf (pág. 1) y fuentes/radiacion/costera.png.
Necesita pdftoppm."""
import os, subprocess, tempfile
import numpy as np
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAD = os.path.join(REPO, 'fuentes', 'radiacion')
W, H = 2400, 1200

with tempfile.TemporaryDirectory() as d:
    subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-r', '300', '-png',
                    os.path.join(RAD, 'MECOM2026_Radiacion.pdf'), os.path.join(d, 'p')],
                   check=True, stderr=subprocess.DEVNULL)
    pag = Image.open(os.path.join(d, 'p-01.png')).convert('RGB')
casa = pag.crop((0, 2700, 3560, 4500))            # render de la vivienda (abajo a la izquierda)

# izquierda: render, corrido para que las personas queden enteras
bg = np.array([196, 196, 196], float)
c = np.array(casa.resize((int(casa.width * H / casa.height), H), Image.LANCZOS)).astype(float)
off = 200
A = np.zeros((H, W, 3)) + bg
A[:, :min(W, c.shape[1] - off)] = c[:, off:off + W]

# derecha: simulación de la vivienda (fuentes/radiacion/costera.png: flujo neto, julio 16 h),
# sin barra de colores ni rótulo, con el fondo beige pasado al gris claro del panel
pbg = np.array([226, 228, 231], float)
sim = np.array(Image.open(os.path.join(RAD, 'costera.png')).convert('RGB')).astype(float)
beige = np.array([220, 219, 196], float)
sim[:60, :400] = beige                               # barra de colores
sim[480:, :260] = beige                              # "t = 16.11 h / Julio"
sim = sim[7:582, 20:888]                             # sin el marco blanco
k = np.clip(1 - np.linalg.norm(sim - beige, axis=2) / 28, 0, 1)[..., None]
sim = sim + k * (pbg - beige)
sw = 1150
s = np.array(Image.fromarray(np.clip(sim, 0, 255).astype('uint8')).resize(
    (sw, int(sim.shape[0] * sw / sim.shape[1])), Image.LANCZOS)).astype(float)
sh = s.shape[0]
B = np.zeros((H, W, 3)) + pbg
x0, y0 = W - sw - 40, (H - sh) // 2 + 20
m = np.ones(s.shape[:2]); fr = 110                   # bordes suaves (no se nota el recuadro)
m[:, :fr] *= np.linspace(0, 1, fr)[None, :]
m[:, -fr:] *= np.linspace(1, 0, fr)[None, :]; m[-fr:, :] *= np.linspace(1, 0, fr)[:, None]
m[:fr, :] *= np.linspace(0, 1, fr)[:, None]
reg = B[y0:y0 + sh, x0:x0 + sw]
B[y0:y0 + sh, x0:x0 + sw] = reg * (1 - m[..., None]) + s * m[..., None]

# corte diagonal suave con una línea fina
yy, xx = np.mgrid[0:H, 0:W]
edge = 1120 + (H / 2 - yy) * 0.35
t = np.clip((xx - edge) / 90 + 0.5, 0, 1); t = t * t * (3 - 2 * t)
O = A * (1 - t[..., None]) + B * t[..., None]
line = np.exp(-((xx - edge) / 2.2) ** 2)
O = O * (1 - 0.5 * line[..., None]) + 255 * 0.5 * line[..., None]

im = Image.fromarray(np.clip(O, 0, 255).astype('uint8')).resize((1920, 960), Image.LANCZOS)
p = os.path.join(REPO, 'media', 'secciones', 'viviendas.webp')
im.save(p, 'WEBP', quality=78, method=6)
print('viviendas', im.size, os.path.getsize(p) // 1024, 'KB')
