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
| `tools/build_page.py` | Lista de trabajos de transferencia (`P`) + arma `index.html` | sí |
| `tools/build_pubs.py` | Publicaciones (`cr_f.json` Crossref, `amca_y.json` OJS AMCA) → `pubs_j.html` / `pubs_c.html` | sí |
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

## Estado (2026-12-01)

- `main` = versión publicada (conversión de Figma, página "Web").
- Rama **`rediseno`** (local, sin push): 2 commits — encabezado con video, solo publicaciones (28 journals + 48 congresos) + trabajos de transferencia con galerías, se mantienen Perfil y Contacto, se quitó Clientes; estética del portfolio A4 de Figma (portada negra, títulos Figtree Bold Italic, imágenes en grises, colores #1d2939 / #30374f).
- Sin commitear: portada con video a pantalla completa de fondo (`media/boiling.mp4` + `boiling.jpg` — **todavía no existen**).
- Video de portada: simulación de film boiling 2D en `fuentes/sim_boiling` (endTime 2.75 s). Al terminar: `pvpython tools/render_boiling.py fuentes/sim_boiling/case.foam <dir_cuadros>`, codificar `media/boiling.mp4` (liviano, loop, sin audio) y `media/boiling.jpg` (poster). Cuando termine, mover el caso a `fuentes/` (ojo: 1.5 GB, disco al 94 %).

## Pendientes

1. Video de portada (arriba) y revisar la portada en escritorio y celular.
2. Falta imagen de `07_ventilacion_plantas`.
3. Revisar imágenes de terceros que vienen del A4 (fuente INVAP, torres de enfriamiento, corte CANDU) y textos de relleno copiados en páginas de detalle.
4. Merge `rediseno` → `main` y push, con OK del usuario.
5. Visor 3D interactivo del tanque (three.js, glTF + colores por vértice, slider de tiempo, campos p / von Mises) como sección; datos en `~/Escritorio/tmp/Esterilizador/ExplosionTanque/TanqueDetonacion/case`.

## Reglas de contenido

- Material de clientes: no publicar geometrías reales (p. ej. `CasoReal/TANK.STEP`). En el tanque decir "recipiente cilíndrico" y "anclajes", nunca "esterilizador" ni "silleta".
- No usar imágenes de terceros sin fuente/permiso.
- Textos en español rioplatense.
- Fuente de diseño: Figma, archivo `Kb1mHbkUNGrJUIDUoKHMyV` (página "Web": frames 4094:20 / 4096:224; página "Portfolio A4": node 1:3). El MCP de Figma está en el límite del plan Starter.
