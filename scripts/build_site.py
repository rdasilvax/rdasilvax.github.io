#!/usr/bin/env python3
"""Build a resource-focused hub, indexable research records and legacy signposts.

Called by build_repository.py. No third-party Python dependencies.
"""
import html
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

SITE = 'https://rdasilvax.github.io/'
PRIMARY = 'https://rdasilvax.home.blog/'

PAGES = [
    ('profile', 'Academic profile', 'Rui da Silva primary academic biography and research identifiers; current profile is maintained on WordPress.', 'Current biography on the primary WordPress website.'),
    ('research-expertise', 'Research expertise', 'Rui da Silva research fields, with a link to the primary research website and structured bibliography.', 'Research areas are described on the primary website.'),
    ('publications', 'Bibliographic records', 'Fifty source-linked scholarly publication records by Rui da Silva with DOI and reusable citation exports.', 'Consult full reference records and bibliographic exports.'),
    ('research-projects', 'Research projects', 'Primary research-project descriptions on WordPress and structured source-linked project records in JSON.', 'Structured project records, not a duplicate research portfolio.'),
    ('consultancy', 'Consultancy information', 'Rui da Silva professional consultancy description on the main website; public outputs available as bibliographic records.', 'Consultancy profile on the primary website.'),
    ('academic-leadership', 'Academic leadership', 'Rui da Silva academic service and roles are maintained on his primary WordPress website.', 'Current roles on the primary website.'),
    ('datasets-and-resources', 'Research resources', 'Guinea-Bissau education bibliography, research protocols and African education mapping reports with original-source links.', 'Find database guides, protocols and research reports.'),
]

SIGNPOST_PAGES = {'profile', 'research-expertise', 'research-projects', 'consultancy', 'academic-leadership'}
RESOURCE_PAGES = {'publications', 'datasets-and-resources'}

