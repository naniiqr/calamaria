# Plantillas Elementor Pro — MissCapriccio

JSON listos para importar en **Elementor → Plantillas → Importar plantillas** (Elementor Pro, contenedores flexbox).

| Archivo | Tipo | Uso |
|---|---|---|
| `00-cabecera.json` | Header (Theme Builder) | Todo el sitio. Requiere un menú de WordPress con slug `misscapriccio` (con submenú «Servicios») |
| `00-pie.json` | Footer (Theme Builder) | Todo el sitio |
| `01-inicio` … `11-contacto` | Páginas | Inicio, MissCapriccio, Eventos, Personal Assistance, Luxury Brand Manager, Journal, Business Partner, Studio, Proyectos, Quién es, Contacto |

**Páginas que ya existían en la web actual** (Eventos, Personal Assistance, Luxury Brand Manager, Quién es, Contacto): mismo diseño y textos que en misscapriccio.com. Lo nuevo (Inicio ampliado, MissCapriccio, Journal, Business Partner, Studio, Proyectos) usa los mismos patrones visuales.

## Reglas de construcción
- Solo widgets nativos: Heading, Text Editor, Image, Button, Icon List, Divider, Nav Menu. **Ningún widget HTML.**
- El CSS extra (gris → color al pasar el ratón, degradados, transiciones) está en el campo **Avanzado → CSS personalizado** de cada widget/contenedor, con `selector`.
- Animaciones de entrada: las nativas de Elementor (`fadeInUp`, `fadeIn`).
- El cliente edita textos, enlaces, imágenes y orden desde el editor de Elementor sin tocar código.

## Imágenes
Las plantillas apuntan a `https://naniiqr.github.io/calamaria/misscapriccio/img/…`. Tras importar, sustituirlas por las de la Mediateca (o subir las de `../img`).

## Pendientes
- URL real de LinkedIn de Capriccio Journal (botón de Journal).
- Crear el menú de WordPress `misscapriccio` y asignarlo en el widget Nav Menu.
- Los enlaces internos son relativos (`/journal/`, `/studio/`…): crear las páginas con esos slugs (`misscapriccio`, `eventos`, `concierge`, `marcas`, `journal`, `business-partner`, `studio`, `proyectos`, `carla`, `contacto`).

## Regenerar
`python3 build_elementor.py` → escribe `templates/*.json`.

## Verificación (sin WordPress)
`tools/render_preview.py plantilla.json salida.html` interpreta una plantilla con las reglas de contenedores flexbox de Elementor
(anchos, saltos de línea, puntos de corte tablet ≤1024 / móvil ≤767, CSS personalizado y estilos por defecto del tema) para
revisar escritorio y móvil en el navegador. Es una emulación: la prueba definitiva es importar en Elementor Pro.

Notas de fidelidad aplicadas: tipografías Cormorant Garamond (300) y Montserrat, colores `#b8a06a` / `#0a0a0a` / `#888880` / `#f5f3ef`,
contenedores con relleno 0 explícito (Elementor pone 10 px por defecto) y filas sin salto de línea para que 50 % + 50 % + separación no se parta.
