import json, sys, html, re
SP = sys.argv[1] if len(sys.argv) > 1 else __import__('os').path.dirname(__import__('os').path.abspath(__file__))
cr = json.load(open(SP + '/cr_f.json'))
amca = json.load(open(SP + '/amca_y.json'))
E = html.escape

def ini(given):
    parts = re.split(r'[\s\-]+', given.strip())
    return ' '.join(p[0] + '.' for p in parts if p and p[0].isalpha())

def fmt_authors(names):
    out = []
    for n in names:
        s = E(n)
        if 'Corzo' in n:
            s = '<b>' + s + '</b>'
        out.append(s)
    return ', '.join(out)

def cr_authors(it):
    r = []
    for a in it.get('author', []):
        fam = a.get('family', '')
        g = a.get('given', '')
        if fam in ('Corzo', 'F. Corzo'):
            r.append('S. F. Corzo'); continue
        r.append((ini(g) + ' ' + fam).strip())
    return r

def amca_authors(s):
    r = []
    for n in [x.strip() for x in s.split(',') if x.strip()]:
        p = n.split()
        if 'Corzo' in n:
            r.append('S. F. Corzo'); continue
        r.append(' '.join(w[0] + '.' for w in p[:-1]) + ' ' + p[-1])
    return r

def title_case_fix(t):
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return t.replace('OpenFOAM(R)', 'OpenFOAM®')

jour, conf = [], []
for it in cr:
    doi = it['DOI']; ct = (it.get('container-title') or [''])[0]
    if it['type'] == 'posted-content' or 'ssrn' in doi or 'rs.3.rs' in doi:
        continue
    y = min(it['issued']['date-parts'][0][0], 2026)
    rec = dict(y=y, t=title_case_fix(it['title'][0]), a=cr_authors(it), url='https://doi.org/' + doi)
    if ct.startswith('Mecánica Computacional') or ct.startswith('Resúmenes de Mecánica'):
        rec['v'] = ct + (' (resumen)' if ct.startswith('Resúmenes') else '')
        rec['v'] = 'Mecánica Computacional · ENIEF/MECOM' if ct.startswith('Mecánica') else 'Resúmenes de Mecánica Computacional · MECOM'
        conf.append(rec)
    elif it['type'].startswith('proceedings'):
        rec['v'] = ct; conf.append(rec)
    else:
        rec['v'] = html.unescape(ct); jour.append(rec)
# SENCIR (autores mal cargados en Crossref)
conf.append(dict(y=2023, t='Simulación termo-hidráulica del generador de vapor RD-14M bajo eventos transitorios rápidos',
                 a=['D. M. Godino', 'S. F. Corzo', 'D. E. Ramajo'], url='https://doi.org/10.29327/vi_sencir.548058',
                 v='VI Semana Nacional de Engenharia Nuclear e da Energia e Ciências das Radiações (SENCIR)'))
for o in amca:
    conf.append(dict(y=int(o['year']), t=o['title'], a=amca_authors(o['au']), url=o['url'],
                     v='Mecánica Computacional · ENIEF/MECOM, vol. ' + o['vol'].split('.')[0].replace('Volume ', '')))
fixes = {'Transient Numerical Assessment of Race Car Dry-Sump Oil Under Extreme Maneuvers': None}
def li(r):
    return ('<li class="pub row"><span class="py">%d</span><div class="col"><a href="%s" target="_blank" rel="noopener">%s</a>'
            '<span class="pa">%s</span><span class="pv">%s</span></div></li>') % (r['y'], E(r['url']), E(r['t']), fmt_authors(r['a']), E(r['v']))
for L in (jour, conf):
    L.sort(key=lambda r: (-r['y'], r['t']))
# datos para otros usos (CV): mismas listas en JSON
json.dump(dict(journals=jour, congresos=conf), open(SP + '/pubs.json', 'w'), ensure_ascii=False, indent=1)
open(SP + '/pubs_j.html', 'w').write('\n'.join(li(r) for r in jour))
open(SP + '/pubs_c.html', 'w').write('\n'.join(li(r) for r in conf))
print(len(jour), 'journals', len(conf), 'congresos')
for r in jour: print(r['y'], r['v'][:40], '|', r['t'][:70])
