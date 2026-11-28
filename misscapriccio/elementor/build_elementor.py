#!/usr/bin/env python3
"""Genera las plantillas JSON de Elementor Pro (contenedores flexbox) de MissCapriccio.

Reglas: solo widgets nativos (heading, text-editor, image, button, icon-list, divider, nav-menu),
NUNCA el widget HTML. El CSS extra va en el campo "CSS personalizado" (Pro) del propio widget/contenedor,
usando `selector`. Efectos de entrada: animaciones nativas de Elementor (_animation / animation).

Uso:  python3 build_elementor.py     -> escribe los .json en ./templates
"""
import json, os, random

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


def W(kind, settings):
    return {'id': uid(), 'elType': 'widget', 'widgetType': kind, 'settings': settings, 'elements': []}


def C(children, inner=False, **s):
    return {'id': uid(), 'elType': 'container', 'settings': s, 'elements': children, 'isInner': inner}


def link(url, ext=False):
    return {'url': url, 'is_external': 'on' if ext else '', 'nofollow': '', 'custom_attributes': ''}

# ------------------------------------------------------------------ widgets


def heading(text, tag='h2', color=BLACK, align='left', font=SERIF, size=40, size_m=None, italic=True, weight='300',
            ls=None, upper=False, anim=None, mb=None, url=None, css=None, lh=1.15):
    s = {'title': text, 'header_size': tag, 'title_color': color, 'align': align}
    s.update(typo(font, size, weight, ls, upper, italic, lh, size_m))
    if anim: s['_animation'] = anim
    if mb is not None: s['_margin'] = pad(0, 0, mb, 0)
    if url: s['link'] = link(url)
    if css: s['custom_css'] = css
    return W('heading', s)


def eyebrow(text, color=GOLD, align='left'):
    return heading(text, 'p', color, align, SANS, 9, None, False, '400', 3.5, True, mb=8, lh=1.7)


def text(html, color=TXT, align='left', font=SERIF, size=20, size_m=18, anim=None, mb=14):
    s = {'editor': html, 'text_color': color, 'align': align, '_margin': pad(0, 0, mb, 0)}
    s.update(typo(font, size, '400' if font == SERIF else '300', None, False, False, 1.7, size_m))
    if anim: s['_animation'] = anim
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
    s = {'icon_list': [{'text': t, 'selected_icon': {'value': 'fas fa-minus', 'library': 'fa-solid'}, '_id': uid()} for t in items],
         'view': 'inline' if inline else 'traditional', 'icon_color': GOLD, 'icon_size': px(8), 'text_color': TXT,
         'text_indent': px(14), 'space_between': px(10)}
    if divider:
        s.update({'divider': 'yes', 'divider_style': 'solid', 'divider_weight': px(1), 'divider_color': 'rgba(184,160,106,.35)'})
    s.update(typo(SANS, 13, '300', .4))
    return W('icon-list', s)

# ------------------------------------------------------------------ layout


def section(children, bg='#ffffff', top=96, bottom=None, width=1120, align='stretch', gap=0, **extra):
    bottom = top if bottom is None else bottom
    s = {'content_width': 'boxed', 'boxed_width': px(width), 'flex_direction': 'column', 'flex_gap': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px', 'size': gap},
         'flex_align_items': align, 'padding': pad(top, 24, bottom, 24), 'padding_mobile': pad(60, 20, 60, 20),
         'background_background': 'classic', 'background_color': bg}
    s.update(extra)
    return C(children, False, **s)


def row(children, gap=48, wrap=True, align='center', mobile_col=True, inner=True, **extra):
    s = {'content_width': 'full', 'flex_direction': 'row', 'flex_direction_mobile': 'column' if mobile_col else 'row',
         'flex_gap': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px', 'size': gap},
         'flex_wrap': 'wrap' if wrap else 'nowrap', 'flex_align_items': align}
    s.update(extra)
    return C(children, inner, **s)


