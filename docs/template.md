# Make your own resume from this repository

**English** · [Português (Brasil)](template.pt-BR.md) · [Español (Latinoamérica)](template.es-419.md)

<p align="center">
  <img src="../assets/logo-wordmark.svg" alt="resume as code: one private file, four outputs: PDF, site, README, LinkedIn" width="480">
</p>

This repository is a resume written as code. One private file, `data.yml`, holds everything about
you; `cv build` turns it into four public outputs that always agree with each other: the PDF, a
site on GitHub Pages, the profile README of GitHub and the texts to paste into LinkedIn. The code
names no owner, so the same repository works for anyone. This page is how to make it yours.

## What you need

- [uv](https://docs.astral.sh/uv/) (it installs the right Python by itself) and git.
- Pango, for the PDF: present on most Linux desktops; `brew install pango` on macOS. See
  [pdf.md](pdf.md#requirements).
- The [GitHub CLI](https://cli.github.com/) (`gh`), logged in, to publish a release.
- Node, only to see the site on your computer: the version of `engines` in `site/package.json`.

## 1. Your own repository

On GitHub, **Use this template** (or fork, or clone and push to a new repository). For the README to
show on your GitHub profile, name the repository exactly as your user: `<user>/<user>`.

```bash
git clone https://github.com/<user>/<user>.git
cd <user>
uv sync
uv run pre-commit install
```

What came with the copy and is not yours:

- [ ] `README.md`, `README.pt-BR.md`, `README.es-419.md` and `content/` are the previous owner's
      resume: your first `cv build` replaces all of them.
- [ ] `assets/photo.png`, if there is one: replace it with yours, or delete it (the site then shows
      `assets/example-photo.png`).
- [ ] `LICENSE`: put your name on the copyright line.
- [ ] `SECURITY.md` and its translations send people to GitHub's private vulnerability reporting:
      turn it on in the repository's security settings, or write a contact there.
- [ ] `docs/adr/` tells why this project is made the way it is. Keep it, or delete it.

## 2. Your data

```bash
cp example_data.yml data.yml
cp example_data.pt-BR.yml data.pt-BR.yml
cp example_data.es-419.yml data.es-419.yml
```

`data.yml`, `data.pt-BR.yml` and `data.es-419.yml` are in `.gitignore`: they never leave your
computer. Replace everything in them with your own; the comments at the top of
`example_data.yml` explain each field. In short:

| Block | What |
|---|---|
| `settings` | your timezone (an IANA name, for the version tag) and `forbidden_terms`, names that must never appear anywhere |
| `identity` | who you are: the public fields and the private ones, such as e-mail, phone, address and birth date (see [the privacy model](#the-privacy-model)) |
| `summary` | one summary per size: `short`, `medium`, `extended` |
| `experience`, `projects` | each with an `id` and bullets; each bullet with its `sizes` and `tags` |
| `education`, `certifications`, `languages`, `skills`, `content`, `interests`, `topics` | the rest of the resume |
| `linkedin` | the About of LinkedIn, as you want it written |

Three rules hold for every item:

- **`id`** is short, lowercase and with hyphens (`acme-senior`), and it does not change: the
  translations and the names of the LinkedIn files use it.
- **`sizes`**: `short` is a cut of `medium`, and `medium` of `extended`. An item in `short` lists
  all three; one in `medium` lists `medium` and `extended`.
- **`todo`**: an open question about an item, such as a missing number. While there is one, the
  build stops and says where.

Each topic also needs its explanation in `topics/`, in every language: public files of general
knowledge, not data, with the product's logo when it has one. Many are already there; for a new
one, the `/cv-explain` skill drafts the three files ([ADR 0007](adr/0007-topic-explanations.md)).

The photo is public: put it in `assets/photo.png` and set `identity.photo: assets/photo.png`.

### Translations

`data.yml` is written in the first language of `cv.toml`. Each other language has its own file,
`data.<lang>.yml`, with the same texts keyed by the ids of the items, in the same nesting.
Names (companies, schools, products, technologies) are written once, in `data.yml`, and are not
translated. Of the address, only the country of the public location is translated
(`identity.address.country`); the city and the state are names, written as in `data.yml`.
A country of `birthplace` or `other_citizenships` that differs from it is translated under its name as
typed in `data.yml` (`identity.countries.Italy: Itália`); only `--show nationality` writes it.

```yaml
experience:
  acme-senior:
    title: Engenheira de Dados Sênior
    bullets:
      migration: Migrei 120 relatórios ...
```

A name that is really a description may be translated too, if you want: the company of an experience
and a skill, by its name as typed in `data.yml`. Without it, they stay as in `data.yml`.

```yaml
experience:
  freelance:
    company: Autônomo
skills:
  AI agents: agentes de IA
```

## 3. The settings: `cv.toml`

`cv.toml` is committed: it holds the choices of the project, not your data.

| Setting | What |
|---|---|
| `languages` | the languages of every output; the first one is the main language and the root of the site. Each language needs its words in `src/cv/labels.py` |
| `linkedin_languages` | the languages of the LinkedIn texts, among `languages` (`["en"]` for a profile in English only); without it, every language |
| `lookback_years` | dated experience only if it ends within this many years of the build |
| `tz_suffix` | how the timezone of the version tag (`YYYYMMDD.HHMMSS.TZ`) is written: `abbr` (BRT), `name` or `offset` |

To have only one language, write `languages = ["en"]`: no translation file is then needed.

## 4. Check and build

```bash
uv run cv validate            # the schema, the rules between items and the translations
uv run cv validate --strict   # a missing translation is an error, not a warning
uv run cv build               # asks for the size, the language, the tags and what to show
```

`cv build` with no option writes the public outputs (`content/`, the READMEs and the public PDFs
in `build/release/`) and asks which resume you want for yourself. With options, it asks nothing:

```bash
uv run cv build --size short --tags backend --lang en --show email,phone
```

`--show` adds private fields to that one PDF, in `build/` (never committed): `email`, `phone`,
`address`, `address-full`, `age`, `nationality`, `photo`, `education-dates`, `grade`. Without it,
the PDF has nothing that the site does not have. `short` must fit in one A4 page and `medium` in
two: a longer one is not written, and the fix is fewer words, never a smaller font. See
[pdf.md](pdf.md).

## 5. LinkedIn

`cv build` writes the texts of LinkedIn in `content/<lang>/linkedin/`, one file per field
(headline, About, each experience, project, featured item, education, certification, skills,
languages and interests), within LinkedIn's limits. They are an exact mirror of the `extended`
resume: paste them as they are. An item with `linkedin: false` stays off, and so does a topic
whose only evidence is in such an item. See [content.md](content.md).

They are written, and their limits checked, only in the languages of `linkedin_languages` in
`cv.toml` (every language when it is not set). A language without LinkedIn texts needs no
translation of `linkedin.about`.

For the profile's look, `uv run python scripts/brand.py` makes, from the public fields only, the
LinkedIn background (1584 × 396), a 1280 × 640 card for GitHub's social preview and other networks, and
your photo on a dark blue background (`photo-blue.jpg`), in `build/brand/`. Upload them by hand.

## 6. The site

The site is made only from `content/`, in every language of `cv.toml`, and published by GitHub
Actions. Commit `content/` and the READMEs, push to `main`, then follow the checklist of
[site.md](site.md#what-you-do-on-github-once) (Pages source, environment). To see it first:

```bash
npm ci --prefix site
npm run build --prefix site    # or `npm run example --prefix site`, from the example data
```

## 7. A release

A release tags what `main` already has and commits nothing: first merge `content/` and the READMEs
of your last build into `main` through a pull request. Then, on an up-to-date `main`:

```bash
uv run cv release --dry-run   # builds and checks, changes nothing
uv run cv release             # asks, then tags, pushes the tag, publishes, deletes older releases
```

A release is a version of your resume: a tag named after the moment of the build
(`20261217.081100.BRT`) and a GitHub release with the public PDFs. The site and the README link the
PDFs of the latest release, the only one kept, so until the first one those links give 404. See
[release.md](release.md).

## The privacy model

| | Where it is | Public |
|---|---|---|
| Name, headline, tagline, pitch, work mode, photo, links, and the city, state and country of the address | `data.yml` → `content/`, the READMEs, the site, the public PDFs | yes |
| E-mail, phone, street, number, neighborhood, postal code, birth date, birthplace, other citizenships | `data.yml` only; in a PDF of `build/` when you ask with `--show` | never |
| `settings.forbidden_terms` | `data.yml` only | never, not even the list |
| `data.yml`, `data.<lang>.yml` | your computer | never: `.gitignore`, and CI never needs them |

- What is public is a fixed list in the code (`PUBLIC_IDENTITY_FIELDS` in `src/cv/schema.py`), not
  a choice in `data.yml`: the build has no way to copy any other field to `content/`.
- Everything is built on your computer. CI only validates the example data and publishes what you
  committed ([ADR 0004](adr/0004-generation-is-local.md)).
- **The leak test**, `uv run cv leak`, runs on every commit (pre-commit hook), in CI and inside
  `cv release`. On your computer it looks for your private values, in any format, and your
  forbidden terms in every committed file and public PDF; in CI, for anything shaped like an
  e-mail address, a phone number or a postal code. See [leak.md](leak.md).
- Never paste `data.yml` into an issue, a pull request or a chat with an AI assistant.

## Going further

- [The documentation](README.md): every page and the decisions behind them.
- [CONTRIBUTING.md](../CONTRIBUTING.md): the checks to run before a pull request.
