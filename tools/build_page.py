import sys, html, os, json
SP, REPO = sys.argv[1], sys.argv[2]
E = html.escape
P = [  # grupo, slot, años, lugar, cliente, título, descripción, etiquetas
 ("Industria nuclear","01_candu_embalse","2012 – 2018","Central Embalse","Autoridad Regulatoria Nuclear","Seguridad en centrales tipo CANDU","Modelo termohidráulico de planta de la Central Nuclear Embalse para licenciamiento y análisis de seguridad. Se simularon pérdidas de refrigerante de distintos tamaños, roturas en líneas de vapor y alimentación, pérdida total del suministro eléctrico y creep en tubos de presión.","RELAP5 · LOCA · Station Blackout"),
 ("Industria nuclear","02_atucha","2013 – 2022","Atucha I y II","Autoridad Regulatoria Nuclear","Estudios termohidráulicos en Atucha I y II","Construcción y puesta a punto de modelos de planta, complementados con modelos CFD del recipiente de presión y los canales de refrigeración. Se evaluaron pérdida de flujo, roturas en el circuito moderador y pérdida de suministro en la máquina de recambio.","RELAP5 · CFD · Accidentes base de diseño"),
 ("Industria nuclear","03_carem","2022 – hoy","CAREM-25","CNEA","Modelado del sistema primario del reactor CAREM","Análisis CFD de generadores de vapor, envolvente del núcleo, domo, inyección de agua en el downcomer y sistemas rompesifones, junto con eventos de despresurización y un modelo integral de la vasija.","OpenFOAM · Transferencia de calor conjugada · Bifásico"),
 ("Industria nuclear","04_smr_reflector","2023 – 2024","Reactores modulares","CONICET · CNPq","Refrigeración del reflector en reactores SMR","Modelado multifísico de reactores modulares pequeños, con foco en la refrigeración del reflector mediante transferencia de calor conjugada.","OpenFOAM · CHT"),
 ("Industria nuclear","05_rompesifones","2017 – 2024","Reactores de investigación","","Sistemas rompesifones y otros estudios","Simulación y ensayos de sistemas rompesifones en reactores tipo pileta abierta, piletas de combustible gastado, el reactor TRIGA IPR-R1 y mezclado en la facilidad ROCOM.","VOF · Validación experimental · Acople 0D/3D"),
 ("Calidad de aire","06_colectivos_subte","2021 – 2023","Transporte público","Santa Fe · CABA","Ventilación y dispersión de aerosoles en colectivos y subte","Modelo CFD de los patrones de ventilación dentro de colectivos urbanos y vagones de subte, con distintas configuraciones de HVAC y apertura de ventanas, para evaluar el riesgo de transmisión aérea y optimizar la ventilación.","CFD · HVAC · Transporte de contaminantes"),
 ("Calidad de aire","07_ventilacion_plantas","2023","Plantas CCU","Proactiva Ingeniería","Ventilación en plantas industriales","Eficiencia de ventilación y concentración de CO₂ en salas de cervecería, y ventilación en zonas de compresores de amoníaco.","CFD · Seguridad industrial"),
 ("Procesos industriales","08_secadero_madera","2024","Montevideo, Uruguay","","Secadero de madera","Simulación y mediciones del secado en un secadero tipo Oxford: flujo de aire, temperatura y transporte de humedad, para lograr un secado más uniforme y reducir defectos en la madera.","CHT fluido-sólido · Mediciones"),
 ("Procesos industriales","09_colapso_tanque","2015","YPF","","Colapso de un tanque de almacenamiento","Cargas hidráulicas por el impacto del fluido tras la rotura catastrófica de un tanque, mecanismo de falla de las contenciones y propuestas de rediseño.","VOF · Seguridad de procesos"),
 ("Procesos industriales","10_decapado_alto_horno","2015 · 2019","Ternium · Siderar","","Línea de decapado y tope de alto horno","Flujo y condiciones térmicas en la línea de decapado de chapa laminada, y distribución de temperatura por la descarga de gases en el tope de un alto horno.","Termohidráulica · Siderurgia"),
 ("Procesos industriales","11_nave_avicola","2021","Agrofood S.A.","","Nave avícola","CFD y mediciones de las condiciones ambientales de una nave de producción de huevos, para evitar la mortandad de aves en períodos de calor intenso y mejorar el control.","Confort térmico · Control"),
 ("Procesos industriales","12_desgaste_tubos","2021","YTEC","","Desgaste en tubos de hidrocarburos","Estudio CFD del desgaste en tuberías de transporte de hidrocarburos.","Erosión · Multifase"),
]
def media(slot, title):
    d = os.path.join(REPO, 'media', 'proyectos')
    for ext in ('mp4',):
        f = os.path.join(d, slot + '.' + ext)
        if os.path.exists(f):
            poster = 'media/proyectos/%s.jpg' % slot
            return ('<video class="media" src="media/proyectos/%s.mp4" poster="%s" muted loop playsinline preload="none" '
                    'aria-label="%s"></video>') % (slot, poster, E(title))
    for ext in ('webp', 'jpg', 'png'):
        if os.path.exists(os.path.join(d, slot + '.' + ext)):
            return '<img class="media" src="media/proyectos/%s.%s" alt="%s" loading="lazy">' % (slot, ext, E(title))
    return '<div class="media ph" aria-hidden="true"><span>imagen pendiente</span></div>'
out, g = [], None
for grp, slot, an, lug, cli, tit, desc, tags in P:
    if grp != g:
        if g: out.append('  </div>')
        out.append('  <div class="wrap group">\n    <h3 class="row"><span class="sp"></span>%s</h3>' % E(grp)); g = grp
    meta = '<b>%s</b><span>%s</span>' % (E(an), E(lug)) + ('<span>%s</span>' % E(cli) if cli else '')
    out.append('''    <article class="proj row">
      <div class="meta">%s</div>
      <div class="col pbody">
        <div class="ptext"><h4>%s</h4><p>%s</p><p class="tags">%s</p></div>
        %s
      </div>
    </article>''' % (meta, E(tit), E(desc), E(tags), media(slot, tit)))
out.append('  </div>')
pj = open(SP + '/pubs_j.html').read(); pc = open(SP + '/pubs_c.html').read()
nj, nc = pj.count('<li'), pc.count('<li')
t = open(SP + '/index_tpl.html').read()
t = t.replace('@@PROYECTOS@@', '\n'.join(out)).replace('@@PJ@@', pj).replace('@@PC@@', pc).replace('@@NJ@@', str(nj)).replace('@@NC@@', str(nc))
open(os.path.join(REPO, 'index.html'), 'w').write(t)
print('ok', nj, nc)
