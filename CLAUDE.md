# Portfolio web — santiagofcorzo.github.io

Sitio estático (HTML/CSS) de Santiago Corzo, publicado con GitHub Pages en https://santiagofcorzo.github.io/
Repo: `santiagofcorzo/santiagofcorzo.github.io`. `gh` está en `~/.local/bin` (logueado, `setup-git` hecho); commits con email noreply.

Esta carpeta es el **único lugar de trabajo de la web**: todo lo que se use para la página vive acá (código en git, material pesado en `fuentes/`, fuera de git).

## Estructura

| Ruta | Qué es | ¿En git? |
|---|---|---|
| `index.html` | **Generado** por `tools/build_page.py` — no editar a mano | sí |
| `style.css` | Estilos (se edita directo) | sí |
| `tools/index_tpl.html` | Plantilla de la página | sí |
| `tools/build_page.py` | Contenido de trabajos (`SECCIONES`) + arma `index.html` | sí |
| `tools/build_pubs.py` | Publicaciones (`cr_f.json` Crossref, `amca_y.json` OJS AMCA) → `pubs_j.html` / `pubs_c.html` | sí |
| `tools/build_heroes.py` | Imágenes grandes de los 4 títulos principales (páginas del A4 en `fuentes/fotos/_de_figma/<pág>/00_*.png`) → `media/secciones/<id>.webp` en grises | sí |
| `fuentes/textos/` | `Temas` (títulos y subtítulos, fuente de verdad), `CurriculumVitae.pdf` (SIGEVA) y `CVa-SCORZO_2026.pdf` (último CV del usuario); ambos con datos personales | no |
| `tools/pubs.json`, `tools/web.json` | **Generados** por `build_pubs.py` / `build_page.py`: publicaciones, trabajos y ponencias en JSON para el CV | sí |
| `fuentes/cv/` | CV privado (repo git propio, privado en GitHub: `santiagofcorzo/cv`): `datos.yaml` + `plantilla.tex` + `build_cv.py` → `CV_Corzo.pdf` con Tectonic (`~/.local/bin/tectonic`). Ver su README | no |
| `tools/build_temas_img.py` | Figuras de cada tema → `media/temas/<trabajo>/<tema>_<k>.webp` | sí |
| `tools/render_boiling.py` | `pvpython` → cuadros 1920×1080 en grises del caso de film boiling (video de portada) | sí |
| `media/` | Lo que se publica: `hero.*`, `site/` (logos, foto, portada), `proyectos/<slot>_<n>.webp` | sí |
| `fuentes/fotos/` | Fotos originales por proyecto + `_de_figma/` (export del portfolio A4) | no |
| `fuentes/video_portada/` | Video original de condensación en banco de tubos (era `~/Descargas/video.mp4`) | no |
| `fuentes/sim_boiling` | Enlace al caso OpenFOAM `~/Escritorio/tmp/FilmBoiling2D` (interCondensatingEvaporatingFoam, 4 procs) | no |

`~/Escritorio/portfolio_fotos` es un enlace a `fuentes/fotos` (compatibilidad).

## Flujo

1. Editar `style.css`, `tools/index_tpl.html` o `tools/build_page.py`.
2. Regenerar: `python3 tools/build_pubs.py` (solo si cambian publicaciones) y `python3 tools/build_page.py`.
3. Mostrar captura con Chrome headless (escritorio 1440 px; celular: iframe de 390 px).
4. Con el OK del usuario: commit + push. **Nunca publicar sin OK.**

Imágenes de proyecto: convertir a `.webp` con nombre `<slot>_<n>.webp` (slot = `01_candu_embalse`, …); `build_page.py` las toma solas, la `_0` es la principal.

