# Contributing

**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español (Latinoamérica)](CONTRIBUTING.es-419.md)

Thanks for your interest in contributing to this project!

## What this repository takes

This repository is two things at once: a template, the code that builds a resume, and one resume
built with it, Nielsen's. Contributions go to the template:

- a bug in it: the build, the PDF, the site, the checks or the docs breaking for your resume;
- a leak: anything private reaching a public file (report it privately, see [SECURITY](SECURITY.md));
- an idea that makes it better for everyone's resume.

Suggestions for Nielsen's own resume are politely declined: it already has a `/cv-review` skill
and a very attached owner. Thanks for caring, though. A pull request that edits `content/` or the
profile README by hand would be overwritten by the next build anyway: both are generated.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/<your-username>/nielsencampos.git
   cd nielsencampos
   ```
3. Install [uv](https://docs.astral.sh/uv/), sync dependencies and install the Git hooks (once):
   ```bash
   uv sync
   uv run pre-commit install
   ```
4. Work on the fictitious data, never on real data:
   ```bash
   uv run cv validate --data example_data.yml --strict
   uv run cv build --data example_data.yml --out /tmp/cv --size medium
   ```

## Your own data stays private

`data.yml` and its translations (`data.pt-BR.yml`, `data.es-419.yml`) are in `.gitignore` and must
never be committed, pasted into an issue or a pull request, or shown to an AI assistant. Tests,
examples and bug reports use `example_data.yml`. Only the public output of the build is committed:
`content/` and the profile READMEs.

The Claude Code skills in `.claude/skills/` are the one exception, and only when you choose it:
`/cv-write` (bullets as skill + measurable result), `/cv-review` (a ranked list of what to fix,
changes nothing), `/cv-tailor` (the variant for a job post, without untrue keywords),
`/cv-translate` (`pt-BR` and `es-419`) and `/cv-release` (every check, then the release only after your
yes) read your `data.yml` in your own session, so the assistant sees what they read. They never
print the private `identity` fields, never invent a number and never copy your data into a commit,
an issue or a pull request. A missing number becomes a `todo:`, which blocks the build.
`/cv-explain` drafts the explanation of a topic, or of the items of a job post, in `topics/` in
the three languages: general knowledge checked against the official docs, never your data. It does
not open `data.yml`; it only suggests the `topics` entry and its evidence for you to add.

## Making Changes

- Branch off `main` for your change; keep commits focused on one logical change each.
- Before opening a pull request, run the checks CI runs:
  ```bash
  uv run pre-commit run --all-files    # file hygiene, ruff, ruff format, pyright, codespell, leak test
  uv run pytest --cov                  # tests, with branch coverage (fails under 97%)
  uv run python scripts/check_docs.py  # links, anchors and the same structure in every language
  ```
- **The leak test** (`uv run cv leak`, also a pre-commit hook and a CI step) scans every committed
  file and the public PDFs in `build/release/`. Where `data.yml` exists, it looks for its private
  values (e-mail, phone in any format, street, postal code, birth date) and its
  `settings.forbidden_terms`; everywhere, CI included, for anything shaped like an e-mail address,
  a phone number or a Brazilian or US postal code. A few fictitious values are allowed, in example
  files, tests, code and docs only: see `ALLOWED` in `src/cv/leak.py`. In a test that needs a
  real-looking value, put it together at run time (as `tests/test_leak.py` does) rather than
  widening the list.
- **Grammar and spelling** of the docs in their three languages, and of `content/`, are checked by
  [LanguageTool](https://languagetool.org/) in CI. To run it locally you need Java 17 or newer; the
  script downloads LanguageTool (about 400 MB) into `.cache/` once:
  ```bash
  scripts/languagetool.sh --background
  uv run python scripts/check_text.py
  ```
  Add a word to `scripts/text_check.toml` only when LanguageTool is wrong, never to hide a real
  error.
- If you change the schema, update `example_data.yml` and its two translation files in the same
  pull request, so the example keeps passing `cv validate --strict`.
- Docs are in three languages: English (the main one), Brazilian Portuguese (`*.pt-BR.md`) and
  Latin American Spanish (`*.es-419.md`), for README, CONTRIBUTING, CODE_OF_CONDUCT and SECURITY.
  Change all three versions in the same pull request.

## Submitting a Pull Request

1. Push your branch and open a pull request against `main`.
2. Describe what changed, why, and how you tested it.
3. CI must pass before a PR is merged.

## Reporting Bugs or Suggesting Features

Use the issue templates — Bug report or Feature request — when opening an issue.
