# Rui da Silva — Academic Knowledge Repository

Version 1.12 · Portuguese-language Guinea-Bissau research discovery added 6 December 2026.

Public companion to https://rdasilvax.home.blog/

Intended GitHub Pages URL: https://rdasilvax.github.io/

English doctoral specialism: Curriculum Studies, confirmed by the author on 6 December 2026. The author also confirms a collaborating researcher affiliation with CEAUP, represented separately from CIIE and Sussex.

## Current bibliography status

The inventory contains 50 records with core bibliographic identity checked across three review steps. There are 38 entries with verified preferred DOI: 30 reviewed in v1.3 and eight added in v1.4. For eleven further records, Rui da Silva has confirmed that the works have no DOI. Their status is no_doi_author_confirmed, with dated author provenance; earlier unsuccessful searches remain audit history. One other book was previously checked against an imprint supplied by the author; the eleven-record confirmation does not extend to that book.

No entire record awaits its first individual review. Specific unresolved fields remain documented: final issue details for 003 and 048, pagination for 035, and the formal relationship between the two registered DOI for 026. One publication is retained for 026, with the DOI selected by the current publisher citation used as preferred. Record 030 pagination is supported by a coauthor's institutional bibliography; the full publisher-designated issue download was not accessible.

This inventory does not claim complete CV coverage. The academic profile and Person identity metadata were reviewed in v1.5 and corrected in v1.5.1. Research expertise and its supporting publications have now been reviewed in v1.6. The nine research-project entries include the eight reviewed in v1.7 and an open-source education project added in v1.7.2. Eight have institutional, funder or publisher corroboration of core elements. The state-of-the-art entry is supported by the author’s portfolio, a supplied transcription of the coordinator’s CV and its Escavador reproduction. Project periods retain field-level provenance, separately from funding and personal participation dates. The open-source project uses the GREPPE period, with a differing USP curriculum interval documented in the audit. Specific unresolved fields remain recorded. Consultancy was reviewed in v1.8.1; academic leadership and professional service were reviewed in v1.9; resources were reviewed in v1.10, with direct links to the 139-record Guinea-Bissau database and two Cambridge/ESSA research documents; availability, citation and reuse limitations are recorded. The site now publishes a compact HTML home page plus seven distinct HTML academic pages, each with its own canonical URL, title, description and JSON-LD graph. The sitemap now lists fourteen canonical HTML URLs, including the six localized pages. Markdown and llms.txt provide optional text views. These files do not guarantee indexing, ranking, citation by AI systems or inclusion in model training.

## Updating the profile, research expertise, projects and bibliography

Edit metadata/publications.json for bibliography changes and metadata/projects.json for project changes; academic/profile.md, academic/research-expertise.md and metadata/person.jsonld are the profile, expertise and identity inputs. The projects Markdown and HTML are generated from projects.json; update the JSON rather than editing its generated Markdown. Keep Person.knowsAbout aligned with the research topics stated in the expertise document. Then run from the repository directory:

```bash
python3 scripts/build_repository.py
```

Python 3 is required; all build scripts use only the standard library. The repository builder generates academic/research-projects.md from the project records, synchronizes the profile, research-expertise and research-projects HTML sections and embedded Person JSON-LD, then runs the bibliography builder to regenerate academic/publications.md, metadata/publications.bib, llms-full.txt and the publications section of index.html. The academic-leadership HTML section is regenerated from academic/academic-leadership.md; resources Markdown and HTML are generated from metadata/resources.json. The builder checks resource identity, date format, category and URL shape, but online links and licensing remain subject to the host websites. The shared profile and expertise renderer supports plain paragraphs, ## headings, single-line - lists and inline HTTP(S) links. The Person name and description must appear verbatim in profile.md; the builder checks that shared introduction before writing. The builder also requires a distinct list of non-empty knowsAbout strings and checks that each label appears in the expertise text, ignoring case. This is an editorial consistency check, not an external certification of expertise. Project output links that use bibliography_id are generated from the corresponding verified publication record. Project records must distinguish date kinds and provide source links; this validates structure, not the underlying factual claims. Other factual fields should be kept consistent when edited. The builder also regenerates the HTML home page, all seven standalone academic HTML pages, six bilingual topic HTML pages, and the fourteen-URL sitemap.xml. The scripts do not upload or deploy anything.

