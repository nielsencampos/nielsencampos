---
name: cv-review
description: >
  Review the owner's data.yml (and its pt-BR and es-419 translations) against
  the content rules of this resume-as-code repo: bullets without a measurable
  result, generic or AI-fluff phrasing, invented-sounding claims, forbidden
  terms, topics without evidence, sizes and tags
  coverage per job type, and the page budget of each size (it builds into a
  temporary folder and counts the pages). Outputs a ranked list and changes
  nothing. Use for "review my resume", "check my data.yml", "is my CV ready",
  "what is missing in my resume", /cv-review.
---

Review the data like the recruiter who reads the PDF for ten seconds, the
hiring manager who asks "how do you know?", and the owner who will be
embarrassed if a former client's name shows up. This is a report: it lists
problems and changes nothing (no edit to `data.yml`, no commit, no build
outside a temporary folder).

## Privacy first

- Read `data.yml`, `data.pt-BR.yml` and `data.es-419.yml` only because the
  owner runs this skill in their own session. Never read backups or other
  copies (`data.old.yml`, `*.bak`, anything else named `data*`).
- Read from the line `summary:` on, plus the public fields of `identity`
  (`name`, `headline`, `tagline`, `pitch`, `work_mode`, `links`). The other
  `identity` fields are checked by `cv leak` and `cv validate`, never by
  reading them: never print, quote or summarize them.
- `settings.forbidden_terms` may be read to check the texts, but never print
  a term: point at it as "forbidden term #N", as `cv leak` does.
- Quote only the bullet or line a finding is about. Never copy the data into
  a commit, an issue, a pull request or a file in the repository.
- No `data.yml` here: say so, and review `example_data.yml` only if the user
  asks.

## 1. Run the checks

Run these and keep their output; each problem becomes a finding below.

```bash
uv run cv validate --strict
uv run cv leak
```

`cv validate --strict` checks the schema, forbidden terms (translations
included), topics without evidence, todos and
missing translations. `cv leak` checks every committed file and the public
PDFs for private values.

Then build each size into a temporary folder (never into the repository, so
`content/` and the READMEs do not change) and count the pages:

```bash
OUT=$(mktemp -d)
for size in short medium extended; do uv run cv build --size "$size" --out "$OUT" || break; done
uv run python -c 'import sys; from pypdf import PdfReader; [print(len(PdfReader(p).pages), p) for p in sys.argv[1:]]' "$OUT"/build/release/*.pdf "$OUT"/build/*.pdf
rm -rf "$OUT"
```

Budgets (`src/cv/pdf.py`): `short` 1 page, `medium` 2, `extended` no limit.
A build over budget stops with the size, the language and the page count:
that is a finding too. A build stopped by a `todo` or a missing translation
cannot count pages: report the blocker and the sizes left unchecked. If the
user prints with `--show` (e-mail, phone, address...), ask which options and
add them to the loop: those lines count against the budget as well.

## 2. Read every text against the content rules

For each bullet of `experience` and `projects`, the summaries, the headline,
the pitch, `linkedin.about`, the interests and the `content` descriptions:

1. **No measurable result:** a bullet with no number or concrete outcome
   (time, count, percentage, size, speed, duration, a before → after).
   "Worked on data pipelines" fails; "Cut pipeline failures by 40% in 6
   months" passes.
2. **Technology before product:** the bullet opens with the stack ("Used
   Spark to...") instead of what the business got.
3. **Generic or AI-fluff phrasing:** "responsible for", "worked on",
   "helped with", "various", "leveraged", "spearheaded", "cutting-edge",
   "passionate", "results-driven", "robust", "seamless", "AI-powered" with no
   result. AI claims that no bullet backs with a result.
4. **Sounds inflated:** an adjective the result does not prove
   ("significantly", "massive", "world-class"), "led" with no team or scope,
   a round number that reads like an estimate. Do not judge if it is true
   (only the owner knows): ask.
5. **Keywords:** abbreviations or internal names a job post would not use
   ("DLT" where posts write "Delta Live Tables"; "k8s" for "Kubernetes").
6. **Repeats:** two bullets that say the same thing in one item, or the same
   number claimed in two places with different values.
7. **Translations:** a pt-BR or es-419 text whose numbers, names or dates
   differ from the English one, or a name that was translated (company,
   product, technology; not a description, such as "AI agents").
8. **Third person:** a text that speaks of the owner as someone else, in any
   language: "plays keys" (should be "play keys"), `Migrou` (`Migrei`),
   `Migró` (`Migré`). Check every verb of the owner in the sentence. A verb
   with another subject (a team "que construiu") and a noun-phrase bullet are
   fine.

## 3. Sizes and tags coverage

Count the bullets per size and tag, and find the jobs a tagged resume would
show empty:

```bash
uv run python - <<'EOF'
from pathlib import Path
from typing import get_args
from cv.load import load_data
from cv.schema import SIZES, Tag
data = load_data(Path("data.yml"))
for size in SIZES:
    for tag in get_args(Tag):
        hits = [w for w, b in data.all_bullets() if size in b.sizes and tag in b.tags]
        empty = [e.id for e in data.experience if not any(size in b.sizes and tag in b.tags for b in e.bullets)]
        print(f"{size:8} {tag:9} {len(hits):3} bullet(s); experience with none: {', '.join(empty) or '-'}")
EOF
```

Findings: a tag with no `short` bullet (that variant has no proof on page
one), a recent experience with no bullet for a tag (it shows as a bare
title), a tag on most bullets (it no longer selects anything), a bullet in
`short` that is weaker than one left in `medium`.

## 4. Output

Very simple English (or the user's language), short sentences. Start with
`State:` one line: `cv validate --strict` errors and warnings, `cv leak`
findings, and the pages of each size and language, as a small table:

| Size | en | pt-BR | es-419 | Budget |
|---|---|---|---|---|

Then one ranked, numbered list, most serious first:

1. **Blocks a release:** leak finding, forbidden term, `cv validate` error,
   todo, missing translation, size over its page budget.
2. **Untrue or unproven:** topic without evidence,
   claim that sounds inflated, translation that changed a fact.
3. **Weak:** bullet without a measurable result, technology before product,
   generic phrasing, wrong keyword form, third person.
4. **Coverage:** tags and sizes gaps.

Each finding: where (`experience[acme].bullets[migration]`), the quoted
text (only that text), what is wrong in one sentence, and the fix: a
rewritten bullet when the facts are already in the data, or the question to
ask the owner when a number is missing (never a made-up number). End with
`Next:` the commands to run after the fixes, such as `/cv-write` for the weak
bullets and `/cv-translate` for missing or third-person translations.

Changes nothing.
