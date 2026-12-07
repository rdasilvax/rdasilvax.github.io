# Technical audit — v1.13 (2026-12-07)

## Scope and editorial purpose

Redesigned the static site to focus on bibliography and research materials. WordPress is now explicitly the primary biography, research and consultancy website; GitHub Pages is a source-linked, machine-readable research-document discovery layer.

## Validation result

- **Errors: 0**, warnings: 0.
- **14 static HTML files**: 1 resource hub, 2 indexable academic pages, 5 compatibility signposts marked `noindex,follow`, and 6 topical Guinea-Bissau pages.
- **9 self-canonical URLs in `sitemap.xml`** (previously 14).
- **261 internal links checked** (external host status not tested).
- **3 reciprocal language pairs** with Portuguese / English URLs and `hreflang`.
- **50 bibliographic records**, including **38 records with DOI**.
- **9 project records** (project dates remain source attributed in JSON).
- **3 research resources** and **18 curated Guinea-Bissau research publications**.
- Legacy signposts excluded from sitemap and marked `noindex,follow`; remaining public HTML pages retain self-referential canonicals.
- `metadata/person.jsonld` points `mainEntityOfPage` at the primary WordPress About page.
- Rebuilding the repository twice without changing inputs produces identical generated outputs (idempotence tested).
- The WordPress HTML differs from the previously supplied HTML only in its closing research-resources block. The six new links point to the bibliographic and Guinea-Bissau collections, not to a duplicate home page.

## Source of truth

`templates/index-scaffold.template` is the stable generator input; all repeated builds use it. Do not use the generated `index.html` as input. Structured project records are retained in `metadata/projects.json`, not repeated in HTML descriptions. `metadata/publications.json` remains the bibliographic source of truth. The localized content still derives from `metadata/guinea-bissau.json` and publication metadata.

## Google Search Console implications

A newly uploaded sitemap will present 9 public indexable URLs, not 14. The five old profile-style pages remain reachable, but any Google index report excluding them by `noindex` reflects an **intentional** change, not a site failure. Do not request indexing for those five signposts. The GitHub Pages homepage, bibliography, resource guide and six Guinea-Bissau pages are the preferred Github pages for Search. WordPress stays separately indexed as the primary personal site.

## Limits

Local audit does not verify live deployment, external links, Googlebot accessibility, Search Console reprocessing or ranking. Headless Chrome visual screenshot was attempted but did not finish in this environment, so pixel-based visual QA remains pending after deployment. No changes to GitHub or WordPress accounts were made by this build. The optional llms.txt convention does not guarantee AI use, citation or inclusion in training data.
