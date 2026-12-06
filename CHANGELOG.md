## v1.12 — 2026-12-06 — Portuguese discoverability of Guinea-Bissau education research

- Added three substantive Portuguese HTML/Markdown pages (topic, historical bibliographic database, selected publications), plus matching English pages with reciprocal `hreflang`.
- Created `metadata/guinea-bissau.json` with 18 publication IDs grouped by theme; references and identifiers are drawn directly from the verified bibliographic inventory.
- Linked the Portuguese RELAAPPE catalogue and distinguished its 139 currently displayed records from the 148 studies reported in the 2017 article.
- Added canonical URLs, page-specific metadata, JSON-LD (including bibliographic collection and linked catalogue metadata), bilingual sitemap entries, and discovery links in the homepage, research expertise, resources and `llms` indexes.
- Preserved 50 original publication records, nine project records and the agreed current/member versus former PEHRC Facilitation Group role; no employer names were added.
- Deployment, live search indexing and third-party link availability remain subject to independent checks.

## v1.11 - 6 December 2026: technical SEO audit and standalone HTML pages

- Replaced one 70 KB HTML page with a concise home page and seven subject-specific pages under academic/*.html. Source Markdown and bibliography remain available.
- Added a self-canonical URL, unique title and description, social metadata and a consistent Person/WebSite/page JSON-LD graph to every HTML page; the profile page uses ProfilePage and the subject pages use CollectionPage.
- Updated sitemap.xml from one to eight canonical HTML URLs. Preserved permissive robots.txt and the optional llms.txt index.
- Added accessible navigation, semantic landmarks, a skip link, keyboard focus states and responsive layout.
- Normalized Person.memberOf to actual Organization values and recorded current PEHRC membership; a historical Facilitation Group role remains stated in academic leadership text.
- Added scripts/build_site.py, scripts/audit_site.py, validation/technical-audit.md and Portuguese publication instructions.
- Live GitHub Pages and Google indexing remain unverified; WordPress homepage requires a separate manual update.

## v1.10 - Research resources reviewed and Facilitation Group correction (2026-12-06)

- Replaced the older single-paragraph resources section with a resource registry and generated Markdown/HTML from metadata/resources.json.
- Verified the searchable RELAAPPE Guinea-Bissau research bibliography, 1975-2015, with 139 displayed records. Preserved a separate author-hosted page referencing download access; actual file type, licence and current download behaviour have not been verified.
- Distinguished the 2023 Cambridge/ESSA literature-search protocol (Rui's Portuguese-language search adaptation) from the 2024 bilingual analytical report by Rui da Silva (125 mapped publications, 2018-2022); neither is represented as an open raw dataset.
- Updated the PEHRC entry to: current member, former member of its Facilitation Group, following the author's explicit corrections. No Steering Committee or Board membership is asserted; service dates are not invented.
- Updated README, machine-readable link index, generator, and review audit. Retained 50 bibliography records, nine projects and the previous consultancy descriptions.
- No third-party document was copied to this repository. Link existence at the host does not establish reuse or redistribution permissions.

## v1.9.1 — Expanded scholarly memberships and advisory service (2026-12-06)

- Added GKI advisory committee, GREPPE, CEAUP, CIIE, PEHRC, SPCE, BAICE and INEE memberships; clarified Sussex advisory group terminology.
- Recorded INEE membership since 2005 and Portuguese Language Community facilitation (2006–May 2012).
- Added CEAUP presidency (2019–2023), vice-presidency (2017–2019), secretaryship (2014–2017) from CiênciaVitae.
- Distinguished self-reported appointments from externally corroborated ones.

## v1.9 — Academic leadership and professional service (2026-12-06)

- Distinguished GCES presidency (author-reported 2026) from publicly documented 2023–2025 predecessor and 2026 presidential address.
- Reviewed editorial roles at Globalisation, Societies and Education, GESPR, and Africana Studia.
- Separated historical CEAUP board presidency from continuing researcher affiliation, Sussex visiting fellowship from author-reported advisory service.
- Documented ReLus founding role and Eduquê podcast service with institutional sources.
- Added academic-leadership Markdown-to-HTML synchronization to repository builder.

## v1.8.1 — consultancy classification and South–South report correction (2026-12-06)

- Reclassified ESSA/Cambridge and TNI commissioned research as consultancies based on author confirmation.
- Corrected the PCSS-Lusófonos entry using the Brazilian National Campaign country report and named Rui as a report coauthor.
- Removed the named funder from the public consultancy description at the author’s request.
- Rebuilt HTML and llms-full.txt from the corrected Markdown.

# Change log

## v1.8 — Consultancy and collaboration (2026-12-06)

- Expanded consultancy into seven selected assignments and two related research collaborations.
- Distinguished UNICEF programme coverage, personal contribution and report publication date.
- Added institutional corroboration for INEE and South Sudan; identified portfolio-only claims.
- Integrated consultancy into the HTML generator; preserved all project and bibliography records.

## v1.7.2 — Supplied coordinator CV and open-source education project (2026-12-06)

- Added the completed open-source technologies project, with Rui named in the supplied coordinator-CV text and the GREPPE institutional directory.
- Used the GREPPE period of 2023–2024 and NEF support; recorded a differing 2024–2025 interval in a USP curriculum as an unresolved source discrepancy.
- Added the supplied CV transcription as corroborating provenance for the four existing UNICAMP entries.
- Kept personal engagement dates, employment, grant beneficiaries and publication authorship distinct from project membership.
- Regenerated the project views and review report for nine entries; the complete profile, expertise, identity and 50-entry bibliography are preserved.

## v1.7.1 — Coordinator-CV project periods (2026-12-06)

- Added source-attributed periods for the state-of-the-art review (2020–2023), privatisation mapping (2019–2023) and broader public-subsidy collaboration (2013–2019).
- Recorded the coordinator-CV reproduction as supplementary support for the already corroborated financialised-capital period (2022–2025).
- Identified Escavador as the accessed secondary source and 22 June 2026 as its declared Lattes collection date; direct Lattes access returned a security-code page.
- Kept literature windows, exact FAPESP funding intervals and personal participation dates distinct.
- Qualified the earlier CNPq phase restriction: the reproduced mapping entry also lists Bolsa support, without a recipient or award reference.
- Updated project Markdown, HTML, consolidated text and the review report; preserved the profile, expertise, identity and all 50 bibliography entries.

## v1.7 — Step 6: research projects and collaborations (2026-12-06)

- Expanded the five grouped project bullets into eight individually sourced entries.
- Distinguished scientific employment support, doctoral studentship, project grants, programme phases and data-coverage periods.
- Added FCT, CNPq, FAPESP and Camões references where supported; separated the funding strands of the REAL Centre/ESSA collaboration.
- Corroborated core elements of seven records and retained one state-of-the-art review as author-reported with explicit missing fields.
- Linked individual outputs and collective project resources with different relationship labels.
- Added metadata/projects.json as the project source of truth and extended the existing builder to generate project Markdown and HTML from it.
- Preserved the complete profile, research expertise, Person identity and all 50 bibliography records.
- Added validation/projects-review.md and validation/projects-review.json.

## v1.6 — Step 5: research expertise and supporting publications (2026-12-06)

- Reorganized research expertise into seven publication-supported areas, with separate sections for research mapping and a specifically scoped recent contribution on the Gulf.
- Included Curriculum Studies, supported by curriculum publications as well as the author-confirmed doctoral specialism; made PALOP student mobility visible.
- Separated development cooperation from crisis and conflict, corrected the scope of geographic examples, and used Social media and education policy for the documented digital-communication research.
- Replaced bare DOI strings and a journal-homepage source with clickable, work-specific citations selected from the verified bibliography.
- Aligned Person.knowsAbout with the visible research content while preserving names, identifiers, affiliations, doctorate and service information.
- Extended the repository builder to synchronize research-expertise HTML from its Markdown input and validate knowsAbout labels before writing.
- Added validation/expertise-review.md and validation/expertise-review.json. The complete 50-record bibliography is preserved.

## v1.5.1 — Author corrections to specialism and academic affiliation (2026-12-06)

- Use Curriculum Studies as the English doctoral specialism, as explicitly confirmed by Rui da Silva.
- Preserve the formal Portuguese specialism Desenvolvimento Curricular, University of Minho and year 2017.
- Update the profile, generated HTML and consolidated text, and both identity-review reports. Attribute the English designation to the author.
- Add the author-confirmed collaborating researcher affiliation with CEAUP as distinct from CIIE, synchronizing the biography and Person JSON-LD.
- All publication metadata, bibliography views and author identifiers remain unchanged.

## v1.5 — Step 4: academic profile and author-confirmed DOI status (2026-12-06)

- Verified the public name, full-name variant, ORCID and Ciência ID against institutional and researcher records, including the ORCID public API.
- Described CIIE membership precisely as collaborating membership; retained Sussex Visiting Research Fellow affiliation.
- Refined the doctorate wording, institution and year. The English specialism introduced in this checkpoint was superseded by the author-confirmed wording in v1.5.1. Distinguished the defence date from the degree year.
- Corroborated GCES presidency using the 2026 presidential publication. Described CIE Advisory Group membership with the 2024/25 institutional report period, without inventing mandate dates.
- Added explicit PropertyValue identifiers, the individual CIIE sameAs link, institution URLs and the GCES membership role to Person JSON-LD. Preserved the existing Person @id and primary website URL.
- Rebuilt the public profile in Markdown, HTML and consolidated text; synchronized the standalone and embedded Person JSON-LD.
- Added a stdlib repository builder with a shared-introduction consistency check and the existing bibliography generator.
- Recorded the author’s confirmation that the eleven specified publications have no DOI; retained doi=null and the original search evidence. Cleared only their resolved DOI-existence pending items.
- All 50 bibliographic citations and all 38 preferred DOI remain unchanged. The other 39 publication objects are unchanged; the separate imprint-verified book is outside the eleven-record confirmation.
- Added validation/profile-review.md and validation/profile-review.json. The public profile follows the author’s academic scope.

The package is prepared for review and upload; this checkpoint does not assert live deployment or search-engine indexing.

## v1.4 — Step 3: 19 remaining records reviewed (2026-12-06)

- Verified the core identity and supported bibliographic fields for all 19 remaining records against publisher or institutional sources.
- Added eight exact work-specific DOI: four articles, one edited book and three chapters. All eight have exact Crossref registrations and doi.org HEAD redirects.
- The inventory retains 50 records and now has 38 preferred DOI. Eleven further records were source-verified without a DOI found; the Cabral imprint-verified book remains unchanged.
- Corrected the five-author list and order for the PEPIP report, including Isaiete Jabula; distinguished Rui da Silva from Rosa Silva in relevant article bylines.
- Corrected four title strings (010, 024, 026 and 049), completed chapter parent-title/editor/page details and added scoped parent-volume ISBNs.
- For 026, selected .3283 as preferred following the current publisher citation and preserved .2930 as an alternate registered identifier for the same work. No duplicate publication or formal alias relation is asserted.
- For 040, verified chapter DOI ending -13 and replaced the former parent-book title with its published title; retained publication and copyright dates separately.
- Replaced obsolete pending-validation notes in 037, 038 and 040. Preserved the known field-level limitations from the earlier stage.
- Kept reviews in their original category and added their book-review subtype; reviewed-book identifiers are not used as review identifiers.
- Fixed the generator to retain both an article number and printed pages, label containing-book ISBNs and count source-verified records.
- Regenerated four bibliography views and added validation/remaining-review.md and validation/remaining-review.json. The earlier 31 metadata records and non-bibliography content remain unchanged.

All 50 records have now received individual bibliographic checks; this does not claim complete CV coverage, universal metadata completeness, live deployment or search indexing. Earlier entries below describe historical checkpoints.

## v1.3 — Step 2: all 30 existing DOI entries checked (2026-12-06)

- All 30 DOI registrations retrieved from Crossref and work identities corroborated against publisher/journal evidence.
- doi.org resolver returned a redirect for 30 of 30 identifiers; target-publisher access and open access are separate questions.
- Corrected the final issue citation years for records 006 (2024 to 2025) and 008 (2023 to 2025).
- Corrected title wording in 008 (that is the question), 021 (para a educação), and 025 (aid programme).
- Completed missing pagination, issue metadata, journal names, book editors and publishers where supported.
- Kept issue/publication years distinct from online/platform dates and copyright years.
- Excluded affiliations incorrectly deposited as authors for record 011; retained author and editor roles supported by publisher evidence.
- Retained the supplied-imprint correction of the Cabral book.
- Added field-level sources and an audit report for all 30 DOI records.
- Added a stdlib Python generator for the four bibliography views from publications.json.
- Clarified the shared parent-volume date note for unverified chapter records 037 and 038; their chapter-specific metadata remains pending.

There are 50 bibliography records: 30 checked in this step, one checked from the supplied imprint in step 1, and 19 awaiting individual validation. Full reports are in validation/doi-review.md and validation/doi-review.json. This checkpoint does not assert live deployment or search-engine indexing.

## v1.2 — Step 1 completed from supplied imprint (2026-12-06)

The author supplied an image of the publisher imprint for the Cabral volume.

- Confirmed the exact subtitle: “Pensar com a nossa cabeça e andar com os nossos pés”.
- Matched title capitalization to the supplied imprint.
- Added edition date May 2025, retaining month precision and asserting no day.
- Added the printed ISBN 978-989-8156-37-2. The ISBN-13 weighted sum is 158 and the check digit is 2, as printed; this is a transcription and checksum check, not an ISBN-registry lookup.
- Confirmed coordinator order and both publishing institutions.
- Added the printed series wording: Revista Soronda / Coleção Estudos Africanos.
- Resolved the v1.1 ISBN and subtitle verification items.
- Updated the same bibliographic record in JSON, BibTeX, Markdown, HTML and consolidated text.
- Recorded the supplied imprint as the primary verification evidence. The image itself and private file identifiers are not included in this public package.

The legal-deposit field in the supplied image is a placeholder. It is not used as an identifier and does not prevent use of the confirmed bibliographic fields. No DOI is asserted for this record.

Verification: 50 bibliography records retained; only rdasilva-032 changed. Six files changed relative to v1.1 (the five representations plus this log). All other files are byte-identical. ZIP integrity, internal links and the revised citation's consistency across formats passed.

This completes the agreed checks for this reference. The other bibliography records and DOI links still require their own validation.

## v1.1 — Step 1: one bibliographic correction (2026-12-06)

### Scope

Revised the edited volume *Memórias e Legados de Amílcar Cabral: Pensar com a nossa cabeça e andar com os nossos pés* (record `rdasilva-032`). This checkpoint does not constitute validation of the complete bibliography or completion of the broader website audit.

### Changes

- Corrected the year from 2026 to 2025, supported by a coeditor's institutional publication record and an official launch announcement dated 6 October 2025.
- Corrected coordinator order to Rui Jorge Semedo; Rui da Silva; Miguel Filipe Silva, following the publisher announcement.
- Represented the contributors as editors/coordinators, including the `editor` field in BibTeX.
- Included both publishing institutions: INEP and CEAUP.
- Recorded field-level evidence and verification limits in the JSON bibliography.
- Applied the same correction to the bibliography JSON, BibTeX, Markdown, consolidated text and HTML.
- Updated the bibliographic scope note to reflect this checked record.

### Evidence

1. [CEAUP publisher announcement](https://africanos.eu/index.php/pt/noticias/item/724-cole%C3%A7%C3%A3o-estudos-africanos-mem%C3%B3rias-e-legados-de-am%C3%ADlcar-cabral-pensar-com-nossa-cabe%C3%A7a-e-andar-com-os-nossos-p%C3%A9s) — role and order of coordinators; institutional partnership. Accessed through a search-index extract because direct retrieval failed.
2. [Forward College: Miguel Filipe Silva](https://forward-college.eu/profiles/faculty/miguel-filipe-silva/) — year 2025, coordination, joint publishers, and the existing title wording. This profile uses a different contributor order, so it was not used for ordering.
3. [Camões: launch announcement](https://ww3.instituto-camoes.pt/activity/o-que-fazemos/cultura-portuguesa/agenda/lisboa-apresentacao-do-livro-memorias-e-legados-de-amilcar-cabral) — launch on 6 October 2025; institutional partnership.

### Remaining verification for this book at v1.1

Historical status: the ISBN and subtitle items below were resolved in v1.2 using the supplied imprint.

- The ISBN mentioned in the earlier audit was not independently corroborated and has not been inserted into the export.
- A photograph or PDF of the final title-page/imprint can confirm the ISBN and the precise subtitle, which differs slightly across public sources.
- No DOI is asserted for this record.

### Note on the earlier audit

The live WordPress Research page consulted on 2026-12-06 shows 2026 and the old coordinator order. Therefore the earlier statement that the current website itself showed 2025 should not be relied on. The correction above is based on the institutional sources identified here.

### Package verification

- All 50 bibliography records retained; only record `rdasilva-032` changed.
- Five existing files updated; twelve existing files preserved byte for byte.
- One new file added: this change log.
- The revised citation is consistent across the five affected representations.
- The complete ZIP passes its integrity check.
