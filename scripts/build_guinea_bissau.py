#!/usr/bin/env python3
"""Generate Portuguese / English Guinea-Bissau topic, database and publication pages.

The source of truth for bibliography is metadata/publications.json. Editorial
selection and grouped topics live in metadata/guinea-bissau.json. This script
requires no external dependencies and never downloads or republishes source files.
"""
from pathlib import Path
import html
import json
import re
from urllib.parse import urlsplit

BASE = 'https://rdasilvax.github.io/'
SLUGS = {
    'topic': {'pt': 'pt/educacao-guine-bissau', 'en': 'en/guinea-bissau-education'},
    'database': {'pt': 'pt/base-dados-educacao-guine-bissau', 'en': 'en/guinea-bissau-education-database'},
    'publications': {'pt': 'pt/publicacoes-educacao-guine-bissau', 'en': 'en/guinea-bissau-education-publications'},
}
TITLE = {
    'topic': {'pt': 'Educação na Guiné-Bissau: investigação, base de dados e artigos',
              'en': 'Education in Guinea-Bissau: research, database and publications'},
    'database': {'pt': 'Base de dados de investigação em educação na Guiné-Bissau (1975–2015)',
                 'en': 'Education research database for Guinea-Bissau (1975–2015)'},
    'publications': {'pt': 'Artigos e publicações sobre educação na Guiné-Bissau',
                     'en': 'Articles and publications about education in Guinea-Bissau'},
}
DESCRIPTION = {
    'topic': {'pt': 'Investigação de Rui da Silva sobre educação na Guiné-Bissau: base de dados, estudos do sistema educativo, cooperação, currículo e acesso à escola.',
              'en': 'Rui da Silva’s research on education in Guinea-Bissau: searchable bibliography, school access, curriculum and development cooperation.'},
    'database': {'pt': 'Consulta da base de dados de investigação em educação na Guiné-Bissau (1975–2015): 139 registos na RELAAPPE e ligações a estudos de Rui da Silva.',
                 'en': 'Search the Guinea-Bissau education research database covering 1975–2015: 139 records in the RELAAPPE catalogue and related publications.'},
    'publications': {'pt': 'Seleção bibliográfica de artigos, capítulos e livros de Rui da Silva sobre educação, currículo, professores e cooperação na Guiné-Bissau, com DOI.',
                     'en': 'Selected peer-reviewed articles, chapters and books by Rui da Silva on education, curriculum, teachers and development aid in Guinea-Bissau.'},
}


def url(kind, lang, ext='.html'):
    return BASE + SLUGS[kind][lang] + ext


def link(label, target):
    if not target.startswith('https://'):
        raise ValueError('External site links must be absolute HTTPS URLs')
    return f'[{label}]({target})'


def load(root):
    data = json.loads((root/'metadata/guinea-bissau.json').read_text(encoding='utf-8'))
    pubs = json.loads((root/'metadata/publications.json').read_text(encoding='utf-8'))
    person = json.loads((root/'metadata/person.jsonld').read_text(encoding='utf-8'))
    if data['schema_version'] != '1.0' or len(data['groups']) != 4:
        raise ValueError('Unexpected Guinea-Bissau content data schema')
    byid = {r['id']: r for r in pubs}
    ids = [i for g in data['groups'] for i in g['publication_ids']]
    if len(ids) != len(set(ids)) or any(i not in byid for i in ids):
        raise ValueError('Duplicate or unknown publication ID in Guinea-Bissau selection')
    for k in ('relaappe_pt_url','relaappe_en_url','wordpress_url','article_en_url','book_pt_url'):
        if urlsplit(data['database'][k]).scheme != 'https':
            raise ValueError('Insecure source URL: '+k)
    if data['database']['online_records_displayed'] != 139 or data['database']['peer_reviewed_article_studies_reported'] != 148:
        raise ValueError('Database counts changed; verify with original hosts before updating')
    return data, byid, person


