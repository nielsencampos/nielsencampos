# content/: the public output of the build

**English** · [Português (Brasil)](content.pt-BR.md) · [Español (Latinoamérica)](content.es-419.md)

`cv build` writes everything public into `content/` (plus the profile READMEs at the root). It is
the only generated data that is committed, the input of the site (see [site.md](site.md)), and what the leak test
scans. It is emptied and rewritten on every build, so never edit it by hand: change `data.yml`.

```
content/
  <lang>/                  one folder per language of cv.toml: en, pt-BR, es-419
    short.json             the resume in each size, channel "site", no tags
    medium.json
    extended.json
    labels.json            the words of the generator in this language (src/cv/labels.py), for the site
    linkedin/              the LinkedIn texts, an exact mirror of extended; only in the
                           languages of linkedin_languages (cv.toml)
      headline.txt
      about.txt            pitch + linkedin.about + generated Topics block
      experience-NN-<id>.txt
      project-NN-<id>.txt
      featured-NN-<id>.txt the content channel items
      education-NN-<id>.txt
      certification-NN-<id>.txt
      skills.txt           one per line
      languages.txt
      interests.txt
    topics/<slug>.json     the explanation of each topic of the data, copied from topics/ (cv.topics)
  logos/<file>.svg         the logos of those topics, from topics/logos/
  languages.json           the languages of cv.toml, in its order (the first is the main one), for the site
README.md                  short, main language, links to the others and to the public PDFs
README.<lang>.md           short, one per other language
```

`NN` keeps LinkedIn's order (most recent first, as in `data.yml`).

## The JSON

JSON, because the site (Astro) reads it natively. Each file is one `Resume` from
`src/cv/select.py`, plus `"format"`, bumped when the shape changes:

| Key | What |
|---|---|
| `format` | shape version (4) |
| `version` | the version tag of the build (`cv.version.tag()`), shown in the footer of the site |
| `lang`, `size`, `tags`, `channel`, `build_date` | how it was selected |
| `identity` | exactly the public fields: `name`, `headline`, `tagline`, `pitch`, `work_mode`, `photo`, `links`, and `location` ("City, State, Country · Remote", derived from the address) |
| `summary` | the summary of this size |
| `experience` | in the lookback window, with `start`, `end` and `dates` already written in the language; `bullets` of this size and tags |
| `projects` | only those with a bullet of this size and tags |
| `education` | without dates or grade (those are PDF `--show` options) |
| `certifications` | with `expired`, computed on `build_date`: after the month of `valid_through`, or from that month on with `lapsed: true` |
| `languages`, `skills`, `content`, `interests`, `topics` | `topics` keep their `tier` and get the `slug` of their explanation |
| `linkedin_about` | the About as written, without pitch or Topics; `null` in a language not in `linkedin_languages` |

Nothing else from `identity` can reach these files: `PublicIdentity` has no field for it.

## What is not here

- The public PDFs: `build/release/cv-<size>.<lang>.pdf`, one per size and language, with no tags, no
  `--show` field and no photo. They are gitignored and attached to the release of each version, so
  the repository keeps no binaries; the site and the README link them through the latest release
  (`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`, with
  owner and repository from `GITHUB_REPOSITORY` or the `origin` remote, never written in the code).
  See `docs/pdf.md`.

- `build/cv-<size>[-<tags>].<lang>.json` and `.pdf`: the resume asked for with `--size`, `--tags`,
  `--lang` and `--show`. The JSON is the selection; the PDF adds the `--show` fields. `build/` is
  gitignored.
- Private fields (`--show`): only in the PDFs of `build/`, never in `content/`. See `docs/pdf.md`.
