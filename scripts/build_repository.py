#!/usr/bin/env python3
"""Rebuild bibliographic resource site from structured metadata and a stable scaffold.

Run: python3 scripts/build_repository.py --root /path/to/repository
Python standard library only. Academic Markdown supports paragraphs, headings,
single-line unordered lists, and inline HTTP(S) links. Other Markdown constructs
are deliberately not interpreted by this small section renderer.
"""
import argparse
import html
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
from urllib.parse import urlsplit

PROFILE_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']profile["\'])[^>]*>.*?</section>', re.S)
EXPERTISE_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']research-expertise["\'])[^>]*>.*?</section>', re.S)
PROJECTS_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']research-projects["\'])[^>]*>.*?</section>', re.S)
RESOURCES_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']datasets-and-resources["\'])[^>]*>.*?</section>', re.S)
LEADERSHIP_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']academic-leadership["\'])[^>]*>.*?</section>', re.S)
CONSULTANCY_SECTION = re.compile(r'<section\b(?=[^>]*\bid=["\']consultancy["\'])[^>]*>.*?</section>', re.S)
JSONLD = re.compile(r'(<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)', re.S)
LINK = re.compile(r'\[([^\]\n]+)\]\((https?://[^\s)]+)\)')


def inline(value):
    parts, last = [], 0
    for match in LINK.finditer(value):
        parts.append(html.escape(value[last:match.start()]))
        label, url = match.groups()
        parsed = urlsplit(url)
        if parsed.scheme not in {'http', 'https'} or not parsed.netloc:
            raise ValueError('Markdown links must be absolute HTTP(S) URLs')
        parts.append('<a href="' + html.escape(url, quote=True) + '">' + html.escape(label) + '</a>')
        last = match.end()
    parts.append(html.escape(value[last:]))
    return ''.join(parts)


def render_section(markdown, section_id, heading, markdown_path):
    lines = markdown.splitlines()
    if not lines or not lines[0].startswith('# '):
        raise ValueError(f'{markdown_path} must begin with one top-level Markdown heading')
    blocks = ['<section id="' + html.escape(section_id, quote=True) + '"><h2>' + html.escape(heading) + '</h2>',
              '<p class="small"><a href="' + html.escape(markdown_path, quote=True) + '">Markdown source</a></p>']
    paragraph, items = [], []

    def flush():
        if paragraph:
            blocks.append('<p>' + inline(' '.join(paragraph)) + '</p>')
            paragraph.clear()
        if items:
            blocks.append('<ul>' + ''.join('<li>' + inline(item) + '</li>' for item in items) + '</ul>')
            items.clear()

    for line in lines[1:]:
        line = line.strip()
        if not line:
            flush()
        elif line.startswith('## '):
            flush(); blocks.append('<h3>' + inline(line[3:]) + '</h3>')
        elif line.startswith('- '):
            if paragraph:
                flush()
            items.append(line[2:])
        else:
            if items:
                flush()
            if line.startswith(('#', '|', '```', '>')):
                raise ValueError(f'Use paragraphs, ## headings, and single-line - lists in {markdown_path}')
            paragraph.append(line)
    flush()
    blocks.append('</section>')
    return ''.join(blocks)


def render_profile(markdown):
    return render_section(markdown, 'profile', 'Academic profile', 'academic/profile.md')


