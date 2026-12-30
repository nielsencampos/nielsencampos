---
name: cv-translate
description: >
  Create or update the translations of data.yml (data.pt-BR.yml and
  data.es-419.yml, or the languages of cv.toml) from the English texts that
  `i18n.source_texts` lists: only the keys that are missing, left over,
  changed or in the third person, in natural Brazilian Portuguese and Latin
  American Spanish, in the owner's first person, with names untranslated and
  numbers and facts unchanged; then runs `cv validate --strict`. Use for "translate my resume", "update the
  translations", "cv validate says not translated", "I changed a bullet",
  /cv-translate.
---

Translate like the owner would write it in each language: a Brazilian
engineer writing their own resume in Portuguese, and the same person writing
for a recruiter in Mexico City or Buenos Aires. Not a machine translation,
not a word-for-word copy of the English, and never a different fact.

## Privacy first

- Read `data.yml`, `data.pt-BR.yml` and `data.es-419.yml` only because the
  owner runs this skill in their own session. Never read backups or other
  copies (`data.old.yml`, `*.bak`).
- The translated `identity` fields are only `headline`, `tagline`, `pitch`,
  `work_mode`, `address.country` (the public location's country) and
  `countries` (private: the owner writes it, see `OWNER` below). Read
  from the line `summary:` on, plus the first five. Never print, quote or
  translate the other `identity` fields (the rest of the address is private).
- Never write a `settings.forbidden_terms` entry in a translation
  (`cv validate` checks the translations too), and never print the list.
- Never copy the data into a commit, an issue or a pull request: the
  translation files are gitignored, like `data.yml`.

## 1. Find what to translate

The keys are those of `cv.i18n.source_texts` (`src/cv/i18n.py`): headline,
tagline, pitch, work mode, the country of the address, summaries, titles, locations, bullets, degrees,
languages, content roles and descriptions, interests and `linkedin.about`
(only for the languages of `linkedin_languages` in `cv.toml`), by item id. The explanations of the topics are not data: `/cv-explain` writes
them in `topics/`. The other languages are those of `cv.toml`
after the first one. List the keys to work on, by name only (no text is
printed):

```bash
uv run python - <<'EOF'
import re
from pathlib import Path
from cv import i18n
from cv.config import load_config
from cv.load import load_data, read_yaml
main = Path("data.yml")
data = load_data(main)
config = load_config(Path("cv.toml"))
digits = lambda s: sorted(re.sub(r"\D", "", n) for n in re.findall(r"\d[\d.,]*", s))
for lang in config.translations:
    # linkedin.about only for the languages of linkedin_languages.
    source = i18n.source_texts(data, lang in config.linkedin)
    path = i18n.translation_file(main, lang)
    done = i18n.flatten(read_yaml(path)) if path.exists() else {}
    for key, text in source.items():
        if key[:2] == ("identity", "countries"):  # private: never print the country
            if key not in done:
                print(f"{lang} OWNER    identity.countries")
        elif key not in done:
            print(f"{lang} MISSING  {i18n.dotted(key)}")
        elif digits(text) != digits(done[key]):
            print(f"{lang} NUMBERS  {i18n.dotted(key)}")
    for key in sorted(done.keys() - source.keys() - {*i18n.LINKEDIN_ONLY, *i18n.optional_texts(data)}):
        private = key[:2] == ("identity", "countries")
        print(f"{lang} LEFTOVER {i18n.dotted(key[:2] if private else key)}")
EOF
```

- `MISSING`: translate it.
- `OWNER`: a country of `birthplace` or `other_citizenships` with no
  translation. Ask the owner to add it to the translation file, under
  `identity.countries`, by its name in `data.yml`; do not ask which it is.
  Until then `cv validate` names the country: have the owner run it.
- `NUMBERS`: the numbers differ from the English (the English changed, or the
  translation is wrong): translate it again from the English.
- `LEFTOVER`: the item was renamed or removed in `data.yml`. Ask before
  removing it; if the id was renamed, move the translation to the new id.
- **Changed text with the same numbers** cannot be found by a script (the
  data has no history: it is not committed). Ask the user which items they
  changed since the last translation, or, if they do not remember, compare
  each English text with its translations and list the ones that no longer
  say the same thing. Translate only those.
- **Third person:** a translation that speaks of the owner in the third
  person (`Migrou`, `Migró`) breaks the rule of section 2, even when the
  English did not change. Read every existing translation for it, and change
  only the person of the owner's verbs: the rest of the wording stays.

Leave every other key as it is, even if you would word it differently: the
owner may have chosen that wording.

## 2. Translate

- **Same facts.** Every number, unit, date, name, team size and duration as
  in the English. Number format of the language: `1.400+` and `7,32` in pt-BR
  and es-419, where the English has `1,400+` and `7.32`.
- **Names stay as they are** (but for the optional keys of `i18n.optional_texts`, a company or a
  skill that is a description, such as "AI agents", when the owner asks): companies, clients, schools, products,
  projects, technologies, certifications, and the stack (`Snowflake`, `dbt`,
  `Apache Airflow`, `Delta Live Tables`). Keywords that job posts in that
  language keep in English stay in English ("pipeline", "data quality" only
  if posts there use it; "CI/CD", "pull request").
- **First person, no pronoun:** the owner is the one speaking, in every text.
  What they did is in the simple past: `Migrei`, `Reduzi` in pt-BR; `Migré`,
  `Reduje` in es-419; never `Eu migrei`, `Yo migré`. What is still true stays
  in the present (`Construo`, `Construyo`).
  - Every verb of the owner in the sentence, not only the first: "Reduzi as
    falhas em 40% e entreguei...", "Reduje las fallas un 40% y entregué...".
  - A verb with another subject keeps its person: a team "que construiu...",
    a supervisor "que reiniciava...".
  - A bullet that is a noun phrase ("Pipeline medallion sobre...") stays one.
- **Brazilian Portuguese:** the way a Brazilian engineer writes, no Portugal
  forms ("equipa", "ficheiro", "utilizador").
- **Latin American Spanish:** neutral, no `vosotros`, no Spain forms
  ("ordenador", "fichero"); "computadora", "archivo", "equipo".
- **The owner's voice:** read the existing translations first and match
  their tone and terms (not a third person); same length as the English or
  shorter (the `short` PDF has one page in every language).
- **No machine-literal phrasing:** rebuild the sentence in the language
  instead of following the English word order; no false friends
  ("realizar" for "realize", "aplicar" for "apply to a job"), no "fez uso de".
- Translated, not kept: `work_mode` (`Remoto`), the country (`Brasil`,
  `Estados Unidos`), language names (`Inglês`, `Inglés`) and levels
  (`Nativo`).

Write the keys in the nesting of `src/cv/i18n.py` (item ids, then field), in
the order of `data.yml`, keeping the comments and the YAML style of the file:

```yaml
experience:
  acme-senior:
    title: Engenheiro de Dados Sênior
    bullets:
      migration: Migrei 120 relatórios para o Snowflake em 3 meses, com testes dbt em todos os modelos.
```

## 3. Check

```bash
uv run cv validate --strict
```

It must end with `valid`. A `not translated` or `not in the main file` line
means a key was missed or misspelled; a forbidden term means a name slipped
in. Fix and run it again.

## Output

Very simple English (or the user's language): per language, the keys
translated, the keys re-translated (and why: numbers, changed text, third
person), the leftovers removed or moved (after a yes), and the
`cv validate --strict` result. Show the new texts only for the keys that changed, never the whole
file.
