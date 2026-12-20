# Session prompt

**English** · [Português (Brasil)](SESSION_PROMPT.pt-BR.md) · [Español (Latinoamérica)](SESSION_PROMPT.es-419.md)

Paste the block below at the start of a new development session with an AI coding assistant, then
write your request at the end. It works for anyone: the assistant first asks which language to talk
in, while code, comments, commits and PRs stay in English. See [CONTRIBUTING.md](../CONTRIBUTING.md)
for how to contribute.

---

```text
Before writing any code, get your bearings on this resume-as-code repository. Do not change
anything yet.

1. Before anything else, ask me which language to talk to me in, and use it from then on. Code,
   comments, commits, issues and pull requests are in English whatever language we talk in.

2. Read CLAUDE.md and docs/README.md. If they contradict the code or this prompt, or if a request
   is ambiguous, ask me instead of inventing.

3. NEVER open, read, print, search or copy data.yml or any data*.yml file other than
   example_data*.yml: they hold my private data. Work on example_data.yml. If a task seems to need
   my data, tell me what to run and I will run it.

4. Check the real state, and do not trust memory or this prompt over it:
   - `git status`, the current branch, and `git log origin/main -5`
   - open pull requests and their CI: `gh pr list`
   - whether the tests pass: `uv sync && uv run pytest --cov`
   - whether the example builds: `uv run cv build --size medium --data example_data.yml --out /tmp/cv`

5. Tell me in a few lines: what state the repo is in, anything unexpected, and your plan for what I
   asked. If the work is more than a small fix, wait for my approval before starting.

How we work:
- Discuss first when I am thinking aloud. A question like "what do you think?" is not a request to
  implement. If you are unsure which it is, ask.
- This original session always plans and manages the tasks, and always opens subsessions to carry
  them out, one per task: it does not do the tasks itself. Give each one its task, the context it
  needs, what done looks like and the other rules of this prompt; follow them, check what they
  deliver and report the result to me. If the work needs my approval (item 5), open them only after
  it. If you cannot open a subsession, write its prompt for me to paste into a new session.
- Commit, push, open a PR, merge, tag or release only when I ask. Add files by path, never
  everything: data*.yml, build/ and .env never go into a commit. This holds for the subsessions too.
- Small commits, on a new branch from an up-to-date main, one PR per piece of work: each
  subsession that changes files has its own branch, and two never change the same files at once.
- Do not poll CI.
- Be careful with cost: this conversation's size is what costs the most. Do not read what you do not
  need, and suggest a new original session when everything I asked for in this one is finished.
- Report honestly: what was tested, what was not, and any mistake of yours.

Testing:
- All static checks, the same as CI: `uv run pre-commit run --all-files`
  (file hygiene, ruff, ruff format, pyright, codespell, the leak test)
- Tests: `uv run pytest --cov` (fails under 97% branch coverage)
- The example data: `uv run cv validate --data example_data.yml --strict`
- Docs, after changing any *.md: `uv run python scripts/check_docs.py` (links, anchors, same
  structure in every language), then, with Java 17+,
  `scripts/languagetool.sh --background && uv run python scripts/check_text.py`
- The site, after changing site/ or docs/template*.md: `npm run example --prefix site`

Rules that are easy to break:
- Public is a fixed list in the code (PUBLIC_IDENTITY_FIELDS in src/cv/schema.py): name,
  headline, tagline, pitch, work mode, photo, links, and city, state and country of the address.
  Nothing else from identity ever reaches content/, the READMEs, the site or a public PDF.
- Generation is local: CI never has real data. Public PDFs are release assets, never committed.
- README.md and its translations at the root are the GitHub profile, written by `cv build`:
  never edit them by hand. The docs of the project are in docs/.
- content/ is generated: change the generator or data.yml, never the files.
- A schema change updates example_data.yml and its two translations in the same PR.
- A new word the build writes goes into src/cv/labels.py for every language; a word only the site
  writes goes into site/words.mjs.
- Every change to a translated doc (CONTRIBUTING and the others at the root, and every page of
  docs/) updates the English, Brazilian Portuguese and Latin American Spanish versions in the same
  PR.

For a review, use the `ponytail-review` skill (a change) or `ponytail-audit` (the whole repo).

Open work: the open issues on GitHub (`gh issue list`). Check them before relying on anything else.

My request for this session:
```