def render_projects(document, bibliography):
    """Validate and optionally render reviewed project records, retained in JSON."""
    if not isinstance(document, dict) or document.get('schema_version') != '1.0':
        raise ValueError('projects.json must use project schema_version 1.0')
    projects = document.get('projects')
    if not isinstance(projects, list) or not projects:
        raise ValueError('projects.json must contain a non-empty projects list')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', document.get('last_reviewed', '')):
        raise ValueError('projects.json must record last_reviewed as YYYY-MM-DD')
    by_id = {item['id']: item for item in bibliography}
    seen = set()

    def plain(value, field):
        if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
            raise ValueError(f'Project {field} must be a non-empty single-line string')
        return value.strip()

    def link(label, url):
        label = plain(label, 'link label')
        if '[' in label or ']' in label:
            raise ValueError('Project link labels cannot contain square brackets')
        url = plain(url, 'link URL')
        parsed = urlsplit(url)
        if parsed.scheme not in {'http', 'https'} or not parsed.netloc or re.search(r'[\s)]', url):
            raise ValueError('Project links must be absolute HTTP(S) URLs supported by the Markdown renderer')
        return '[' + label + '](' + url + ')'

    lines = ['# Research projects', '', 'Last reviewed: ' + document['last_reviewed'] + '.', '',
             plain(document['introduction'], 'introduction'), '']
    for project in projects:
        identifier = plain(project.get('id'), 'id')
        if not re.fullmatch(r'[A-Za-z0-9_-]+', identifier) or identifier in seen:
            raise ValueError('Every project must have a distinct identifier')
        seen.add(identifier)
        lines += ['## ' + plain(project.get('title'), 'title'), '',
                  plain(project.get('summary'), 'summary'), '']
        if project.get('original_title'):
            lines += ['Original title: ' + plain(project['original_title'], 'original_title') + '.', '']
        lines.append('- Role: ' + plain(project.get('role'), 'role') + '.')
        for organization in project.get('organizations', []):
            lines.append('- ' + plain(organization['label'], 'organization label') + ': ' +
                         plain(organization['name'], 'organization name') + '.')
        funding = project.get('funding')
        if funding and funding.get('text'):
            lines.append('- Funding: ' + plain(funding['text'], 'funding') + '.')
        for date in project.get('dates', []):
            if date.get('kind') not in {'project', 'funding', 'contribution', 'evidence_window', 'recorded_start'}:
                raise ValueError('Project dates must explicitly distinguish their kind')
            lines.append('- ' + plain(date['label'], 'date label') + ': ' + plain(date['text'], 'date text') + '.')
        lines.append('')
        for note in project.get('notes', []):
            lines += [plain(note, 'note'), '']
        outputs = project.get('outputs', [])
        if outputs:
            lines += ['Selected outputs and resources:', '']
        for output in outputs:
            relation = plain(output['relationship_label'], 'output relationship label')
            if output.get('bibliography_id'):
                record = by_id.get(output['bibliography_id'])
                if record is None:
                    raise ValueError('Unknown project output bibliography ID: ' + output['bibliography_id'])
                url = 'https://doi.org/' + record['doi'] if record.get('doi') else (record.get('url') or record.get('source'))
                entry = link(record['title'], url) + ' (' + str(record['year']) + ')'
            else:
                entry = link(output['title'], output['url'])
            lines.append('- ' + relation + ': ' + entry + '.')
        if outputs:
            lines.append('')
        sources = project.get('sources')
        if not isinstance(sources, list) or not sources:
            raise ValueError('Every project must provide source links')
        lines += ['Sources: ' + '; '.join(link(s['label'], s['url']) for s in sources) + '.', '']
    return '\n'.join(lines).rstrip() + '\n'


def render_resources(document):
    """Build a resource index from a single reviewed JSON source."""
    from datetime import date
    if document.get('schema_version') != '1.0' or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', document.get('last_reviewed', '')):
        raise ValueError('resources.json requires schema_version 1.0 and review date')
    if not isinstance(document.get('resources'), list) or not document['resources']:
        raise ValueError('resources.json requires a nonempty list')
    seen = set()
    def plain(value, field):
        if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
            raise ValueError(f'Resource {field} must be nonempty single-line text')
        return value.strip()
    def md_link(label, url):
        label = plain(label, 'link label')
        if '[' in label or ']' in label:
            raise ValueError('Link label contains reserved characters')
        url = plain(url, 'URL')
        parts=urlsplit(url)
        if parts.scheme not in {'https', 'http'} or not parts.netloc or re.search(r'[\s)]',url):
            raise ValueError('Resource links must be HTTP(S) URLs')
        return '['+label+']('+url+')'
    lines=['# Datasets and research resources', '', 'Last reviewed: '+document['last_reviewed']+'.', '', plain(document['introduction'],'introduction'), '']
    allowed={'bibliographic_database','research_protocol','research_report'}
    for item in document['resources']:
        identifier=plain(item.get('id'),'id')
        if identifier in seen or not re.fullmatch('[a-z0-9-]+',identifier):
            raise ValueError('Duplicate or invalid resource id')
        seen.add(identifier)
        if item.get('kind') not in allowed:
            raise ValueError('Invalid resource kind')
        lines.extend(['## '+plain(item.get('title'),'title'), '', plain(item.get('description'),'description'), '',
           '- Resource type: '+{'bibliographic_database':'Bibliographic research database','research_protocol':'Research methodology protocol','research_report':'Research report'}[item['kind']]+'.',
           '- Date / coverage: '+plain(item.get('date'),'date')+'.',
           '- Rui da Silva\'s contribution: '+plain(item.get('contribution'),'contribution'),
           '- Access: '+plain(item.get('access'),'access'), '', 'Access and citation links:', ''])
        for entry in item['links']:
            lines.append('- '+md_link(entry['label'],entry['url']))
        if not item.get('evidence'):
            raise ValueError('Resource must have evidence')
        if item.get('license'):
            lines.extend(['', 'Licence for the authors’ bibliographic compilation: '+md_link('Creative Commons Attribution 4.0 International (CC BY 4.0)', item['license'])+'. Creators: '+', '.join(item.get('creators',[]))+'.'])
        lines.extend(['','Reuse note: '+plain(item.get('access_notes'),'access notes'),''])
    lines += ['## Data access and reuse', '', 'Resources are linked at their existing institutional or author-hosted locations. A free-to-read PDF or searchable bibliography is not necessarily released under an open data licence. This repository does not redistribute research instruments, student-level data or third-party full texts, and does not claim that unlisted datasets are publicly available.', '']
    return '\n'.join(lines)


