#!/usr/bin/env python3
"""Genera dos archivos de importación de WordPress (Herramientas > Importar > WordPress):
  menu-misscapriccio.xml     -> menú 'MissCapriccio' con los enlaces a los slugs-keyword
  paginas-misscapriccio.xml  -> 11 páginas vacías con slug = keyword, título y SEO (Yoast / Rank Math) ya rellenos
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo import SEO, SITE
from xml.sax.saxutils import escape
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ('<?xml version="1.0" encoding="UTF-8" ?>\n<rss version="2.0" xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/" xmlns:content="http://purl.org/rss/1.0/modules/content/" '
        'xmlns:wfw="http://wellformedweb.org/CommentAPI/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:wp="http://wordpress.org/export/1.2/">\n<channel><title>MissCapriccio</title>'
        '<link>%s</link><description></description><pubDate>Sun, 29 Nov 2026 12:00:00 +0000</pubDate><language>es-ES</language><wp:wxr_version>1.2</wp:wxr_version>'
        '<wp:base_site_url>%s</wp:base_site_url><wp:base_blog_url>%s</wp:base_blog_url>\n<generator>https://wordpress.org/?v=6.5</generator>\n') % (SITE, SITE, SITE)
D = '2026-11-29 12:00:00'


def meta(k, v):
    return '<wp:postmeta><wp:meta_key><![CDATA[%s]]></wp:meta_key><wp:meta_value><![CDATA[%s]]></wp:meta_value></wp:postmeta>' % (k, v)


def item(pid, title, slug, ptype, order, parent, extra, cat=''):
    return ('<item><title><![CDATA[%s]]></title><link>%s/?p=%d</link><pubDate>Sun, 29 Nov 2026 12:00:00 +0000</pubDate><dc:creator><![CDATA[admin]]></dc:creator><guid isPermaLink="false">%s/?p=%d</guid>'
            '<description></description><content:encoded><![CDATA[]]></content:encoded><excerpt:encoded><![CDATA[]]></excerpt:encoded><wp:post_id>%d</wp:post_id>'
            '<wp:post_date><![CDATA[%s]]></wp:post_date><wp:post_date_gmt><![CDATA[%s]]></wp:post_date_gmt><wp:post_modified><![CDATA[%s]]></wp:post_modified><wp:post_modified_gmt><![CDATA[%s]]></wp:post_modified_gmt>'
            '<wp:comment_status><![CDATA[closed]]></wp:comment_status><wp:ping_status><![CDATA[closed]]></wp:ping_status><wp:post_name><![CDATA[%s]]></wp:post_name><wp:status><![CDATA[publish]]></wp:status>'
            '<wp:post_parent>0</wp:post_parent><wp:menu_order>%d</wp:menu_order><wp:post_type><![CDATA[%s]]></wp:post_type><wp:post_password><![CDATA[]]></wp:post_password><wp:is_sticky>0</wp:is_sticky>%s%s</item>'
            % (title, SITE, pid, SITE, pid, pid, D, D, D, D, slug, order, ptype, cat, extra))


def url(key):
    return '%s/%s/' % (SITE, SEO[key][1])

# ---- menú
tree = [('Servicios', '#', 0), ('MissCapriccio', url('02-misscapriccio'), 1), ('Organización de Eventos', url('03-eventos'), 1), ('Personal Assistance', url('04-personal-assistance'), 1),
        ('Luxury Brand Manager', url('05-luxury-brand-manager'), 1), ('Capriccio Journal', url('06-capriccio-journal'), 1), ('Capriccio Business Partner', url('07-capriccio-business-partner'), 1),
        ('Capriccio Studio', url('08-capriccio-studio'), 1), ('Proyectos', url('09-proyectos'), 0), ('Quién es MissCapriccio', url('10-quien-es'), 0), ('Contacto', url('11-contacto'), 0)]
x = HEAD + '<wp:term><wp:term_id>9001</wp:term_id><wp:term_taxonomy>nav_menu</wp:term_taxonomy><wp:term_slug>misscapriccio</wp:term_slug><wp:term_name><![CDATA[MissCapriccio]]></wp:term_name></wp:term>\n'
for i, (t, u, lvl) in enumerate(tree, 1):
    pid = 9100 + i
    m = (meta('_menu_item_type', 'custom') + meta('_menu_item_menu_item_parent', '9101' if lvl else '0') + meta('_menu_item_object_id', str(pid)) + meta('_menu_item_object', 'custom') +
         meta('_menu_item_target', '') + meta('_menu_item_classes', 'a:1:{i:0;s:0:"";}') + meta('_menu_item_xfn', '') + meta('_menu_item_url', u))
    x += item(pid, t, str(pid), 'nav_menu_item', i, 0, m, '<category domain="nav_menu" nicename="misscapriccio"><![CDATA[MissCapriccio]]></category>') + '\n'
open(os.path.join(HERE, 'menu-misscapriccio.xml'), 'w', encoding='utf-8').write(x + '</channel></rss>')

# ---- páginas
x = HEAD
for i, (key, (nm, slug, kw, mt, md)) in enumerate(SEO.items(), 1):
    m = (meta('_yoast_wpseo_focuskw', kw) + meta('_yoast_wpseo_title', mt) + meta('_yoast_wpseo_metadesc', md) +
         meta('rank_math_focus_keyword', kw) + meta('rank_math_title', mt) + meta('rank_math_description', md))
    x += item(9200 + i, nm, slug, 'page', i, 0, m) + '\n'
open(os.path.join(HERE, 'paginas-misscapriccio.xml'), 'w', encoding='utf-8').write(x + '</channel></rss>')
import xml.dom.minidom as md_
for f in ('menu-misscapriccio.xml', 'paginas-misscapriccio.xml'): md_.parse(os.path.join(HERE, f))
print('XML ok')
