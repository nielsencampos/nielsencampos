# ADR 0007: the explanations of the topics

**English** · [Português (Brasil)](0007-topic-explanations.pt-BR.md) · [Español (Latinoamérica)](0007-topic-explanations.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: after 8 (topics)

## Context

Each topic of the resume (Snowflake, Data Quality, Mentoring...) gets an explanation of one to
three paragraphs: accurate general knowledge, not in the owner's words, for the owner to study
from and for a reader to see that the owner knows the subject, with the product's logo when it has
one. Until now a topic could carry a one-line `explain` in `data.yml`, translated in
`data.<lang>.yml`. But an explanation is not personal data: it is the same for anybody, it is long,
it needs review like any text of the repository, and a resume made from the template can reuse it.

## Options

- **Keep `explain` in `data.yml`.** Private, gitignored and untested text for something public;
  three paragraphs in a YAML field, translated key by key.
- **Files in `topics/`, read by the site directly.** Public and reviewed, but the site would build
  a page from the repository at its current commit and not from the build of the version, and it
  would need its own copy of the rule that turns a topic into a file name.
- **Files in `topics/`, copied by `cv build` into `content/`.** Public and reviewed; the site stays
  made from `content/` only, like every other page of the resume.

## Decision

The last one. `topics/<slug>.md` in the main language and `topics/<slug>.<lang>.md` in the others,
each a front matter (`topic`, as in `data.yml`; `logo`, in the main file only; `links` to learn
more) and one to three paragraphs. `cv.topics.slug` is the only function that names a file.
There is no `Topic.explain` anymore, nor its translation keys. For every topic of the data, the
build writes `content/<lang>/topics/<slug>.json` and copies its logo to `content/logos/`; each
topic in the JSON of the resume carries its `slug` (content format 3).
`site/prepare.mjs` makes the page `topics/<slug>/` from it, linked from `topics/`.

Validation warns when a topic has no explanation in a language, and `--strict` (CI, on the
example, and every build) makes it an error; a file that is there but wrong (another topic, more
than three paragraphs, a missing logo) is always an error. LanguageTool checks `topics/*.md` in
the three languages.

The logos are SVG files kept in `topics/logos/`, listed in its `NOTICE`: brands from Simple
Icons (CC0, each in its brand color), and a neutral Lucide icon (ISC) for the brands Simple Icons
does not carry (Microsoft, AWS, dbt) and for abstract topics. They only identify the product next
to its name, and the pages with logos say that they are trademarks of their owners.

## Consequences

- The explanations are reviewed in pull requests, checked for grammar and shared with anybody who
  uses the template; `data.yml` keeps only what is about the owner.
- `content/` holds a copy of each explanation used: the version of the site shows the text of its
  build.
- A new topic blocks the build until it is explained in every language; the `cv-explain` skill
  drafts the three files for review.
