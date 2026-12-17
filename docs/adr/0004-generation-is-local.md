# ADR 0004: generation is local

**English** · [Português (Brasil)](0004-generation-is-local.pt-BR.md) · [Español (Latinoamérica)](0004-generation-is-local.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 2 (the selection and the public content)

## Context

`data.yml` holds the e-mail, the phone, the address, the birth date and the names that must never
be written. The public outputs (the site, the README, the LinkedIn texts, the public PDFs) are
made from it. Something has to run `cv build` with the real data, and whatever runs it sees all of
it.

## Options

- **In CI, with the data in a secret.** A GitHub secret holds `data.yml` (or its encrypted copy),
  and a workflow builds and commits the outputs. Everything is automatic, but the real data is in
  the hands of every workflow, every action it uses and every log it writes; a mistake in a step,
  or a compromised action, publishes it.
- **In a private repository** that builds and pushes to the public one. The data is versioned, at
  the cost of two repositories and a token that writes into the public one.
- **On the owner's computer.** `cv build` runs where `data.yml` is, and only its public output is
  committed.

## Decision

Generation is local. `data.yml` and its translations are in `.gitignore`, never in git, never in
CI. `cv build` writes the public output (`content/`, the profile READMEs and the public PDFs in
`build/release/`) on the owner's computer; only `content/` and the READMEs are committed.

CI never builds from real data. It checks the code and the example (`cv validate --strict` and a
build of `example_data.yml`), runs the generic leak test on every committed file, and builds the
site from the committed `content/`, or from the example when there is none.

## Consequences

- The real data cannot leak through CI: CI never has it.
- Nothing is automatic: a change of the resume is a `cv build` and a commit. `cv release` does the
  rest in one command.
- The leak test has two forms: the personal one, with the real values, runs where they are (the
  pre-commit hook and `cv release`); the generic one, by shape, runs everywhere.
- A backup of `data.yml` is the owner's job; git does not keep it.