STYLE = '''
:root{color-scheme:light;--ink:#22313b;--muted:#4c5d69;--teal:#145b62;--link:#075b77;--line:#cbd5d9;--paper:#fff;--bg:#f7f9fa}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
a{color:var(--link);text-underline-offset:.16em;overflow-wrap:anywhere}a:hover{text-decoration-thickness:2px}a:focus-visible{outline:3px solid #df850c;outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0;background:#fff;padding:.7rem 1.2rem;z-index:2}.skip:focus{left:1rem;top:1rem}
.container{max-width:1060px;margin:auto;padding:0 clamp(18px,3vw,36px)}.top{border-top:7px solid var(--teal);background:var(--paper);border-bottom:1px solid var(--line)}.topline{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:17px 0}.brand{font-size:1.1rem;font-weight:750;text-decoration:none;color:#204650}.descriptor{color:var(--muted);font-size:.88rem}.nav{display:flex;flex-wrap:wrap;gap:.25rem 1.15rem;padding:0 0 16px;font-size:.9rem}.nav a{white-space:normal}.nav [aria-current=page]{color:var(--ink);font-weight:750;text-decoration-thickness:2px}
main{padding-top:30px;padding-bottom:56px}h1{font-size:clamp(2.0rem,5vw,3rem);line-height:1.16;letter-spacing:-.025em;margin:.2em 0 .35em}h2{font-size:clamp(1.3rem,2.6vw,1.75rem);line-height:1.3;color:#164f57;margin:1.5em 0 .45em}h3{font-size:1.18rem;color:#164f57;margin:1.3em 0 .3em}
p{margin:.6em 0 1.1em}.lead{font-size:1.12rem;max-width:75ch}.eyebrow{font-weight:750;letter-spacing:.08em;font-size:.78rem;text-transform:uppercase;color:var(--teal)}
.breadcrumb{font-size:.88rem;color:var(--muted);margin:0 0 1rem}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:15px;margin:30px 0}.tile{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:15px 18px}.tile h2{font-size:1.2rem;margin:.2rem 0 .6rem}.tile p{color:var(--muted);font-size:.95rem}.tile a{font-weight:680}.content{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:clamp(16px,3vw,35px);max-width:100%;overflow-wrap:anywhere}.content section>h1{margin-top:0}.content section>h2{margin-top:0}.content ul{padding-left:1.4rem}.content li{margin-bottom:.75em}.small{font-size:.85rem;color:var(--muted)}.tags{display:flex;flex-wrap:wrap;gap:8px;margin:1.2rem 0}.tags a{background:#e9f2f3;color:#164951;padding:.25rem .6rem;border-radius:8px;text-decoration:none;font-size:.89rem}.tags a:hover{text-decoration:underline}
.footer{background:var(--paper);border-top:1px solid var(--line);padding:25px 0 40px}.footer p{font-size:.89rem;color:var(--muted)}
@media(max-width:600px){body{font-size:16px}.topline{display:block}.descriptor{display:block}.nav{gap:.45rem .8rem}.content{border-radius:0}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''.strip()


def escape(s):
    return html.escape(str(s), quote=True)


def encoded(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('>', '\\u003e').replace('&','\\u0026')


def site_graph(url, title, description, person, page_type):
    person_ref = {'@id': person['@id']}
    site_ref = {'@id': SITE + '#website'}
    item = {'@type': page_type, '@id': url + '#webpage', 'url': url,
            'name': title, 'description': description, 'inLanguage': 'en',
            'isPartOf': site_ref}
    if page_type == 'ProfilePage':
        item['mainEntity'] = person_ref
    else:
        item['about'] = person_ref
    return {'@context':'https://schema.org','@graph':[
        {'@type':'WebSite','@id':SITE+'#website','url':SITE,'name':'Rui da Silva Bibliographic and Research Resources','inLanguage':'en','about':person_ref},
        item, person
    ]}


def head(title, desc, canonical, person, kind, markdown_path=None, noindex=False):
    alternate = '<link rel="alternate" type="text/markdown" title="Markdown source" href="' + escape(markdown_path) + '">' if markdown_path else ''
    graph = encoded(site_graph(canonical, title, desc, person, kind))
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ''
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">'
            f'<link rel="canonical" href="{escape(canonical)}">{robots}'
            f'<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}">'
            f'<meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{escape(canonical)}">'
            f'<meta name="twitter:card" content="summary">{alternate}'
            f'<script type="application/ld+json">{graph}</script><style>{STYLE}</style></head><body>')


def navigation(current):
    links = [('home','Resources','/'),
             ('publications','Bibliographic records','/academic/publications.html'),
             ('datasets-and-resources','Research resources','/academic/datasets-and-resources.html'),
             ('pt-guinea-bissau','Guiné-Bissau (PT)','/pt/educacao-guine-bissau.html'),
             ('en-guinea-bissau','Guinea-Bissau (EN)','/en/guinea-bissau-education.html'),
             ('primary','Main website',PRIMARY)]
    return '<nav class="nav" aria-label="Primary navigation">' + ''.join(
        '<a ' + ('aria-current="page" ' if slug == current else '') +
        'href="'+escape(url)+'">'+escape(label)+'</a>' for slug,label,url in links) + '</nav>'


def header(current):
    return ('<a class="skip" href="#content">Skip to main content</a><header class="top">'
            '<div class="container"><div class="topline">'
            '<a class="brand" href="/">Rui da Silva</a>'
            '<span class="descriptor">Bibliography · research resources · data</span></div>'
            + navigation(current) + '</div></header>')


def footer():
    return ('<footer class="footer"><div class="container"><p>Complementary research materials; biography and current positions on the '
            '<a href="'+PRIMARY+'">primary personal website</a> · '
            '<a href="/llms.txt">LLM index</a> · '
            '<a href="/llms-full.txt">Full text</a> · '
            '<a href="/metadata/person.jsonld">Person data</a> · '
            '<a href="/metadata/publications.json">Bibliographic JSON</a> · '
            '<a href="/metadata/publications.bib">BibTeX</a> · '
            '<a href="/metadata/projects.json">Projects JSON</a> · '
            '<a href="/metadata/resources.json">Resources JSON</a> · '
            '<a lang="pt" href="/pt/educacao-guine-bissau.html">Educação na Guiné-Bissau</a></p>'
            '<p>Bibliographic metadata and research materials are provided for discovery; consult the cited original sources for formal references and reuse conditions.</p>'
            '</div></footer></body></html>')


def article_page(slug, label, desc, section, person):
    url = SITE+'academic/'+slug+'.html'
    section = section.replace('<section id="'+slug+'"><h2>'+escape(label)+'</h2>',
                              '<section id="'+slug+'"><h1>'+escape(label)+'</h1>',1)
    # The published bibliography section and a few others have different headings.
    section = re.sub(r'(<section id="'+re.escape(slug)+r'">)<h2>[^<]*</h2>',
                     r'\1<h1>'+escape(label)+'</h1>', section, count=1)
    section = section.replace('<h3>', '<h2>').replace('</h3>', '</h2>')
    # References written for the root landing page must resolve from /academic/.
    section = section.replace('href="academic/'+slug+'.md"', 'href="'+slug+'.md"')
    guinealink = ('<p><a lang="pt" href="/pt/educacao-guine-bissau.html">'
                 'Educação na Guiné-Bissau: base de dados e artigos em português</a></p>') if slug in ('publications','research-projects','research-expertise','datasets-and-resources') else ''
    return (head('Rui da Silva | '+label,desc,url,person,
                 'WebPage' if slug in SIGNPOST_PAGES else 'CollectionPage',
                 'https://rdasilvax.github.io/academic/'+slug+'.md',
                 noindex=slug in SIGNPOST_PAGES)
            +header(slug)+'<main id="content" class="container">'
            +'<p class="breadcrumb"><a href="/">Home</a> / '+escape(label)+'</p>'
            +'<article class="content">'+section+guinealink+'</article></main>'+footer())


def home_page(person):
    desc=('Browse verified bibliographic records, reusable BibTeX and JSON exports, '
          'and Portuguese-language resources on education in Guinea-Bissau.')
    title='Rui da Silva | Bibliographic and research resources'
    cards = [
        ('Publication bibliography', '/academic/publications.html',
         '50 source-linked publications with DOI where available, including books, chapters and reports.'),
        ('Bibliography export — BibTeX', '/metadata/publications.bib',
         'Reusable bibliographic references for research writing and reference managers.'),
        ('Bibliography export — JSON', '/metadata/publications.json',
         'Structured references, identifiers and recorded source-verification notes.'),
        ('Research resources', '/academic/datasets-and-resources.html',
         'Direct links to the Guinea-Bissau bibliography, literature-search protocol and analytical reports.'),
    ]
    tiles = ''.join('<section class="tile"><h2><a href="'+escape(href)+'">'+escape(label)+'</a></h2>'
                    '<p>'+escape(body)+'</p></section>' for label,href,body in cards)
    return (head(title,desc,SITE,person,'WebPage') + header('home') +
      '<main id="content" class="container"><p class="eyebrow">Companion to rdasilvax.home.blog</p>'
      '<h1>Bibliographic records and research resources</h1>'
      '<p class="lead">A structured companion to '
      '<a href="https://rdasilvax.home.blog/">Rui da Silva’s main academic website</a>. '
      'Find citation metadata, source-linked publications and research materials here. '
      'For a current biography, appointments, research overview, consultancy or contact information, '
      'use the <a href="https://rdasilvax.home.blog/">main website</a>.</p>'
      '<div class="grid">'+tiles+'</div>'
      '<section class="content" lang="pt" aria-labelledby="guinea-bissau-topic">'
      '<h2 id="guinea-bissau-topic">Educação na Guiné-Bissau: base de dados e publicações</h2>'
      '<p>Recursos documentais em português sobre a educação na Guiné-Bissau, com ligações à base de dados bibliográfica '
      'da RELAAPPE (1975–2015) e a 18 publicações selecionadas com referências verificadas.</p>'
      '<p><a href="/pt/educacao-guine-bissau.html">Ver a coleção em português</a> · '
      '<a href="/pt/base-dados-educacao-guine-bissau.html">Base de dados</a> · '
      '<a href="/pt/publicacoes-educacao-guine-bissau.html">Publicações</a> · '
      '<a href="/en/guinea-bissau-education.html">English overview</a></p>'
      '</section>'
      '<section class="content" aria-labelledby="machine-resources"><h2 id="machine-resources">Structured records</h2>'
      '<p><a href="/metadata/projects.json">Project metadata (JSON)</a> · '
      '<a href="/metadata/resources.json">Resources catalogue (JSON)</a> · '
      '<a href="/llms.txt">LLM-friendly index</a></p>'
      '<p class="small">The GitHub site indexes external resources; it does not redistribute restricted data or publisher PDFs. '
      'The main WordPress site remains the authoritative personal profile.</p></section>'
      '</main>'+footer())


def build(root):
    index = (root/'index.html').read_text(encoding='utf-8')
    person = json.loads((root/'metadata/person.jsonld').read_text(encoding='utf-8'))
    missing=[]
    for slug,label,desc,_ in PAGES:
        match=re.search(r'<section\b(?=[^>]*\bid="'+re.escape(slug)+r'")[^>]*>.*?</section>',index,re.S)
        if not match:
            missing.append(slug)
            continue
        (root/'academic'/f'{slug}.html').write_text(article_page(slug,label,desc,match.group(0),person),encoding='utf-8')
    if missing:
        raise ValueError('Missing generated HTML sections: '+', '.join(missing))
    (root/'index.html').write_text(home_page(person),encoding='utf-8')
    from build_guinea_bissau import generate_html, all_page_paths
    generate_html(root)
    # Standard sitemap XML; only canonical public HTML pages, not source documents.
    ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
    namespace='{http://www.sitemaps.org/schemas/sitemap/0.9}'
    root_element=ET.Element(namespace+'urlset')
    entries=[('', '2026-12-07')] # root was redesigned in v1.13
    for slug,_,_,_ in PAGES:
        if slug not in RESOURCE_PAGES:
            continue
        txt=(root/'academic'/f'{slug}.md').read_text(encoding='utf-8')
        found=re.search(r'(?:Last reviewed|Bibliographic checks updated):\s*(\d{4}-\d{2}-\d{2})',txt)
        entries.append(('academic/'+slug+'.html',found.group(1) if found else '2026-12-06'))
    for path in all_page_paths():
        entries.append((path, '2026-12-07'))
    # Home changes on each reviewed source update; use most recent source review date.
    entries[0]=('',max('2026-12-07',*(val for _,val in entries[1:])))
    for path,last in entries:
        node=ET.SubElement(root_element,namespace+'url')
        ET.SubElement(node,namespace+'loc').text=SITE+path
        ET.SubElement(node,namespace+'lastmod').text=last
    ET.indent(root_element,space='  ')
    xml=ET.tostring(root_element,encoding='unicode',xml_declaration=False)
    (root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+xml+'\n',encoding='utf-8')
    print('Generated resource hub, two indexable academic pages, five noindex signposts and six bilingual topic pages; nine sitemap URLs.')

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    build(parser.parse_args().root.resolve())
