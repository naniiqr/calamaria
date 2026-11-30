#!/usr/bin/env python3
"""Genera las plantillas JSON de Elementor Pro (contenedores flexbox) de MissCapriccio.

Reglas: solo widgets nativos (heading, text-editor, image, button, icon-list, divider, nav-menu),
NUNCA el widget HTML. El CSS extra va en el campo "CSS personalizado" (Pro) del propio widget/contenedor,
usando `selector`. Efectos de entrada: animaciones nativas de Elementor (_animation / animation).

Uso:  python3 build_elementor.py     -> escribe los .json en ./templates
"""
import json, os, random
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo import SEO, SITE

BASE = 'https://naniiqr.github.io/calamaria/misscapriccio/img/'   # al importar, el cliente sustituye por la Mediateca
MAIL = 'mailto:carla@misscapriccio.com'
IG = 'https://www.instagram.com/misscapriccio?igsh=ZHJmcHNia3RqdXhn'
LI = 'https://www.linkedin.com/search/results/all/?keywords=Capriccio%20Journal'  # TODO: URL real de LinkedIn
GOLD, BLACK, MUTED, SOFT, TXT = '#b8a06a', '#0a0a0a', '#888880', '#f5f3ef', '#55554f'
SERIF, SANS = 'Cormorant Garamond', 'Montserrat'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')

random.seed(7)
_used = set()


def uid():
    while True:
        i = '%07x' % random.getrandbits(28)
        if i not in _used:
            _used.add(i)
            return i


def px(n, unit='px'):
    return {'unit': unit, 'size': n, 'sizes': []}


def pad(t, r=None, b=None, l=None, unit='px'):
    r = t if r is None else r
    b = t if b is None else b
    l = r if l is None else l
    return {'unit': unit, 'top': str(t), 'right': str(r), 'bottom': str(b), 'left': str(l), 'isLinked': t == r == b == l}


def typo(family=SANS, size=None, weight='300', ls=None, upper=False, italic=False, lh=None, size_m=None, ls_m=None):
    s = {'typography_typography': 'custom', 'typography_font_family': family, 'typography_font_weight': weight}
    if size is not None: s['typography_font_size'] = px(size)
    if size_m is not None: s['typography_font_size_mobile'] = px(size_m)
    if ls is not None: s['typography_letter_spacing'] = px(ls)
    if ls_m is not None: s['typography_letter_spacing_mobile'] = px(ls_m)
    if upper: s['typography_text_transform'] = 'uppercase'
    if italic: s['typography_font_style'] = 'italic'
    if lh is not None: s['typography_line_height'] = px(lh, 'em')
    return s


def retype(d, group):
    """typography_xxx -> <group>_xxx  (p. ej. menu_typography_typography, menu_typography_font_family)."""
    return {group + k[len('typography'):]: v for k, v in d.items()}


def W(kind, settings):
    return {'id': uid(), 'elType': 'widget', 'widgetType': kind, 'settings': settings, 'elements': []}


def C(children, inner=False, **s):
    s.setdefault('padding', pad(0))
    return {'id': uid(), 'elType': 'container', 'settings': s, 'elements': children, 'isInner': inner}


def link(url, ext=False):
    return {'url': url, 'is_external': 'on' if ext else '', 'nofollow': '', 'custom_attributes': ''}

# ------------------------------------------------------------------ widgets


def heading(text, tag='h2', color=BLACK, align='left', font=SERIF, size=40, size_m=None, italic=True, weight='300',
            ls=None, upper=False, anim=None, mb=None, url=None, css=None, lh=1.15, ls_m=None):
    s = {'title': text, 'header_size': tag, 'title_color': color, 'align': align}
    s.update(typo(font, size, weight, ls, upper, italic, lh, size_m, ls_m))
    if anim: s['_animation'] = anim
    if mb is not None: s['_margin'] = pad(0, 0, mb, 0)
    if url: s['link'] = link(url)
    c = css or ''
    if url: c = 'selector a{color:inherit;transition:color .3s}selector a:hover{color:%s}' % GOLD + c
    if c: s['custom_css'] = c
    return W('heading', s)


def eyebrow(text, color=GOLD, align='left'):
    return heading(text, 'p', color, align, SANS, 9, None, False, '400', 3.5, True, mb=8, lh=1.7)


def text(html, color=TXT, align='left', font=SERIF, size=20, size_m=18, anim=None, mb=14):
    s = {'editor': html, 'text_color': color, 'align': align, '_margin': pad(0, 0, mb, 0)}
    s.update(typo(font, size, '300', None, False, False, 1.7, size_m))
    if anim: s['_animation'] = anim
    s['custom_css'] = 'selector p{margin:0 0 .9rem}selector p:last-child{margin-bottom:0}'
    return W('text-editor', s)


def rule(align='center', color=GOLD, width=60):
    return W('divider', {'style': 'solid', 'weight': px(1), 'color': color, 'width': px(width), 'align': align,
                         'gap': px(14)})


def button(label, url, kind='dark', ext=False, align='left'):
    bg, fg, hbg, hfg = {'dark': (BLACK, '#fff', GOLD, '#fff'), 'gold': (GOLD, '#fff', '#fff', BLACK),
                        'line': ('rgba(0,0,0,0)', BLACK, BLACK, '#fff')}[kind]
    s = {'text': label, 'link': link(url, ext), 'align': align, 'background_color': bg, 'button_text_color': fg,
         'hover_color': hfg, 'button_background_hover_color': hbg, 'border_border': 'solid',
         'border_width': pad(1), 'border_color': bg if kind != 'line' else BLACK, 'hover_border_color': hbg if kind != 'line' else BLACK,
         'border_radius': pad(0), 'text_padding': pad(16, 38), 'button_hover_animation': None}
    s.update(typo(SANS, 10, '400', 3, True))
    return W('button', s)


def image(name, ratio_h=None, gray=False, align='center', css=None, anim=None, alt=''):
    s = {'image': {'url': BASE + name + '.jpg', 'id': '', 'alt': alt, 'source': 'library'}, 'image_size': 'full',
         'align': align, '_element_width': 'initial', '_element_custom_width': px(100, '%')}
    if ratio_h: s['height'] = px(ratio_h); s['object_fit'] = 'cover'
    c = css or ''
    if gray:
        c += 'selector img{filter:grayscale(1);transition:filter .7s ease,transform 1.2s ease}selector:hover img{filter:none}'
    if c: s['custom_css'] = c
    if anim: s['_animation'] = anim
    return W('image', s)


def ilist(items, inline=False, divider=True):
    s = {'icon_list': [dict({'text': (t[0] if isinstance(t, tuple) else t), 'selected_icon': {'value': 'fas fa-minus', 'library': 'fa-solid'}, '_id': uid()}, **({'link': link(t[1])} if isinstance(t, tuple) else {})) for t in items],
         'view': 'inline' if inline else 'traditional', 'icon_color': GOLD, 'icon_size': px(8), 'text_color': MUTED,
         'text_indent': px(14), 'space_between': px(0)}
    if divider:
        s.update({'divider': 'yes', 'divider_style': 'solid', 'divider_weight': px(1), 'divider_color': 'rgba(184,160,106,.35)'})
    s.update(typo(SERIF, 17.6, '300', None, False, False, 1.5, 17))
    s['_padding'] = pad(0)
    s['custom_css'] = 'selector .elementor-icon-list-item{padding:12px 0}'
    return W('icon-list', s)

