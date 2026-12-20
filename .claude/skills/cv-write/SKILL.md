---
name: cv-write
description: >
  Write or rewrite resume bullets in data.yml as skill + measurable result,
  product before technology, in the owner's voice, with nothing invented. When
  a number or fact is missing, asks for it and marks the item with todo: (which
  blocks the build) until it is answered. Suggests sizes and tags for each
  bullet. Use for "write a bullet", "rewrite this bullet", "improve my
  experience at X", "add this project to my resume", "this bullet is weak",
  /cv-write.
---

Write bullets like a recruiter who reads two hundred resumes a day and a
hiring manager who will ask "how do you know?" in the interview. Every bullet
answers both: what the person can do, and the result that proves it.

## Privacy first

- Read `data.yml` only because the owner runs this skill in their own session.
  Never read backups or other copies (`data.old.yml`, `*.bak`, anything not
  named `data.yml`, `data.pt-BR.yml` or `data.es-419.yml`).
- The bullets live in `experience` and `projects`: read from the line
  `summary:` on. The non-public `identity` fields (e-mail, phone, birth date,
  birthplace, citizenships, address beyond city, state and country) are never
  needed here: do not print them, quote them or edit them.
- `settings.forbidden_terms` lists names that must never appear. Never write
  one in a bullet, and never print the list; say "forbidden term #N" if you
  must point at one.
- Quote only the bullets you are working on. Never copy the data into a
  commit, an issue, a pull request or a file outside the data files.
- No `data.yml` here: work on `example_data.yml` only if the user says so.

## 1. Understand the item

- Read the experience or project the user names: company, title, client,
  dates, stack and the bullets it already has, so the new bullet does not
  repeat one.
- Read `topics` and `skills`: a bullet is the evidence that proves a topic
  (`cv validate` checks it), so keep the words of a topic the bullet proves.
- Ask the user what happened if the request is only a theme ("my work on the
  migration"). Get, in their words: the problem or the need of the business,
  what they did, with what, and what changed because of it.

## 2. Write it

One sentence per bullet, as the content rules want it:

1. **Skill + measurable result.** A verb in the same tense as the other
   bullets of the file (past tense by default), the action, then the result as
   a number: time (from 15 days to 2), count (120 reports,
   3 clients), percentage (40% fewer failures), size (1 billion rows), speed
   (under 10 s), duration (in 4 months). The result is the problem the job
   post wants solved.
2. **Product before technology.** Lead with what the client or the business
   got; the stack comes after, as proof: "Migrated 120 reports to Snowflake in
   3 months, with dbt tests on every model", not "Used Snowflake and dbt to
   migrate reports".
3. **Only what is true.** Every number, name, team size and duration comes
   from the user or from the data. No rounding up, no "about" turned into an
   exact number, no "led" where they helped, no adjective that the result does
   not prove ("highly", "significantly", "world-class").
4. **No generic AI words:** no "leveraged", "spearheaded", "cutting-edge",
   "passionate", "results-driven", "synergy", "robust", "seamless". AI work is
   a story with a result ("led AI agents by scope, with tests as the
   acceptance criteria, and migrated N objects in M months"), and only when it
   happened.
5. **Keywords as job posts write them:** "Apache Airflow", "CI/CD", "data
   quality", "Snowflake", not internal names or abbreviations nobody searches
   for.
6. **Names:** a client only if the user allows it; otherwise the sector ("a
   healthcare client", "a public-sector energy company"). Never a forbidden
   term.
7. **First person, implied:** the owner speaks, with no "I" in a bullet:
   "Migrated", never "He migrated" or "Migrates". The same in interests and
   descriptions: "play keys", not "plays keys". The translations say it in the
   verb (`Migrei`, `Migré`).
8. **Short:** about 25 words at most; the `short` PDF has one page for
   everything (see `docs/pdf.md`).

Show two versions when the choice is real (one leading with the business
result, one with the scale), and say which you would pick and why in one line.

## 3. A number is missing

Never invent it, estimate it or leave a vague word in its place.

- Ask one short question per missing fact, all of them at once: "How many
  reports did you migrate?", "How long did the nightly job take before?".
- If the user cannot answer now, write the bullet with the number left out
  and put the question in `todo:` on that bullet:

  ```yaml
  - id: migration
    text: Migrated the reports of the finance team to Snowflake, with dbt tests on every model.
    sizes: [medium, extended]
    tags: [analytics]
    todo: how many reports, and in how many months?
  ```

  `todo` blocks `cv build` and `cv release` (`cv validate` lists it as a
  warning), so the bullet cannot ship without its number. Tell the user so.
- When the answer comes, put the number in the text and remove `todo:`.

## 4. Sizes and tags

Suggest both for every bullet, with one line of why:

- `sizes`: a bullet in a shorter version is in every longer one, so it is one
  of `[short, medium, extended]`, `[medium, extended]` or `[extended]`.
  `short` is one A4 page for the whole resume: only the strongest one or two
  bullets of a recent job. `medium` is two pages. Older or smaller results go
  to `extended` (which is also the LinkedIn mirror).
- `tags`: the job types the bullet serves, one or more of `architect`, `fde`
  (forward-deployed engineer: client-facing delivery), `backend`, `analytics`.
  A tag says "a recruiter for this job wants to read this", not "this bullet
  mentions a related technology".
- `linkedin: false` only if the user wants the bullet off LinkedIn.
- `id`: kebab-case, short, stable (`migration`, `on-call`); never rename an
  existing id, the translation files are keyed by it.

## 5. Write and check

- Edit only the bullets the user agreed on, in `data.yml`, keeping the YAML
  style of the file (folded `>-` for long text).
- A new or changed English text needs its translation: say so and offer
  `/cv-translate` (it updates `data.pt-BR.yml` and `data.es-419.yml`).
- Run `uv run cv validate --strict` and show the problems that concern the
  edited items (a topic that lost its evidence, a missing translation, a
  forbidden term).
- If the bullet went to `short` or `medium`, offer to check the page budget:
  `uv run cv build --size short --out <temp folder>` stops with the page count
  when the PDF is over its budget.

## Output

For each bullet: the text, `sizes`, `tags`, and either "ready" or the
`todo:` question it is waiting on. Then the `cv validate --strict` result. Very
simple English (or the user's language), no praise, no filler.
