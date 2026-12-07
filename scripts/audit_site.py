#!/usr/bin/env python3
"""Local SEO, navigation and data-integrity checks for the static repository.

No network calls; external link availability must be checked separately.
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
from build_guinea_bissau import SLUGS as LOCALIZED_SLUGS, all_page_paths, url as localized_url

BASE='https://rdasilvax.github.io/'
SLUGS=['profile','research-expertise','publications','research-projects','consultancy','academic-leadership','datasets-and-resources']

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs=[]; self.title=[]; self.headings=[]; self.canonical=[]; self.descriptions=[]
        self.ids=[]; self.nav=0; self.main=0; self.lang=[]; self.images=[]; self.jsonld=[]
        self.hreflangs=[]; self.in_title=False; self.in_jsonld=False; self.buffer=[]
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if tag=='html': self.lang.append(a.get('lang'))
        if tag=='title': self.in_title=True
        if tag=='script' and a.get('type')=='application/ld+json':
            self.in_jsonld=True; self.buffer=[]
        if tag in ('h1','h2','h3','h4'): self.headings.append(tag)
        if tag=='a' and a.get('href'): self.hrefs.append(a['href'])
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href'))
        if tag=='link' and a.get('rel')=='alternate' and a.get('hreflang'): self.hreflangs.append((a['hreflang'],a.get('href')))
        if tag=='meta' and a.get('name')=='description': self.descriptions.append(a.get('content'))
        if tag=='img': self.images.append(a)
        if tag=='main': self.main+=1
        if tag=='nav': self.nav+=1
        if a.get('id'): self.ids.append(a['id'])
    def handle_data(self,data):
        if self.in_title: self.title.append(data)
        if self.in_jsonld: self.buffer.append(data)
    def handle_endtag(self,tag):
        if tag=='title': self.in_title=False
        if tag=='script' and self.in_jsonld:
            self.jsonld.append(''.join(self.buffer)); self.in_jsonld=False

def audit(root):
    errors=[]; warns=[]
    files=[root/'index.html']+[root/'academic'/f'{s}.html' for s in SLUGS]+[root/p for p in all_page_paths()]
    if not (root/'.nojekyll').exists(): errors.append('Missing .nojekyll')
    person=json.loads((root/'metadata/person.jsonld').read_text(encoding='utf-8'))
    pubs=json.loads((root/'metadata/publications.json').read_text(encoding='utf-8'))
    projects=json.loads((root/'metadata/projects.json').read_text(encoding='utf-8'))['projects']
    resources=json.loads((root/'metadata/resources.json').read_text(encoding='utf-8'))['resources']
    parsed={}
    def report_error(page,msg):errors.append(f'{page}: {msg}')
    for f in files:
        if not f.is_file(): report_error(f.relative_to(root),'Missing file');continue
        page=f.relative_to(root).as_posix(); expected=BASE if page=='index.html' else BASE+page
        src=f.read_text(encoding='utf-8'); p=Inspect();p.feed(src);parsed[page]=p
        signpost=page in {'academic/profile.html','academic/research-expertise.html','academic/research-projects.html','academic/consultancy.html','academic/academic-leadership.html'}
        has_noindex=bool(re.search(r'<meta\s+name="robots"\s+content="noindex,follow"', src))
        if has_noindex != signpost: report_error(page,'Incorrect noindex policy for resource-focused release')
        expected_lang='pt' if page.startswith('pt/') else 'en'
        if p.lang!=[expected_lang]: report_error(page,'Incorrect or missing HTML lang')
        if not p.title or len(''.join(p.title).strip())<8: report_error(page,'Missing/short title')
        if len(p.canonical)!=1 or p.canonical[0]!=expected: report_error(page,'Non-self canonical')
        if len(p.descriptions)!=1 or not 45<=len(p.descriptions[0])<=190: report_error(page,'Missing or unsuitable description')
        if p.headings.count('h1')!=1: report_error(page,'Expected exactly one H1')
        if p.main!=1 or p.nav<1: report_error(page,'Missing main or navigation landmark')
        if len(p.ids)!=len(set(p.ids)): report_error(page,'Duplicate HTML IDs')
        if not p.jsonld or len(p.jsonld)!=1: report_error(page,'Expected one JSON-LD graph');continue
        try: graph=json.loads(p.jsonld[0])
        except Exception as e: report_error(page,'Invalid JSON-LD: '+str(e));continue
        nodes=graph.get('@graph',[])
        if not any(n.get('@type')=='Person' and n.get('@id')==person['@id'] for n in nodes):
            report_error(page,'Missing consistent Person in graph')
        pagetype='WebPage' if page=='index.html' or page.endswith('education-database.html') or page.endswith('base-dados-educacao-guine-bissau.html') or any(page=='academic/'+x+'.html' for x in {'profile','research-expertise','research-projects','consultancy','academic-leadership'}) else 'CollectionPage'
        if not any(n.get('@type')==pagetype and n.get('url')==expected for n in nodes):
            report_error(page,'Missing matching page structured data')
        if page.startswith(('pt/','en/')):
            group=next((kind for kind,pair in LOCALIZED_SLUGS.items() if page[:-5] in pair.values()),None)
            if not group:
                report_error(page,'Unknown localized page')
            else:
                want={'pt':localized_url(group,'pt'),'en':localized_url(group,'en'),'x-default':localized_url(group,'en')}
                if len(p.hreflangs)!=3 or dict(p.hreflangs)!=want:
                    report_error(page,'Missing / asymmetric / incorrect reciprocal hreflang links')
                if len(graph.get('@graph',[]))<3: report_error(page,'Missing content entity in JSON-LD')
        for img in p.images:
            if 'alt' not in img: report_error(page,'Image lacks alt text')
        for href in p.hrefs:
            parts=urlsplit(href)
            if parts.scheme and parts.scheme not in ('http','https','mailto'):
                report_error(page,'Unexpected href scheme: '+href); continue
            if parts.scheme in ('http','https') and parts.netloc!='rdasilvax.github.io':
                continue  # external links require online verification
            if parts.scheme=='mailto':continue
            path=parts.path
            if not path and not parts.netloc:
                relative=f.relative_to(root)
            elif parts.netloc=='rdasilvax.github.io' and parts.scheme in ('https','http'):
                relative=path.lstrip('/')
            elif path.startswith('/'):
                relative=path.lstrip('/')
            else:
                relative=f.parent.relative_to(root)/unquote(path)
            relative=str(relative).strip('.')
            relative=relative.lstrip('/')
            if not relative or relative in ('.','/'):
                target=root/'index.html'
            else:
                target=root/relative
                if target.is_dir():target=target/'index.html'
            if not target.is_file():report_error(page,'Broken internal link: '+href)
            elif parts.fragment and target.suffix=='.html':
                ids=parsed.get(target.relative_to(root).as_posix())
                if ids is not None and parts.fragment not in ids.ids:
                    report_error(page,'Unresolved fragment: '+href)
    ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
    site=ET.parse(root/'sitemap.xml').getroot()
    locs=[x.findtext('s:loc',namespaces=ns) for x in site.findall('s:url',ns)]
    expected=[BASE]+[BASE+'academic/'+s+'.html' for s in ('publications','datasets-and-resources')]+[BASE+p for p in all_page_paths()]
    if locs != expected: errors.append('Sitemap differs from the canonical HTML URL inventory')
    for s in site.findall('s:url',ns):
        stamp=s.findtext('s:lastmod',namespaces=ns)
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',stamp or ''):errors.append('Invalid sitemap lastmod')
    if 'Sitemap: '+BASE+'sitemap.xml' not in (root/'robots.txt').read_text(): errors.append('robots.txt does not advertise the correct sitemap')
    llms=(root/'llms.txt').read_text(encoding='utf-8')
    for slug in ('publications','datasets-and-resources'):
        if BASE+'academic/'+slug+'.md' not in llms: errors.append('llms.txt omits '+slug)
    for lang in ('pt','en'):
        for kind in LOCALIZED_SLUGS:
            slug=LOCALIZED_SLUGS[kind][lang]
            md=root/(slug+'.md')
            if not md.is_file():errors.append('Missing localized Markdown '+str(md))
            elif not md.read_text(encoding='utf-8').lstrip().startswith('# '):errors.append('Invalid Markdown '+str(md))
    index=(root/'llms.txt').read_text(encoding='utf-8')
    full=(root/'llms-full.txt').read_text(encoding='utf-8')
    for kind in LOCALIZED_SLUGS:
        for lang in ('pt','en'):
            path=localized_url(kind,lang,ext='.md')
            if kind=='topic' or lang=='pt':
                if path not in index:errors.append('llms.txt omits localized link '+path)
            md=root/(LOCALIZED_SLUGS[kind][lang]+'.md')
            if md.is_file() and md.read_text(encoding='utf-8').splitlines()[0] not in full:
                errors.append('llms-full.txt omits '+str(md))
    curated=json.loads((root/'metadata/guinea-bissau.json').read_text(encoding='utf-8'))
    curated_ids=[pid for g in curated['groups'] for pid in g['publication_ids']]
    if len(set(curated_ids))!=18 or not set(curated_ids)<=set(p['id'] for p in pubs):
        errors.append('Guinea-Bissau curated bibliography is not 18 distinct source-linked references')
    if len(pubs)!=50 or len(projects)!=9 or len(resources)!=3:
        warns.append(f'Inventory changed: {len(pubs)} publications, {len(projects)} projects, {len(resources)} resources')
    if len(set(r['id'] for r in pubs))!=len(pubs): errors.append('Duplicate bibliography identifiers')
    if not any(x.get('doi') for x in pubs): errors.append('No DOI metadata')
    counts={'html_pages':len(files),'local_links_checked':sum(1 for p in parsed.values() for h in p.hrefs if h.startswith(('/','academic/')) or urlsplit(h).netloc=='rdasilvax.github.io'),
            'bibliography_records':len(pubs),'doi_records':sum(bool(r.get('doi')) for r in pubs),
            'project_records':len(projects),'resource_records':len(resources),
            'sitemap_urls':len(locs), 'localized_pairs':len(LOCALIZED_SLUGS),
            'guinea_bissau_selected_publications':len(curated_ids),'errors':errors,'warnings':warns}
    return counts

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);args=ap.parse_args()
    r=audit(args.root.resolve());print(json.dumps(r,indent=2,ensure_ascii=False))
    sys.exit(0 if not r['errors'] else 1)
