#!/usr/bin/env python3
"""Build bibliography views from metadata/publications.json (Python stdlib only).

Run: python3 scripts/build_bibliography.py --root /path/to/repository
The other six academic Markdown documents and the HTML scaffold remain inputs.
Only the publications section of index.html is replaced.
"""
import argparse
import calendar
import html
import json
from pathlib import Path
import re
from urllib.parse import quote, urlsplit

CATEGORIES = (
    ('article', 'Journal articles'), ('book', 'Books and edited volumes'),
    ('incollection', 'Chapters'), ('report', 'Reports and policy outputs'),
    ('review', 'Book reviews'),
)
ACADEMIC_ORDER = ('profile', 'research-expertise', 'publications',
                  'research-projects', 'consultancy', 'academic-leadership',
                  'datasets-and-resources')
SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']publications["\'])[^>]*>.*?</section>', re.S)


def text(value):
    return '' if value is None else str(value).strip()


def people(record, editor=False):
    key = 'editor_people' if editor else 'authors'
    structured = record.get(key) or []
    if structured:
        return [f"{text(p.get('family'))}, {text(p.get('given'))}".strip(', ')
                for p in structured]
    return [text(p) for p in record.get('contributors', []) if text(p)]


def edited(record):
    return record.get('role') == 'editor' or (
        record.get('type') == 'book' and bool(record.get('editor_people')))


def display_people(record):
    # Approved abbreviated citations can preserve an author's preferred naming.
    names = record.get('contributors') or people(record, edited(record))
    return '; '.join(text(n) for n in names) + (' (Eds.)' if edited(record) else '')


def online_only(record):
    status = text(record.get('publication_status')).lower().replace('_', ' ').replace('-', ' ')
    return status in {'advance online publication', 'online only', 'online first',
                      'ahead of print', 'advance online'}


def doi_url(record):
    doi = text(record.get('doi'))
    return 'https://doi.org/' + quote(doi, safe='/():;.-_') if doi else ''


def http_url(value):
    value = text(value)
    parsed = urlsplit(value)
    return value if parsed.scheme in {'https', 'http'} and parsed.netloc else ''


def citation(record):
    author_text = display_people(record)
    lead = f"{author_text} ({record['year']}). {record['title']}."
    kind = record['type']
    if kind in {'article', 'review', 'report'} and record.get('journal'):
        container = text(record['journal'])
        volume, issue = text(record.get('volume')), text(record.get('issue'))
        if volume:
            container += ' ' + volume + (f'({issue})' if issue else '')
        elif issue:
            container += ' ' + issue
        if record.get('article_number'):
            container += ', Article ' + text(record['article_number'])
        if record.get('pages'):
            container += ', ' + text(record['pages']).replace('--', '–').replace('-', '–')
    elif kind == 'incollection' and record.get('booktitle'):
        editors = '; '.join((text(p.get('given')) + ' ' + text(p.get('family'))).strip()
                            for p in record.get('book_editors', []))
        editor_label = 'Ed.' if len(record.get('book_editors', [])) == 1 else 'Eds.'
        container = 'In ' + (editors + f' ({editor_label}), ' if editors else '') + text(record['booktitle'])
        if record.get('pages'):
            container += ' (pp. ' + text(record['pages']).replace('--', '–').replace('-', '–') + ')'
        if record.get('publisher'):
            container += '. ' + text(record['publisher'])
    elif kind == 'book' and record.get('publisher'):
        container = text(record['publisher'])
    else:
        container = text(record.get('container'))
    if container:
        lead += ' ' + container.rstrip('.') + '.'
    if online_only(record):
        lead += ' Advance online publication.'
    if record.get('isbn'):
        label = 'Containing book ISBN: ' if kind == 'incollection' else 'ISBN: '
        lead += ' ' + label + text(record['isbn']) + '.'
    if kind == 'book' and re.fullmatch(r'\d{4}-\d{2}', text(record.get('publication_date'))):
        year, month = map(int, record['publication_date'].split('-'))
        if 1 <= month <= 12:
            lead += f' Edition: {calendar.month_name[month]} {year}.'
    return lead