def col(children, pct=50, gap=0, **extra):
    s = {'content_width': 'full', 'flex_direction': 'column', 'width': px(pct, '%'), 'width_tablet': px(100, '%'), 'width_mobile': px(100, '%'),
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


def gallery(names, h=420):
    n = len(names)
    cs = [col([image(x, h, True, css='selector img{object-fit:cover;width:100%}')], 100 / n, 0, background_background='classic', background_color='#1a1a1a') for x in names]
    return row(cs, 2, mobile_col=True, align='stretch')


def tile(name, title, sub, url):
    """Tarjeta de portada: imagen en gris que se colorea al pasar el ratón + degradado + título (todo nativo)."""
    img = image(name, 448, True, css='selector{position:absolute;inset:0}selector img{height:100%;width:100%;object-fit:cover}selector:hover img{transform:scale(1.03)}')
    img['settings']['_position'] = 'absolute'
    img['settings']['_offset_x'] = px(0)
    img['settings']['_offset_y'] = px(0)
    h = heading(title, 'h2', '#ffffff', 'left', SERIF, 40, 30, mb=8, url=url,
                css='selector a{color:#fff;transition:color .4s}selector a:hover{color:%s}' % GOLD)
    s = eyebrow(sub, '#ffffff', 'left')
    return col([img, h, s], 50, 0, min_height=px(448), flex_justify_content='flex-end', padding=pad(40),
               background_background='gradient', background_color='rgba(0,0,0,0)', background_color_b='rgba(0,0,0,.68)',
               background_gradient_type='linear', background_gradient_angle={'unit': 'deg', 'size': 180, 'sizes': []},
               background_color_stop=px(40, '%'),
               custom_css='selector{position:relative;overflow:hidden;background-color:#1a1a1a}selector>.elementor-widget:not(:first-child){position:relative;z-index:2}')

# ------------------------------------------------------------------ pages


def tpl(title, content, kind='page'):
    return {'version': '0.4', 'title': title, 'type': kind, 'content': content, 'page_settings': [], 'metadata': []}


def home():
    hero = section([heading('MissCapriccio', 'h1', BLACK, 'center', SANS, 48, 24, False, '300', 24, True, anim='fadeInUp', mb=14),
                    eyebrow('Luxury · Strategy · Connections', GOLD, 'center'), rule(),
                    heading('Una plataforma que conecta marcas, empresas, talento y oportunidades dentro del mercado del lujo.', 'p', MUTED, 'center', SERIF, 26, 20, anim='fadeInUp', lh=1.5)],
                   top=88, bottom=56, width=720, align='center')
    grid = C([row([tile('miss-eventos', 'MissCapriccio', 'Eventos · Asistencia privada · Representación', 'misscapriccio/'),
                   tile('journal-1', 'Capriccio Journal', 'Noticias · Análisis · Estrategia', 'journal/')], 2, mobile_col=True, align='stretch'),
              row([tile('bp-3', 'Capriccio Business Partner', 'Representación · Expansión · Desarrollo comercial', 'business-partner/'),
                   tile('studio-3', 'Capriccio Studio', 'Modelos reales · IA · Producción publicitaria', 'studio/')], 2, mobile_col=True, align='stretch')],
             False, content_width='full', flex_direction='column', flex_gap={'column': '2', 'row': '2', 'isLinked': True, 'unit': 'px', 'size': 2})
    eco_intro = section([eyebrow('Una sola visión', GOLD, 'center'), heading('El lujo como ecosistema', 'h2', BLACK, 'center', SERIF, 46, 32, anim='fadeInUp', mb=20),
                         text('No entendemos el lujo únicamente como un producto. Lo entendemos como mercado, experiencia, posicionamiento, relaciones, estrategia y acceso. Cuatro áreas que no son negocios independientes, sino cuatro piezas de un mismo ecosistema.', MUTED, 'center', SERIF, 22, 19)],
                        width=720, align='center')
    def pair(l, r):
        return row([col([heading(l, 'p', BLACK, 'right', SERIF, 36, 26, mb=0, lh=1.1)], 42, 0),
                    col([rule('center', GOLD, 40)], 16, 0, flex_justify_content='center'),
                    col([heading(r, 'p', GOLD, 'left', SANS, 10, 9, False, '400', 3.5, True, mb=0, lh=1.7)], 42, 0)],
                   16, False, 'center', False, padding=pad(30, 8, 30, 8), border_border='solid', border_color='rgba(184,160,106,.45)',
                   border_width={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False},
                   flex_justify_content='center')
    pairs = [pair(a, b) for a, b in [('Marcas', 'Clientes'), ('Empresas', 'Mercados'), ('Talento', 'Marcas'), ('Información', 'Estrategia'), ('Oportunidades', 'Personas')]]
    pairs[0]['settings'].update({'border_width': {'unit': 'px', 'top': '1', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False}})
    conn = section([eyebrow('MissCapriccio connects', GOLD, 'center'), heading('Conectamos', 'h2', BLACK, 'center', SERIF, 46, 32, anim='fadeInUp', mb=0), rule()] + pairs,
                   bg=SOFT, width=760, align='stretch', gap=0)
    eco = []
    for n, (t, k, d, u) in enumerate([('MissCapriccio', 'Eventos · Asistencia privada · Representación', 'Creamos experiencias y representamos marcas.', 'misscapriccio/'),
                                      ('Capriccio Journal', 'Noticias · Análisis · Estrategia', 'Analizamos el mercado y las estrategias que lo transforman.', 'journal/'),
                                      ('Capriccio Business Partner', 'Representación · Expansión · Desarrollo comercial', 'Conectamos empresas con nuevos mercados y oportunidades comerciales.', 'business-partner/'),
                                      ('Capriccio Studio', 'Modelos reales · IA · Producción publicitaria', 'Conectamos marcas con nuevas formas de comunicación y representación visual.', 'studio/')], 1):
        eco.append(col([eyebrow('0%d' % n), heading(t, 'h3', BLACK, 'left', SERIF, 26, 24, mb=10, url=u), eyebrow(k, GOLD), text(d, TXT, 'left', SANS, 13, 13), button('Descubrir →', u, 'line')], 25, 0,
                       padding=pad(36, 28, 40, 28), border_border='solid', border_color='rgba(184,160,106,.4)',
                       border_width={'unit': 'px', 'top': '1', 'right': '1', 'bottom': '0', 'left': '0', 'isLinked': False},
                       custom_css='selector{transition:background .4s}selector:hover{background:%s}' % SOFT))
    eco_sec = section(sec_head('El ecosistema', 'Cuatro divisiones, una misma red') + [row(eco, 0, align='stretch')])
    proj = section(sec_head('Proyectos', 'No solo comunicamos servicios: ejecutamos proyectos') +
                   [text('Eventos, marcas representadas, campañas, modelos, colaboraciones y casos de éxito.', MUTED, 'left', SERIF, 22, 19),
                    gallery(['miss-eventos', 'studio-3', 'journal-1', 'bp-3']), button('Ver proyectos', 'proyectos/', 'line', False, 'center')], bg=SOFT, gap=20)
    paths = section(sec_head('Contacto', 'Dos vías de entrada') + [row([
        card([heading('Soy una empresa / marca', 'h3', BLACK, 'left', SERIF, 28, 24, mb=10),
              text('Representación · Expansión comercial · Organización de un evento · Campaña publicitaria · Incorporar mi marca al ecosistema', TXT, 'left', SANS, 13, 13), button('Contactar →', 'contacto/#empresa', 'line')], 50, '#fff', 48, 40, True),
        card([heading('Soy cliente privado', 'h3', BLACK, 'left', SERIF, 28, 24, mb=10),
              text('Asistencia personal · Organización de una experiencia · Servicio privado', TXT, 'left', SANS, 13, 13), button('Contactar →', 'contacto/#privado', 'line')], 50, '#fff', 48, 40, True)],
        2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)')])
    return tpl('MissCapriccio — Inicio', [hero, grid, eco_intro, conn, eco_sec, proj, paths])


def miss():
    c = [page_head('Eventos · Asistencia personal privada · Representación de marcas', 'MissCapriccio',
                   'Conectar oportunidades, representar talento y marcas, y crear estrategias para posicionarse en mercados de valor.')]
    blocks = [
        ('01 · Eventos', 'Eventos que se recuerdan', 'Diseño, organización y producción de eventos para marcas, empresas y clientes privados. El objetivo no es solo organizar un evento, sino utilizarlo como herramienta de posicionamiento, comunicación y generación de oportunidades.',
         ['Eventos corporativos y privados', 'Presentaciones de producto', 'Activaciones de marca', 'Eventos de posicionamiento', 'Experiencias exclusivas', 'Networking y encuentros estratégicos', 'Colaboraciones entre marcas'], 'miss-eventos', SOFT, False, 'eventos'),
        ('02 · Asistencia personal privada', 'Convertimos lo complejo en sencillo', 'Un servicio para quienes desean delegar necesidades personales, profesionales o de estilo de vida, con una asistencia discreta, personalizada y orientada a la resolución.',
         ['Gestión de reservas', 'Organización de experiencias', 'Coordinación de viajes', 'Restaurantes y espacios exclusivos', 'Organización de eventos privados', 'Gestión de proveedores', 'Búsqueda y coordinación de servicios', 'Peticiones especiales'], 'miss-concierge', '#ffffff', True, 'asistencia'),
        ('03 · Representación de marcas de lujo emergentes', 'Más que representar, construimos valor', 'Actuamos como representante y partner de marcas con potencial de crecimiento que quieren introducirse, posicionarse o desarrollar negocio en nuevos mercados: marcas de lujo emergentes, marcas premium, diseñadores, productos exclusivos y empresas con una propuesta diferenciadora.',
         ['Representación', 'Introducción en nuevos mercados', 'Desarrollo de oportunidades comerciales', 'Búsqueda de partners y networking', 'Eventos y activaciones', 'Posicionamiento y relaciones comerciales'], 'miss-marcas', SOFT, False, 'marcas')]
    for eb, h, p, items, im, bg, rev, anchor in blocks:
        left = [eyebrow(eb), heading(h, 'h2', BLACK, 'left', SERIF, 44, 32, anim='fadeInUp', mb=20), text(p), ilist(items)]
        s = split(left, [photo(im)], rev, bg)
        s['settings']['_element_id'] = anchor
        c.append(s)
    c.append(section(sec_head('Cómo lo hacemos', 'De la idea a la experiencia') + [steps([
        ('Escucha', 'Entendemos tu visión, tus valores y lo que quieres transmitir.'), ('Concepto', 'Diseñamos una propuesta única: espacio, estética, ritmo, experiencia. Nada es estándar.'),
        ('Producción', 'Seleccionamos y coordinamos cada elemento: proveedores, espacios, gastronomía, ambientación.'), ('Ejecución', 'El día del evento, estamos ahí. Supervisamos, anticipamos y resolvemos.')])]))
    c.append(cta('Cada gran experiencia empieza con una conversación.', 'Cuéntanos tu proyecto. Nos encargamos del resto.', 'Contactar'))
    return tpl('MissCapriccio — Eventos, asistencia y representación', c)


def journal():
    c = [page_head('The Luxury Market Journal', 'Capriccio Journal', 'Analizamos qué está pasando en el mercado del lujo y cómo las grandes marcas toman decisiones empresariales.')]
    c.append(split([eyebrow('Qué hacemos'), heading('El área editorial y de análisis', 'h2', BLACK, 'left', SERIF, 44, 32, anim='fadeInUp', mb=20),
                    text('Capriccio Journal es el área editorial de MissCapriccio. Hoy tiene presencia principalmente en LinkedIn y se integrará progresivamente en la web como medio editorial propio.'),
                    text('No es simplemente un blog de noticias: interpreta la actualidad desde una perspectiva empresarial y estratégica.')], [photo('journal-1')]))
    c.append(section([eyebrow('Diferencial', GOLD, 'center'), heading('No solo «¿qué ha pasado?»', 'h2', '#ffffff', 'center', SERIF, 46, 32, mb=16),
                      text('Sino: ¿por qué lo ha hecho la marca, qué estrategia hay detrás y qué podemos aprender?', '#c9c6bd', 'center', SERIF, 22, 19, mb=28),
                      button('Leer Capriccio Journal en LinkedIn', LI, 'gold', True, 'center')], bg=BLACK, width=720, align='center'))
    c.append(section(sec_head('Categorías', 'Secciones editoriales') + [cards([
        ('Luxury Market', 'Noticias y movimientos del mercado del lujo.'), ('Business Strategy', 'Estrategias comerciales, alianzas y movimientos empresariales.'),
        ('Brand Strategy', 'Posicionamiento de marcas, marketing y comunicación.'), ('International Expansion', 'Nuevos mercados y expansión internacional.'),
        ('Retail & Experiences', 'Retail, experiencias y cambios en el comportamiento del consumidor.'), ('Innovation & AI', 'Innovación y tecnología aplicada al lujo.')])]))
    c.append(section(sec_head('Próximamente', 'Hacia una plataforma editorial completa') + [
        ilist(['Artículos', 'Entrevistas', 'Análisis', 'Opinión', 'Rankings', 'Informes', 'Estudios de mercado', 'Casos de estrategia empresarial'], True, False),
        gallery(['journal-1', 'journal-2', 'journal-3'], 480)], bg=SOFT, gap=24))
    c.append(cta('Sigue el análisis del mercado del lujo.', 'Capriccio Journal en LinkedIn.', 'Ir a LinkedIn', LI, True))
    return tpl('Capriccio Journal', c)


def bp():
    c = [page_head('Representación y desarrollo comercial territorial', 'Capriccio Business Partner', 'Lleva tu negocio a nuevos mercados sin tener que construir una estructura desde cero.')]
    c.append(split([eyebrow('Qué hacemos'), heading('El brazo comercial de tu empresa', 'h2', BLACK, 'left', SERIF, 44, 32, anim='fadeInUp', mb=20),
                    text('Capriccio Business Partner funciona como el brazo comercial de las empresas que quieren crecer en nuevos territorios sin asumir inicialmente el coste y la estructura de abrir una oficina propia.'),
                    text('No somos simplemente una agencia comercial: somos un socio externo de expansión territorial.')], [photo('bp-3')]))
    trad = card([heading('El camino tradicional', 'h3', BLACK, 'left', SERIF, 28, 24, mb=10),
                 ilist(['Abrir una oficina', 'Contratar personal', 'Crear una estructura comercial', 'Asumir alquileres y costes fijos', 'Gestionar directamente el nuevo mercado'])], 50, '#fff', 48, 40)
    cbp = card([heading('Con Capriccio Business Partner', 'h3', '#ffffff', 'left', SERIF, 28, 24, mb=10),
                text('La empresa externaliza la fase de expansión y nosotros nos convertimos en su partner comercial local.', '#d8d4c8', 'left', SANS, 13, 13),
                ilist(['Representación comercial', 'Prospección de clientes', 'Generación de oportunidades', 'Presentación de la empresa', 'Contacto con potenciales clientes',
                       'Networking y seguimiento comercial', 'Coordinación entre empresa y cliente', 'Apoyo en la implantación territorial'])], 50, BLACK, 48, 40)
    cbp['elements'][2]['settings']['text_color'] = '#d8d4c8'
    flow = row([heading(t, 'p', BLACK, 'center', SERIF, 24, 20, True, mb=0) if t != '→' else heading('→', 'p', GOLD, 'center', SERIF, 26, 22, False, mb=0)
                for t in ['Empresa', '→', 'Capriccio Business Partner', '→', 'Nuevo mercado', '→', 'Cliente']], 18, True, 'center', False, flex_justify_content='center')
    c.append(section(sec_head('Ejemplo', 'Una empresa de Girona quiere clientes en Madrid') + [
        row([trad, cbp], 2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)'), flow,
        text('Permite a una compañía testar y desarrollar un mercado antes de realizar una inversión estructural importante.', MUTED, 'center', SERIF, 22, 19)], bg=SOFT, gap=36))
    c.append(split([eyebrow('Para quién'), heading('Marcas y empresas con proyección', 'h2', BLACK, 'left', SERIF, 44, 32, mb=20),
                    ilist(['Marcas de lujo emergentes', 'Marcas premium y diseñadores', 'Productos exclusivos', 'Empresas con una propuesta diferenciadora'])],
                   [row([col([photo('bp-1')], 50), col([photo('bp-2')], 50)], 8, mobile_col=False)]))
    c.append(section(sec_head('Cómo trabajamos', 'De la estrategia a la implantación') + [steps([
        ('Conocemos', 'Estudiamos la empresa, su producto y el mercado en el que quiere crecer.'), ('Estrategia', 'Definimos el territorio, el posicionamiento y las conexiones necesarias.'),
        ('Implantación', 'Activamos la presencia comercial: prospección, contactos y networking.'), ('Seguimiento', 'Acompañamos cada paso, de la oportunidad al cliente.')])], bg=SOFT))
    c.append(cta('Lleva tu negocio a nuevos mercados', 'Sin haber construido una estructura desde cero.', 'Hablar de expansión', MAIL + '?subject=Capriccio%20Business%20Partner'))
    return tpl('Capriccio Business Partner', c)


def studio():
    c = [page_head('Hybrid Model Agency', 'Capriccio Studio', 'Una nueva generación de agencia de modelos donde el talento humano y la inteligencia artificial conviven para ofrecer soluciones publicitarias más flexibles.')]
    c.append(split([eyebrow('Qué hacemos'), heading('Perfiles para campañas y comunicación de marca', 'h2', BLACK, 'left', SERIF, 44, 32, anim='fadeInUp', mb=20),
                    text('Una agencia de modelaje híbrida especializada en la creación de perfiles para campañas publicitarias. Combina modelos reales y modelos generados mediante inteligencia artificial.')],
                   [photo('studio-3')], True))
    real = card([eyebrow('Modelos reales'), heading('Perfiles profesionales seleccionados', 'h3', BLACK, 'left', SERIF, 28, 24, mb=10),
                 ilist(['Campañas y editoriales', 'Publicidad y redes sociales', 'Catálogos', 'Eventos', 'Producciones audiovisuales']), button('Perfiles y campañas realizadas →', '../proyectos/', 'line')], 50, '#fff', 48, 40)
    ia = card([eyebrow('Modelos generados con IA · Embajadores digitales'), heading('Perfiles digitales sin modelo físico', 'h3', BLACK, 'left', SERIF, 28, 24, mb=10),
               ilist(['Mayor flexibilidad creativa', 'Producción de contenidos a medida', 'Diferentes escenarios y localizaciones', 'Continuidad visual', 'Creación de campañas digitales', 'Estructura de costes más flexible']),
               button('Redes sociales y campañas →', IG, 'line', True)], 50, '#fff', 48, 40)
    c.append(section([row([real, ia], 2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)')], bg=SOFT))
    hyb = row([card([heading(a, 'h3', BLACK, 'left', SERIF, 24, 22, mb=10), eyebrow(b)], 33.33, '#fff', 36, 30) for a, b in
               [('Campaña premium · producción física', '→ Modelo real'), ('Campaña digital · redes · contenido recurrente', '→ Modelo generado con IA'), ('Campaña que combina ambos formatos', '→ Producción híbrida')]],
              2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)')
    c.append(section(sec_head('Modelo híbrido', 'El perfil adecuado según proyecto, objetivo y presupuesto') + [hyb, gallery(['studio-1', 'studio-2', 'studio-3'], 480)], gap=36))
    c.append(cta('Una nueva generación de agencia de modelos', 'Talento humano e inteligencia artificial, al servicio de tu marca.', 'Solicitar una campaña', MAIL + '?subject=Capriccio%20Studio'))
    return tpl('Capriccio Studio', c)


def proyectos():
    c = [page_head('Portfolio', 'Proyectos', 'Una plataforma que ejecuta: eventos, marcas representadas, campañas, modelos y colaboraciones.')]
    items = [('miss-eventos', 'Eventos', 'Eventos y experiencias', '../misscapriccio/#eventos'), ('miss-marcas', 'Marcas representadas', 'Marcas de lujo emergentes', '../misscapriccio/#marcas'),
             ('studio-3', 'Campañas · Modelos', 'Perfiles y campañas', '../studio/'), ('studio-1', 'Colaboraciones', 'Colaboraciones entre marcas', '../studio/'),
             ('bp-3', 'Proyectos comerciales', 'Expansión territorial', '../business-partner/'), ('journal-1', 'Casos de éxito', 'Casos de estrategia empresarial', '../journal/')]
    cards_ = [col([image(n, 420, True), eyebrow(cat), heading(t, 'h3', BLACK, 'left', SERIF, 26, 24, mb=0, url=u)], 33.33 - 2, 8) for n, cat, t, u in items]
    c.append(section([text('MissCapriccio no solo comunica servicios: ejecuta proyectos.', MUTED, 'center', SERIF, 24, 20), row(cards_, 28, align='flex-start')], gap=36))
    c.append(cta('¿Tienes un proyecto en mente?', 'Cuéntanos en qué podemos acompañarte.', 'Contactar'))
    return tpl('Proyectos', c)


def contacto():
    c = [page_head('Contacto', 'Hablemos', 'Dos vías principales de entrada.')]
    emp = card([heading('Soy una empresa / marca', 'h3', BLACK, 'left', SERIF, 30, 26, mb=10), text('Quiero:', TXT, 'left', SANS, 13, 13),
                ilist(['Representación', 'Expansión comercial', 'Organización de un evento', 'Campaña publicitaria', 'Incorporar mi marca al ecosistema']),
                button('Escribir como empresa', MAIL + '?subject=Empresa%20/%20marca')], 50, '#fff', 48, 40)
    emp['settings']['_element_id'] = 'empresa'
    pri = card([heading('Soy cliente privado', 'h3', BLACK, 'left', SERIF, 30, 26, mb=10), text('Quiero:', TXT, 'left', SANS, 13, 13),
                ilist(['Asistencia personal', 'Organización de una experiencia', 'Servicio privado']),
                button('Escribir como cliente privado', MAIL + '?subject=Cliente%20privado')], 50, '#fff', 48, 40)
    pri['settings']['_element_id'] = 'privado'
    c.append(section([row([emp, pri], 2, align='stretch', background_background='classic', background_color='rgba(184,160,106,.35)'),
                      heading('carla@misscapriccio.com', 'p', MUTED, 'center', SERIF, 24, 20, False, '400', url=MAIL),
                      button('Instagram', IG, 'line', True, 'center')], gap=36))
    return tpl('Contacto', c)


def carla():
    c = [page_head('Fundadora', 'Carla Solà', 'Una mirada estratégica, creativa y profundamente orientada al detalle.')]
    c.append(split([photo('carla')], [eyebrow('Quién hay detrás'),
                    text('Carla Solà es la fundadora y alma creativa de MissCapriccio. Con más de 17 años de experiencia en hospitalidad, gestión de proyectos y atención al cliente, combina sensibilidad estética, estrategia y excelencia operativa.', size=22),
                    text('Concibe cada marca, espacio o evento como una experiencia global que debe emocionar, funcionar y perdurar en el recuerdo.', size=22)]))
    c.append(section(sec_head('Forma de trabajar', 'Lo que guía cada proyecto') + [cards([
        ('Sensibilidad estética', 'Cada proyecto tiene una identidad visual y emocional. La cuidamos desde el primer detalle.'),
        ('Excelencia operativa', 'La belleza sin ejecución no existe. Cada idea se traduce en un proceso riguroso.'),
        ('Presencia real', 'No delegamos lo importante. Estamos en cada fase del proyecto.')], SOFT)], bg=SOFT))
    c.append(cta('¿Tienes un proyecto en mente?', 'Cuéntame en qué puedo acompañarte.', 'Contactar'))
    return tpl('Quién es MissCapriccio', c)

# ------------------------------------------------------------------ header / footer (Theme Builder)


def header():
    logo = heading('MissCapriccio', 'p', BLACK, 'left', SANS, 11, 11, False, '400', 4, True, url='/')
    nav = W('nav-menu', {'layout': 'horizontal', 'align_items': 'end', 'menu': 'misscapriccio',
                         'color_menu_item': MUTED, 'color_menu_item_hover': GOLD, 'color_menu_item_active': GOLD,
                         'pointer': 'none', 'toggle': 'burger', 'full_width': 'stretch', 'dropdown': 'tablet',
                         **{k.replace('typography', 'menu_typography'): v for k, v in typo(SANS, 9, '400', 2.5, True).items()}})
    return tpl('MissCapriccio — Cabecera', [C([logo, nav], False, content_width='full', flex_direction='row', flex_justify_content='space-between', flex_align_items='center',
                                              padding=pad(22, 48), padding_mobile=pad(16, 20), background_background='classic', background_color='#ffffff',
                                              border_border='solid', border_color='rgba(184,160,106,.4)',
                                              border_width={'unit': 'px', 'top': '0', 'right': '0', 'bottom': '1', 'left': '0', 'isLinked': False},
                                              sticky='top', sticky_on=['desktop', 'tablet', 'mobile'])], 'header')


def footer():
    left = col([eyebrow('MISSCAPRICCIO', MUTED), text('Luxury. Strategy. Connections.<br>Events · Private Assistance · Brand Representation<br>Business Development · Editorial · Talent', MUTED, 'left', SERIF, 18, 17)], 40)
    mid = col([eyebrow('Ecosistema', GOLD, 'center'), ilist(['MissCapriccio', 'Capriccio Journal', 'Capriccio Business Partner', 'Capriccio Studio', 'Proyectos', 'Quién es'], False, False)], 30)
    right = col([eyebrow('Contacto', GOLD, 'right'), heading('carla@misscapriccio.com', 'p', MUTED, 'right', SERIF, 18, 17, False, '400', url=MAIL), button('Instagram', IG, 'line', True, 'right')], 30)
    bar = row([eyebrow('© 2025 MissCapriccio · Carla Solà', MUTED), heading('Diseñado con criterio.', 'p', MUTED, 'right', SERIF, 17, 16, True, mb=0)], 10, True, 'center', True,
              flex_justify_content='space-between', padding=pad(24, 64, 0, 64), border_border='solid', border_color='rgba(184,160,106,.3)',
              border_width={'unit': 'px', 'top': '1', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': False})
    top = C([row([left, mid, right], 48, True, 'flex-start', True)], False, content_width='full', padding=pad(80, 64, 40, 64), padding_mobile=pad(56, 24, 24, 24),
            border_border='solid', border_color='rgba(184,160,106,.5)', border_width={'unit': 'px', 'top': '1', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': False})
    return tpl('MissCapriccio — Pie', [top, bar], 'footer')


PAGES = {'00-cabecera': header, '00-pie': footer, '01-inicio': home, '02-misscapriccio': miss, '03-capriccio-journal': journal,
         '04-capriccio-business-partner': bp, '05-capriccio-studio': studio, '06-proyectos': proyectos, '07-contacto': contacto, '08-quien-es': carla}


def validate(node, path=''):
    if isinstance(node, dict):
        assert node.get('widgetType') != 'html', 'widget HTML prohibido en ' + path
        for k, v in node.items():
            validate(v, path + '/' + k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            validate(v, path + '[%d]' % i)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in PAGES.items():
        t = fn()
        validate(t)
        with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as f:
            json.dump(t, f, ensure_ascii=False, indent=1)
        n = json.dumps(t).count('"elType": "widget"')
        print(name, '→', n, 'widgets')