Use year for the selected citation year. Preserve online, print, platform, release and copyright dates separately where supported. Document disputed dates and the basis of the chosen year. Populate journal, volume, issue, pages and article_number separately; article_number and pages may coexist. For chapters, use booktitle, book_editors and publisher. The ISBN is scoped to the containing book and edition. Use authors or editor_people for structured personal names; contributors retains preferred abbreviated display names. Keep the review category for reviews and use publication_type for a more specific subtype.

Verification states are verified_doi, source_verified and imprint_verified. They confirm the supported identity and fields, not universal metadata completeness. Sources, unresolved fields, identifier-search limits and alternate identifiers are recorded per entry.

## Portuguese-language research discovery: Guinea-Bissau

Version 1.12 adds three Portuguese pages and three truly corresponding English pages: a research overview, a guide to the 1975–2015 RELAAPPE bibliographic database, and a curated bibliography of 18 author publications. All six pages are provided as HTML and Markdown with canonical URLs, reciprocal `hreflang` (`pt`, `en`, `x-default`), structured data and sitemap entries. The original seven academic sections remain in English. This is subject-focused multilingual content, not a machine translation of the whole repository.

`metadata/guinea-bissau.json` is the editorial source of the 18 selected publication IDs and research-theme groups; the titles and DOI links are read from `metadata/publications.json`. To change those selections, edit the JSON and run `python3 scripts/build_repository.py`. The generator also updates six localized Markdown/HTML pairs. The `llms-full.txt` build includes these Portuguese and English documents.

RELAAPPE displays 139 searchable records while the 2017 journal article reports 148 studies reviewed; these are kept explicitly distinct. No local copies of the database or third-party full text have been deposited, and no licence has been inferred. The Portuguese-language catalogue is linked directly.

Google Search may discover these pages based on their actual Portuguese content; `hreflang` associates equivalent-language pages. `llms.txt` is optional and experimental, without guaranteed AI discovery or citation. Publish the files and request indexing through the Search Console after deploying.

## Resource records and licence limits

Edit metadata/resources.json and run the builder. The three listed resources are one searchable bibliographic database, one public search protocol and one bilingual analytical report (counted as one resource). Downloads remain on their host websites. A freely accessible file should not be described as openly licensed without explicit rights information. The 139 records describe the historical Guinea-Bissau bibliography; the 125 publications mentioned in the 2024 report belong to a different mapping exercise.

## Publication

Upload the extracted package contents, preserving the academic, metadata, scripts and validation folders, and the .nojekyll file. The archive itself is not a website file. Use GitHub Pages with the main branch and repository root as the publishing source. Instructions in Portuguese: PUBLISH_GITHUB_PT.md.

The WordPress homepage should be updated by the author separately to remove outdated professional affiliations and add a link to this companion repository. The live GitHub Pages site and Google indexing have not been independently confirmed by the local audit.

Run the offline test after updates:

```bash
python3 scripts/build_repository.py
python3 scripts/audit_site.py
```

The second command checks local links, page titles, descriptions, headings, canonical URLs, JSON-LD identity, sitemap, robots.txt and inventory counts. External-link availability, live deployment and search indexing require separate online checks.

## Validation evidence

- validation/technical-audit.md and validation/technical-audit.json: v1.12 SEO, local link, multilingual pairing, schema and sitemap QA, with live-site limitations.
- validation/portuguese-discovery-review.md: multilingual decisions, sources, dataset count qualifications and implementation notes.

- validation/resources-review.md: v1.10 resource inventory, evidence, license and access qualifications and consistency checks.


- validation/projects-review.md and validation/projects-review.json: v1.7.2 project roles, institutions, funding, source-attributed project dates, outputs and outstanding fields.

- validation/expertise-review.md and validation/expertise-review.json: v1.6 topic-to-publication evidence, editorial decisions and synchronization checks.

- validation/profile-review.md and validation/profile-review.json: v1.5 profile evidence, identity decisions, link-verification scope and author-confirmed no-DOI status.

- validation/remaining-review.md: v1.4 bibliographic report with a dated v1.5 amendment recording the author’s no-DOI confirmation.
- validation/remaining-review.json: field changes, sources and resolver receipts for this step.
- validation/doi-review.md and validation/doi-review.json: historical v1.3 audit of the previous 30 DOI entries; their remaining-record count describes that earlier checkpoint.
- CHANGELOG.md: incremental changes and prior verification history.

This package has not been deployed to the live GitHub Pages site by this validation step.