Videos en temas: `media/videos/<trabajo>/<tema>_<k>.mp4` + cuadro fijo `<tema>_<k>.jpg` (miniatura/póster); `T()` los pone antes de las figuras del tema. Van fuera de `media/temas/` porque `build_temas_img.py` borra esa carpeta. Original en `fuentes/videos/`. Codificar sin audio y sin franjas negras: `ffmpeg -i fuentes/videos/X.mp4 -an -vf "crop=…,format=yuv420p" -c:v libx264 -crf 28 -preset slow -movflags +faststart media/videos/<trabajo>/<tema>_<k>.mp4` y el póster con `-ss <t> -frames:v 1 -q:v 4 …jpg`. En la galería el video se reproduce mudo y la rotación espera a que termine; al hacer clic se abre ampliado con controles. Videos en PTS: `otros_nuclear/1_0` (original `fuentes/videos/PTS1.mp4`, concentración) y `otros_nuclear/1_1` (armado de los 37 PNG de `fuentes/videos/PTS2/`, temperatura: `ffmpeg -framerate 6 -i fuentes/videos/PTS2/Video1.%04d.png -vf "crop=830:660:260:14,format=yuv420p" -c:v libx264 -crf 26 -preset slow -movflags +faststart …/1_1.mp4`; póster = cuadro 27).

## Estado (2026-12-01)

