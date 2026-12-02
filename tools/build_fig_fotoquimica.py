"""Figura del ciclo fotoestacionario NO–NO2–O3 para el trabajo de calidad de aire urbana
-> media/proyectos/14_urbano_7.webp
Izquierda: NO2 en el cañón con sol pleno y con media sombra (paper Atmospheric Environment 2026, fig. de sombras,
fuentes/urbano/imgpaper/p-011.png). Derecha: las reacciones (5)-(7) del paper como ciclo."""
import os, io
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyArrowPatch, Circle
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(REPO, 'fuentes', 'cv', 'fonts')
for f in ('Figtree-Regular.ttf', 'Figtree-SemiBold.ttf', 'Figtree-BoldItalic.ttf'):
    fm.fontManager.addfont(os.path.join(FONTS, f))
plt.rcParams.update({'font.family': 'Figtree', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Figtree',
                     'mathtext.it': 'Figtree:italic', 'mathtext.bf': 'Figtree:bold'})
INK, INK2, MUTED = '#1d2939', '#30374f', '#667085'

src = Image.open(os.path.join(REPO, 'fuentes', 'urbano', 'imgpaper', 'p-011.png')).convert('RGB')
sol = np.asarray(src.crop((0, 0, 550, 410)))
sombra = np.asarray(src.crop((560, 0, 1110, 410)))
cbar = np.asarray(src.crop((1440, 575, 1560, 780)))

fig = plt.figure(figsize=(18, 8.4), dpi=100)
fig.patch.set_facecolor('white')
fig.text(0.03, 0.92, 'Química fotoestacionaria en un cañón urbano', fontsize=30, color=INK,
         fontweight='bold', fontstyle='italic')
fig.text(0.03, 0.865, 'NO$_2$ en el cañón (ppb): con sol pleno y con media sombra de los edificios',
         fontsize=17, color=MUTED)
for k, (im, t) in enumerate(((sol, 'Sol pleno'), (sombra, 'Media sombra'))):
    ax = fig.add_axes([0.03 + k * 0.235, 0.12, 0.22, 0.68]); ax.imshow(im); ax.axis('off')
    ax.set_title(t, fontsize=19, color=INK2, pad=8)
ax = fig.add_axes([0.505, 0.30, 0.05, 0.32]); ax.imshow(cbar); ax.axis('off')
fig.text(0.03, 0.06, 'La sombra frena la fotólisis del NO$_2$: con media sombra el NO$_2$ sube cerca de un 54 %.',
         fontsize=15, color=MUTED)

# ciclo de reacciones
ax = fig.add_axes([0.58, 0.04, 0.41, 0.84]); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
P = {'no2': (5, 8.3), 'no': (8.4, 2.6), 'o3': (1.6, 2.6)}
def nodo(p, txt):
    ax.add_patch(Circle(p, 1.15, fc='#f2f4f7', ec=INK, lw=2.2))
    ax.text(*p, txt, ha='center', va='center', fontsize=26, color=INK, fontweight='bold')
nodo(P['no2'], 'NO$_2$'); nodo(P['no'], 'NO + O'); nodo(P['o3'], 'O$_3$')
def flecha(a, b, rad, col):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle='arc3,rad=%s' % rad, arrowstyle='-|>,head_length=12,head_width=7',
                                 lw=3, color=col, shrinkA=62, shrinkB=62))
flecha(P['no2'], P['no'], -0.25, '#e8a317')
flecha(P['no'], P['o3'], -0.25, '#1570ef')
flecha(P['o3'], P['no2'], -0.25, '#b42318')
# sol sobre la fotólisis
sx, sy = 8.9, 7.4
ax.add_patch(Circle((sx, sy), 0.45, fc='#fdb022', ec='none'))
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    ax.plot([sx + 0.62 * np.cos(a), sx + 0.9 * np.cos(a)], [sy + 0.62 * np.sin(a), sy + 0.9 * np.sin(a)], color='#fdb022', lw=2.5)
kw = dict(fontsize=16, color=INK2, ha='center', va='center')
ax.text(6.05, 5.75, 'fotólisis\nNO$_2$ + h$\\nu$ → NO + O', **kw)
ax.text(5.0, 0.75, 'O + O$_2$ + M → O$_3$ + M', **kw)
ax.text(3.95, 4.55, 'titulación del ozono\nO$_3$ + NO → NO$_2$ + O$_2$', **kw)
buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=100, facecolor='white'); plt.close(fig)
out = Image.open(buf).convert('RGB')
p = os.path.join(REPO, 'media', 'proyectos', '14_urbano_7.webp')
out.save(p, 'WEBP', quality=85, method=6); print(p, out.size, os.path.getsize(p) // 1024, 'KB')
