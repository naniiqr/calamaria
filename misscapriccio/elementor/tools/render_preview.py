"""Emulador de Elementor (contenedores flexbox + widgets nativos) para verificar plantillas JSON en navegador."""
import json, sys, html as H
COMPAT = open('/home/user/calamaria/css/elementor-compat.css').read()
uid = [0]
css = []

def px(v, d=''):
    if isinstance(v, dict) and 'size' in v: return f"{v['size']}{v.get('unit','px')}"
    return d

def box(v):
    if not isinstance(v, dict): return None
    return f"{v.get('top',0)}{v.get('unit','px')} {v.get('right',0)}{v.get('unit','px')} {v.get('bottom',0)}{v.get('unit','px')} {v.get('left',0)}{v.get('unit','px')}"

def resp(cls, st, prop, key, f):
    for suf, mq in (('', None), ('_tablet', '(max-width:1024px)'), ('_mobile', '(max-width:767px)')):
        v = st.get(key + suf)
        if v in (None, '', {}): continue
        r = f(v)
        if r is None: continue
        rule = f".{cls}{{{prop}:{r}}}"
        css.append(f"@media{mq}{{{rule}}}" if mq else rule)

def typo(cls, st, pre='typography_'):
    if st.get(pre + 'typography') != 'custom': return
    d = []
    if st.get(pre + 'font_family'): d.append(f"font-family:'{st[pre+'font_family']}',serif")
    if st.get(pre + 'font_weight'): d.append(f"font-weight:{st[pre+'font_weight']}")
    if st.get(pre + 'text_transform'): d.append(f"text-transform:{st[pre+'text_transform']}")
    if st.get(pre + 'font_style'): d.append(f"font-style:{st[pre+'font_style']}")
    if px(st.get(pre + 'letter_spacing')): d.append(f"letter-spacing:{px(st[pre+'letter_spacing'])}")
    if px(st.get(pre + 'line_height')): d.append(f"line-height:{px(st[pre+'line_height'])}")
    css.append(f".{cls}{{{';'.join(d)}}}")
    resp(cls, st, 'font-size', pre + 'font_size', px)
    mv = st.get(pre + 'font_size_mobile')
    if mv: css.append(f"@media(max-width:767px){{.{cls}{{font-size:{px(mv)}}}}}")
    lm = st.get(pre + 'letter_spacing_mobile')
    if lm: css.append(f"@media(max-width:767px){{.{cls}{{letter-spacing:{px(lm)}}}}}")

def custom(cls, st):
    c = st.get('custom_css')
    if c: css.append(c.replace('selector', '.' + cls))

def common(cls, st):
    if st.get('_margin'): css.append(f".{cls}{{margin:{box(st['_margin'])}}}")
    if st.get('_padding'): css.append(f".{cls}{{padding:{box(st['_padding'])}}}")
    if st.get('_position') == 'absolute':
        css.append(f".{cls}{{position:absolute;top:{px(st.get('_offset_y')) or 0};left:{px(st.get('_offset_x')) or 0};width:100%;height:100%;z-index:0}}")
    custom(cls, st)

def render(e):
    uid[0] += 1; cls = f"e{uid[0]}"; st = e['settings']
    if e['elType'] == 'container': return container(e, cls, st)
    w = e['widgetType']
    common(cls, st)
    if w == 'heading':
        tag = st.get('header_size', 'h2'); typo(cls + ' .elementor-heading-title', st)
        css.append(f".{cls} .elementor-heading-title{{color:{st.get('title_color','#000')};text-align:{st.get('align','left')};margin:0}}")
        css.append(f".{cls}{{text-align:{st.get('align','left')}}}")
        t = st['title']; 
        if st.get('link', {}).get('url'): t = f'<a href="{st["link"]["url"]}">{t}</a>'
        return f'<div class="elementor-widget {cls}"><{tag} class="elementor-heading-title">{t}</{tag}></div>'
    if w == 'text-editor':
        typo(cls, st); css.append(f".{cls}{{color:{st.get('text_color','#000')};text-align:{st.get('align','left')}}}")
        return f'<div class="elementor-widget {cls}">{st["editor"]}</div>'
    if w == 'divider':
        css.append(f".{cls}{{display:flex;justify-content:{ {'left':'flex-start','center':'center','right':'flex-end'}[st.get('align','center')] };padding:{px(st.get('gap'))} 0}}.{cls} i{{display:block;width:{px(st.get('width'))};border-top:{px(st.get('weight'))} solid {st.get('color','#000')}}}")
        return f'<div class="elementor-widget {cls}"><i></i></div>'
    if w == 'image':
        u = st['image']['url'].replace('https://naniiqr.github.io/calamaria/misscapriccio/', '/home/user/calamaria/misscapriccio/')
        hh = px(st.get('height')); fit = st.get('object_fit', '')
        css.append(f".{cls}{{width:100%}}.{cls} img{{width:100%;{'height:'+hh+';' if hh else ''}{'object-fit:'+fit+';' if fit else ''}display:block}}")
        return f'<div class="elementor-widget {cls}"><img src="file://{u}"></div>'
    if w == 'button':
        typo(cls + ' a', st); b = st
        css.append(f".{cls}{{text-align:{st.get('align','left')}}}.{cls} a{{display:inline-block;background:{b.get('background_color')};color:{b.get('button_text_color')};padding:{box(b.get('text_padding'))};border:1px solid {b.get('border_color','transparent')};border-radius:0;white-space:nowrap}}")
        return f'<div class="elementor-widget {cls}"><a href="#">{st["text"]}</a></div>'
    if w == 'icon-list':
        typo(cls + ' li', st)
        inline = st.get('view') == 'inline'
        dv = f"border-bottom:1px solid {st.get('divider_color')};" if st.get('divider') == 'yes' else ''
        css.append(f".{cls} ul{{list-style:none;margin:0;padding:0;display:{'flex;flex-wrap:wrap;gap:12px' if inline else 'block'}}}.{cls} li{{color:{st.get('text_color')};{dv}padding:12px 0;margin:0}}.{cls} li:before{{content:'—';color:#b8a06a;margin-right:14px;font-size:10px}}")
        return f'<div class="elementor-widget {cls}"><ul>' + ''.join(f"<li>{i['text']}</li>" for i in st['icon_list']) + '</ul></div>'
    if w == 'nav-menu':
        typo(cls + ' a', st, 'menu_typography_')
        return f'<div class="elementor-widget {cls}"><ul style="display:flex;gap:28px;list-style:none;margin:0;padding:0">' + ''.join(f'<li><a style="color:#0a0a0a">{x}</a></li>' for x in ['Servicios', 'Proyectos', 'Quién es MissCapriccio', 'Contacto']) + '</ul></div>'
    if w == 'form':
        css.append(f".{cls} label{{display:block;font:300 9px Montserrat;text-transform:uppercase;letter-spacing:.2em;color:#888880}}.{cls} input,.{cls} textarea,.{cls} select{{border:0;border-bottom:1px solid rgba(184,160,106,.4);margin-bottom:48px;border-radius:0}}")
        return f'<div class="elementor-widget {cls}">' + ''.join(f"<label>{f['field_label']}</label><input>" for f in st['form_fields']) + f'<div style="text-align:center"><a style="background:#b8a06a;color:#fff;padding:19px 64px;display:inline-block">{st["button_text"]}</a></div></div>'
    return f'<div class="{cls}">[{w}]</div>'

