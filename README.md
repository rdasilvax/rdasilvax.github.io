# Rui da Silva — bibliographic and research resources

Version **1.13** · Last updated 7 December 2026.

**Primary personal website:** https://rdasilvax.home.blog/  
**Bibliographic companion repository:** https://rdasilvax.github.io/

These two websites serve different purposes. The WordPress website is the **authoritative place for the biography, current appointments, teaching/research overview, consultancy, speaking and contact details**. GitHub Pages hosts **structured bibliographic records, source links, research-resource guides and Portuguese-language materials on education in Guinea-Bissau**. The GitHub homepage is intentionally not a second curriculum vitae.

## Publicly indexable content

- `index.html`: resource-focused entry point, linking to WordPress for personal information.
- `academic/publications.html`: 50 curated publication entries, with original publication identifiers and source links.
- `academic/datasets-and-resources.html`: database, literature-search protocol and public reports.
- `pt/educacao-guine-bissau.html`, `pt/base-dados-educacao-guine-bissau.html`, `pt/publicacoes-educacao-guine-bissau.html`: three Portuguese topic/resource pages.
- Three matching `en/` pages: substantive English-language versions of those same resources.
- Machine-readable records: `metadata/publications.json`, `metadata/publications.bib`, `metadata/projects.json`, `metadata/resources.json`, `metadata/guinea-bissau.json`, `metadata/person.jsonld`.
- Markdown renditions for discovery and citation plus experimental `llms.txt` and `llms-full.txt`.

Five legacy URLs (`academic/profile.html`, `research-expertise.html`, `research-projects.html`, `consultancy.html`, `academic-leadership.html`) are retained as short **navigation pages marked `noindex,follow`**. They are not in `sitemap.xml` and should not be submitted for indexing. They exist to keep historical links working and direct readers to the WordPress originals. Rich project details remain preserved in `metadata/projects.json`, not repeated in profile-style prose.

## Records and editorial scope

The metadata retains **50 bibliographic references**, **nine projects**, **three reviewed resources**, and **18 selected Guinea-Bissau publications**. The RELAAPPE catalogue currently lists 139 searchable records; the 2017 research article mentions 148 reviewed studies. The different counts are intentionally distinguished. Available bibliographic records do not constitute a comprehensive CV, an open licence, or a mirror of the underlying scholarly texts.

## Editing and building

Edit `metadata/publications.json` for publication records; `metadata/guinea-bissau.json` for Guinea-Bissau bibliographic selections; `metadata/resources.json` for the three resources; and `metadata/projects.json` for structured research-project history. The five academic signpost documents are short markdown files that can be updated without duplicating the WordPress biography. `metadata/person.jsonld` provides identity anchors and research topics for structured data. `templates/index-scaffold.template` is the **permanent HTML input** for repeatable builds; do not edit the generated `index.html` as a source.

From the unzipped repository root, with Python 3:

```bash
python3 scripts/build_repository.py
python3 scripts/audit_site.py
```

The first command generates HTML, Markdown bibliography/Guinea-Bissau pages, JSON-LD in HTML, text indexes, BibTeX and sitemap. The second verifies source consistency, internal paths, canonical URLs, reciprocal language tags, HTML landmarks and the intentional `noindex` policy. Tests are local and **do not check the deployed website, Google indexing, external URLs or third-party reuse rights**.

## Publication and Search Console

Upload the **contents of the ZIP**, not the ZIP file itself, to the `rdasilvax/rdasilvax.github.io` repository root (branch `main`), preserving all folders and `.nojekyll`. Existing five legacy URLs are retained as signposts. Replace all files with their v1.13 counterparts. The public sitemap now lists **9 indexable HTML URLs rather than 14**, intentionally. Use `PUBLISH_GITHUB_PT.md` for upload and Search Console verification instructions.

Do **not** request indexing for the five navigation pages. Indexing is meaningful for the GitHub homepage, bibliography, research-resource page, and six multilingual pages. Updates to the primary personal profile should be made in WordPress only. No GitHub deployment has been made as part of local package preparation.

## Supporting evidence

`validation/` preserves bibliographic, research, consultancy, leadership, resource and multilingual review notes from previous releases. `validation/technical-audit.md` will record validation of this release once the build completes.


### Guinea-Bissau education bibliography licence (v1.14)

The bibliography compiled by Rui da Silva and Joana Oliveira is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The licence does not cover third-party full texts linked from catalogue records. The licence is visible on both database pages and set in their `Dataset` structured metadata.
