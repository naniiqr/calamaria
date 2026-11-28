# Plantillas Elementor Pro — MissCapriccio

JSON listos para importar en **Elementor → Plantillas → Importar plantillas** (Elementor Pro, contenedores flexbox).

| Archivo | Tipo | Uso |
|---|---|---|
| `00-cabecera.json` | Header (Theme Builder) | Condición: todo el sitio. Requiere un menú de WordPress con slug `misscapriccio` |
| `00-pie.json` | Footer (Theme Builder) | Condición: todo el sitio |
| `01…08-*.json` | Páginas | Inicio, MissCapriccio, Journal, Business Partner, Studio, Proyectos, Contacto, Quién es |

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
- Los enlaces internos son relativos (`journal/`, `studio/`…): crear las páginas con esos slugs.

## Regenerar
`python3 build_elementor.py` → escribe `templates/*.json`.
