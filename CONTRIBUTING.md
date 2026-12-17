# Contributing

**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español (Latinoamérica)](CONTRIBUTING.es-419.md)

Thanks for your interest in contributing to this project!

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/<your-username>/nielsencampos.git
   cd nielsencampos
   ```
3. Install [uv](https://docs.astral.sh/uv/) and sync dependencies:
   ```bash
   uv sync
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

## Making Changes

- Branch off `main` for your change; keep commits focused on one logical change each.
- Before opening a pull request, run the checks CI runs:
  ```bash
  uv run pytest --cov        # tests, with branch coverage (fails under 97%)
  uv run ruff check .        # lint
  uv run ruff format --check .
  uv run pyright             # types
  uv run codespell           # English spelling
  ```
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
