# ADR 0001: the PDF engine is WeasyPrint

**English** · [Português (Brasil)](0001-pdf-engine.pt-BR.md) · [Español (Latinoamérica)](0001-pdf-engine.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 3 (the PDF)

## Context

The PDF is the one output that carries private fields (chosen with `--show`), so it is built
locally, from the selection of Phase 2 (`select()` → `Resume`). It must be:

- ATS-friendly: one column for the body, standard section titles, real selectable text in reading
  order, clickable links;
- the same look as the rest of the project (blues and light grays, Inter);
- held to page budgets: `short` fits in 1 A4 page, `medium` in 2, `extended` has no limit, and the
  build never shrinks fonts or margins to fit, so it must know how many pages it made;
- trilingual, with every text coming from `data.yml` and its translations, which are free text a
  person writes (quotes, `#`, `*`, `$`, `@`, `_` included).

Two engines were weighed. A prototype (`build_preview.py`, Jinja2 + WeasyPrint + Inter) had already
built the `medium` version in 2 A4 pages.

## Options

### WeasyPrint (HTML + CSS → PDF, Python)

- A Python library: called in process, tested with pytest, no other tool to install from the
  Python side. It needs Pango (and HarfBuzz, fontconfig) from the system: present on every common
  Linux desktop and on GitHub's Ubuntu runners, one `brew install pango` on macOS.
- HTML and CSS: the same knowledge as the site (Phase 4), and Jinja2 escapes every text by default,
  so free text can never turn into markup.
- `HTML(...).render()` returns the pages before writing: the page budget is checked on the real
  layout, with no second pass.
- CSS Paged Media covers what the prototype needed: `@page` margins, a footer with
  `counter(page)/counter(pages)`, `break-inside`/`break-after` control, two-column grids.
- Real text, embedded subsets of the font, clickable `<a href>`, PDF metadata (title, author,
  dates) from `<title>` and `<meta>`.
- Slower than Typst (about a second per document), and the layout engine is less mature than a
  browser's for edge cases; none of them matter for a resume.

### Typst (markup → PDF, Rust, also as the `typst` Python package)

- Fast, one binary (or a wheel with the compiler inside), excellent typography, no system
  libraries.
- Its own markup and scripting language: a second template language next to the site's HTML.
- Free text must be escaped for Typst markup (`#`, `*`, `_`, `$`, `@`, `<`, the backtick, `\`) or passed
  as data and read with `json()`; a missed case breaks the layout or runs code. Jinja2 has no
  Typst escaping out of the box.
- The page count comes from the PDF (or from `query`), after the fact.
- Nothing built yet: the prototype would be redone.

## Decision

WeasyPrint, rendered from a Jinja2 template with autoescape on.

What the prototype taught stays in the template and CSS:

- page breaks are allowed **inside** an experience; they are avoided only inside a bullet and
  between an entry's title row and its first bullet (and right after a section title). Keeping a
  whole experience together leaves a hole at the end of the page. *Amended:* the owner preferred
  fewer splits, so an entry now splits only with at least 3 bullets on each side (whole when it
  has fewer than 6), see `docs/pdf.md`;
- skills in two columns (each line is a self-contained `Group: a, b, c`, so the reading order stays
  right for parsers);
- a footer with the version tag and `page/pages`.

## Consequences

- Pango must be on the machine that builds (documented in the README; CI installs it in Phase 6).
- Inter is bundled under `assets/fonts/` (Regular, Italic, Medium, SemiBold, Bold of Inter 4.1, with
  `OFL.txt`), so the PDF looks the same on every machine; the CSS falls back to an installed
  `Inter`, then to a sans-serif.
- Margins (15 mm top, 16 mm sides, 14 mm bottom) and font sizes are constants of the stylesheet.
  When a size goes over its budget, the build stops and names the size, the language and the page
  count; the fix is in the content (fewer words, bullets moved to `extended`).
- The PDF creation date is the build date (from `<meta name="dcterms.created">`), so two builds of
  the same data on the same day give the same text and metadata.
