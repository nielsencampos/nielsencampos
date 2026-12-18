# ADR 0006: where the template docs live

**English** · [Português (Brasil)](0006-where-the-template-docs-live.pt-BR.md) · [Español (Latinoamérica)](0006-where-the-template-docs-live.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 8 (documentation and template)

## Context

This repository is two things: the owner's resume and a template for anyone else's. The README at
its root is the GitHub profile of the owner, written by `cv build` from `data.yml` in three
languages; any hand edit is gone at the next build. The guide on how to use the template, and the
rest of the documentation, need another home, one that a visitor of the profile can still find.

## Options

- **A handwritten section in the README**, kept by the generator. It mixes a manual with a resume
  on the profile page, and the generator would have to carry text it does not own.
- **One `TEMPLATE.md` at the root**, in three languages. Easy to find in the file list, but three more
  files at the root of a profile repository, apart from the rest of the docs.
- **`docs/template.md`**, in three languages, next to the other pages, the same name the owner's
  other template repositories use; shown on the site as a page of its own; linked from one line
  that the generator writes in every README.

## Decision

`docs/template.md` and its translations. `site/prepare.mjs` turns it into the page `template/` of
the site, in the language of each page (links to other files go to GitHub). `cv build` ends every
profile README with one localized line, "This resume is built as code. Make yours from this
repository.", linking that doc on GitHub in the language of the README (`src/cv/readme.py`). The
index of the documentation is `docs/README.md`.

## Consequences

- The profile stays a resume, with one quiet line at its end.
- The guide is written once per language and shown in two places, with no copy to get old.
- `docs/` is trilingual like the rest; `scripts/check_docs.py` requires the translations.