def md_citation(r, lang):
    author = '; '.join(r.get('contributors') or [])
    year = str(r['year'])
    title = r['title']
    doi = r.get('doi')
    loc = 'https://doi.org/'+doi if doi else (r.get('url') or r.get('source'))
    if not loc or not loc.startswith('https://'):
        raise ValueError('Unresolved bibliographic link '+r['id'])
    label = ('DOI' if doi else ('Página da publicação' if lang=='pt' else 'Publication source'))
    # Preserve recorded citation year; DOI metadata and dates may legitimately differ.
    return f'- {author} ({year}). {title}. {link(label,loc)}.'


def mk_doc(kind, lang, data, pubs):
    is_pt = lang == 'pt'
    d = data['database']
    t = TITLE[kind][lang]
    date = data['last_reviewed']
    topic = url('topic',lang)
    database = url('database',lang)
    publ = url('publications',lang)
    lines = ['# '+t, '', ('Última revisão: ' if is_pt else 'Last reviewed: ')+date+'.', '']
    if kind == 'topic':
        if is_pt:
            lines += [
                'Esta página reúne investigação de Rui da Silva sobre a educação na Guiné-Bissau. Destina-se a estudantes, docentes, investigadores e profissionais interessados no sistema educativo guineense, no ensino básico, na política educativa, no currículo, na língua portuguesa e na cooperação internacional para o desenvolvimento. Apresenta uma base de dados bibliográfica e ligações a artigos científicos, capítulos e livros. Não é um relatório estatístico atualizado sobre o país.', '',
                '## Encontrar rapidamente os recursos', '',
                '- '+link('Base de dados de investigação em educação na Guiné-Bissau (1975–2015)',database)+': catálogo pesquisável e ligação à RELAAPPE em português.',
                '- '+link('Artigos científicos e publicações sobre a Guiné-Bissau',publ)+': bibliografia temática com títulos, autores, anos e DOI ou fonte.',
                '- '+link('Pesquisar diretamente na base de dados da RELAAPPE',d['relaappe_pt_url'])+': página em português com pesquisa e filtro por ano.', '',
                '## Mapeamento da investigação em educação', '',
                'Com Joana Oliveira, Rui da Silva desenvolveu investigação de mapeamento da literatura sobre a educação na Guiné-Bissau. O catálogo da RELAAPPE apresenta atualmente 139 registos relativos ao período de 1975 a 2015. O artigo científico de 2017 refere 148 estudos analisados; esta página conserva ambos os valores com as respetivas fontes, sem pressupor que sejam conjuntos idênticos.', '',
                '- '+link('40 anos de investigação no setor da educação na Guiné-Bissau: um olhar sobre as publicações de 1975 a 2015 (livro, 2023)',d['book_pt_url']),
                '- '+link('40 years of educational research in Guinea-Bissau: Mapping the terrain (artigo, 2017)',d['article_en_url']), '',
                '## Principais linhas de investigação', '',
                'O conjunto de publicações aborda o acesso à escola e as crianças fora do sistema educativo; a formação de professores; o impacto da cooperação internacional; as relações entre atores externos e escolas; a política curricular e linguística; e a memória educativa relacionada com Amílcar Cabral. Para referências verificadas e publicações em português e inglês, consultar a '+link('bibliografia temática',publ)+'.', '',
                '## Termos e âmbito', '',
                'Este índice cobre literatura sobre educação na Guiné-Bissau (também frequentemente pesquisada como educação na Guine Bissau), políticas de ensino, investigação educacional guineense e estudos comparativos no espaço lusófono. O intervalo 1975–2015 refere-se à cobertura histórica da base de dados, não à data de publicação de todos os trabalhos do autor.', '',
                '## Identificação do investigador', '',
                'Rui da Silva é investigador em educação comparada e internacional, membro colaborador do Centro de Estudos Africanos da Universidade do Porto (CEAUP) e do Centro de Investigação e Intervenção Educativas (CIIE). '+link('Perfil académico completo',BASE+'academic/profile.html')+'.'
            ]
        else:
            lines += [
                'This page brings together Rui da Silva’s research on education in Guinea-Bissau. It is intended for researchers, students, teachers and practitioners seeking scholarship on the country’s education system, school access, curriculum, language policy and international development cooperation. It links to a searchable bibliography and scholarly publications. It is not a current national education statistics report.', '',
                '## Find the resources', '',
                '- '+link('Guinea-Bissau education research database, 1975–2015',database)+': catalogue details and public search links.',
                '- '+link('Articles, chapters and books about education in Guinea-Bissau',publ)+': selected verified bibliography with DOI and publication links.',
                '- '+link('Search the RELAAPPE database',d['relaappe_en_url'])+': public catalogue searchable by text and year.', '',
                '## Research mapping and literature', '',
                'With Joana Oliveira, Rui da Silva mapped published education research on Guinea-Bissau. The RELAAPPE online catalogue currently displays 139 records from 1975 to 2015. The 2017 scholarly article reports reviewing 148 studies. These figures are attributed to their respective sources and are not presented as interchangeable counts.', '',
                '- '+link('40 years of educational research in Guinea-Bissau: Mapping the terrain (2017)',d['article_en_url']),
                '- '+link('40 anos de investigação no setor da educação na Guiné-Bissau (2023 book, in Portuguese)',d['book_pt_url']), '',
                '## Research themes', '',
                'The selected publications address access to schooling and out-of-school children, teacher professional learning, development cooperation, international and private actors, curriculum and language policy, and educational memory linked to Amílcar Cabral. The '+link('thematic publication bibliography',publ)+' lists full titles, dates and verified identifiers.', '',
                '## Scope', '',
                'The 1975–2015 dates describe the historical bibliography, not the publication dates of all works by Rui da Silva. The linked scholarly publications include more recent research.', '',
                '## Author identity', '',
                'Rui da Silva is a researcher in comparative and international education and a collaborating researcher at the University of Porto’s CEAUP and CIIE. '+link('Full academic profile',BASE+'academic/profile.html')+'.'
            ]
    elif kind == 'database':
        if is_pt:
            lines += [
                'Base bibliográfica sobre a investigação publicada no setor da educação da Guiné-Bissau, com cobertura de 1975 a 2015. A base de dados encontra-se na RELAAPPE, onde é possível consultar registos, pesquisar por termos e utilizar o filtro de ano. É especialmente útil para trabalhos sobre o sistema educativo guineense, políticas educativas, currículo, língua de ensino, professores e cooperação internacional.', '',
                '## Aceder à base de dados', '',
                '- '+link('Abrir a base de dados na RELAAPPE (versão portuguesa)',d['relaappe_pt_url'])+'.',
                '- '+link('Consultar a página pessoal de Rui da Silva com informações sobre o ficheiro para descarga',d['wordpress_url'])+'.', '',
                '## Quantos estudos estão disponíveis?', '',
                'Na consulta de 6 de dezembro de 2026, a página da RELAAPPE apresentava 139 registos consultáveis. O artigo publicado em 2017 refere uma revisão de 148 estudos. Os dois números provêm de apresentações distintas da investigação; a diferença não foi resolvida nesta página e deve ser confirmada nas fontes originais antes de fazer análises quantitativas.', '',
                '## Investigações relacionadas', '',
                '- '+link('Silva e Oliveira (2017), 40 years of educational research in Guinea-Bissau: Mapping the terrain',d['article_en_url'])+'.',
                '- '+link('Silva e Oliveira (2023), 40 anos de investigação no setor da educação na Guiné-Bissau',d['book_pt_url'])+'.', '',
                '## Como utilizar e citar', '',
                'A base de dados bibliográfica compilada por Rui da Silva e Joana Oliveira é disponibilizada sob a licença '+link('Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)',d['license'])+'. A reutilização requer a atribuição dos autores, uma referência à licença e a indicação de alterações efetuadas. Esta licença abrange a compilação bibliográfica dos autores, não os textos completos de terceiros nem os materiais externos ligados pelos registos. Para citar o mapeamento, utiliza o artigo ou o livro acima; para citar uma obra individual, consulta a fonte original. Este repositório não reproduz nem redistribui o ficheiro integral.', '',
                '## Outras publicações', '',
                link('Ver artigos e livros sobre educação na Guiné-Bissau',publ)+'.'
            ]
        else:
            lines += [
                'Public bibliographic research database covering publications on education in Guinea-Bissau from 1975 to 2015. The RELAAPPE site provides searchable records and a year filter. The catalogue is especially relevant to research on the education system, curriculum, language of instruction, teachers, education policy and international cooperation.', '',
                '## Access the catalogue', '',
                '- '+link('Search the RELAAPPE catalogue (English)',d['relaappe_en_url'])+'.',
                '- '+link('Visit the author’s database page for download information',d['wordpress_url'])+'.', '',
                '## How many studies does it include?', '',
                'As checked on 6 December 2026, RELAAPPE displays 139 searchable entries. The original 2017 journal article reports a review of 148 studies. The counts are source-specific, and this repository does not assert that they are identical or reconcile the difference.', '',
                '## Related research outputs', '',
                '- '+link('Silva and Oliveira (2017), 40 years of educational research in Guinea-Bissau: Mapping the terrain',d['article_en_url'])+'.',
                '- '+link('Silva and Oliveira (2023), 40 anos de investigação no setor da educação na Guiné-Bissau',d['book_pt_url'])+'.', '',
                '## Access, citation and reuse', '',
                'The bibliographic database compiled by Rui da Silva and Joana Oliveira is licensed under '+link('Creative Commons Attribution 4.0 International (CC BY 4.0)',d['license'])+'. Reusers must credit the creators, link to the licence and indicate any changes. This licence applies to the authors’ bibliographic compilation, not third-party full texts or materials linked in its entries; consult the original source for those rights. Cite the 2017 article or 2023 book for the mapping study and cite individual works separately. This GitHub repository does not mirror the underlying file.', '',
                '## Related scholarly publications', '',
                link('Explore the selected Guinea-Bissau education publications',publ)+'.'
            ]
    elif kind == 'publications':
        if is_pt:
            lines += [
                'Seleção de artigos científicos, capítulos e livros de Rui da Silva relacionados com educação na Guiné-Bissau. Os títulos originais são preservados para facilitar a identificação em repositórios, bases bibliográficas e motores de busca. As datas seguem os registos bibliográficos verificados; algumas publicações têm datas de publicação online diferentes das datas da edição.', '',
                '## Base de dados e contexto', '',
                'Para localizar outros estudos de investigadores diversos sobre educação na Guiné-Bissau entre 1975 e 2015, consulta a '+link('base de dados histórica',database)+'. Esta seleção contém apenas publicações associadas a Rui da Silva; não deve ser confundida com a totalidade dos registos da RELAAPPE.', ''
            ]
        else:
            lines += [
                'Selected journal articles, book chapters and books by Rui da Silva on education in Guinea-Bissau. Original publication titles are preserved for accurate citation, indexing and retrieval. Years follow verified bibliographic entries; the first online release may differ from the year assigned to an issue.', '',
                '## Research database and scope', '',
                'For other research by multiple authors on Guinea-Bissau education between 1975 and 2015, see the '+link('historical education research database',database)+'. This selected list contains work involving Rui da Silva and is not the entire RELAAPPE bibliography.', ''
            ]
        for group in data['groups']:
            lines += ['## '+group['title_'+lang], '', group['intro_'+lang], '']
            lines += [md_citation(pubs[i],lang) for i in group['publication_ids']]
            lines.append('')
        if is_pt:
            lines += ['## Outros trabalhos e dados bibliográficos', '',
                      'A '+link('lista académica geral',BASE+'academic/publications.html')+' contém os restantes registos de Rui da Silva, incluindo publicações não relacionadas diretamente com a Guiné-Bissau. Para exportação bibliográfica consulta o '+link('ficheiro BibTeX',BASE+'metadata/publications.bib')+' ou os '+link('metadados JSON',BASE+'metadata/publications.json')+'.']
        else:
            lines += ['## Other outputs and citation formats', '',
                      'The '+link('full publication list',BASE+'academic/publications.html')+' contains the remaining publications. Bibliographic exports are available in '+link('BibTeX',BASE+'metadata/publications.bib')+' and '+link('JSON',BASE+'metadata/publications.json')+'.']
    lines.append('')
    return '\n'.join(lines)


