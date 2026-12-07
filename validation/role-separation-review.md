# Roles of WordPress and GitHub Pages — editorial policy (v1.13)

**WordPress: `https://rdasilvax.home.blog/`** is the author’s primary public identity and the single place to update current biography, academic roles, research overview, consultancy services, contact details and featured work. It should link *directly* to unique resources that are difficult to present or export on WordPress.

**GitHub Pages: `https://rdasilvax.github.io/`** provides a structured bibliography, machine-readable BibTeX/JSON, source-linked resource guides, research-project metadata and original Portuguese-/English-language collections on education in Guinea-Bissau. GitHub is a document index, not an alternative CV or a mirror of paywalled PDFs.

### Pages intentionally preserved but not indexed

Five former indexable academic pages remain available to prevent broken historical links. They contain a short notice and appropriate WordPress links. Each has `<meta name="robots" content="noindex,follow">`. They are excluded from sitemap.xml. The WordPress pages remain independent and are not replaced by duplicate GitHub biographies.

### Why not redirect everything?

GitHub Pages cannot configure ordinary server-side 301 redirects by editing HTML alone. A static signpost avoids unsupported redirects while guiding readers. A future migration with server-side redirects could replace the stubs if the hosting setup changes.

### Canonical handling

All nine substantive HTML URLs keep their own self-referential canonical and were retained in the sitemap. The Portuguese/English pairs remain genuine content-language equivalents with reciprocal hreflang. Neither the Portuguese resource pages nor the structured bibliography are canonicalized to the WordPress homepage: they offer different content and formats. Noindex is used to omit the intentionally non-search-target signposts, not to force a canonical selection between equivalent substantive pages.

### Future maintenance

Update biography and current appointments in WordPress only. Update publication records or datasets in GitHub metadata and rebuild. Add bilingual collection content selectively when it contributes new subject-specific information. This reduces maintenance burden and makes each cross-site link meaningful.