# ------------------------------------------------------------------ layout


def section(children, bg='#ffffff', top=96, bottom=None, width=1120, align='stretch', gap=0, **extra):
    bottom = top if bottom is None else bottom
    s = {'content_width': 'boxed', 'boxed_width': px(width), 'flex_direction': 'column', 'flex_gap': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px', 'size': gap},
         'flex_align_items': align, 'padding': pad(top, 40, bottom, 40), 'padding_mobile': pad(min(top, 96), 24, min(bottom, 96), 24),
         'background_background': 'classic', 'background_color': bg}
    s.update(extra)
    return C(children, False, **s)


def row(children, gap=48, wrap=False, align='center', mobile_col=True, inner=True, **extra):
    s = {'content_width': 'full', 'flex_direction': 'row', 'flex_direction_mobile': 'column' if mobile_col else 'row',
         'flex_gap': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px', 'size': gap},
         'flex_wrap': 'wrap' if wrap else 'nowrap', 'flex_align_items': align}
    s.update(extra)
    return C(children, inner, **s)


def col(children, pct=50, gap=0, **extra):
    s = {'content_width': 'full', 'flex_direction': 'column', 'width': px(pct, '%'), 'width_mobile': px(100, '%'),
         'flex_gap': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px', 'size': gap}}
    s.update(extra)
    return C(children, True, **s)


def card(children, pct, bg='#ffffff', top=36, side=30, border_hover=False):
    return col(children, pct, 0, background_background='classic', background_color=bg, padding=pad(top, side, top, side),
               flex_gap={'column': '0', 'row': '0', 'isLinked': True, 'unit': 'px', 'size': 0},
               **({'custom_css': 'selector{transition:background .4s ease}selector:hover{background:%s}' % SOFT} if border_hover else {}))


def page_head(sub, h1, quote=None):
    kids = [eyebrow(sub, GOLD, 'center'), heading(h1, 'h1', BLACK, 'center', SERIF, 64, 40, anim='fadeInUp', mb=0), rule()]
    if quote:
        kids.append(heading(quote, 'p', MUTED, 'center', SERIF, 24, 20, anim='fadeInUp', lh=1.5))
    return section(kids, top=88, bottom=64, width=860, align='center')


def split(left, right, rev=False, bg='#ffffff'):
    a, b = (right, left) if rev else (left, right)
    return section([row([col(a, 50, 0, flex_justify_content='center'), col(b, 50, 0, flex_justify_content='center')], 72)], bg=bg)


def photo(name):
    return image(name, 640, False, css='selector img{object-fit:cover}')


def sec_head(eb, h, align='left', color=BLACK):
    return [eyebrow(eb, GOLD, align), heading(h, 'h2', color, align, SERIF, 46, 32, anim='fadeInUp', mb=24)]


def steps(items):
    cols = []
    for i, (a, b) in enumerate(items):
        cols.append(col([eyebrow('0%d' % (i + 1)), heading(a, 'h3', BLACK, 'left', SERIF, 26, 24, mb=8), text(b, TXT, 'left', SANS, 13, 13)], 25, 0,
                        border_border='solid', border_width={'unit': 'px', 'top': '1', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': False},
                        border_color=GOLD, padding=pad(22, 0, 0, 0)))
    return row(cols, 36)


def cards(items, bg='#ffffff'):
    cs = [card([heading(a, 'h3', BLACK, 'left', SERIF, 26, 24, mb=8), text(b, TXT, 'left', SANS, 13, 13, mb=0)], 33.33, bg) for a, b in items]
    return row(cs, 2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)')


def cta(h, p, label, url='%s' % MAIL, ext=False):
    return section([eyebrow('Hablemos', GOLD, 'center'), heading(h, 'h2', '#ffffff', 'center', SERIF, 46, 30, anim='fadeInUp', mb=12),
                    text(p, '#c9c6bd', 'center', SERIF, 20, 18, mb=28), button(label, url, 'gold', ext, 'center')],
                   bg=BLACK, top=110, width=760, align='center')



GRAY = 'selector{filter:grayscale(1);transition:filter .7s ease-in-out}selector:hover{filter:none}'


def bg_photo(name, overlay='rgba(0,0,0,0)', overlay_b=None, pos='center center'):
    """Foto como fondo NATIVO del contenedor (Elementor) + superposición nativa (color o degradado)."""
    d = {'background_background': 'classic', 'background_color': '#1a1a1a',
         'background_image': {'url': BASE + name + '.jpg', 'id': '', 'source': 'library'}, 'background_position': pos, 'background_repeat': 'no-repeat', 'background_size': 'cover'}
    if overlay_b:   # degradado
        d.update({'background_overlay_background': 'gradient', 'background_overlay_color': overlay, 'background_overlay_color_b': overlay_b,
                  'background_overlay_gradient_type': 'linear', 'background_overlay_gradient_angle': {'unit': 'deg', 'size': 180, 'sizes': []},
                  'background_overlay_color_stop': px(30, '%'), 'background_overlay_color_b_stop': px(100, '%'), 'background_overlay_opacity': {'unit': 'px', 'size': 1, 'sizes': []}})
    else:           # color liso
        d.update({'background_overlay_background': 'classic', 'background_overlay_color': overlay})
    return d


def gallery(names, h=420):
    n = len(names)
    cs = [col([], 100 / n, 0, min_height=px(h), min_height_mobile=px(300), custom_css=GRAY, **bg_photo(x)) for x in names]
    return row(cs, 2, mobile_col=True, align='stretch')


def tile(name, title, sub, url):
    """Mosaico de portada: foto en gris que se colorea al pasar el ratón + degradado nativo + título (todo nativo)."""
    h = heading(title, 'h2', '#ffffff', 'left', SERIF, 40, 30, mb=8, url=url)
    kids = [h] + ([eyebrow(sub, '#ffffff', 'left')] if sub else [])
    return col(kids, 50, 0, min_height=px(448), min_height_mobile=px(320), flex_justify_content='flex-end', padding=pad(40), padding_mobile=pad(28),
               custom_css=GRAY + 'selector .elementor-heading-title a{color:#fff;transition:color .4s}selector:hover .elementor-heading-title a{color:' + GOLD + '}',
               **bg_photo(name, 'rgba(0,0,0,0)', 'rgba(0,0,0,.65)'))

# ------------------------------------------------------------------ patrones (idénticos a las páginas actuales de misscapriccio.com)
MUT = MUTED


SAND = '#ece6d9'
CYCLE = ['#ffffff', SOFT, SAND]


def recolor(content):
    """Reparte blanco / beige / arena entre las secciones para que dos contiguas nunca coincidan (negro y bandas de imagen se respetan)."""
    def kind(e):
        st = e['settings']
        if st.get('background_background') != 'classic': return 'img'
        c = st.get('background_color')
        return 'dark' if c == BLACK else 'img' if c == '#1a1a1a' else 'flex'
    kinds = [kind(e) for e in content]
    prev, k = None, 0
    for n, e in enumerate(content):
        if kinds[n] != 'flex':
            prev = None if kinds[n] == 'img' else 'dark'
            continue
        last = all(x != 'flex' for x in kinds[n + 1:])
        for _ in range(3):
            col = CYCLE[k % 3]; k += 1
            if col != prev and not (last and col == '#ffffff'): break
        e['settings']['background_color'] = col
        prev = col
    return content


RECOLOR = {'MissCapriccio — Inicio', 'MissCapriccio', 'Capriccio Journal', 'Capriccio Business Partner', 'Capriccio Studio', 'Proyectos'}


def tpl(title, content, kind='page'):
    if title in RECOLOR: content = recolor(content)
    return {'version': '0.4', 'title': title, 'type': kind, 'content': content, 'page_settings': [], 'metadata': []}


LOGICAL = {'misscapriccio': '02-misscapriccio', 'eventos': '03-eventos', 'concierge': '04-personal-assistance', 'marcas': '05-luxury-brand-manager', 'journal': '06-capriccio-journal',
           'business-partner': '07-capriccio-business-partner', 'studio': '08-capriccio-studio', 'proyectos': '09-proyectos', 'carla': '10-quien-es', 'contacto': '11-contacto'}
# Enlaces internos: por defecto SOLO la ruta (sin dominio), para que sigan valiendo al cambiar de dominio.
# MC_LINKS=absolute genera la variante de pruebas con el dominio/subcarpeta actual.
LINK_BASE = SITE if os.environ.get('MC_LINKS') == 'absolute' else ''
HOME = LINK_BASE + '/'


def P(slug):
    """URL absoluta de una página; el slug es la keyword de su ficha SEO."""
    return '%s/%s/' % (LINK_BASE, SEO[LOGICAL[slug]][1])


def hero_c(img, title, vh=70):
    h = heading(title, 'h1', '#ffffff', 'center', SERIF, 64, 48, mb=0, anim='fadeIn')
    return C([h], False, content_width='full', flex_direction='column', flex_justify_content='center', flex_align_items='center', min_height=px(vh, 'vh'), min_height_mobile=px(60, 'vh'),
             padding=pad(0, 24), custom_css=GRAY, **bg_photo(img, 'rgba(0,0,0,.38)'))


def quote_text(q, paras):
    return section([row([col([heading('“%s”' % q, 'p', GOLD, 'left', SERIF, 38, 30, lh=1.2, anim='fadeInUp')], 50),
                         col([text(p, MUT, 'left', SERIF, 17.6, 17, mb=24) for p in paras], 50)], 96, align='flex-start')], top=128, width=1100)


def steps_c(title, sub, items):
    cols = []
    for i, (a, b) in enumerate(items):
        bw = {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0' if i == 0 else '1', 'isLinked': False}
        cols.append(col([heading('0%d' % (i + 1), 'p', GOLD, 'left', SERIF, 56, 44, False, '300', mb=24, lh=1), heading(a, 'h3', BLACK, 'left', SERIF, 24, 22, mb=16, anim='fadeInUp'), text(b, BLACK, 'left', SERIF, 16, 16, mb=0)], 25, 0,
                        padding=pad(24, 32), border_border='solid', border_width=bw, border_width_mobile={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True}, border_color='rgba(184,160,106,.2)'))
    head = [heading(title, 'h2', BLACK, 'center', SERIF, 48, 36, anim='fadeInUp', mb=24), eyebrow(sub, GOLD, 'center'), rule('center', GOLD, 40)]
    return section(head + [row(cols, 0, align='stretch')], top=16, bottom=128, width=1200, gap=0)


def band(lines, top=160):
    return section([rule('center', GOLD, 60), heading('<br>'.join(lines), 'p', '#ffffff', 'center', SERIF, 40, 32, anim='fadeIn', lh=1.3), rule('center', GOLD, 60)],
                   bg=BLACK, top=top, width=900, align='center', gap=24)


def incl_c(eb, title, items, cols=3):
    cells = []
    n = len(items)
    for i, (a, b) in enumerate(items):
        bw = {'unit': 'px', 'top': '0', 'right': '1' if i % cols != cols - 1 else '0', 'bottom': '1' if i < n - (n % cols or cols) else '0', 'left': '0', 'isLinked': False}
        cells.append(col([heading(a, 'h3', GOLD, 'left', SERIF, 24, 22, False, '600', mb=16), text(b, BLACK, 'left', SERIF, 15.2, 15, mb=0)], 100 / cols, 0,
                         padding=pad(48, 32), border_border='solid', border_width=bw, border_width_mobile={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False}, border_color='rgba(184,160,106,.2)'))
    rows = [row(cells[i:i + cols], 0, align='stretch') for i in range(0, n, cols)]
    head = [eyebrow(eb, GOLD, 'center'), heading(title, 'h2', BLACK, 'center', SERIF, 48, 36, anim='fadeInUp', mb=24), rule('center', GOLD, 40)]
    return section(head + rows, top=128, width=1200)


def lines2(eb, title, items, soft=True):
    return section([row([col([eyebrow(eb), heading(title, 'h2', BLACK, 'left', SERIF, 44, 30, anim='fadeInUp', lh=1.15)], 50), col([ilist(items)], 50)], 96, align='flex-start')],
                   bg=SOFT if soft else '#ffffff', top=128, width=1100)


def hablemos(h, p, label='Contactar', url=None, ext=False, insta=True):
    url = url or P('contacto')
    kids = [eyebrow('Hablemos', GOLD, 'center'), rule('center', GOLD, 40), heading(h, 'h2', BLACK, 'center', SERIF, 48, 40, anim='fadeInUp', mb=24, lh=1.2),
            text(p, MUT, 'center', SERIF, 16, 16, mb=32), button(label, url, 'gold', ext, 'center')]
    if insta:
        kids.append(heading('Instagram', 'p', MUT, 'center', SANS, 9, 9, False, '300', 3.5, True, url=IG, mb=0, lh=1.7))
    return section(kids, top=128, width=800, align='center', gap=0)


def final_black(h='¿Hablamos?', label='Contacto'):
    return section([heading(h, 'h2', '#ffffff', 'center', SERIF, 48, 36, mb=32), button(label, P('contacto'), 'gold', False, 'center')], bg=BLACK, top=96, width=800, align='center')


def home_tile(img, title, sub, slug):
    return tile(img, title, sub, P(slug))


def contact_paths():
    return section([eyebrow('Contacto', GOLD, 'center'), heading('Dos vías de entrada', 'h2', BLACK, 'center', SERIF, 48, 36, anim='fadeInUp', mb=24), rule('center', GOLD, 40),
                    row([card([heading('Soy una empresa / marca', 'h3', BLACK, 'left', SERIF, 30, 26, mb=16), text('Representación · Expansión comercial · Organización de un evento · Campaña publicitaria · Incorporar mi marca al ecosistema', MUT, 'left', SERIF, 16, 16), button('Contactar →', P('contacto'), 'line')], 50, SOFT, 48, 40, True),
                         card([heading('Soy cliente privado', 'h3', BLACK, 'left', SERIF, 30, 26, mb=16), text('Asistencia personal · Organización de una experiencia · Servicio privado', MUT, 'left', SERIF, 16, 16), button('Contactar →', P('contacto'), 'line')], 50, SOFT, 48, 40, True)], 0, align='stretch')],
                   bg=SOFT, top=128, width=1000)

# ------------------------------------------------------------------ páginas


def home():
    hero = section([heading('MissCapriccio', 'h1', BLACK, 'center', SANS, 48, 26, False, '300', 24, True, anim='fadeInUp', mb=14, ls_m=9), eyebrow('Luxury · Strategy · Connections', GOLD, 'center'), rule('center', GOLD, 60),
                    heading('Una plataforma que conecta marcas, empresas, talento y oportunidades dentro del mercado del lujo.', 'p', MUT, 'center', SERIF, 21.6, 19, anim='fadeInUp', lh=1.6)],
                   top=130, bottom=60, width=720, align='center')
    grid = C([row([home_tile('eventos', 'MissCapriccio', 'Eventos · Asistencia privada · Representación', 'misscapriccio'), home_tile('journal-1', 'Capriccio Journal', 'Noticias · Análisis · Estrategia', 'journal')], 2, mobile_col=True, align='stretch'),
              row([home_tile('bp-3', 'Capriccio Business Partner', 'Representación · Expansión · Desarrollo comercial', 'business-partner'), home_tile('studio-3', 'Capriccio Studio', 'Modelos reales · IA · Producción publicitaria', 'studio')], 2, mobile_col=True, align='stretch')],
             False, content_width='full', flex_direction='column', flex_gap={'column': '2', 'row': '2', 'isLinked': True, 'unit': 'px', 'size': 2})
    intro = section([text('No entendemos el lujo únicamente como un producto. Lo entendemos como mercado, experiencia, posicionamiento, relaciones, estrategia y acceso. Cuatro áreas que no son negocios independientes, sino cuatro piezas de un mismo ecosistema.', MUT, 'center', SERIF, 19.2, 17, mb=0)], top=128, width=800)

    def pair(l, r):
        return row([col([heading(l, 'p', BLACK, 'right', SERIF, 36, 26, mb=0, lh=1.1)], 42, 0), col([rule('center', GOLD, 40)], 16, 0, flex_justify_content='center'),
                    col([heading(r, 'p', GOLD, 'left', SANS, 10, 9, False, '400', 3.5, True, mb=0, lh=1.7)], 42, 0)], 16, False, 'center', False, padding=pad(30, 8, 30, 8),
                   border_border='solid', border_color='rgba(184,160,106,.45)', border_width={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False}, flex_justify_content='center')
    pairs = [pair(a, b) for a, b in [('Marcas', 'Clientes'), ('Empresas', 'Mercados'), ('Talento', 'Marcas'), ('Información', 'Estrategia'), ('Oportunidades', 'Personas')]]
    pairs[0]['settings']['border_width'] = {'unit': 'px', 'top': '1', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False}
    conn = section([eyebrow('MissCapriccio connects', GOLD, 'center'), heading('Conectamos', 'h2', BLACK, 'center', SERIF, 48, 36, anim='fadeInUp', mb=24), rule('center', GOLD, 40), *pairs], bg=SOFT, top=128, width=760)
    eco = incl_c('El ecosistema', 'Cuatro divisiones, una misma red', [
        ('MissCapriccio', 'Eventos · Asistencia privada · Representación. Creamos experiencias y representamos marcas.'), ('Capriccio Journal', 'Noticias · Análisis · Estrategia. Analizamos el mercado y las estrategias que lo transforman.'),
        ('Capriccio Business Partner', 'Representación · Expansión · Desarrollo comercial. Conectamos empresas con nuevos mercados y oportunidades comerciales.'),
        ('Capriccio Studio', 'Modelos reales · IA · Producción publicitaria. Conectamos marcas con nuevas formas de comunicación y representación visual.')], 2)
    for i, slug in enumerate(['misscapriccio', 'journal', 'business-partner', 'studio']):
        c = eco['elements'][i // 2 + 3]['elements'][i % 2]['elements'][0]
        c['settings']['link'] = link(P(slug))
    return tpl('MissCapriccio — Inicio', [hero, grid, band(['El lujo como ecosistema.'], 112), intro, conn, eco, gallery(['evento-boda', 'studio-2', 'bp-1'], 400), contact_paths()])


def miss():
    t = [hero_c('evento-privado', 'MissCapriccio'), quote_text('Creamos experiencias y representamos marcas.', [
        'Es la marca principal y el núcleo del ecosistema. Su actividad se divide en tres grandes áreas, con una misma filosofía: confianza, discreción, eficiencia y personalización.',
        'Eventos, asistencia personal privada y representación de marcas de lujo emergentes: tres maneras de conectar oportunidades, representar talento y crear estrategias para posicionarse en mercados de valor.']),
         C([row([tile('eventos', 'Organización de Eventos', '', P('eventos')), tile('concierge', 'Personal Assistance', '', P('concierge')), tile('marcas', 'Luxury Brand Manager', '', P('marcas'))], 2, mobile_col=True, align='stretch')], False, content_width='full'),
         band(['MissCapriccio connects.']),
         incl_c('Entre otros', 'Qué hacemos', [('Eventos', 'Corporativos, privados, presentaciones de producto, activaciones de marca y eventos de posicionamiento.'), ('Asistencia privada', 'Reservas, viajes, experiencias, proveedores y peticiones especiales, con total discreción.'),
                                               ('Representación de marcas', 'Introducción en nuevos mercados, desarrollo comercial, partners, networking y posicionamiento.')]),
         hablemos('Cada gran experiencia empieza<br>con una conversación.', 'Cuéntanos tu proyecto. Nos encargamos del resto.')]
    for k in t[2]['elements'][0]['elements']:
        k['settings']['width'] = px(33.33, '%')
    return tpl('MissCapriccio', t)


def eventos():
    return tpl('Organización de Eventos', [hero_c('eventos', 'Organización de Eventos'),
        quote_text('Creamos eventos que no solo se viven, se recuerdan.', ['En MissCapriccio diseñamos eventos que trascienden lo convencional para convertirse en experiencias memorables. Cada proyecto nace de una idea única, desarrollada con sensibilidad estética, atención al detalle y una ejecución impecable. Nos encargamos de todo el proceso, desde la conceptualización hasta la coordinación integral, seleccionando cuidadosamente cada elemento: espacios, gastronomía, ambientación y ritmo del evento. Trabajamos con una red de colaboradores de confianza para garantizar resultados a la altura de cada ocasión.']),
        steps_c('Cómo lo hacemos', 'De la idea a la experiencia', [('Escucha', 'Entendemos tu visión, tus valores y lo que quieres transmitir. Cada proyecto empieza por comprender quién eres y qué quieres crear.'), ('Concepto', 'Diseñamos una propuesta única adaptada a ti: espacio, estética, ritmo, experiencia. Nada es estándar. Todo tiene un porqué.'),
                                                           ('Producción', 'Seleccionamos y coordinamos cada elemento: proveedores, espacios, gastronomía, ambientación. Cuidamos cada detalle antes del gran día.'), ('Ejecución', 'El día del evento, estamos ahí. Supervisamos, anticipamos y resolvemos para que tú solo tengas que disfrutar.')]),
        band(['Nos encargamos de todo el proceso.', 'Tú solo tienes que estar presente.']),
        incl_c('Entre otros', 'Qué incluye cada evento', [('Espacios exclusivos', 'Seleccionamos y negociamos los mejores espacios adaptados a cada ocasión.'), ('Gastronomía a medida', 'Diseñamos la experiencia gastronómica en coordinación con los mejores proveedores.'),
                                                          ('Ambientación y diseño', 'Cada elemento visual del evento responde a una estética definida y coherente.'), ('Coordinación integral', 'Gestionamos todos los proveedores y tiempos para que todo fluya.'),
                                                          ('Presencia el día del evento', 'Estamos ahí en todo momento, resolviendo y anticipando.'), ('Red de colaboradores', 'Trabajamos con profesionales de confianza seleccionados para cada proyecto.')]),
        gallery(['evento-boda', 'evento-corporativo', 'evento-privado'], 400),
        hablemos('Cada gran experiencia empieza<br>con una conversación.', 'Cuéntanos tu proyecto. Nos encargamos del resto.')])


def concierge():
    return tpl('Personal Assistance', [hero_c('concierge', 'Personal Assistance'),
        quote_text('Convertimos lo complejo en sencillo y lo cotidiano en extraordinario.', ['Ofrecemos un servicio de atención personalizada diseñado para quienes valoran su tiempo, su comodidad y la excelencia en cada detalle. Desde la gestión de reservas exclusivas hasta la organización de experiencias privadas, en MissCapriccio anticipamos necesidades y resolvemos cada petición con discreción, eficacia y un enfoque completamente a medida.']),
        steps_c('Cómo te acompañamos', 'Discreción · Eficacia · Detalle', [('Escuchamos', 'Entendemos tus necesidades, tu ritmo y lo que esperas. Sin formularios. Sin procesos. Solo atención real.'), ('Planificamos', 'Diseñamos una respuesta a medida para cada petición, por pequeña o compleja que sea.'),
                                                                       ('Gestionamos', 'Nos ocupamos de todo: reservas, coordinación, logística y cualquier detalle que necesites resolver.'), ('Acompañamos', 'Estamos disponibles en cada momento. Antes, durante y después. Porque el servicio no termina con la entrega.')]),
        band(['Anticipamos lo que necesitas', 'antes de que tengas que pedirlo.']),
        incl_c('Entre otros', 'Qué incluye el servicio', [('Reservas exclusivas', 'Restaurantes, hoteles, espacios privados y experiencias de difícil acceso, gestionados con criterio y discreción.'), ('Gestión de agenda', 'Coordinamos compromisos, viajes y citas para que tu tiempo sea siempre tuyo.'),
                                                          ('Experiencias privadas', 'Diseñamos momentos únicos adaptados a tus gustos, desde una cena íntima hasta una escapada exclusiva.'), ('Logística y coordinación', 'Nos ocupamos de los detalles que consumen tiempo y energía para que tú no tengas que hacerlo.'),
                                                          ('Asistencia presencial', 'Cuando la situación lo requiere, estamos allí. En persona, con total discreción.'), ('Atención continua', 'Disponibles cuando nos necesitas. Resolvemos, anticipamos y acompañamos en cada momento del proceso.')]),
        final_black()])


def marcas():
    return tpl('Luxury Brand Manager', [hero_c('marcas', 'Luxury Brand Manager'),
        quote_text('Más que representar, construimos valor y proyección a largo plazo.', ['Actuamos como puente estratégico entre marcas de lujo y nuevos mercados, desarrollando su presencia con coherencia, elegancia y conocimiento del entorno. En MissCapriccio representamos marcas a nivel nacional e internacional, creando conexiones sólidas con clientes, espacios y oportunidades alineadas con su posicionamiento. Cuidamos cada detalle de su imagen, comunicación y experiencia para garantizar una implantación auténtica y diferenciadora.']),
        steps_c('Cómo trabajamos tu marca', 'Estrategia · Presencia · Valor', [('Conocemos', 'Estudiamos tu marca en profundidad: su identidad, sus valores y el mercado donde quiere crecer.'), ('Estrategia', 'Definimos el posicionamiento, la narrativa y las conexiones necesarias para una implantación real y diferenciadora.'),
                                                                        ('Implantación', 'Activamos la presencia de la marca en el mercado: espacios, clientes, distribución y oportunidades.'), ('Seguimiento', 'Acompañamos cada paso del proceso, desde la recepción del pedido hasta la gestión del cobro y la logística.')]),
        band(['Más que representar una marca,', 'construimos su valor', 'y su proyección a largo plazo.']),
        incl_c('Entre otros', 'Qué incluye la representación', [('Representación nacional e internacional', 'Actuamos como tu presencia en el mercado, creando conexiones reales con clientes, espacios y distribuidores.'), ('Posicionamiento estratégico', 'Definimos cómo, dónde y a quién se dirige tu marca para maximizar su impacto y coherencia.'),
                                                                ('Gestión de imagen', 'Cuidamos cada punto de contacto de la marca: comunicación, estética y experiencia de cliente.'), ('Desarrollo de negocio', 'Identificamos y activamos oportunidades reales de crecimiento alineadas con el ADN de tu marca.'),
                                                                ('Gestión operativa', 'Nos ocupamos de pedidos, logística y cobros para que la marca funcione de forma autónoma y eficiente.'), ('Lanzamientos y eventos', 'Creamos el escenario donde la marca cobra vida: exposiciones, presentaciones y experiencias a medida.')]),
        gallery(['marca-lanzamiento', 'marca-producto', 'marca-showroom'], 400), final_black()])


def carla():
    h1 = heading('Carla Solà', 'h1', '#ffffff', 'left', SERIF, 64, 36, mb=0, anim='fadeInRight')
    ey = eyebrow('Fundadora', GOLD, 'left')
    hero = C([ey, h1], False, content_width='full', flex_direction='column', flex_justify_content='flex-end', min_height=px(90, 'vh'), min_height_mobile=px(60, 'vh'), padding=pad(48),
             **bg_photo('carla', 'rgba(0,0,0,.38)', pos='center top'))

    def stat(big, small, italic=True, size=32):
        return col([heading(big, 'p', GOLD, 'center', SERIF, size, 26, italic, '300', mb=20, lh=1.2), heading(small, 'p', MUT, 'center', SANS, 9, 9, False, '300', 3, True, mb=0, lh=1.7)], 33.33, 0, flex_align_items='center')
    body = section([eyebrow('Quién hay detrás', MUT), heading('“Una mirada estratégica, creativa y profundamente orientada al detalle.”', 'h2', BLACK, 'left', SERIF, 48, 32, lh=1.2, mb=24, anim='fadeInUp'), rule('left', GOLD, 60),
                    *[text(x, MUT, 'left', SERIF, 17.6, 17, mb=32) for x in [
                        'Carla Solà es la fundadora y alma creativa de MissCapriccio. Con más de 17 años de experiencia en el sector de la hospitalidad, la gestión de proyectos y la atención al cliente, ha desarrollado una visión única que combina sensibilidad estética, estrategia y excelencia operativa.',
                        'A lo largo de su trayectoria, ha trabajado en la optimización de restaurantes, la gestión de espacios y la creación de experiencias personalizadas, entendiendo que cada detalle influye directamente en la percepción y el éxito de un proyecto.',
                        'Su enfoque va más allá de la organización o la gestión: Carla concibe cada marca, espacio o evento como una experiencia global que debe emocionar, funcionar y perdurar en el recuerdo.',
                        'Hoy, a través de MissCapriccio, canaliza su experiencia para acompañar a clientes y marcas en el desarrollo de proyectos únicos, aportando una mirada estratégica, creativa y profundamente orientada al detalle.']],
                    row([stat('17+', 'Años de experiencia en lujo', False, 56), stat('Nacional e internacional', 'Presencia de marca'), stat('Cada detalle', 'Desde la idea hasta la ejecución')], 80, False, 'flex-start', padding=pad(96, 0, 0, 0))],
                   top=128, width=900)
    work = section([eyebrow('Forma de trabajar', GOLD, 'center'), heading('Lo que guía cada proyecto', 'h2', BLACK, 'center', SERIF, 48, 36, anim='fadeInUp', mb=24), rule('center', GOLD, 40),
                    row([col([heading(a, 'h3', BLACK, 'left', SERIF, 24, 22, mb=16), text(b, MUT, 'left', SERIF, 16, 16, mb=0)], 33.33, 0, padding=pad(24, 32),
                             border_border='solid', border_color='rgba(184,160,106,.2)', border_width={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0' if i == 0 else '1', 'isLinked': False})
                         for i, (a, b) in enumerate([('Sensibilidad estética', 'Cada proyecto tiene una identidad visual y emocional. La cuidamos desde el primer detalle hasta el último.'), ('Excelencia operativa', 'La belleza sin ejecución no existe. Cada idea se traduce en un proceso riguroso y sin fisuras.'),
                                                     ('Presencia real', 'No delegamos lo importante. Estamos en cada fase del proyecto, de principio a fin.')])], 0, align='stretch')], bg=SOFT, top=128, width=1200)
    return tpl('Quién es MissCapriccio', [hero, body, work, band(['Cada marca, espacio o evento', 'debe emocionar, funcionar', 'y perdurar en el recuerdo.']), hablemos('¿Tienes un proyecto en mente?', 'Cuéntame en qué puedo acompañarte.', insta=False)])


def journal():
    return tpl('Capriccio Journal', [hero_c('journal-1', 'Capriccio Journal'),
        quote_text('¿Por qué lo ha hecho la marca, qué estrategia hay detrás y qué podemos aprender de ello?', ['Capriccio Journal es el área editorial y de análisis de MissCapriccio: The Luxury Market Journal. Hoy tiene presencia principalmente en LinkedIn y se integrará progresivamente en la web como medio editorial propio.',
                                                                                                           'No es simplemente un blog de noticias. Interpreta la actualidad desde una perspectiva empresarial y estratégica: analiza qué está pasando en el mercado del lujo y cómo las grandes marcas toman decisiones.']),
        band(['No solo qué ha pasado.', 'Sino por qué, y qué podemos aprender.']),
        incl_c('Categorías', 'Secciones editoriales', [('Luxury Market', 'Noticias y movimientos del mercado del lujo.'), ('Business Strategy', 'Estrategias comerciales, alianzas y movimientos empresariales.'), ('Brand Strategy', 'Posicionamiento de marcas, marketing y comunicación.'),
                                                       ('International Expansion', 'Nuevos mercados y expansión internacional.'), ('Retail & Experiences', 'Retail, experiencias y cambios en el comportamiento del consumidor.'), ('Innovation & AI', 'Innovación y tecnología aplicada al lujo.')]),
        lines2('Próximamente', 'Hacia una plataforma editorial completa', ['Artículos', 'Entrevistas', 'Análisis', 'Opinión', 'Rankings', 'Informes', 'Estudios de mercado', 'Casos de estrategia empresarial']),
        gallery(['journal-2', 'journal-3'], 480),
        hablemos('Sigue el análisis del<br>mercado del lujo.', 'Capriccio Journal en LinkedIn.', 'Ir a LinkedIn', LI, True)])


def bp():
    return tpl('Capriccio Business Partner', [hero_c('bp-4', 'Capriccio Business Partner'),
        quote_text('Lleva tu negocio a nuevos mercados sin haber de construir una estructura desde cero.', ['Capriccio Business Partner funciona como el brazo comercial de las empresas que quieren crecer en nuevos territorios sin asumir inicialmente el coste y la estructura de abrir una oficina propia.', 'No somos simplemente una agencia comercial: somos un partner externo de expansión territorial.']),
        lines2('El camino tradicional', 'Una empresa de Girona quiere clientes en Madrid', ['Abrir una oficina', 'Contratar personal', 'Crear una estructura comercial', 'Asumir alquileres y costes fijos', 'Gestionar directamente el nuevo mercado']),
        lines2('Con Capriccio Business Partner', 'La empresa externaliza la fase de expansión', ['Representación comercial', 'Prospección de clientes', 'Generación de oportunidades', 'Presentación de la empresa', 'Contacto con potenciales clientes', 'Networking y seguimiento comercial', 'Coordinación entre empresa y cliente', 'Apoyo en la implantación territorial'], False),
        band(['Empresa → Capriccio Business Partner', '→ Nuevo mercado → Cliente']),
        steps_c('Cómo trabajamos', 'De la estrategia a la implantación', [('Conocemos', 'Estudiamos la empresa, su producto y el mercado en el que quiere crecer.'), ('Estrategia', 'Definimos el territorio, el posicionamiento y las conexiones necesarias.'), ('Implantación', 'Activamos la presencia comercial: prospección, contactos y networking.'), ('Seguimiento', 'Acompañamos cada paso, de la oportunidad al cliente.')]),
        lines2('Para quién', 'Marcas y empresas con proyección', ['Marcas de lujo emergentes', 'Marcas premium y diseñadores', 'Productos exclusivos', 'Empresas con una propuesta diferenciadora']),
        gallery(['bp-1', 'bp-2', 'bp-3'], 480),
        hablemos('Lleva tu negocio a<br>nuevos mercados.', 'Sin haber construido una estructura desde cero.', 'Hablar de expansión')])


def studio():
    return tpl('Capriccio Studio', [hero_c('studio-1', 'Capriccio Studio'),
        quote_text('Una nueva generación de agencia de modelos donde el talento humano y la inteligencia artificial conviven.', ['Hybrid Model Agency: una agencia de modelaje híbrida especializada en la creación de perfiles para campañas publicitarias y comunicación de marcas.', 'Combina modelos reales y modelos generados mediante inteligencia artificial, para ofrecer a cada marca el perfil adecuado según el proyecto, el objetivo y el presupuesto.']),
        incl_c('Dos formas de talento', 'Modelos reales · Modelos IA', [('Modelos reales', 'Perfiles profesionales seleccionados para campañas, editoriales, publicidad, redes sociales, catálogos, eventos y producciones audiovisuales.'),
                                                                      ('Modelos generados con IA', 'Embajadores digitales creados mediante inteligencia artificial, para campañas y contenidos en los que no es necesaria la contratación de un modelo físico.'),
                                                                      ('Producción híbrida', 'Campañas que combinan ambos formatos, con continuidad visual y una estructura de costes más flexible.')]),
        band(['Talento humano e inteligencia artificial', 'para soluciones publicitarias más flexibles.']),
        lines2('Modelo híbrido', 'El perfil adecuado según el proyecto', ['Campaña premium / producción física → Modelo real', 'Campaña digital / redes sociales / contenido recurrente → Modelo generado con IA', 'Campaña que combina ambos formatos → Producción híbrida']),
        lines2('Con IA, las marcas disponen de', 'Más flexibilidad creativa', ['Producción de contenidos a medida', 'Diferentes escenarios y localizaciones', 'Continuidad visual', 'Creación de campañas digitales'], False),
        gallery(['studio-2', 'studio-3'], 480),
        hablemos('Una nueva generación de<br>agencia de modelos.', 'Cuéntanos tu campaña.', 'Solicitar una campaña')])


def proyectos():
    head = section([eyebrow('Portfolio', MUT), heading('Proyectos', 'h1', BLACK, 'left', SERIF, 48, 36, lh=1.2, mb=16, anim='fadeInUp'), text('MissCapriccio no solo comunica servicios: ejecuta proyectos.', MUT, 'left', SERIF, 20, 18, mb=24), rule('left', GOLD, 60)], top=128, bottom=64, width=900)
    cells = [('eventos', 'Eventos', 'eventos'), ('marcas', 'Marcas representadas', 'marcas'), ('studio-3', 'Campañas y modelos', 'studio'), ('evento-corporativo', 'Colaboraciones', 'misscapriccio'), ('bp-3', 'Proyectos comerciales', 'business-partner'), ('journal-1', 'Casos de éxito', 'journal')]
    rows = [row([tile(i, t, '', P(s)) for i, t, s in cells[k:k + 3]], 2, mobile_col=True, align='stretch') for k in (0, 3)]
    for r in rows:
        for k in r['elements']: k['settings']['width'] = px(33.33, '%')
    return tpl('Proyectos', [head, C(rows, False, content_width='full', flex_direction='column', flex_gap={'column': '2', 'row': '2', 'isLinked': True, 'unit': 'px', 'size': 2}), hablemos('¿Tienes un proyecto<br>en mente?', 'Cuéntanos en qué podemos acompañarte.')])


def contacto():
    fields = [{'custom_id': 'name', 'field_type': 'text', 'field_label': 'Nombre', 'required': 'true', 'width': '100', '_id': uid()},
              {'custom_id': 'email', 'field_type': 'email', 'field_label': 'Email', 'required': 'true', 'width': '100', '_id': uid()},
              {'custom_id': 'tipo', 'field_type': 'select', 'field_label': 'Soy', 'field_options': 'Empresa / marca\nCliente privado', 'width': '100', '_id': uid()},
              {'custom_id': 'message', 'field_type': 'textarea', 'field_label': 'Mensaje', 'required': 'true', 'rows': 4, 'width': '100', '_id': uid()}]
    form = W('form', {'form_name': 'Contacto', 'form_fields': fields, 'button_text': 'Enviar', 'button_align': 'center', 'submit_actions': ['email'], 'email_to': 'carla@misscapriccio.com', 'email_subject': 'Contacto web MissCapriccio',
                      'show_labels': 'yes', 'label_color': MUT, 'field_text_color': BLACK, 'field_background_color': 'rgba(0,0,0,0)', 'field_border_color': 'rgba(184,160,106,.4)', 'field_border_width': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False},
                      'button_background_color': GOLD, 'button_text_color': '#ffffff', 'button_border_radius': pad(0), 'button_text_padding': pad(19, 64), 'row_gap': px(48),
                      **retype(typo(SANS, 10, '300', 4, True), 'button_typography')})
    return tpl('Contacto', [section([eyebrow('Hablemos', MUT), heading('Cada gran experiencia empieza con una conversación.', 'h1', BLACK, 'left', SERIF, 48, 32, lh=1.2, mb=16, anim='fadeInUp'), text('Cuéntanos tu proyecto. Nos encargamos del resto.', MUT, 'left', SERIF, 20, 18, mb=16),
                                    rule('left', GOLD, 60), form, heading('Instagram', 'p', MUT, 'center', SANS, 9, 9, False, '300', 3, True, url=IG, mb=0, lh=1.7)], top=160, bottom=128, width=700, gap=32)])

# ------------------------------------------------------------------ cabecera / pie


def header():
    """Cabecera (Theme Builder): logo + widget Menú de Pro totalmente configurado. Solo hay que asignar el menú 'MissCapriccio'."""
    logo = heading('MissCapriccio', 'p', BLACK, 'left', SANS, 10, 10, False, '300', 3.5, True, url=HOME, mb=0, lh=1.7)
    nav_typo = retype(typo(SANS, 10, '300', 3.5, True), 'menu_typography')
    drop_typo = retype(typo(SERIF, 16.8, '300', 0, False, False, 1.4), 'dropdown_typography')
    css = ('selector .elementor-nav-menu--main .elementor-item{font-family:"Montserrat",sans-serif;font-size:10px;font-weight:300;letter-spacing:.35em;text-transform:uppercase}'
           'selector .elementor-nav-menu--main .elementor-item:hover,selector .elementor-nav-menu--main .elementor-item.elementor-item-active{color:' + GOLD + '}'
           'selector .elementor-nav-menu--dropdown a,selector .elementor-nav-menu--dropdown .elementor-sub-item{font-family:"Cormorant Garamond",Georgia,serif;font-size:16.8px;font-weight:300;letter-spacing:0;text-transform:none}'
           'selector .elementor-nav-menu--dropdown a:hover{color:' + GOLD + '}')
    nav = W('nav-menu', {
        # Contenido: al elegir el menú «MissCapriccio» ya queda anclado a este diseño
        'menu': 'misscapriccio', 'layout': 'horizontal', 'align_items': 'end', 'pointer': 'none', 'indicator': 'chevron',
        'dropdown': 'mobile', 'full_width': 'stretch', 'text_align': 'aside', 'toggle': 'burger', 'toggle_align': 'end',
        # Menú principal (Montserrat 10 px / 300 / mayúsculas / 3,5 px, como la web)
        **nav_typo, 'color_menu_item': BLACK, 'color_menu_item_hover': GOLD, 'color_menu_item_active': GOLD,
        'pointer_color_menu_item_hover': GOLD, 'pointer_color_menu_item_active': GOLD,
        'padding_horizontal_menu_item': px(0), 'padding_vertical_menu_item': px(8), 'menu_space_between': px(32),
        # Submenú «Servicios» y menú móvil (Cormorant Garamond 300)
        **drop_typo, 'color_dropdown_item': MUTED, 'color_dropdown_item_hover': GOLD, 'color_dropdown_item_active': GOLD,
        'background_color_dropdown_item': '#ffffff', 'background_color_dropdown_item_hover': '#ffffff', 'background_color_dropdown_item_active': '#ffffff',
        'padding_horizontal_dropdown_item': px(28), 'padding_vertical_dropdown_item': px(9), 'dropdown_top_distance': px(18),
        'dropdown_border_border': 'solid', 'dropdown_border_color': 'rgba(184,160,106,.4)',
        'dropdown_border_width': {'unit': 'px', 'top': '1', 'right': '1', 'bottom': '1', 'left': '1', 'isLinked': True},
        'dropdown_divider_border': 'none', 'dropdown_box_shadow_box_shadow_type': '',
        # Botón hamburguesa
        'toggle_color': BLACK, 'toggle_color_hover': GOLD, 'toggle_background_color': 'rgba(0,0,0,0)', 'toggle_size': px(22),
        'toggle_border_width': px(0), 'toggle_border_radius': px(0),
        'custom_css': css})
    bar = C([logo, nav], False, content_width='boxed', boxed_width=px(1280), flex_direction='row', flex_justify_content='space-between', flex_align_items='center', flex_wrap='nowrap',
            min_height=px(60), padding=pad(0, 40), padding_mobile=pad(0, 24), background_background='classic', background_color='rgba(255,255,255,.92)',
            border_border='solid', border_color='rgba(184,160,106,.2)', border_width={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False},
            sticky='top', sticky_on=['desktop', 'tablet', 'mobile'], sticky_effects_offset=px(0), z_index=50,
            custom_css='selector{backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}')
    return tpl('MissCapriccio — Cabecera', [bar], 'header')


def flist(items):
    """Lista de enlaces del pie: solo texto (sin icono/guion), serif 16 px gris, dorado al pasar el ratón, centrada."""
    s = {'icon_list': [{'text': t, 'selected_icon': {'value': '', 'library': ''}, 'link': link(u), '_id': uid()} for t, u in items],
         'view': 'traditional', 'align': 'center', 'icon_color': MUTED, 'icon_size': px(1), 'text_color': MUTED, 'text_color_hover': GOLD,
         'text_indent': px(0), 'space_between': px(8), '_padding': pad(0)}
    s.update(typo(SERIF, 16, '400', None, False, False, 1.5, 16))
    s['custom_css'] = ('selector .elementor-icon-list-icon{display:none}selector .elementor-icon-list-item{justify-content:center;padding:0}'
                       'selector .elementor-icon-list-text{padding:0!important;margin:0!important;transition:color .3s}')
    return W('icon-list', s)


def footer():
    left = col([eyebrow('MISSCAPRICCIO', BLACK), text('Luxury. Strategy. Connections.<br>Events · Personal Assistance<br>Luxury Brand Manager', MUT, 'left', SERIF, 16, 16, mb=0)], 33.33)
    mid = col([eyebrow('Servicios', GOLD, 'center'), flist([('Organización de Eventos', P('eventos')), ('Personal Assistance', P('concierge')), ('Luxury Brand Manager', P('marcas')),
                                                           ('Capriccio Journal', P('journal')), ('Capriccio Business Partner', P('business-partner')), ('Capriccio Studio', P('studio'))])], 33.33)
    right = col([eyebrow('Contacto', GOLD, 'right'), heading('carla@misscapriccio.com', 'p', MUT, 'right', SERIF, 16, 16, False, '400', url=MAIL, mb=16), heading('Instagram', 'p', MUT, 'right', SANS, 9, 9, False, '300', 3, True, url=IG, mb=0, lh=1.7)], 33.33)
    bar = row([eyebrow('© 2025 MissCapriccio · Carla Solà', MUT), heading('Diseñado con criterio.', 'p', MUT, 'right', SERIF, 16, 16, True, mb=0)], 10, False, 'center', True, flex_justify_content='space-between', padding=pad(24, 64),
              border_border='solid', border_color='rgba(184,160,106,.3)', border_width={'unit': 'px', 'top': '1', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': False})
    top = C([row([left, mid, right], 32, False, 'flex-start', True)], False, content_width='full', padding=pad(80, 64), padding_mobile=pad(56, 24), border_border='solid', border_color='rgba(184,160,106,.5)',
            border_width={'unit': 'px', 'top': '1', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': False})
    return tpl('MissCapriccio — Pie', [top, bar], 'footer')


PAGES = {'00-cabecera': header, '00-pie': footer, '01-inicio': home, '02-misscapriccio': miss, '03-eventos': eventos, '04-personal-assistance': concierge, '05-luxury-brand-manager': marcas,
         '06-capriccio-journal': journal, '07-capriccio-business-partner': bp, '08-capriccio-studio': studio, '09-proyectos': proyectos, '10-quien-es': carla, '11-contacto': contacto}


def validate(node, path=''):
    if isinstance(node, dict):
        assert node.get('widgetType') != 'html', 'widget HTML prohibido en ' + path
        for k, v in node.items(): validate(v, path + '/' + k)
    elif isinstance(node, list):
        for i, v in enumerate(node): validate(v, path + '[%d]' % i)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    for name, fn in PAGES.items():
        t = fn(); validate(t)
        if name in SEO:
            nm, slug, kw, mt, md = SEO[name]
            t['page_settings'] = {'post_title': nm}
            t['metadata'] = {'_yoast_wpseo_focuskw': kw, '_yoast_wpseo_title': mt, '_yoast_wpseo_metadesc': md,
                             'rank_math_focus_keyword': kw, 'rank_math_title': mt, 'rank_math_description': md}
        with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as f: json.dump(t, f, ensure_ascii=False, indent=1)
        print(name, '→', json.dumps(t).count('"elType": "widget"'), 'widgets')