def container(e, cls, st):
    parent_w = st.get('width')
    d = ['display:flex', 'position:relative', 'box-sizing:border-box']
    d.append(f"flex-direction:{st.get('flex_direction','column')}")
    g = st.get('flex_gap', {}); d.append(f"gap:{g.get('row',20)}px {g.get('column',20)}px")
    if st.get('flex_wrap'): d.append(f"flex-wrap:{st['flex_wrap']}")
    if st.get('flex_align_items'): d.append(f"align-items:{st['flex_align_items']}")
    if st.get('flex_justify_content'): d.append(f"justify-content:{st['flex_justify_content']}")
    if e.get('isInner'):
        d.append(f"width:{px(parent_w)}" if parent_w else 'width:100%'); d.append('min-width:0')
    else: d.append('width:100%')
    if px(st.get('min_height')): d.append(f"min-height:{px(st['min_height'])}")
    if st.get('padding'): d.append(f"padding:{box(st['padding'])}")
    bg = st.get('background_background')
    if bg == 'classic' and st.get('background_color'): d.append(f"background:{st['background_color']}")
    if bg == 'gradient': d.append(f"background:linear-gradient({st.get('background_gradient_angle',{}).get('size',180)}deg,{st.get('background_color')} {px(st.get('background_color_stop')) or '0%'},{st.get('background_color_b')} 100%)")
    if st.get('border_border'):
        bw = st.get('border_width', {}); d.append(f"border-style:solid;border-color:{st.get('border_color')};border-width:{bw.get('top',0)}px {bw.get('right',0)}px {bw.get('bottom',0)}px {bw.get('left',0)}px")
    css.append(f".{cls}{{{';'.join(d)}}}")
    # responsive
    for suf, mq in (('_tablet', '(max-width:1024px)'), ('_mobile', '(max-width:767px)')):
        r = []
        if st.get('border_width' + suf):
            bw = st['border_width' + suf]; r.append(f"border-width:{bw.get('top',0)}px {bw.get('right',0)}px {bw.get('bottom',0)}px {bw.get('left',0)}px")
        if st.get('flex_direction' + suf): r.append(f"flex-direction:{st['flex_direction'+suf]}")
        if st.get('width' + suf): r.append(f"width:{px(st['width'+suf])}")
        if st.get('padding' + suf): r.append(f"padding:{box(st['padding'+suf])}")
        if st.get('min_height' + suf): r.append(f"min-height:{px(st['min_height'+suf])}")
        if r: css.append(f"@media{mq}{{.{cls}{{{';'.join(r)}}}}}")
    if st.get('flex_direction_mobile') == 'column': css.append(f"@media(max-width:767px){{.{cls}{{gap:0}}}}")
    custom(cls, st)
    inner = ''.join(render(c) for c in e['elements'])
    if st.get('content_width') == 'boxed' and not e.get('isInner'):
        bw = px(st.get('boxed_width')) or '1140px'
        css.append(f".{cls}>.in{{display:flex;flex-direction:{st.get('flex_direction','column')};gap:{g.get('row',20)}px;width:100%;max-width:{bw};margin:0 auto;{'align-items:'+st['flex_align_items']+';' if st.get('flex_align_items') else ''}}}")
        return f'<div class="e-con {cls}" style="flex-direction:column;align-items:center"><div class="in">{inner}</div></div>'
    return f'<div class="e-con {cls}">{inner}</div>'

def page(path, out):
    css.clear(); uid[0] = 0
    t = json.load(open(path))
    body = ''.join(render(e) for e in t['content'])
    doc = f'''<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&family=Montserrat:wght@300;400;500&display=swap" rel=stylesheet>
<style>{COMPAT}
body{{margin:0}} .elementor-widget{{width:100%}} .e-con>.elementor-widget{{box-sizing:border-box}}
{chr(10).join(css)}</style></head><body class="elementor-kit-5">{body}</body></html>'''
    open(out, 'w').write(doc)

if __name__ == '__main__':
    page(sys.argv[1], sys.argv[2])