def build(root):
    profile = (root / 'academic/profile.md').read_text(encoding='utf-8')
    expertise = (root / 'academic/research-expertise.md').read_text(encoding='utf-8')
    person = json.loads((root / 'metadata/person.jsonld').read_text(encoding='utf-8'))
    project_records = json.loads((root / 'metadata/projects.json').read_text(encoding='utf-8'))
    bibliography = json.loads((root / 'metadata/publications.json').read_text(encoding='utf-8'))
    resource_records = json.loads((root / 'metadata/resources.json').read_text(encoding='utf-8'))
    resources = render_resources(resource_records)
    bibliography_tools = runpy.run_path(str(root / 'scripts/build_bibliography.py'))
    bibliography_tools['validate_records'](bibliography)
    for name in bibliography_tools['ACADEMIC_ORDER']:
        if name not in {'publications', 'research-projects'}:
            (root / f'academic/{name}.md').read_text(encoding='utf-8')
    render_projects(project_records, bibliography)  # validate full source records
    projects = (root / 'academic/research-projects.md').read_text(encoding='utf-8')  # public signpost
    if person.get('@type') != 'Person' or not person.get('@id'):
        raise ValueError('person.jsonld must contain an identified Person object')
    if person.get('name') not in profile:
        raise ValueError('Person name must appear in the short profile.md navigation document')
    topics = person.get('knowsAbout')
    if not isinstance(topics, list) or not topics or any(not isinstance(topic, str) or not topic.strip() for topic in topics):
        raise ValueError('Person knowsAbout must be a non-empty list of non-empty strings')
    normalized_topics = [topic.strip().casefold() for topic in topics]
    if len(normalized_topics) != len(set(normalized_topics)):
        raise ValueError('Person knowsAbout strings must be distinct, ignoring case')
    missing_topics = [topic for topic, normalized in zip(topics, normalized_topics) if normalized not in expertise.casefold()]
    if missing_topics:
        raise ValueError('Person knowsAbout terms must appear in research-expertise.md: ' + ', '.join(missing_topics))
    scaffold = (root / 'templates/index-scaffold.template').read_text(encoding='utf-8')
    sections = (PROFILE_SECTION, EXPERTISE_SECTION, PROJECTS_SECTION, CONSULTANCY_SECTION, LEADERSHIP_SECTION, RESOURCES_SECTION, JSONLD, bibliography_tools['SECTION'])
    if any(len(pattern.findall(scaffold)) != 1 for pattern in sections):
        raise ValueError('Expected exactly one profile, research-expertise, research-projects, consultancy, academic-leadership and publications sections and one JSON-LD script in index.html')
    encoded = json.dumps(person, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    scaffold = JSONLD.sub(lambda m: m[1] + encoded + m[3], scaffold, count=1)
    scaffold = PROFILE_SECTION.sub(lambda _: render_profile(profile), scaffold, count=1)
    scaffold = EXPERTISE_SECTION.sub(lambda _: render_section(expertise, 'research-expertise', 'Research expertise', 'academic/research-expertise.md'), scaffold, count=1)
    scaffold = PROJECTS_SECTION.sub(lambda _: render_section(projects, 'research-projects', 'Research projects', 'academic/research-projects.md'), scaffold, count=1)
    consultancy = (root / 'academic/consultancy.md').read_text(encoding='utf-8')
    scaffold = CONSULTANCY_SECTION.sub(lambda _: render_section(consultancy, 'consultancy', 'Consultancy and collaboration', 'academic/consultancy.md'), scaffold, count=1)
    leadership = (root / 'academic/academic-leadership.md').read_text(encoding='utf-8')
    scaffold = LEADERSHIP_SECTION.sub(lambda _: render_section(leadership, 'academic-leadership', 'Academic leadership and professional service', 'academic/academic-leadership.md'), scaffold, count=1)
    scaffold = RESOURCES_SECTION.sub(lambda _: render_section(resources, 'datasets-and-resources', 'Datasets and resources', 'academic/datasets-and-resources.md'), scaffold, count=1)
    (root / 'academic/datasets-and-resources.md').write_text(resources, encoding='utf-8')
    # research-projects.md is deliberately a stable signpost; the full records live in projects.json.
    (root / 'index.html').write_text(scaffold, encoding='utf-8')
    subprocess.run([sys.executable, str(root / 'scripts/build_guinea_bissau.py'), '--root', str(root), '--markdown-only'], check=True)
    subprocess.run([sys.executable, str(root / 'scripts/build_bibliography.py'), '--root', str(root)], check=True)
    subprocess.run([sys.executable, str(root / 'scripts/build_site.py'), '--root', str(root)], check=True)
    print('All seven academic sections, bibliography, metadata, HTML hub, standalone pages and sitemap synchronized.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    build(parser.parse_args().root.resolve())
