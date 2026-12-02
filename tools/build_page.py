"""Arma index.html a partir de tools/index_tpl.html.
Contenido de trabajos: títulos y subtítulos del archivo Temas (sin números ni años) + detalle del CV."""
import html, os, glob, json
HERE = os.path.dirname(os.path.abspath(__file__)); SP, REPO = HERE, os.path.dirname(HERE)
E = html.escape

def T(work, temas):
    """Lista de temas (título, descripción, figuras de media/temas/<work>/<i>_<k>.webp)."""
    res = []
    for i, (tt, dd) in enumerate(temas, 1):
        k = lambda f: int(f.rsplit('_', 1)[1].split('.')[0])
        vs = sorted(glob.glob(os.path.join(REPO, 'media', 'videos', work, '%d_*.mp4' % i)), key=k)
        fs = sorted(glob.glob(os.path.join(REPO, 'media', 'temas', work, '%d_*.webp' % i)), key=k)
        # figuras agregadas a mano (build_temas_img.py borra media/temas, esta carpeta no)
        fs += sorted(glob.glob(os.path.join(REPO, 'media', 'temas_extra', work, '%d_*.webp' % i)), key=k)
        res.append((tt, dd, [os.path.relpath(f, REPO) for f in vs + fs]))
    return res

def im(*names):
    return ['media/proyectos/%s.webp' % n for n in names]