def generate_markdown(root):
    data, byid, _ = load(root)
    for kind in SLUGS:
        for lang in ('pt','en'):
            out = root/(SLUGS[kind][lang]+'.md')
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_text(mk_doc(kind,lang,data,byid),encoding='utf-8')
    print('Generated six bilingual topic/source Markdown documents.')


def as_json(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')


def schema_data(kind,lang,data,byid,person):
    page_url=url(kind,lang)
    page={'@type':'CollectionPage' if kind!='database' else 'WebPage',
          '@id':page_url+'#webpage','url':page_url,'name':TITLE[kind][lang],
          'description':DESCRIPTION[kind][lang], 'inLanguage':lang,
          'isPartOf':{'@id':BASE+'#website'},
          'about': {'@type':'Place','name':'Guiné-Bissau' if lang=='pt' else 'Guinea-Bissau'},
          'author':{'@id':person['@id']}}
    nodes=[{'@type':'WebSite','@id':BASE+'#website','url':BASE,
            'name':'Rui da Silva Academic Repository','inLanguage':['en','pt'],
            'about':{'@id':person['@id']}},page,person]
    if kind=='database':
        rel=data['database']['relaappe_pt_url']
        data_node={'@type':'Dataset','@id':rel+'#dataset',
                   'name':'Base de dados — mapeamento da investigação em educação na Guiné-Bissau de 1975 a 2015',
                   'description':'Catálogo bibliográfico público com 139 registos atualmente apresentados pela RELAAPPE; cobertura de publicações de 1975 a 2015.',
                   'url':rel,'inLanguage':'pt','temporalCoverage':'1975/2015',
                   'creator':[{'@id':person['@id']},{'@type':'Person','name':'Joana Oliveira'}],
                   'isAccessibleForFree':True, 'license':data['database']['license']}
        page['mainEntity']={'@id':data_node['@id']}
        nodes.append(data_node)
    if kind=='publications':
        entries=[]
        for g in data['groups']:
            for ident in g['publication_ids']:
                r=byid[ident]
                puburl='https://doi.org/'+r['doi'] if r.get('doi') else (r.get('url') or r.get('source'))
                item={'@type':{'article':'ScholarlyArticle','book':'Book','incollection':'Chapter','report':'Report','review':'Review'}.get(r['type'],'CreativeWork'),
                      'name':r['title'],'url':puburl,'datePublished':str(r['year'])}
                if r.get('doi'):item['identifier']='https://doi.org/'+r['doi']
                entries.append({'@type':'ListItem','position':len(entries)+1,'item':item})
        lst={'@type':'ItemList','@id':page_url+'#publications','name':TITLE[kind][lang],
             'numberOfItems':len(entries),'itemListElement':entries}
        page['mainEntity']={'@id':lst['@id']}
        nodes.append(lst)
    return {'@context':'https://schema.org','@graph':nodes}


def generate_html(root):
    # Imported only at runtime to avoid an import cycle with build_site.py.
    from build_site import STYLE, escape, footer
    from build_repository import render_section
    data, byid, person = load(root)
    for kind in SLUGS:
        for lang in ('pt','en'):
            t=TITLE[kind][lang]
            p_url=url(kind,lang)
            pt=url(kind,'pt'); en=url(kind,'en')
            tags=''.join('<link rel="alternate" hreflang="'+l+'" href="'+escape(u)+'">' for l,u in [('pt',pt),('en',en),('x-default',en)])
            markdown=(root/(SLUGS[kind][lang]+'.md')).read_text(encoding='utf-8')
            section=render_section(markdown,'guinea-bissau-'+kind,t,'/'+SLUGS[kind][lang]+'.md')
            section=re.sub(r'(<section id="guinea-bissau-'+re.escape(kind)+r'">)<h2>[^<]*</h2>',
                           lambda m:m.group(1)+'<h1>'+escape(t)+'</h1>',section,count=1)
            section=section.replace('<h3>','<h2>').replace('</h3>','</h2>')
            graph=schema_data(kind,lang,data,byid,person)
            shortdesc=DESCRIPTION[kind][lang]
            first='Acesso ao conteúdo em inglês' if lang=='pt' else 'View this page in Portuguese'
            alturl=en if lang=='pt' else pt
            nav=[('topic','Investigação' if lang=='pt' else 'Research'),
                 ('database','Base de dados' if lang=='pt' else 'Database'),
                 ('publications','Publicações' if lang=='pt' else 'Publications')]
            links=''.join('<a '+('aria-current="page" ' if k==kind else '')+'href="'+escape(url(k,lang))+'">'+escape(label)+'</a>' for k,label in nav)
            html_page=(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
                       '<meta name="viewport" content="width=device-width,initial-scale=1">'
                       f'<title>{escape(t)} | Rui da Silva</title>'
                       f'<meta name="description" content="{escape(shortdesc)}">'
                       f'<link rel="canonical" href="{escape(p_url)}">{tags}'
                       f'<link rel="alternate" type="text/markdown" href="{escape(url(kind,lang,".md"))}" title="Markdown source">'
                       f'<meta property="og:type" content="website"><meta property="og:title" content="{escape(t)}">'
                       f'<meta property="og:description" content="{escape(shortdesc)}"><meta property="og:url" content="{escape(p_url)}">'
                       f'<meta name="twitter:card" content="summary"><script type="application/ld+json">{as_json(graph)}</script>'
                       f'<style>{STYLE}</style></head><body>'
                       f'<a class="skip" href="#content">{"Saltar para o conteúdo" if lang=="pt" else "Skip to main content"}</a>'
                       f'<header class="top"><div class="container"><div class="topline"><a class="brand" href="/">Rui da Silva</a>'
                       f'<span class="descriptor">{"Investigação em educação" if lang=="pt" else "Education research"}</span></div>'
                       f'<nav class="nav" aria-label="{"Navegação principal" if lang=="pt" else "Primary navigation"}">'
                       f'<a href="/">{"Início" if lang=="pt" else "Home"}</a>{links}'
                       f'<a href="{escape(alturl)}" lang="{"en" if lang=="pt" else "pt"}">{escape(first)}</a>'
                       '</nav></div></header>'
                       '<main id="content" class="container">'
                       f'<p class="breadcrumb"><a href="/">Rui da Silva</a> / {escape(t)}</p>'
                       f'<article class="content">{section}</article></main>'
                       +footer())
            out=root/(SLUGS[kind][lang]+'.html')
            out.write_text(html_page,encoding='utf-8')
    print('Generated six localized HTML pages with reciprocal hreflang and structured data.')


def all_page_paths():
    return [SLUGS[k][lang]+'.html' for k in SLUGS for lang in ('pt','en')]


def metadata_audit():
    return {'pairs':{kind:{lang:url(kind,lang) for lang in ('pt','en')} for kind in SLUGS},'titles':TITLE}


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--markdown-only',action='store_true')
    ap.add_argument('--html-only',action='store_true')
    args=ap.parse_args()
    if not args.html_only: generate_markdown(args.root.resolve())
    if not args.markdown_only: generate_html(args.root.resolve())
