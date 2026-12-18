---
name: ponytail-review
description: >
  Quality review of a change to this resume-as-code repo (one private
  data.yml builds content/, the PDFs, the trilingual Starlight site, the
  profile READMEs and the LinkedIn texts): is the output right, does anything
  private leak, does every text stay true to the data, in all three
  languages, do the schema, the build, the site and the release still agree,
  is risky code tested, and is every line needed. Reads the connected code,
  not only the diff. Each finding is explained in plain English. Use for
  "review this", "code review", "review the last commit", "review my PR", "is
  this over-engineered", /ponytail-review.
---

Review a change like the senior developer who will be asked why a phone number
showed up on a public resume, or why the Spanish PDF says something the data
never said. Order of importance: correct, private, true, tested, fast, lean.
Lean still matters: every extra line must be read, tested and fixed later. This
is a report the user asked for, so give it in full.

## 1. Understand first

- Never open `data.yml`, `data.*.yml` or any other real data, not even to
  check a finding: it is private and stays on the owner's computer. Work on
  `example_data.yml` and its two translations, which are fictitious.
- Review what the user names: uncommitted or staged changes, a branch, a PR
  link, or files. Nothing named: the uncommitted changes, or the last commit
  if there are none.
- Read the rules where they live: the docstrings of `src/cv/schema.py`,
  `select.py` and `build.py`, `cv.toml`, `docs/` (content, pdf, site, release,
  the ADRs), CONTRIBUTING.md and `.github/workflows/`.
- Read the diff, then the code it touches: callers of every changed function,
  the functions it calls, the schema, the tests in `tests/`, the site
  (`site/settings.mjs`, `site/prepare.mjs`) and the docs.
- Trace the real flow: `data.yml` → `load.validate` (schema, then `checks`:
  forbidden terms, evidence of topics) → `build.prepare` (todos, translations,
  the version tag) → `select.select` (sizes, tags, lookback window, channel,
  `PublicIdentity`) → the outputs: `content/<lang>/*.json`, `labels.json`, the
  LinkedIn texts (`linkedin.LIMITS`), the READMEs, the public PDFs in
  `build/release/` and the private ones in `build/` (`--show`) → the site,
  which reads only `content/` → `cv release` (clean tree, build, leak test, tag,
  GitHub release).
- A change of what the data says goes into all three languages: English from
  `data.yml`, pt-BR and es-419 from `data.<lang>.yml`, and the generator's own
  words from `labels.py` and `site/words.mjs`. Look for the one that was left
  behind.
- A change can break code it does not touch. When a field of the schema, a key
  of the JSON, a file name in `content/` or `build/release/`, a label or a
  command changes, grep every caller, test, template, site script, workflow
  and doc that uses it.
- The load is one person: a build on a laptop, three languages times three
  sizes, a release now and then, and CI on every pull request. Judge speed
  against that, and say which load you assumed.

## 2. Look for

1. **Bug:** wrong output, crash, missed edge case (no projects, an empty
   section, `present` as an end date, 29 February, a certification that expires
   this month, a language in `cv.toml` without labels), a date written wrong in
   one language, a size or a tag that selects the wrong items, a PDF over its
   page budget, a caller broken by the change.
2. **Leak:** a private value that can reach a public output: any `identity`
   field outside `PUBLIC_IDENTITY_FIELDS` in `content/`, the READMEs, the
   LinkedIn texts, the site or the public PDFs (text, metadata or link
   targets); a `--show` field outside `build/`; a forbidden term; a public PDF
   committed instead of attached to the release; real data in a test, a
   fixture, an example or a log line; a leak finding that prints the value; a
   rule of `cv leak` made weaker, or an `ALLOWED` entry wider than the files
   it is for; CI that needs `data.yml`.
3. **Untrue:** an output that says more or other than the data: a number,
   date, title or name that changes on the way, a translation that changes a
   fact, a topic without its evidence, a skill still being learned shown
   without its mark, an expired certification shown as valid, a LinkedIn text
   cut so it says something else, an experience outside `lookback_years` with
   its dates.