# Títulos principales: id, título, texto, encuadre de la imagen grande (media/secciones/<id>.webp), trabajos.
# Cada trabajo: título, lugar · cliente, descripción, etiquetas, temas (lista), imágenes.
SECCIONES = [
 ("nuclear", "Industria nuclear",
  "Modelos de planta y de CFD para el análisis termohidráulico y la evaluación de accidentes de las centrales nucleares argentinas, en articulación con la Autoridad Regulatoria Nuclear, la CNEA y empresas del sector. Estos trabajos dieron lugar a servicios tecnológicos y publicaciones científicas.",
  "50% 40%",
  [
   ("Estudios termohidráulicos en centrales tipo CANDU", "Central Nuclear Embalse · Autoridad Regulatoria Nuclear",
    "Modelo de planta de la Central Nuclear Embalse en RELAP5 para licenciamiento y evaluaciones de seguridad, complementado con modelos detallados de los tubos de presión y de los generadores de vapor.",
    "RELAP5 · LOCA · Station Blackout · Creep",
    T('candu', [
     ("Evaluación de seguridad en centrales tipo CANDU empleando modelos de planta",
      "Construcción del modelo de planta (primario, secundario y sistemas de control) para licenciamiento ante la ARN. Para cada evento se analizaron la evolución del accidente, la secuencia y los criterios de aceptación: pérdida del suministro eléctrico principal, trip de turbina, cierre espurio de válvulas, pérdidas de refrigerante de distintos tamaños, roturas en tubos del GV, en líneas de vapor y de alimentación, bloqueo de canal y station blackout."),
     ("Estudio de deformación por creep térmico en tubos de presión",
      "Deformación por creep a alta temperatura de los tubos de presión de Zr-2,5 %Nb durante un station blackout, acoplando la termohidráulica del canal con el modelo de deformación. Publicado en Nuclear Engineering and Design y en International Journal of Pressure Vessels and Piping."),
     ("Estudios detallados de los generadores de vapor",
      "Modelos CFD del generador de vapor (haz de tubos, separadores y bafles) con evaporación en el secundario, comparados con el código de sistema en ambas ramas."),
    ])),
   ("Estudios termohidráulicos en centrales Atucha I y II", "Atucha I y II · Autoridad Regulatoria Nuclear",
    "Modelos de planta en RELAP5 de Atucha I y II y modelos CFD del recipiente de presión y de los canales combustibles, para evaluaciones de seguridad de la ARN.",
    "RELAP5 · CFD · Accidentes base de diseño",
    T('atucha', [
     ("Modelos detallados de la vasija de presión",
      "Modelos CFD del recipiente de presión de Atucha II: distribución de caudal entre canales, mezcla en los plenos y perfiles de velocidad, fracción de vacío y temperatura."),
     ("Estudio de la evaporación en canales combustibles",
      "Modelo 3D de un canal de refrigeración para calcular la transferencia de calor y la evaporación entre las barras combustibles."),
     ("Evaluación de seguridad en la central Atucha I empleando modelos de planta",
      "Modelo termohidráulico y neutrónico de Atucha I en RELAP para distintas condiciones de operación, y evolución de la máquina de recambio ante la pérdida total del suministro eléctrico."),
     ("Evaluación de seguridad en la central Atucha II empleando modelos de planta",
      "Modelo de planta (primario, moderador, secundario y control) con estado estacionario y accidentes operacionales y de base de diseño: pérdida del suministro eléctrico principal, apagado de bombas principales, pérdida de vacío en el condensador, trip de turbina, LOCA en el sistema moderador y station blackout en la máquina de recambio. Publicado en Nuclear Engineering and Design."),
    ])),
   ("Estudios termohidráulicos en la central CAREM", "CAREM-25 · CNEA",
    "Modelado CFD del sistema primario del reactor CAREM-25, acompañando las etapas de diseño y licenciamiento.",
    "OpenFOAM · Transferencia de calor conjugada · Bifásico",
    T('carem', [
     ("Análisis de los sistemas rompesifones",
      "Análisis CFD de la Tee rompesifones en las cañerías del reactor: ruptura del sifón y alternativas de rediseño."),
     ("Análisis de la transferencia de energía en la zona del tabique del GV",
      "Modelo termohidráulico acoplado de los plenos del generador de vapor para evaluar la transferencia de energía en el tabique y las zonas de mayor carga térmica."),
     ("Estudio de la transferencia de energía en el domo",
      "Flujo y mezclado en el domo, estratificación térmica y transferencia de energía en la zona superior de la vasija."),
     ("Análisis de la transferencia de energía en los tubos del GV",
      "Modelo CFD del haz de tubos helicoidales: transferencia de calor primario-secundario, coeficientes por tubo y distribución de temperaturas en el GV."),
     ("Estudio de un evento de despresurización brusca en la vasija",
      "Evento de pérdida de refrigerante con descarga líquido-vapor en cañerías: evolución de la presión y del caudal."),
     ("Evaluación de la transferencia de energía en los internos de los GV",
      "Distribución de temperatura y transferencia de energía en los componentes internos de los generadores de vapor, para verificar sus condiciones térmicas."),
     ("Evaluación de la transferencia de calor en la envolvente del núcleo",
      "Cálculo CFD de la envolvente del núcleo en operación: transferencia de calor, temperaturas y gradientes en el barrel y en el agua estanca."),
     ("Modelo de vasija completa",
      "Modelo 3D integral de la vasija que acopla núcleo, generadores de vapor y downcomer, aplicado a la inyección de agua en la maniobra de arranque."),
    ])),
   ("Estudios termohidráulicos en el reactor ACR300", "ACR-300 · MEITNER Energy",
    "Modelos termohidráulicos en RELAP para el reactor modular ACR-300.",
    "RELAP5 · Contención · MSLB",
    T('acr300', [
     ("Desarrollo de modelos termohidráulicos para evaluar la contención",
      "Modelo de la contención del ACR-300 desarrollado en RELAP."),
     ("Modelos detallados de los generadores de vapor",
      "Modelos detallados de los generadores de vapor, aplicados al estudio de pérdida de refrigerante por rotura de la línea de vapor principal (MSLB)."),
    ])),
   ("Otros aportes en el sector nuclear", "Reactores de investigación, PWR y BWR",
    "Estudios con CFD y códigos de sistema, en buena parte validados con datos experimentales y publicados en revistas internacionales, junto con grupos de Argentina y Brasil.",
    "VOF · CFD · Validación experimental · Acople 0D/3D",
    T('otros_nuclear', [
     ("Estudios de pressurized thermal shock (PTS) en vasijas de reactores PWR",
      "Mezclado del agua fría inyectada en la vasija de un PWR, base para evaluar el choque térmico presurizado, validado con la facilidad ROCOM mediante CFD y TRACE5."),
     ("Estudios de la limitación de flujo a contracorriente (CCFL) en reactores PWR",
      "Flujo a contracorriente en la pierna caliente de un PWR con modelos VOF-RANS y RELAP5, validados con experimentos aire-agua. Publicado en Nuclear Engineering and Design."),
     ("Análisis de seguridad en reactores de pileta abierta",
      "Sistema de refrigeración de reactores de pileta abierta con un enfoque multidominio que acopla modelos de sistema y CFD. Publicado en Nuclear Engineering and Design."),
     ("Evaluación de la refrigeración de combustibles gastados en repositorios geológicos",
      "Comportamiento térmico del combustible gastado en un repositorio geológico (canister, fundición de hierro, bentonita y roca), comparando ANSYS y OpenFOAM."),
     ("Estudio de sistemas rompesifones convencionales",
      "Sistemas rompesifones de reactores de investigación tipo pileta abierta, simulados con CFD y validados con ensayos. Publicado en Journal of Nuclear Engineering and Radiation Science."),
     ("Capacidad de las piletas supresoras de presión",
      "Mezcla y estratificación térmica en la pileta supresora de un reactor BWR al condensar vapor, simulada en OpenFOAM y validada con un experimento a escala 1/20 de Fukushima Daiichi Unidad 3. La condensación se representa con fuentes de calor y de energía turbulenta, sin resolver el vapor, y se propone una correlación para la agitación en función del caudal. Presentado en MECOM 2026."),
    ]), [], [("Ponencia MECOM 2026: piletas supresoras (PDF)", "media/ponencias/MECOM2026_Supresora.pdf")]),
  ]),
 ("industria", "Otros aportes en la industria",
  "Servicios tecnológicos y proyectos con empresas, donde la mecánica computacional ayuda a entender una falla, rediseñar un componente o mejorar un proceso productivo.",
  "50% 40%",
  [
   ("Estudio del colapso de un tanque de combustible", "YPF",
    "Cargas hidráulicas por el impacto del fluido tras la rotura catastrófica de un tanque de almacenamiento de crudo, mecanismo de falla de los muros de contención y propuestas de rediseño. Publicado en Journal of Loss Prevention in the Process Industries.",
    "VOF · Seguridad de procesos", [],
    ['media/videos/tanque/%d.mp4' % i for i in range(6)] + im('09_colapso_tanque_0', '09_colapso_tanque_1')),
   ("Detonación en el interior de recipientes", "",
    "Respuesta estructural de un recipiente cilíndrico de acero ante una detonación interna. En lugar de resolver el gas reactivo, la detonación entra como una condición de borde propia en OpenFOAM: un frente de presión que barre la pared interior a la velocidad de Chapman-Jouguet, con pico, decaimiento y valle de presión. Así se obtiene, con una sola simulación estructural de bajo costo, la evolución de las tensiones de von Mises en la envolvente y en los anclajes. Surge de un trabajo para un cliente industrial; la geometría que se muestra es descriptiva.",
    "OpenFOAM · Elastodinámica · Condición de borde propia", [],
    ['media/videos/detonacion/0.mp4']),
   ("Estudio de una pileta de decapado", "Siderar · San Nicolás",
    "Estudio fluidodinámico y térmico del proceso de decapado de chapa laminada en la planta de San Nicolás.",
    "CFD · Siderurgia", [], ['media/videos/decapado/0.mp4'] + im('10_decapado_alto_horno_1', '10_decapado_alto_horno_2')),
   ("Análisis de una nave avícola", "Agrofood S.A.",
    "Simulación y mediciones de las condiciones ambientales en una nave de producción de huevos, para evitar la mortandad de aves en períodos de calor intenso y mejorar el control.",
    "Confort térmico · Mediciones · Control", [], im(*['11_nave_avicola_%d' % i for i in range(4)])),
   ("Transferencia de calor en el tope de un alto horno", "Ternium Argentina · San Nicolás",
    "Simulación CFD de la transferencia de calor y la distribución de temperatura por la descarga de gases en el tope del Alto Horno N.º 2.",
    "CFD · Transferencia de calor · Siderurgia", [], im('10_decapado_alto_horno_0', '10_decapado_alto_horno_3')),
   ("Desgaste en tubos de hidrocarburos", "YTEC",
    "Estudio CFD del desgaste erosivo en tuberías de transporte de hidrocarburos.",
    "Erosión · Multifase", [], im('10_decapado_alto_horno_4', '12_desgaste_tubos_2')),
   ("Rediseño de un depósito de aceite de un auto de competición", "JAS Motorsport",
    "Evaluación de las condiciones de trabajo de un tanque de aceite sometido a las aceleraciones de competición y propuesta de mejora con herramientas de mecánica computacional.",
    "VOF · Diseño", [], ['media/videos/aceite/%d.mp4' % i for i in (0, 2, 3, 4, 9, 15, 18, 19)] + im('12_desgaste_tubos_0', '12_desgaste_tubos_1')),
   ("Estudio de un secadero de madera", "Montevideo, Uruguay",
    "Simulación y mediciones del secado en un secadero solar tipo Oxford: flujo de aire, temperatura y transporte de humedad, para lograr un secado más uniforme y reducir defectos en la madera. Publicado en Drying Technology.",
    "CHT fluido-sólido · Radiación solar · Mediciones", [],
    ['media/videos/secadero/%d.mp4' % i for i in range(2)] + im(*['08_secadero_madera_%d' % i for i in range(5)]),
    [("Ponencia MECOM 2024 (PDF)", "media/ponencias/MECOM2024_Secadero.pdf")]),
  ]),
 ("viviendas", "Eficiencia energética en viviendas",
  "Modelos de transferencia de calor y ventilación para evaluar el desempeño energético de viviendas, en línea con el etiquetado de eficiencia energética de viviendas.",
  "68% 50%",
  [
   ("Simulación de transferencia de energía en viviendas", "",
    "Modelos CFD de transferencia de calor y ventilación en una vivienda unifamiliar, y formación de docentes en el uso del software de etiquetado de viviendas.",
    "CFD · Ventilación · Etiquetado de viviendas", [], []),
   ("Modelos de carga solar en viviendas", "Vivienda Costera II · plan PROCREAR",
    "Metodología en OpenFOAM para calcular la carga radiante sobre los muros exteriores de una vivienda a lo largo del día: radiación superficie a superficie con factores de forma, posición del sol según lugar, fecha y hora, e irradiancia directa y difusa de cielo despejado. Resuelve las sombras propias y las reflexiones múltiples de la geometría real. Se compararon enero y julio con orientaciones oeste y sur, y se obtuvo el flujo recibido y neto en cada superficie como base para condiciones de contorno del diseño térmico. Presentado en MECOM 2026.",
    "OpenFOAM · Radiación superficie a superficie · Posición solar", [],
    ['media/videos/viviendas/carga_solar_0.mp4'] + im(*['13_carga_solar_%d' % i for i in range(1, 8)]),
    [("Ponencia MECOM 2026 (PDF)", "media/ponencias/MECOM2026_Radiacion.pdf")]),
  ]),
 ("aire", "Calidad de aire",
  "Modelos CFD de ventilación y dispersión de contaminantes en espacios cerrados y en la ciudad, para evaluar riesgos de transmisión aérea y la calidad del aire urbano.",
  "72% 50%",
  [
   ("Ventilación y dispersión de aerosoles en colectivos y subte", "Santa Fe · CABA",
    "Modelo CFD de los patrones de ventilación dentro de colectivos urbanos y vagones de subte, con distintas configuraciones de HVAC y apertura de ventanas, para evaluar el riesgo de transmisión aérea y optimizar la ventilación.",
    "CFD · HVAC · Transporte de contaminantes", [],
    ['media/videos/colectivos/%d.mp4' % i for i in range(7)] + im(*['06_colectivos_subte_%d' % i for i in range(6)]),
    [("Ponencia MECOM 2024: deflectores en colectivos (PDF)", "media/ponencias/MECOM2024_Colectivo.pdf")]),
   ("Ventilación en plantas industriales", "Plantas CCU · Proactiva Ingeniería",
    "Eficiencia de ventilación y concentración de CO₂ en salas de cervecería, y ventilación en zonas de compresores de amoníaco.",
    "CFD · Seguridad industrial", [], im(*['07_ventilacion_plantas_%d' % i for i in range(8)])),
   ("Calidad de aire en entornos urbanos y reacciones fotoquímicas", "",
    "Modelos CFD en OpenFOAM de la dispersión de los contaminantes que emite el tránsito en cañones urbanos y manzanas de baja altura. Con reactingFoam se resuelve la química fotoestacionaria NO–NO₂–O₃, con una modificación propia para tener en cuenta la sombra de los edificios sobre la fotólisis, y se evaluó el efecto de la geometría del cañón, la velocidad del viento y la posición del sol: ignorar la química subestima el NO₂, y en cañones profundos la exposición a nivel peatón crece hasta un 33 %. En 3D se estudió además el transporte de gases y de material particulado (Euler–Lagrange) en distintas configuraciones de manzanas. Publicado en Atmospheric Environment y presentado en MECOM 2026.",
    "OpenFOAM · reactingFoam · Química atmosférica · Euler–Lagrange", [],
    im(*['14_urbano_%d' % i for i in (7, 0, 1, 2, 3, 4, 5, 6)]),  # 7 = ciclo fotoquímico (tools/build_fig_fotoquimica.py)
    [("Artículo en Atmospheric Environment (2026)", "https://doi.org/10.1016/j.atmosenv.2026.122337"),
     ("Ponencia MECOM 2026: dispersión en geometrías urbanas (PDF)", "media/ponencias/MECOM2026_Urbano.pdf")]),
  ]),
]

