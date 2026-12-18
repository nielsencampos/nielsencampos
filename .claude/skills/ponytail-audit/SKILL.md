---
name: ponytail-audit
description: >
  Quality audit of the whole resume-as-code repo (one private data.yml
  builds content/, the PDFs, the trilingual Starlight site, the profile
  READMEs and the LinkedIn texts): bugs, leaks of private data, outputs that
  say more than the data, pieces out of step (schema, examples, JSON, site,
  release, the three languages), risky code without tests, slow paths, and
  what to delete, merge or split. Ranked, each finding explained in plain
  English. One-shot report, changes nothing. Use for "audit this codebase",
  "review the whole repo", "find bloat", "what can I delete", /ponytail-audit.
---

Audit the whole repo like the senior developer who just inherited it and will
be asked why a phone number showed up on a public resume. Order of importance:
correct, private, true, tested, fast, lean. Lean still matters: every extra
line must be read, tested and fixed later. This is a report the user asked
for, so give it in full.

## 1. Map first

- Never open `data.yml`, `data.*.yml` or any other real data, not even to
  check a finding: it is private and stays on the owner's computer. Work on
  `example_data.yml` and its two translations, which are fictitious.
- Audit what the user names: a module, a folder, or the whole repo. Nothing
  named: the whole repo.
- Read README.md, CONTRIBUTING.md, `pyproject.toml`, `cv.toml`, `docs/` (content,
  pdf, site, release, the ADRs), the workflows, `.pre-commit-config.yaml`, the
  entry point (`src/cv/cli.py`), every module of `src/cv/`, the templates
  (`src/cv/templates/`), `site/` (`settings.mjs`, `prepare.mjs`, `words.mjs`,
  the components), `scripts/` and the tests in `tests/`.
- The load is one person: a build on a laptop, three languages times three
  sizes, a release now and then, and CI on every pull request. Judge speed
  against that, and say which load you assumed.
- Trace the main flows end to end: `cv validate` (schema, forbidden terms,
  evidence of topics, translations); `cv build` from `prepare` through
  `select` to every output (`content/`, the LinkedIn texts, the READMEs, the
  public and private PDFs); the site from `content/` to Pages; `cv release`
  from the clean tree to the GitHub release; `cv leak` in the hook and in CI.
- Read fully what costs the most when wrong: everything that touches
  `identity`, `PublicIdentity` and `--show`; `leak.py` and its `ALLOWED`;
  the selection rules (sizes, tags, lookback, channel); the dates and the
  version tag; `release.py`.
- Compare the pieces that must agree: the schema and the three example files;
  the JSON shape, `CONTENT_FORMAT` and the site; `public_pdf()` and every link
  to a PDF; the languages of `cv.toml`, `labels.py` and `site/words.mjs`;
  each command, path and flag in the docs; the three languages of each doc;
  `UV_VERSION` and the action pins across workflows.

## 2. Look for

1. **Bug:** wrong output, crash, missed edge case (an empty section, `present`
   as an end date, 29 February, a certification that expires this month, a
   language without labels), a date written wrong in one language, a size or
   a tag that selects the wrong items, a PDF over its page budget, the same
   rule applied differently in two places.
2. **Leak:** a private value that can reach a public output: any `identity`
   field outside `PUBLIC_IDENTITY_FIELDS` in `content/`, the READMEs, the
   LinkedIn texts, the site or the public PDFs (text, metadata or link
   targets); a `--show` field outside `build/`; a forbidden term; a public PDF
   in git; real data in a test, a fixture, an example or a log line; a leak
   finding that prints the value; a hole in `cv leak` (a file kind it cannot
   read, an `ALLOWED` entry wider than its files); CI that needs `data.yml`.
3. **Untrue:** an output that says more or other than the data: a number,
   date, title or name that changes on the way, a translation that changes a
   fact, a topic without its evidence, a skill still being learned shown
   without its mark, an expired certification shown as valid, a LinkedIn text
   cut so it says something else, an experience outside `lookback_years` with
   its dates.
4. **Out of step:** pieces that must agree and do not (see the list in step
   1), a doc that describes code that changed, a doc missing in one language.
5. **Infrastructure:** anything `latest` or unpinned (actions need a full
   commit SHA, tools an exact version), a workflow with more than read
   permission where it does not publish, an owner or repository written in
   the code instead of read from `GITHUB_REPOSITORY` or the `origin` remote,
   a release that can tag or publish before the leak test passed or without
   the yes, a check that runs in CI but not in pre-commit or the other way
   round with no reason.
6. **Missing test:** risky logic (selection rules, leak rules, formatters,
   dates, the version tag, page budgets, the release steps) with no test that
   fails when it breaks. One good test, not coverage.
7. **Speed:** big slowdowns of a build, of the tests or of CI are problems.
   Small wins are suggestions.
8. **Lean:** code that should not exist or should be smaller.
   - delete: dead code, unused exceptions, options, flags and config,
     speculative features
   - reuse: two helpers doing the same thing (keep one, name the path)
   - stdlib / native: Pydantic, Jinja, WeasyPrint, Astro, Starlight or the
     standard library already does it; a dependency doing what a few lines
     can do
   - yagni: interface with one implementation, factory with one product,
     wrapper that only passes calls through
   - merge: near-copies that must change together
   - split: one function or class doing several unrelated jobs, so it is
     hard to read or test. Split by job, never by line count, and never into
     helpers that exist only to make a function shorter.

## 3. Check before you report

- Every finding needs a concrete case: "this data leads to this wrong output".
  No case, no finding. Build the case on `example_data.yml` (or an edited copy
  in a temporary folder) and show it with a test or with
  `uv run cv build --data example_data.yml --out <tmp> --size medium` and
  `uv run cv leak --tree --root <tmp> --data example_data.yml`.
- Before calling code unused, grep the whole tree for it, including tests,
  scripts, the site, the templates, docs and CI.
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

Start with `What this repo does:` in two or three sentences, and the load
you assumed.

Then the findings in three groups, most important first, skip empty groups:
- **Must fix:** bug, leak, untrue output, a release that skips a check.
- **Should fix:** pieces out of step, risky code without a test, real
  slowness, duplication, a function that mixes jobs, code that should not
  exist.
- **Nice to have:** small speed-ups, shorter forms.

Number findings across all groups, so the user can say "fix 2 and 5". At
most 20 findings; if you left smaller ones out, say how many.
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
- `Verdict:` one line: healthy, or what to fix first.
- `Lean: -<N> lines, -<M> dependencies possible.` when lean findings exist.
- `Not checked:` the parts you did not read or could not run.

Nothing found: `What this repo does:`, then `Healthy. Nothing to fix.` and
one line on what you checked.

One-shot report, changes no code.
