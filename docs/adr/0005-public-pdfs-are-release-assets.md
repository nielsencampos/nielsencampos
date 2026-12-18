# ADR 0005: the public PDFs are release assets

**English** · [Português (Brasil)](0005-public-pdfs-are-release-assets.pt-BR.md) · [Español (Latinoamérica)](0005-public-pdfs-are-release-assets.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 4 (the site) and 5 (releases)

## Context

The site and the README offer the resume as a PDF, in every size and language: nine files for
three languages. They are public, but they are built locally ([ADR 0004](0004-generation-is-local.md)),
and every build changes them (the version tag is in the footer).

## Options

- **Commit them** (`content/` or `assets/`). Simple links, but nine binaries rewritten on every
  build: the history grows with copies nobody diffs, and a PDF that ever held a mistake stays in the
  history even after it is fixed.
- **Build them in CI** from `content/`. Nothing binary in git, but CI would need the PDF template,
  the fonts and Pango, and a second way to build the same file.
- **Attach them to a GitHub release.** Each version gets its PDFs as assets, and GitHub serves the
  newest ones at a fixed address.

## Decision

Release assets. `cv build` writes them in `build/release/cv-<size>.<lang>.pdf` (gitignored), and
`cv release` creates the tag and the release with them. The site and the README link
`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`, with the
owner and the repository read from `GITHUB_REPOSITORY` or the `origin` remote, never written in
the code.

## Consequences

- No binary in git, and a PDF can be withdrawn by deleting its release.
- Every version keeps its own PDFs next to its tag.
- Until the first release the PDF links give 404, and a release is what updates them.
- The links follow the repository: a copy made from the template points to its own releases with
  no change.
