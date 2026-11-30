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

## Cabecera y menú (solo asignar el menú)
1. **Menú de WordPress listo:** `menu-misscapriccio.xml` → Herramientas → Importar → WordPress. Crea el menú «MissCapriccio» (slug `misscapriccio`) con «Servicios» (submenú: MissCapriccio, Organización de Eventos, Personal Assistance, Luxury Brand Manager, Capriccio Journal, Capriccio Business Partner, Capriccio Studio), Proyectos, Quién es MissCapriccio y Contacto. Los enlaces son relativos (`/eventos/`…). Si prefieres crearlo a mano, usa esa misma estructura y el nombre «MissCapriccio».
2. **Cabecera:** `templates/00-cabecera.json` (Theme Builder → Cabecera, condición «Todo el sitio»). El widget **Menú** de Pro ya trae todo configurado: horizontal, alineado a la derecha, Montserrat 10 px / 300 / mayúsculas / 3,5 px de espaciado, color negro con dorado al pasar el ratón, indicador chevron en «Servicios», desplegable blanco con borde dorado, hamburguesa a partir del móvil (<768 px), cabecera fija con desenfoque.
3. Si el widget no encuentra el menú, en el panel del widget elige «Menú» → MissCapriccio (una sola vez).

## Enlaces = keywords (slugs)
El slug de cada página es su keyword SEO (minúsculas, sin tildes, con guiones) y **todos los enlaces internos** (mosaicos, botones, pie, cabecera y menú) apuntan a esas URLs absolutas.
URL base actual: `https://websfigueres.com/misscapriccio` (definida en `seo.py` → `SITE`). Si cambia el dominio: Elementor → Herramientas → Reemplazar URL (o cambia `SITE` y ejecuta
`python3 build_elementor.py && python3 build_wp_import.py`).

Importación recomendada: 1) `paginas-misscapriccio.xml` (crea las 11 páginas con slug, título y SEO ya puestos), 2) `menu-misscapriccio.xml`, 3) cabecera y pie, 4) en cada página abrir con Elementor e insertar su plantilla JSON.
La portada (`agencia-de-eventos-de-lujo`) se fija en Ajustes → Lectura → «Una página estática»; su URL pública es la raíz del sitio.

## Importación en un solo paso (sitio vacío + Elementor Pro + Yoast)
`misscapriccio-importar.xml` (Herramientas → Importar → WordPress → marcar **«Descargar e importar archivos adjuntos»**) crea:
11 páginas (slug = keyword, SEO de Yoast/Rank Math y el diseño de Elementor ya montado), cabecera y pie del Theme Builder (condición: todo el sitio),
el menú «MissCapriccio» y las 20 imágenes en la mediateca. Después: Ajustes → Lectura → portada = «agencia de eventos de lujo»; Elementor → Herramientas → Regenerar CSS.
Las imágenes se descargan de GitHub Pages (`naniiqr.github.io/calamaria/misscapriccio/img/`): ese sitio debe estar activo durante la importación.
Regenerar: `python3 build_elementor.py && python3 build_wp_import.py`.