def md_escape(value):
    return re.sub(r'([\\\[\]*_<>])', r'\\\1', text(value))


def entries(record):
    body = citation(record)
    md, web = md_escape(body), html.escape(body)
    url = doi_url(record)
    label = 'https://doi.org/' + text(record.get('doi'))
    if not url:
        url = http_url(record.get('url')) or http_url(record.get('source'))
        label = 'Source'
    if url:
        md += f' [{md_escape(label)}](<{url}>)'
        web += f' <a href="{html.escape(url, quote=True)}">{html.escape(label)}</a>'
    note = text(record.get('citation_note'))
    if note:
        md += ' ' + md_escape(note)
        web += ' <span class="small">' + html.escape(note) + '</span>'
    return '- ' + md, '<li>' + web + '</li>'


def tex_escape(value):
    replacements = {'\\': r'\textbackslash{}', '{': r'\{', '}': r'\}',
                    '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#',
                    '_': r'\_', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(replacements.get(c, c) for c in text(value))


def bibtex_entry(record):
    kind = record['type']
    entry_type = {'article': 'article', 'book': 'book', 'incollection': 'incollection',
                  'report': 'misc', 'review': 'article' if record.get('journal') else 'misc'}[kind]
    fields = {'editor' if edited(record) else 'author': ' and '.join(people(record, edited(record))),
              'title': record['title'], 'year': record['year']}
    if entry_type == 'article':
        fields['journal'] = record.get('journal') or record.get('container')
        for source, destination in [('volume', 'volume'), ('issue', 'number')]:
            if record.get(source):
                fields[destination] = record[source]
        if record.get('article_number'):
            fields['eid'] = record['article_number']
        if record.get('pages'):
            fields['pages'] = re.sub(r'[-–—]+', '--', text(record['pages']))
    elif entry_type == 'book':
        fields['publisher'] = record.get('publisher') or record.get('container')
    elif entry_type == 'incollection':
        fields['booktitle'] = record.get('booktitle') or record.get('container')
        if record.get('book_editors'):
            fields['editor'] = ' and '.join(
                f"{text(p.get('family'))}, {text(p.get('given'))}".strip(', ')
                for p in record['book_editors'])
        if record.get('publisher'):
            fields['publisher'] = record['publisher']
        if record.get('pages'):
            fields['pages'] = re.sub(r'[-–—]+', '--', text(record['pages']))
    else:
        fields['howpublished'] = record.get('container') or record.get('publisher')
        if record.get('pages'):
            fields['pages'] = re.sub(r'[-–—]+', '--', text(record['pages']))
    if record.get('publication_type') == 'bookreview':
        fields['entrysubtype'] = 'bookreview'
    for key in ('isbn', 'series'):
        if record.get(key):
            fields[key] = record[key]
    date = text(record.get('publication_date'))
    if kind == 'book' and re.fullmatch(r'\d{4}-\d{2}', date) and int(date[:4]) == int(record['year']):
        if 1 <= int(date[5:]) <= 12:
            fields['month'] = calendar.month_abbr[int(date[5:])]
    if record.get('doi'):
        fields['doi'], fields['url'] = record['doi'], doi_url(record)
    elif http_url(record.get('url')) or http_url(record.get('source')):
        fields['url'] = http_url(record.get('url')) or http_url(record.get('source'))
    notes = (['Advance online publication'] if online_only(record) else [])
    if record.get('article_number'):
        # Some importers discard BibLaTeX's eid; keep a readable fallback.
        notes.append('Article ' + text(record['article_number']))
    if record.get('citation_note'):
        notes.append(text(record['citation_note']))
    if notes:
        fields['note'] = '; '.join(notes)
    parts = []
    for key, value in fields.items():
        if not text(value):
            continue
        # DOI and URL fields retain literal underscores for citation managers.
        escaped = text(value).replace('{', '%7B').replace('}', '%7D') if key in {'doi', 'url'} else tex_escape(value)
        braced = '{{' + escaped + '}}' if key in {'title', 'booktitle', 'series'} else '{' + escaped + '}'
        parts.append(f'  {key} = {braced}')
    return '@' + entry_type + '{' + record['id'] + ',\n' + ',\n'.join(parts) + '\n}'


def validate_records(records):
    if not isinstance(records, list) or not records:
        raise ValueError('publications.json must contain a non-empty list')
    ids = [r.get('id') for r in records]
    if len(ids) != len(set(ids)) or any(not re.fullmatch(r'[A-Za-z0-9_.:-]+', text(i)) for i in ids):
        raise ValueError('Every record must have a distinct, BibTeX-safe ID')
    for r in records:
        if r.get('type') not in dict(CATEGORIES) or not r.get('title') or not r.get('year'):
            raise ValueError(f"Missing or unsupported bibliography fields: {r.get('id')}")
        int(r['year'])


def build(root):
    records = json.loads((root / 'metadata/publications.json').read_text(encoding='utf-8'))
    validate_records(records)
    scaffold = (root / 'index.html').read_text(encoding='utf-8')
    if len(SECTION.findall(scaffold)) != 1:
        raise ValueError('index.html must contain exactly one publications section')
    inputs = {name: (root / f'academic/{name}.md').read_text(encoding='utf-8')
              for name in ACADEMIC_ORDER if name != 'publications'}
    checked = sum(r.get('verification_status') in {'verified_doi', 'imprint_verified', 'source_verified'} for r in records)
    doi_checked = sum(r.get('verification_status') == 'verified_doi' and bool(r.get('doi')) for r in records)
    overview = (f'Bibliographic inventory; coverage does not claim a complete CV. Core bibliographic identity '
                f'has been checked for {checked} of {len(records)} records; {doi_checked} entries have a verified preferred DOI. '
                'Field-level evidence and unresolved details are recorded in the metadata. '
                'Citation years follow assigned issues where available; first online dates are recorded separately in the metadata.')
    checked_date = max((text(r.get('last_verified')) for r in records), default='')
    md = ['# Publications by Rui da Silva', '']
    if checked_date:
        md.extend(['Bibliographic checks updated: ' + checked_date + '.', ''])
    md.extend([overview, ''])
    web = ['<section id="publications"><h2>Publications</h2>',
           '<p class="small"><a href="academic/publications.md">Markdown source</a></p>',
           '<p>' + html.escape(overview) + '</p>']
    ordered = []
    for kind, label in CATEGORIES:
        group = sorted((r for r in records if r['type'] == kind), key=lambda r: -int(r['year']))
        if not group:
            continue
        ordered.extend(group)
        md.extend(['## ' + label, ''])
        web.append('<h3>' + html.escape(label) + '</h3><ul>')
        for r in group:
            markdown_entry, html_entry = entries(r)
            md.append(markdown_entry)
            web.append(html_entry)
        md.append('')
        web.append('</ul>')
    web.append('</section>')
    inputs['publications'] = '\n'.join(md).rstrip() + '\n'
    outputs = {
        'academic/publications.md': inputs['publications'],
        'metadata/publications.bib': '\n\n'.join(bibtex_entry(r) for r in ordered) + '\n',
        'llms-full.txt': ('\n\n---\n\n'.join(inputs[name].strip() for name in ACADEMIC_ORDER) +
                          '\n\n---\n\n# Recursos sobre educação na Guiné-Bissau / Guinea-Bissau education resources\n\n' +
                          '\n\n---\n\n'.join((root / path).read_text(encoding='utf-8').strip() for path in (
                             'pt/educacao-guine-bissau.md', 'pt/base-dados-educacao-guine-bissau.md',
                             'pt/publicacoes-educacao-guine-bissau.md', 'en/guinea-bissau-education.md',
                             'en/guinea-bissau-education-database.md', 'en/guinea-bissau-education-publications.md')) + '\n'),
        'index.html': SECTION.sub(lambda _: ''.join(web), scaffold, count=1),
    }
    for name, content in outputs.items():
        path = root / name
        temporary = path.with_name(path.name + '.tmp')
        temporary.write_text(content, encoding='utf-8')
        temporary.replace(path)
    print(f'Generated four bibliography views from {len(records)} records ({checked} checked).')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    build(parser.parse_args().root.resolve())
