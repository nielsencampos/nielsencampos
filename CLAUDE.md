# Resume as code

One private `data.yml` builds four public outputs that always agree: the PDF, a trilingual site on
GitHub Pages (Astro Starlight), the GitHub profile README and the LinkedIn texts. The repository is
the owner's resume and a template for anyone's. [docs/README.md](docs/README.md) indexes the docs;
[docs/template.md](docs/template.md) is how to use the template; [docs/adr/](docs/adr/README.md)
holds the decisions. If something is unclear, or the code and the docs disagree, ask instead of
inventing. [docs/SESSION_PROMPT.md](docs/SESSION_PROMPT.md) is the prompt a contributor pastes at
the start of a session.

## Never read the real data

**Never open, read, print, grep, copy, summarize or diff `data.yml` or any `data*.yml` other than
`example_data*.yml`**, here or in `~/Downloads`: they hold the owner's e-mail, phone, address, date of
birth and the names that must never be written. Not even to "check a field". Work on
`example_data.yml`; when a task needs the real data, tell the user the command to run and let them
run it. Never put a real personal value in a test, a doc, a commit or a message: a test that needs
a real-looking value assembles it at run time (`tests/test_leak.py`).

## Stack

- Python 3.13 with uv (`src/cv/`): Pydantic schema, Jinja2 + WeasyPrint PDF (needs Pango), argparse
  CLI `cv`.
- `cv.toml`: project settings (languages, lookback, date format, version format). Committed.
- `site/`: Astro Starlight, made only from `content/` by `site/prepare.mjs`, plus the page
  `template/` from `docs/template*.md`. Node 26.15.0 (`engines`).
- `topics/`: the explanation of each topic, `<slug>.md` and `<slug>.<lang>.md` (`cv.topics`),
  general knowledge and public; logos in `topics/logos/` with their `NOTICE`. `cv build` copies
  those of the data's topics into `content/` ([ADR 0007](docs/adr/0007-topic-explanations.md)).
- CI (`.github/workflows/ci.yml`): pre-commit hooks, pytest, a build of the example, the generic leak
  test, LanguageTool and `check_docs.py`. `pages.yml` builds the site on PRs and deploys from
  `main`.

## Commands

```bash
uv sync && uv run pre-commit install                  # once
uv run cv validate --data example_data.yml --strict   # schema, cross-item rules, translations
uv run cv build --size medium --data example_data.yml --out /tmp/cv   # --out: never over the README
uv run cv leak                                        # every committed file and build/release/*.pdf
uv run cv release --dry-run                           # the owner's release, changes nothing
uv run pre-commit run --all-files                     # ruff, ruff format, pyright, codespell, leak
uv run pytest --cov                                   # fails under 97% branch coverage
uv run python scripts/check_docs.py                   # links, anchors, translations, structure
scripts/languagetool.sh --background && uv run python scripts/check_text.py   # pt-BR, es-419; Java 17+
npm ci --prefix site && npm run example --prefix site # the site from the example data
```

## Privacy

- Public is a fixed list in the code: `PUBLIC_IDENTITY_FIELDS` and `PUBLIC_ADDRESS_FIELDS` in
  `src/cv/schema.py` (name, headline, tagline, pitch, work mode, photo, links; city, state and
  country). The public resume uses `PublicIdentity`, which has no other field. Never widen these
  without the owner asking.
- Private fields appear only in a PDF of `build/` (gitignored), one by one, through `--show`.
- Generation is local ([ADR 0004](docs/adr/0004-generation-is-local.md)): no workflow ever gets
  real data. Public PDFs are release assets, never committed
  ([ADR 0005](docs/adr/0005-public-pdfs-are-release-assets.md)).
- `cv leak` must stay clean. Widen `ALLOWED` in `src/cv/leak.py` only for a value that can be
  nobody's (reserved domains, fiction phone ranges).

## Generated files: never edit by hand

- `README.md`, `README.pt-BR.md`, `README.es-419.md` at the root: the profile, from `src/cv/readme.py`.
  Template docs therefore live in `docs/` ([ADR 0006](docs/adr/0006-where-the-template-docs-live.md)).
- `content/`: from `cv build`.
- `src/cv/tz_table.json`: from `scripts/tz_table.py`.
- `site/src/content/docs/`, `site/public/`, `site/src/generated.json`: from `site/prepare.mjs`.

## Content rules (summary)

The owner's content follows rules the `cv-*` skills in `.claude/skills/` apply: each bullet is a
skill plus a measurable result (no number → `todo`, and ask); product before technology; only what
is true, nothing inflated; nothing generic; the owner's first person with no pronoun (`Migrated`,
`Migrei`, `Migré`), never the third; English first, with pt-BR and es-419; ATS-friendly;
dated experience within `lookback_years`, dates as month and year, no graduation year; `short`
fits 1 A4 page, `medium` 2, never by shrinking the font or the margins; `settings.forbidden_terms`
never appear anywhere. `/cv-explain` writes the explanations of the topics in `topics/` (1 to 3
paragraphs of accurate general knowledge, never in the owner's words or about the owner), and never
edits `data.yml`.

## How to work

- Small commits on a branch from an up-to-date `main`, one PR per piece of work; commit, push, tag
  or release only when asked. Add files by path; `data*.yml`, `build/` and `.env` never go in.
- Code, comments, commits and PRs in English. Every doc at the root (except this file and the
  generated READMEs) and every page of `docs/` has `.pt-BR.md` and `.es-419.md` versions with the
  same structure; change the three together.
- A schema change updates `example_data.yml` and both translations in the same PR.
- A word the build writes goes into `src/cv/labels.py` for every language; a word only the site
  writes into `site/words.mjs`.
- Pin exact versions (actions, tools, Node, npm packages); never `latest`.
- Reviews: the `ponytail-review` skill for a change, `ponytail-audit` for the whole repo.