def poster(r):
    """Miniatura: la imagen, o para un video (.mp4) su cuadro fijo (.jpg al lado)."""
    return r[:-4] + '.jpg' if r.endswith('.mp4') else r

def gallery(rel, title):
    v = rel[0].endswith('.mp4')
    main = ('<button type="button" class="main" aria-label="Ampliar"><img src="%s" alt="%s" loading="lazy"%s>'
            '<video muted playsinline preload="none" poster="%s"%s></video></button>') % (
        poster(rel[0]), E(title), ' hidden' if v else '', poster(rel[0]), ' src="%s"' % rel[0] if v else ' hidden')
    th = '<div class="thumbs">' + ''.join('<button type="button" data-src="%s" class="%s" aria-label="Ver"><img src="%s" alt="" loading="lazy"></button>' % (r, ' '.join(c for c in ('on' if i == 0 else '', 'vid' if r.endswith('.mp4') else '') if c), poster(r)) for i, r in enumerate(rel)) + '</div>' if len(rel) > 1 else '<div class="thumbs"></div>'
    return main + th

HERO_COLOR = {'viviendas', 'aire'}  # portadas que van en color (las demás, en grises)
out = []
for k, (sid, stit, sdesc, pos, trabajos) in enumerate(SECCIONES):
    if k: out.append('  </section>')
    # fondo alternado blanco / gris para separar los títulos principales
    out.append('  <section class="grupo%s">' % (' gris' if k % 2 else ''))
    out.append('''  <header class="sec" id="%s">
    <div class="wrap">
      <div class="shero"><img src="media/secciones/%s.webp" alt=""%s style="object-position:%s" loading="lazy"></div>
      <h2><em>%s</em></h2>
      <p class="sdesc">%s</p>
    </div>
  </header>''' % (sid, sid, ' class="color"' if sid in HERO_COLOR else '', pos, E(stit), E(sdesc)))
    for w in trabajos:
        tit, sub, desc, tags, temas, *r = w; rel = r[0] if r else []
        links = r[1] if len(r) > 1 else []  # enlaces opcionales: [(texto, url)]
        for _, u in links:
            assert u.startswith('http') or os.path.exists(os.path.join(REPO, u)), u
        # imágenes del trabajo: las propias, o todas las de sus temas
        todas = rel or [f for _, _, fs in temas for f in fs]
        for r in todas:
            assert os.path.exists(os.path.join(REPO, r)) and os.path.exists(os.path.join(REPO, poster(r))), r
        lst = ''
        if temas:
            items = ''.join('''<li><button type="button" class="tema" aria-pressed="false" data-imgs='%s'><span>%s</span></button><p class="tdesc">%s</p></li>''' % (E(json.dumps(fs)), E(tt), E(dd)) for tt, dd, fs in temas)
            lst = '<p class="tlab">Temas <small>· pasá el mouse o tocá un tema para ver el detalle</small></p><ul class="temas">%s</ul>' % items
        txt = '''<div class="wtxt">
      <h3><em>%s</em></h3>
      %s
      <p class="desc">%s</p>
      %s
      <p class="tags">%s</p>%s
    </div>''' % (E(tit), '<p class="loc">%s</p>' % E(sub) if sub else '', E(desc), lst, E(tags),
             ''.join('\n      <p class="wlink"><a href="%s" target="_blank" rel="noopener">%s ↗</a></p>' % (E(u), E(t)) for t, u in links))
        if todas:
            out.append('''  <article class="work wrap" data-imgs='%s'>\n    <div class="wimg">%s</div>\n    %s\n  </article>''' % (E(json.dumps(todas)), gallery(todas, tit), txt))
        else:
            out.append('  <article class="work solo wrap">\n    %s\n  </article>' % txt)
