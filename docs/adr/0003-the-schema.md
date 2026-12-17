# ADR 0003: the schema of data.yml

**English** · [Português (Brasil)](0003-the-schema.pt-BR.md) · [Español (Latinoamérica)](0003-the-schema.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 1 (the schema)

## Context

`data.yml` is the one source of every output, written by hand by a person who is not always a
programmer, in three languages. A mistake in it must stop the build with a message that says where
and what, before anything is written; a field with a typo in its name must not be silently ignored.
The same file is the input of the leak test, so what is public and what is not has to be known
without asking the file.

## Options

- **Pydantic models** in Python, next to the code that uses them: types, defaults, validators and
  error paths for free; pyright reads them.
- **JSON Schema** checked on the YAML: language-neutral and editor-friendly, but the rules between
  items (unique ids, sizes, the evidence of a topic) would still be code, written apart from it.
- **Plain dataclasses** with handwritten checks: no dependency, and every message to write by hand.

And, for the translations:

- **Inline**: `title: {en: ..., pt-BR: ...}` in each item. One file, but every item triples, and a
  person writing in one language reads past the other two.
- **Separate files**: `data.<lang>.yml`, the same texts keyed by the ids of the items.

## Decision

Pydantic (`src/cv/schema.py`), with these rules:

- **Unknown fields are an error** (`extra="forbid"`) and the models are frozen.
- **Every item has an `id`**: lowercase with hyphens, unique in its section, never changed. The
  translations and the names of the LinkedIn files are keyed by it, so reordering or rewording an
  item breaks nothing.
- **Sizes nest**: `short` is a cut of `medium`, and `medium` of `extended`. An item lists the
  smallest size it is in and every larger one (`[medium, extended]`); anything else is an error that
  says which list to write. The pages of a size are then never missing what a smaller one has.
- **Tags** are a fixed list (`architect`, `fde`, `backend`, `analytics`), so a typo cannot create a
  new variant.
- **`todo`** marks an open question, such as a missing number; it blocks the build.
- **What is public is in the code**: `PUBLIC_IDENTITY_FIELDS` and `PUBLIC_ADDRESS_FIELDS`. The
  public resume is built from a `PublicIdentity` that has no field for anything else.
- Rules that compare items (forbidden terms, the evidence of topics) are in `src/cv/checks.py`;
  they run after the schema accepts the file.

Translations are **separate files**, `data.<lang>.yml` (`src/cv/i18n.py`): the main file is
written in the first language of `cv.toml`, and each translation has the same nesting, by id.
Names (companies, schools, products, technologies) are not translated. A text missing from a
translation is a warning (an error with `cv validate --strict`); a key the main file does not have
is always an error, since it means an id was renamed.

## Consequences

- One more dependency at run time, Pydantic, already used by most Python tools.
- Every error names the field by the ids on its path
  (`experience[acme-senior].bullets[migration].sizes`) and says what is wrong.
- A new field is one line in a model plus `example_data.yml` and its translations, which CI
  validates with `--strict`.
- Renaming an id means renaming it in every translation too; `cv validate` lists each one left
  behind.
