## 1.14 — 7 December 2026 — Licence for the Guinea-Bissau bibliographic database

- Added CC BY 4.0 licence to the dataset JSON-LD on the Portuguese and English pages, sourced from `metadata/guinea-bissau.json`.
- Added a visible, linked licence and author attribution on both language pages and the resources catalogue.
- Restricted the licence claim to the authors’ bibliographic compilation; it does not licence third-party full texts.
- Updated generation scripts to retain the declaration in future rebuilds.

# Changelog

## 1.13 — 2026-12-07

- Repositioned GitHub Pages as a companion archive for bibliography, structured records and Guinea-Bissau research resources; WordPress remains the sole primary academic and professional profile.
- Rewrote the GitHub home page to highlight reusable bibliographic exports, the public research-resource catalogue and original Portuguese-language collections.
- Removed repetitive narrative profiles, professional service, consultancy and research-project descriptions from five legacy pages. The original addresses remain as short HTML/Markdown signposts, marked `noindex,follow` and excluded from sitemap.xml so old incoming links continue to work without competing in Search.
- Preserved 50 publication records, 9 source-linked project records, 3 research-resource records and the 18 Guinea-Bissau bibliography selections.
- Retained the six Portuguese/English thematic HTML/Markdown pages, their reciprocal hreflang tags and distinct self-canonicals. Bibliography and resource pages remain indexable.
- Reduced sitemap from 14 to 9 indexable URLs, retaining existing resource URLs, and updated llms.txt to focus on document and data discovery.
- Fixed the build's source template so `python3 scripts/build_repository.py` can run repeatedly without reading its own previously generated home page.
- Replaced the footer's generic repository reference on the WordPress homepage with a clear description of the complementary bibliographic function. A ready-to-paste standalone HTML file is supplied separately, outside this repository ZIP.

## 1.12 and earlier

See previous archived releases for the stage-by-stage bibliography, identity, research, consultancy, leadership and multilingual-page validation history. The historical validation evidence remains in `validation/`.
