# ADR 0002: the version is the moment of the build

**English** · [Português (Brasil)](0002-version-by-timestamp.pt-BR.md) · [Español (Latinoamérica)](0002-version-by-timestamp.es-419.md)

- Status: accepted
- Date: 2026-12-17
- Phase: 5 (versions and releases)

## Context

Every public output (the PDF footer, the README, the JSON in `content/`, the site footer and the
GitHub release) shows which build it came from, with one tag written in one place
(`cv.version.tag()`). A resume has no API and no compatibility promise: nobody upgrades from one
version to the next, and nothing depends on "the same major version". What a reader asks is "how
recent is this?".

## Decision

The tag is `YYYYMMDD.HHMMSS.TZ`, the moment of the build in the timezone of `data.yml`
(`settings.timezone`, an IANA name): `20261217.081100.BRT`.

- **Not semver.** Semver answers "will this break me?", a question a resume does not raise, and it
  needs a person to decide each bump. A timestamp needs no decision, sorts as text in the order of
  the builds, and says by itself when the resume was last touched.
- **Local time, not UTC.** The person reads the tag in their own day: a build at 08:11 in São Paulo
  is `081100`, not `111100`. The suffix keeps it unambiguous.
- **The suffix** is chosen in `cv.toml` (`tz_suffix`):
  - `abbr` (default): `BRT`, `CET`, `CEST`, short and familiar;
  - `name`: the IANA name with `/` as `-` (`America-Sao_Paulo`), never ambiguous;
  - `offset`: `-0300`, exact UTC offset.
  Abbreviation and offset are those in force **at the moment of the build**, so daylight saving
  is followed (`CET` in January, `CEST` in July). Every form is safe in a git tag and in a URL (only
  letters, digits, `.`, `_`, `-`, `+`).
- `cv build --date YYYY-MM-DD` builds as of a day: the tag is that day at `000000`.

### Where abbreviations come from

The plan asks for a table of (abbreviation, IANA name, offset) generated from the official tzdata,
never typed by hand. `scripts/tz_table.py` writes `src/cv/tz_table.json` from the `tzdata` package
(through `zoneinfo`, never the system's `/usr/share/zoneinfo`, so every machine writes the same
file): one row per state (zone, abbreviation, offset, daylight saving) found from 2020 to 2040.
`tests/test_version.py` fails when the committed file differs from what the script writes, so an
upgrade of `tzdata` or `babel` in `uv.lock` asks for a regeneration.

Since 2017 tzdata writes many abbreviations as numbers: `-03` for `America/Sao_Paulo`, because its
maintainers removed abbreviations they found invented rather than in use. The plan wants `BRT`.
Options weighed:

1. **Keep tzdata's numbers** (`20261217.081100.-03`): official, but not what the plan asks, and
   `-03` reads as a broken offset.
2. **A handwritten list** (`America/Sao_Paulo: BRT`): exactly what the plan forbids, and it rots.
3. **CLDR short names** (Unicode's locale data, used by ICU, browsers and phones), through `babel`,
   a maintained library that ships CLDR. CLDR gives a short name for a metazone (`Brasilia`) only in
   the locales where it is in common use: `BRT` in `pt_BR`, nothing in `en`.

Chosen: **3, as a fallback to tzdata.** For each state of the table:

- tzdata's abbreviation when it is letters (`CET`, `EST`, `IST`, `UTC`): tzdata stays the source;
- otherwise, the CLDR short name (2 to 5 capital letters) of the zone's metazone, standard or
  daylight as the state is, in the official languages of the zone's own country first
  (`pt_BR` for Brazil, `es_AR` for Argentina), then `en`. It is accepted only when every zone of
  that metazone and country has the same offset and daylight saving at that moment, so a name never
  claims an offset the zone does not have (CLDR still puts `America/Punta_Arenas`, at -03 all year,
  in the metazone of Santiago, at -04/-03, so neither gets `CLT`);
- otherwise tzdata's number stays (`Etc/GMT+3` → `-03`).

`America/Sao_Paulo` gives `BRT`, `America/Argentina/Buenos_Aires` `ART`, `Australia/Lord_Howe`
`LHST`/`LHDT`. At build time the table is only looked up; when the system's tzdata is newer than
the table and reports a state the table lacks, tzdata's own abbreviation is used.

`babel` is a development dependency only (the generator); `tzdata` is a runtime one, for systems
without a zoneinfo database (Windows).

## Consequences

- Two builds in the same second have the same tag; `cv release` refuses a tag that already exists.
- An abbreviation can be shared by zones (`IST` is India, Ireland and Israel in tzdata): readers
  who need certainty use `name` or `offset`.
- Changing `settings.timezone` or `tz_suffix` changes how later tags read, never the order of the
  moments they stand for; tags of different suffixes still sort by date first.
