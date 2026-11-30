#!/usr/bin/env python3
"""Genera UN archivo de importación de WordPress (Herramientas > Importar > WordPress) para un sitio vacío con Elementor Pro:
  - 11 páginas con slug = keyword, título, SEO (Yoast y Rank Math) y el diseño de Elementor YA montado (_elementor_data)
  - cabecera y pie del Theme Builder con condición «todo el sitio»
  - menú 'MissCapriccio' con los enlaces a las páginas
  - las imágenes como adjuntos (WordPress las descarga a la mediateca al importar; hay que marcar «Descargar e importar archivos adjuntos»)
"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_elementor as be
from seo import SEO, SITE
HERE = os.path.dirname(os.path.abspath(__file__))
D = '2026-11-29 12:00:00'
ABS = os.environ.get('MC_LINKS') == 'absolute'
UP = (SITE if ABS else '') + '/wp-content/uploads/2026/11/'          # ruta final de las imágenes tras importar (carpeta año/mes del adjunto)
SRC = be.BASE                                         # origen de las imágenes (GitHub Pages)
HEAD = ('<?xml version="1.0" encoding="UTF-8" ?>\n<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" '
        'xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">\n<channel><title>MissCapriccio</title>'
        '<link>%s</link><description></description><pubDate>Sun, 29 Nov 2026 12:00:00 +0000</pubDate><language>es-ES</language><wp:wxr_version>1.2</wp:wxr_version>'
        '<wp:base_site_url>%s</wp:base_site_url><wp:base_blog_url>%s</wp:base_blog_url>\n<generator>https://wordpress.org/?v=6.5</generator>\n') % (SITE, SITE, SITE)


def meta(k, v):
    return '<wp:postmeta><wp:meta_key><![CDATA[%s]]></wp:meta_key><wp:meta_value><![CDATA[%s]]></wp:meta_value></wp:postmeta>' % (k, v)


def item(pid, title, slug, ptype, order, extra, cat='', status='publish', attach=''):
    return ('<item><title><![CDATA[%s]]></title><link>%s/?p=%d</link><pubDate>Sun, 29 Nov 2026 12:00:00 +0000</pubDate><dc:creator><![CDATA[admin]]></dc:creator><guid isPermaLink="false">%s/?p=%d</guid>'
            '<description></description><content:encoded><![CDATA[]]></content:encoded><excerpt:encoded><![CDATA[]]></excerpt:encoded><wp:post_id>%d</wp:post_id>'
            '<wp:post_date><![CDATA[%s]]></wp:post_date><wp:post_date_gmt><![CDATA[%s]]></wp:post_date_gmt><wp:post_modified><![CDATA[%s]]></wp:post_modified><wp:post_modified_gmt><![CDATA[%s]]></wp:post_modified_gmt>'
            '<wp:comment_status><![CDATA[closed]]></wp:comment_status><wp:ping_status><![CDATA[closed]]></wp:ping_status><wp:post_name><![CDATA[%s]]></wp:post_name><wp:status><![CDATA[%s]]></wp:status>'
            '<wp:post_parent>0</wp:post_parent><wp:menu_order>%d</wp:menu_order><wp:post_type><![CDATA[%s]]></wp:post_type><wp:post_password><![CDATA[]]></wp:post_password><wp:is_sticky>0</wp:is_sticky>%s%s%s</item>\n'
            % (title, SITE, pid, SITE, pid, pid, D, D, D, D, slug, status, order, ptype, attach, cat, extra))


def url(key):
    return '%s/%s/' % (SITE if ABS else '', SEO[key][1])


def elementor_meta(content, kind, extra=''):
    data = json.dumps(content, ensure_ascii=False, separators=(',', ':')).replace(SRC, UP)
    return (meta('_elementor_data', data) + meta('_elementor_edit_mode', 'builder') + meta('_elementor_template_type', kind) + meta('_elementor_version', '3.25.0') + extra), data


out = HEAD
out += '<wp:term><wp:term_id>9001</wp:term_id><wp:term_taxonomy>nav_menu</wp:term_taxonomy><wp:term_slug>misscapriccio</wp:term_slug><wp:term_name><![CDATA[MissCapriccio]]></wp:term_name></wp:term>\n'
files = set()

# ---- páginas con diseño + SEO
for i, (key, (nm, slug, kw, mt, md)) in enumerate(SEO.items(), 1):
    t = be.PAGES[key]()
    em, data = elementor_meta(t['content'], 'wp-page', meta('_wp_page_template', 'elementor_header_footer'))
    files |= set(re.findall(re.escape(UP) + r'([A-Za-z0-9_.-]+\.jpg)', data))
    m = (em + meta('_yoast_wpseo_focuskw', kw) + meta('_yoast_wpseo_title', mt) + meta('_yoast_wpseo_metadesc', md) +
         meta('rank_math_focus_keyword', kw) + meta('rank_math_title', mt) + meta('rank_math_description', md))
    out += item(9200 + i, nm, slug, 'page', i, m)

# ---- cabecera y pie (Theme Builder, condición: todo el sitio)
for pid, key, kind, title in ((9301, '00-cabecera', 'header', 'MissCapriccio — Cabecera'), (9302, '00-pie', 'footer', 'MissCapriccio — Pie')):
    t = be.PAGES[key]()
    em, data = elementor_meta(t['content'], kind, meta('_elementor_conditions', 'a:1:{i:0;s:15:"include/general";}'))
    out += item(pid, title, 'misscapriccio-' + kind, 'elementor_library', 0, em + meta('_wp_page_template', 'default'))

# ---- menú
tree = [('Servicios', '#', 0), ('MissCapriccio', url('02-misscapriccio'), 1), ('Organización de Eventos', url('03-eventos'), 1), ('Personal Assistance', url('04-personal-assistance'), 1),
        ('Luxury Brand Manager', url('05-luxury-brand-manager'), 1), ('Capriccio Journal', url('06-capriccio-journal'), 1), ('Capriccio Business Partner', url('07-capriccio-business-partner'), 1),
        ('Capriccio Studio', url('08-capriccio-studio'), 1), ('Proyectos', url('09-proyectos'), 0), ('Quién es MissCapriccio', url('10-quien-es'), 0), ('Contacto', url('11-contacto'), 0)]
for i, (tt, u, lvl) in enumerate(tree, 1):
    pid = 9100 + i
    m = (meta('_menu_item_type', 'custom') + meta('_menu_item_menu_item_parent', '9101' if lvl else '0') + meta('_menu_item_object_id', str(pid)) + meta('_menu_item_object', 'custom') +
         meta('_menu_item_target', '') + meta('_menu_item_classes', 'a:1:{i:0;s:0:"";}') + meta('_menu_item_xfn', '') + meta('_menu_item_url', u))
    out += item(pid, tt, str(pid), 'nav_menu_item', i, m, '<category domain="nav_menu" nicename="misscapriccio"><![CDATA[MissCapriccio]]></category>')

# ---- imágenes (adjuntos que WordPress descarga a la mediateca)
for n, f in enumerate(sorted(files), 1):
    stem = f.rsplit('.', 1)[0]
    out += item(9400 + n, stem, stem, 'attachment', 0, meta('_wp_attached_file', '2026/11/' + f), status='inherit',
                attach='<wp:attachment_url>%s%s</wp:attachment_url>' % (SRC, f))

OUTNAME = 'misscapriccio-importar-pruebas.xml' if ABS else 'misscapriccio-importar.xml'
open(os.path.join(HERE, OUTNAME), 'w', encoding='utf-8').write(out + '</channel></rss>')
import xml.dom.minidom as x
d = x.parse(os.path.join(HERE, OUTNAME))
print('XML ok:', len(d.getElementsByTagName('item')), 'items |', len(files), 'imágenes |', os.path.getsize(os.path.join(HERE, OUTNAME)) // 1024, 'KB')