out.append('  </section>')

# Ponencias (diapositivas): id = nombre de media/ponencias/<id>.pdf; láminas con tools/build_ponencias.py
PONENCIAS = [
 ("MECOM2026_Supresora", 2026,
  "Estratificación térmica en la piscina de supresión de presión de un reactor nuclear: simulación CFD de un experimento a escala 1/20 de Fukushima Daiichi Unidad 3",
  "J. Sarache Piña, S. F. Corzo, D. E. Ramajo", "MECOM 2026"),
 ("MECOM2026_Urbano", 2026,
  "Simulación CFD de la dispersión de contaminantes gaseosos y particulados en geometrías urbanas",
  "M. I. Mendoza, S. F. Corzo, D. E. Ramajo", "MECOM 2026"),
 ("MECOM2026_Radiacion", 2026,
  "Estudio de la transferencia de calor y efecto de la radiación exterior en una vivienda mediante mecánica de fluidos computacional",
  "S. F. Corzo, J. Sarache, D. E. Ramajo", "MECOM 2026"),
 ("MECOM2024_Colectivo", 2024,
  "Design of a deflector to improve airflow inside urban buses using CFD",
  "X. García, N. López, D. M. Godino, D. E. Ramajo, S. F. Corzo", "MECOM 2024"),
 ("MECOM2024_Secadero", 2024,
  "Estudio mediante CFD de un equipo de secado de madera por radiación solar",
  "P. Galione Klot, S. F. Corzo", "MECOM 2024"),
]
# Curso de OpenFOAM: video que recorre las láminas del material (fuentes/cursos/CURSO_OpenFOAM.pdf, sin las de terceros)
CURSO_IMGS = ['media/videos/cursos/openfoam.mp4']
CURSO_TXT = """<div class="wtxt">
      <h3><em>Introducción al modelado por mecánica computacional en OpenFOAM</em></h3>
      <p class="desc">Curso teórico-práctico de 20 h en el que cada tema se trabaja sobre un caso armado de principio a fin: geometría y malla, condiciones de borde, esquemas numéricos, simulación y post-proceso.</p>
      <ul class="mods">
        <li><b>Introducción a OpenFOAM:</b> volúmenes finitos, estructura del código, archivos de configuración, pre y post-proceso con ParaView.</li>
        <li><b>Mecánica de fluidos:</b> flujo estacionario y transitorio (simpleFoam, pimpleFoam), condiciones de borde, convergencia, functionObjects, setFields, cálculo en paralelo y medios porosos.</li>
        <li><b>Turbulencia y transferencia de energía:</b> modelos k-ε y k-ω SST, leyes de pared, convección natural y deformación de sólidos.</li>
        <li><b>Mallado, multifase y calor conjugado:</b> blockMesh y snappyHexMesh, VOF y dos fluidos, chtMultiRegionFoam.</li>
      </ul>
      <p class="tags">OpenFOAM · ParaView · CFD · Turbulencia · Multifase · CHT</p>
    </div>"""