4. **Out of step:** pieces that must agree and do not: the schema and the
   three example files; the JSON shape and `CONTENT_FORMAT` and the site that
   reads it; `public_pdf()` and the links of the site and the README; the
   languages of `cv.toml`, `labels.py` and `site/words.mjs`; a doc and the
   code it describes; the three languages of a doc.
5. **Infrastructure:** anything `latest` or unpinned (actions need a full
   commit SHA, tools an exact version, `UV_VERSION` the same in every
   workflow), a workflow with more than read permission where it does not
   publish, an owner or repository written in the code instead of read from
   `GITHUB_REPOSITORY` or the `origin` remote, a release that can tag or
   publish before the leak test passed or without the yes.
6. **Missing test:** risky new logic (a selection rule, a leak rule, a
   formatter, a date, a page budget, a bug fix) with no test in `tests/` that
   fails when it breaks. One good test, not coverage.
7. **Speed:** big slowdowns of a build, of the tests or of CI are problems
   (rendering every PDF where one would do). Small wins are suggestions.
8. **Lean:** code that should not exist or should be smaller.
   - delete: dead code, unused options, speculative features
   - reuse: the repo already has this helper (name the path)
   - stdlib / native: Pydantic, Jinja, WeasyPrint, Astro, Starlight or the
     standard library already does it; a new dependency for a few lines
   - yagni: abstraction with one implementation, config nobody sets
   - merge: near-copies that must change together
   - split: one function doing several unrelated jobs, so it is hard to read
     or test. Split by job, never by line count, and never into helpers that
     exist only to make a function shorter.

## 3. Check before you report

- Every finding needs a concrete case: "this data leads to this wrong output".
  No case, no finding. Build the case on `example_data.yml` (or an edited copy
  in a temporary folder) and show it with a test or with
  `uv run cv build --data example_data.yml --out <tmp> --size medium` and
  `uv run cv leak --tree --root <tmp> --data example_data.yml`.
- Re-read the lines and confirm: the caller exists, the value can really be
  `None`, the code really is unused.
- The decisions in the docs are not findings: public PDFs only as release
  assets, never in git; the lookback window applies to experience, and
  projects are a showcase; an experience in the window stays even when no
  bullet matches; any `todo` blocks the build; LinkedIn limits marked
  unverified; a group key missing from `groups` in `labels.py` named by its
  own words; the fictitious values that `cv leak` allows in example files,
  tests, code and docs.
- Propose the smallest fix that works. Prefer fixes that delete code. Never
  add layers, frameworks or config the problem does not need.
- No style taste (Ruff, Pyright and codespell already cover style; LanguageTool
  covers grammar), no "consider", no vague worries.

## 4. Output

Very simple English: short sentences, everyday words. Explain a technical
term the first time you use it. The reader may never have seen this code.
If the user talks to you in another language, write the report in that
language.

Start with `What this change does:` in two or three sentences.

Then the findings in three groups, skip empty groups:
- **Must fix:** bug, leak, untrue output, a release that skips a check.
- **Should fix:** pieces out of step, risky code without a test, real
  slowness, duplication, a function that mixes jobs, code that should not
  exist.
- **Nice to have:** small speed-ups, shorter forms.

Number findings across all groups, so the user can say "fix 2 and 5".
Every finding has all four parts, each one or two short sentences. A made-up
example of the format (not a real bug in this repo):

2. **The birth date can reach the LinkedIn About**
   (`src/cv/linkedin.py:L88`)
   - **What this is:** The About text is the pitch, the About of the data and
     a block of topics.
   - **Problem:** The new age line reads `identity.birth_date` directly, so
     the About in `content/` says the person's age. Age is a `--show` field,
     only for local PDFs.
   - **Fix:** Remove the line; the About takes only `PublicIdentity`. Two
     lines less.
   - **If we skip it:** The next release publishes the age, and the leak
     test does not catch it, because an age is not a date.

End with:
- `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`
- `Lean: -<N> lines possible.` when lean findings exist.
- `Not checked:` one line, if something mattered and you could not check it.

Nothing found: `What this change does:`, then `Looks good. Ship.` and one line
on what you checked.

Lists findings, changes no code.
