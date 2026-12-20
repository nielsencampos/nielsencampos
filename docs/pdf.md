# The PDF

**English** · [Português (Brasil)](pdf.pt-BR.md) · [Español (Latinoamérica)](pdf.es-419.md)

`cv build` writes two kinds of PDF, both from the selection of `src/cv/select.py` and the template
`src/cv/templates/` (Jinja2 + WeasyPrint, see [ADR 0001](adr/0001-pdf-engine.md)):

| Path | What | Committed |
|---|---|---|
| `build/release/cv-<size>.<lang>.pdf` | public: every language and size, no tags, no `--show` field, no photo. Attached to the release of each version; the site and the README link them through the latest release. | no: release assets only |
| `build/cv-<size>[-<tags>].<lang>.pdf` | the resume asked for, with the `--show` fields | no (`build/` is gitignored) |

```
cv build --size short|medium|extended [--tags fde,backend] [--lang en|pt-BR|es-419]
         [--show email,phone,address,address-full,age,nationality,photo,education-dates,grade]
```

With no `--size`, and in a terminal, `cv build` asks for the size, the language, the tags and what
to show (Enter takes the default in brackets; `none` is an empty list). Options given on the command
line are not asked again.

## `--show`

Without `--show` the PDF has nothing that `content/` does not have. Each option adds exactly one
field (`src/cv/private.py`):

| Option | Adds |
|---|---|
| `email` | the e-mail, as a `mailto:` link |
| `phone` | the phone, from E.164 in the international format of its country (`+55 11 98765-4321`, `+1 555-555-0123`); as stored when the number cannot be read |
| `address` | the neighborhood before city, state and country; street, number, complement and postal code stay hidden |
| `address-full` | the whole address, in the order of its country (Brazil, United States, or a generic order), postal code formatted per country (`06000-000`, `62701-1234`) |
| `age` | the age on the build date, computed from `birth_date` |
| `nationality` | the country of `birthplace` plus `other_citizenships`. In a translated resume, a country equal to `identity.address.country` uses the translation of that field; any other country uses `identity.countries.<country>` of the translation file |
| `photo` | `identity.photo` (relative to the folder of `data.yml`) at the top right. Off by default: many international jobs and ATS prefer none |
| `education-dates` | the start and end of each degree (never the graduation year otherwise) |
| `grade` | the grade of each degree that has one |

## Layout

- A4, one column for the body, standard section titles (Summary, Experience, Projects, Skills,
  Education, Certifications, Languages; Content and Interests in the longer sizes), real
  selectable text, clickable links, tagged PDF (PDF/UA-1). Skills in two columns, each line a whole
  `Group: a, b`.
- Inter, bundled in `assets/fonts/` (OFL, `assets/fonts/OFL.txt`); an installed Inter otherwise.
- Footer: the version tag and `page/pages`. The tag comes from `cv.version.tag()`:
  `YYYYMMDD.HHMMSS.TZ`, the moment of the build (see `docs/release.md`).
- A page may break inside an entry, never inside a bullet, nor between an entry's title row and its
  first bullet.

## Page budgets

`short` fits in 1 A4 page, `medium` in 2, `extended` has no limit. A PDF over its budget is not
written: the build stops with, for example,
`short (en): 2 pages, over its budget of 1. Cut words or move bullets to extended; the font and the
margins do not shrink.` The budget holds for the public PDFs and for the ones with `--show` (the
extra lines count too).

## Requirements

WeasyPrint needs Pango from the system: present on most Linux desktops and on GitHub's Ubuntu
runners (`apt install libpango-1.0-0 libpangoft2-1.0-0` otherwise); `brew install pango` on macOS.