for r in CURSO_IMGS:
    assert os.path.exists(os.path.join(REPO, r)) and os.path.exists(os.path.join(REPO, poster(r))), r
cur = ["""  <article class="work wrap" data-imgs='%s'>\n    <div class="wimg">%s</div>\n    %s\n  </article>""" % (
    E(json.dumps(CURSO_IMGS)), gallery(CURSO_IMGS, 'Curso de OpenFOAM'), CURSO_TXT)]
pon = []
for pid, y, t, au, ev in PONENCIAS:
    pags = sorted(glob.glob(os.path.join(REPO, 'media', 'ponencias', pid, '*.webp')))
    assert pags and os.path.exists(os.path.join(REPO, 'media', 'ponencias', pid + '.pdf')), pid
    rel = ['media/ponencias/%s/%s' % (pid, os.path.basename(f)) for f in pags]
    pon.append('''<li><button type="button" class="pon" data-pdf="media/ponencias/%s.pdf" data-pags='%s' aria-label="Ver diapositivas: %s">
        <span class="pcov"><img src="%s" alt="" loading="lazy"><span class="pn">%d láminas</span></span>
        <span class="pt">%s</span><span class="pa">%s</span><span class="pv">%s</span></button></li>''' % (
        pid, E(json.dumps(rel)), E(t), rel[0], len(rel), E(t), au.replace('S. F. Corzo', '<b>S. F. Corzo</b>'), E(ev if str(y) in ev else '%s · %d' % (ev, y))))