- **Publicado el 2026-12-01**: `rediseno` se fusionó en `main` (fast-forward, `5eb8794`) y está en línea. Contenido: encabezado con video, solo publicaciones (28 journals + 48 congresos) + trabajos de transferencia con galerías, se mantienen Perfil y Contacto, se quitó Clientes; estética del portfolio A4 de Figma (portada negra, títulos Figtree Bold Italic, imágenes en grises, colores #1d2939 / #30374f).
- Portada con video de fondo (publicada): `media/boiling.mp4` (1280×718, 7.3 s, 24 fps, 690 KB, cuadros 45–219 del caso para saltear el arranque con película plana) + `media/boiling.jpg` (cuadro 150). Video anclado abajo (`object-position: 50% 100%`) para que se vea la placa; leyenda con sombra. Capturas en `fuentes/capturas/`.
- Regenerar video: `pvpython tools/render_boiling.py fuentes/sim_boiling/case.foam <dir>` (sale 1854×1011) y `ffmpeg -framerate 24 -start_number 45 -i <dir>/b_%04d.png -vf "crop=1796:1008:29:0,scale=1280:-2,format=yuv420p" -c:v libx264 -crf 28 -preset slow -movflags +faststart -an media/boiling.mp4`.
- Caso de boiling terminado (t = 2.75 s); cuadros completos en `fuentes/sim_boiling/frames_full/`. Pendiente mover el caso a `fuentes/` (1.5 GB) o borrar los tiempos intermedios.

- Trabajos reorganizados (publicado 2026-12-01, `c8bad25`): títulos y subtítulos según `fuentes/textos/Temas` (archivo del usuario), detalle tomado de `fuentes/textos/CurriculumVitae.pdf` (CV SIGEVA, con datos personales: NUNCA publicar ni commitear). Cuatro títulos principales con imagen grande en grises (`media/secciones/<id>.webp`, estilo apertura del A4): Industria nuclear, Otros aportes en la industria, Eficiencia energética en viviendas, Calidad de aire (este último no está en Temas: se agregó como 4.º por el CV y lo que ya había; confirmar con el usuario). Los subtítulos NO llevan imagen grande: galería (principal + miniaturas) a la izquierda y texto + lista de temas a la derecha; sin galería si no hay imágenes. Sin números ni años. Todo el contenido está en `SECCIONES` de `tools/build_page.py`, con las imágenes asignadas a mano (las de `10_*` y `12_*` estaban mezcladas: alto horno 10_0/10_3, decapado 10_1/10_2, desgaste 10_4/12_2, depósito de aceite 12_0/12_1). `04_smr_reflector_0` (reflector SMR) quedó sin usar: no está en Temas.

- Temas con pestaña propia (publicado 2026-12-01, `c8bad25`): en los trabajos nucleares cada tema (a, b, c… de Temas) es una pestaña con su descripción y sus figuras. La galería rota en bucle (3,5 s; pausa con el mouse encima; respeta prefers-reduced-motion) con todas las figuras del trabajo; hover sobre un tema muestra sus figuras + descripción, clic lo fija, al salir del trabajo vuelve a lo general. En celular la galería va debajo de la lista. Figuras por tema: `tools/build_temas_img.py` (mapa tema → figuras de las páginas de detalle del A4) → `media/temas/<trabajo>/<tema>_<k>.webp`; descripciones en `T(...)` de `tools/build_page.py`. Las imágenes viejas `media/proyectos/01-05_*` se borraron (quedan en git).

- Carga solar en viviendas (publicado 2026-12-01): galería = video `media/videos/viviendas/carga_solar_0.mp4` (de `fuentes/radiacion/Radiacion.mp4`, enero vs julio en el día) + `media/proyectos/13_carga_solar_1..7.webp` recortadas del PDF `fuentes/radiacion/MECOM2026_Radiacion.pdf` (pdftoppm -r 108; páginas 12 sombras, 10 enero, 11 julio, 13 promedio, 9 dominio, 8 malla 3D, 15 CHT). No se usó el render de la vivienda de la página 8 (es del plan PROCREAR, de terceros). Texto en `SECCIONES`. Diapositivas publicadas: `media/ponencias/MECOM2026_Radiacion.pdf` (gs /ebook, 3,1 MB), enlazadas desde el trabajo (5.º elemento opcional del trabajo: lista de (texto, url)). Imagen grande de Industria nuclear: corte del edificio CANDU (`_de_figma/2-1`, encuadre 50% 40%; antes CAREM 2-3).

- Ponencias (publicado 2026-12-01): bloque al final de Publicaciones (Congresos queda como estaba). Tarjetas con la portada; al tocar abre un visor de láminas (flechas, teclado, deslizar, "Descargar PDF"). Para sumar una: PDF en `media/ponencias/<id>.pdf` (comprimir con `gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook`), `python3 tools/build_ponencias.py` (láminas → `media/ponencias/<id>/NN.webp`) y una línea en `PONENCIAS` de `tools/build_page.py`.

- Videos de colectivos (publicado 2026-12-01): `media/videos/colectivos/0..6.mp4` (+ .jpg) delante de las imágenes del trabajo de colectivos. Originales en `fuentes/videos/colectivos/`: 0 = Colectivo1 (1.05–13.9 s, crop 1280:650:0:35), 1 = Colectivo2 (0.5–13 s, crop 1280:492:0:114), 2 = Colectivo3 (0.5–18.3 s), 3 = Colectivo4 (entero, 58 s; trae "Consentración" mal escrito en la placa), 4/5 = videoHabla con/sin AA, 6 = Video_Estornudo (9.55–16.4 s, crop 1920:996:0:42). Se cortaron las placas de créditos (tienen mails) y las de título.

- Videos de tanque y secadero (publicado 2026-12-01): de los GIF de `fuentes/videos/gif/` (mp4 a 10 fps, ~5 MB en total contra 54 MB de GIF). Tanque YPF (`media/videos/tanque/0..5`): por escenario, presión y velocidad (pressure1/tanque1, pressure2/tanque3, pressure4/tanque2). Secadero (`media/videos/secadero/0..1`): Madera (secadero + curva de temperatura) y Madera1 (corte del secadero solar).

- Más videos y ponencias (publicado 2026-12-01). Videos de `fuentes/videos/avi/mp4/<carpeta>` (el usuario los ordenó por trabajo): Aceite → `media/videos/aceite/0..19` (orden: Case1rig_v2, Case2lef_v2..v4, Case3acc_v2, Case4decc_v2, Case5_1..5_4, Case5_3_vs_5_1, Case5_4_vs_5_3, anim_decc1, anim_der1..3, anim_izq0, 1, 3, 4; se sacaron anim_decc2 y anim_izq2 por repetidos); el 2026-12-02 el usuario borró 1, 5–8, 10–14, 16 y 17: quedan 0, 2, 3, 4, 9, 15, 18, 19 (lista fija en `build_page.py`); Decapado (animation_x3) → `media/videos/decapado/0`; creepTermicoCANDU (TempPT_x3) → tema 2 de CANDU (`media/videos/candu/2_0`); TRIGA (LOCA, anim1, anim2) → tema 3 de otros_nuclear, pileta abierta (`media/videos/otros_nuclear/3_0..2`). Ponencias MECOM 2024 (colectivo y secadero; originales en `fuentes/ponencias/`), enlazadas también desde sus trabajos.

- CV (2026-12-02): `fuentes/cv/` arma `CV_Corzo.pdf` (`make` ahí: regenera los JSON de la web y compila). Estética de la web (portada negra, Figtree Bold Italic, #1d2939/#30374f). Artículos, congresos, líneas de trabajo y ponencias salen de la web; lo demás de `datos.yaml` (unión de `CVa-SCORZO_2026.pdf` + SIGEVA). Lo que el CV tiene y la web no: `journals_extra` (1) y `congresos_extra` (~26); si se suman a la web, `build_cv.py` avisa. **Privado: nunca al repo público.**

- Detonación en recipientes (2026-12-02): trabajo nuevo en "Otros aportes en la industria", después del tanque YPF. Video `media/videos/detonacion/0.mp4` (1600 px, crf 27, 2,1 MB; póster en t = 24 s) del original `fuentes/videos/detonacion_tanque.mp4` (demo LinkedIn hecha en `~/Escritorio/tmp/Esterilizador/ExplosionTanque/TanqueDetonacion`). Geometría descriptiva, no la del cliente; sin nombrar al cliente.

- Portada de viviendas (2026-12-02): `tools/build_hero_viviendas.py` arma `media/secciones/viviendas.webp` en color (única portada sin grises: `HERO_COLOR` en `build_page.py` + `.shero img.color`): render de la carátula de MECOM 2026 a la izquierda y flujo de calor simulado sobre la vivienda (`fuentes/radiacion/costera.png`, julio 16 h, imagen que pasó el usuario) a la derecha, corte diagonal; encuadre 68% 50%. `build_heroes.py` ya no toca viviendas. El render de la carátula es el de la vivienda del plan PROCREAR (de terceros); el usuario pidió usarlo.

- Portada de calidad de aire (2026-12-02): `tools/build_hero_aire.py` arma `media/secciones/aire.webp` en color según el boceto del usuario (`fuentes/capturas/boceto_portada_aire.png`): colectivo con líneas de corriente (panel a de `_de_figma/3/02_*`) a la izquierda y los instantes 0, 4, 8 y 12 s de la concentración (`_de_figma/3/01_*`) apilados a la derecha; todo por encima del degradado blanco de `.shero`; encuadre 72% 0%. `build_heroes.py` ya solo arma nuclear e industria.

- Ventilación en plantas (2026-12-02): galería `media/proyectos/07_ventilacion_plantas_0..7.webp` de los informes CCU (`fuentes/ventilacion/`: PDF, capturas del usuario, `img/` = imágenes incrustadas en los PDF, `limpias/` = capturas sin la marca "Preliminar" rearmadas con esas imágenes). 0 = planta 3D (c5), 1 = líneas de corriente en planta (c7), 2 = 4 paneles de velocidad (c6), 3 = sala de compresores (c0), 4 = ductos A–D 3D (c4), 5 = cortes ductos A–D (c3), 6 = colector, 7 = U y p en el colector. El usuario confirmó publicar la geometría de la planta.

- Secciones (2026-12-02): cada título principal con sus trabajos va en `<section class="grupo">`, con fondo alternado blanco / gris (`.grupo.gris`, var `--bg` que también usa el degradado de la portada). Portadas de sección a 2/3 del ancho (`.shero` 66.667%, máx. 374 px de alto, esquinas redondeadas; en celular, ancho completo). El usuario dejó la portada de viviendas con el render PROCREAR tal cual.

- Calidad de aire urbana (2026-12-02): trabajo nuevo al final de "Calidad de aire", galería `media/proyectos/14_urbano_0..6.webp` (0–2 del paper Atmospheric Environment 2026, `fuentes/urbano/imgpaper/p-010, p-011, p-009`; 3–6 de la ponencia MECOM 2026 de Mendoza, `fuentes/urbano/img8884/i-101, i-108, i-087, i-096`), enlace al DOI 10.1016/j.atmosenv.2026.122337. Primera imagen: `14_urbano_7` = figura propia del ciclo fotoestacionario NO–NO₂–O₃ (reacciones 5–7 del paper) + NO₂ con sol pleno / media sombra (`tools/build_fig_fotoquimica.py`, matplotlib con Figtree de `fuentes/cv/fonts`). Ponencia `MECOM2026_Urbano` (de `ID8884`, Mendoza primera autora; el usuario dio el OK) en PONENCIAS y enlazada desde el trabajo. En `fuentes/urbano/` también quedaron `ID8984` (= ponencia de radiación en viviendas, ya publicada) e `ID8995` (silo HI-STORM, TRACE5, Messiga et al.; sin usar todavía).

- Cursos (publicado 2026-12-02): sección `#cursos` "Cursos y capacitaciones en CFD" entre Publicaciones y Contacto (link en el menú). Un bloque tipo trabajo: video `media/videos/cursos/openfoam.mp4` (+ .jpg = lámina 87) que recorre el material a 4 láminas/s (35 s, 3 MB) + descripción por temas (`CURSO_TXT` en `build_page.py`). Láminas en `fuentes/cursos/frames/` (pdftoppm 1280 px), secuencia en `fuentes/cursos/seq/`; se excluyen la 1 (portada con "MODELADOa") y las de terceros 3, 110, 112, 114, 118, 119, 131, 137, 142–144. Regenerar: `ffmpeg -framerate 4 -i fuentes/cursos/seq/%04d.png -an -vf format=yuv420p -c:v libx264 -crf 26 -preset slow -r 4 -movflags +faststart media/videos/cursos/openfoam.mp4`. El PDF NO se publica. Sin tarjetas de ARN / Meitner / Física (el usuario las sacó).
- Fondo gris de secciones: #e4e7ec (el --soft era muy claro). Portadas `.shero` a ancho completo y 2/3 del alto original: 24:7, máx. 374 px (antes 16:7 y 560 px); en celular 2:1 (antes 4:3). La de aire se rearmó a 24:7 con los 4 instantes en 2×2.

- Piletas supresoras (publicado 2026-12-02): tema 6 de "Otros aportes en el sector nuclear" (subtítulo ahora "Reactores de investigación, PWR y BWR"). Figuras = láminas 14, 4, 5, 10, 13 y 15 de `fuentes/supresoras/Presentacion_JOHANS.pdf` (ponencia MECOM 2026 de Sarache) recortadas sin barra de título → `media/temas_extra/otros_nuclear/6_0..5.webp`. `T()` también lee `media/temas_extra/<trabajo>/` (no la borra `build_temas_img.py`). No se usaron las láminas 2 y 3 (figuras de Jo et al. 2016). Ponencia `MECOM2026_Supresora` (15 láminas: el PDF original sin las láminas 2 y 3, con pdfseparate/pdfunite + gs /ebook; la numeración interna sigue diciendo "/ 17") en PONENCIAS y enlazada desde el trabajo.

## Pendientes

1. Sin imágenes: ACR300, "Simulación de transferencia de energía en viviendas".
2. Imágenes posiblemente de terceros: la grande de "Otros aportes en la industria" (tuberías, página 5 del A4) y, dentro de galerías, la fuente INVAP y textos de relleno copiados en páginas de detalle.
3. Visor 3D interactivo del tanque (three.js, glTF + colores por vértice, slider de tiempo, campos p / von Mises) como sección; datos en `~/Escritorio/tmp/Esterilizador/ExplosionTanque/TanqueDetonacion/case`.

## Reglas de contenido

- Material de clientes: no publicar geometrías reales (p. ej. `CasoReal/TANK.STEP`). En el tanque decir "recipiente cilíndrico" y "anclajes", nunca "esterilizador" ni "silleta".
- No usar imágenes de terceros sin fuente/permiso.
- Textos en español rioplatense.
- Fuente de diseño: Figma, archivo `Kb1mHbkUNGrJUIDUoKHMyV` (página "Web": frames 4094:20 / 4096:224; página "Portfolio A4": node 1:3). El MCP de Figma está en el límite del plan Starter.