pj = open(SP + '/pubs_j.html').read(); pc = open(SP + '/pubs_c.html').read()
nj, nc = pj.count('<li'), pc.count('<li')
t = open(os.path.join(REPO, 'tools', 'index_tpl.html')).read()
t = t.replace('@@PROYECTOS@@', '\n'.join(out)).replace('@@PJ@@', pj).replace('@@PC@@', pc).replace('@@NJ@@', str(nj)).replace('@@NC@@', str(nc)).replace('@@PON@@', '\n'.join(pon)).replace('@@NP@@', str(len(pon))).replace('@@CURSOS@@', '\n'.join(cur))
open(os.path.join(REPO, 'index.html'), 'w').write(t)
# datos para otros usos (CV): trabajos y ponencias en JSON
json.dump(dict(secciones=[dict(id=sid, titulo=stit, texto=sdesc, trabajos=[dict(titulo=w[0], lugar=w[1], texto=w[2], etiquetas=w[3],
                temas=[dict(titulo=tt, texto=dd) for tt, dd, _ in w[4]], enlaces=[dict(texto=a, url=b) for a, b in (w[6] if len(w) > 6 else [])])
                for w in trabajos]) for sid, stit, sdesc, pos, trabajos in SECCIONES],
               ponencias=[dict(id=a, anio=b, titulo=c, autores=d, evento=e) for a, b, c, d, e in PONENCIAS]),
          open(os.path.join(HERE, 'web.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', nj, nc)
