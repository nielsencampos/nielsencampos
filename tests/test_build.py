# pyright: basic
# Tests edit raw YAML (dicts of Any) in lambdas; strict mode would only add noise here.
"""The build of Phase 2: selection, content/, the profile READMEs, the LinkedIn texts and the
first leak test, all on example_data.yml and edited copies."""

from __future__ import annotations

import json
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from test_data import CONFIG as REPOSITORY_CONFIG
from test_data import EXAMPLE, ROOT, Edit, bullet, write

from cv import leak, linkedin
from cv.build import (
    CONTENT_FORMAT,
    Source,
    build_public,
    prepare,
    readme_name,
    resume,
    today,
)
from cv.cli import main
from cv.errors import BuildError
from cv.labels import LABELS, labels
from cv.linkedin import LIMITS, length
from cv.readme import md
from cv.schema import PUBLIC_IDENTITY_FIELDS, SIZES
from cv.select import Resume, Translator, select, years_before

BUILD = date(2026, 12, 17)

# The default of the template: LinkedIn texts in every language. This repository's cv.toml has
# English only (linkedin_languages), tested on its own below.
CONFIG = REPOSITORY_CONFIG.model_copy(update={"linkedin_languages": None})


@pytest.fixture(scope="module")
def src() -> Source:
    return prepare(EXAMPLE, CONFIG, BUILD)


def source(tmp_path: Path, edit: Edit | None = None, on: date = BUILD, **kw: Any) -> Source:
    return prepare(write(tmp_path, edit, **kw), CONFIG, on)


def bullet_ids(res: Resume) -> dict[str, list[str]]:
    items = [*res.experience, *res.projects]
    return {item.id: [b.id for b in item.bullets] for item in items}


# --- selection ---------------------------------------------------------------------------------


def test_sizes(src: Source) -> None:
    assert bullet_ids(resume(src, "short", "en")) == {
        "acme-senior": ["migration"],
        "globex": ["spark"],
        "weather-pipeline": ["medallion"],
    }
    assert bullet_ids(resume(src, "extended", "en")) == {
        "acme-senior": ["migration", "on-call"],
        "globex": ["spark", "mentoring"],
        "weather-pipeline": ["medallion"],
    }
    assert [i.id for i in resume(src, "short", "en").interests] == []
    assert [i.id for i in resume(src, "medium", "en").interests] == ["hiking"]
    assert [c.id for c in resume(src, "medium", "en").content] == []
    assert [c.id for c in resume(src, "extended", "en").content] == ["blog"]
    summaries = {size: resume(src, size, "en").summary for size in SIZES}
    assert len(set(summaries.values())) == 3


def test_tags(src: Source) -> None:
    res = resume(src, "extended", "en", tags=["fde"])
    # Experience in the window stays, even with no bullet: the dated history has no gaps. A
    # project with no bullet left is only a showcase, and goes.
    assert bullet_ids(res) == {"acme-senior": [], "globex": ["mentoring"]}
    assert res.tags == ["fde"]
    res = resume(src, "medium", "en", tags=["backend", "fde"])
    assert bullet_ids(res) == {
        "acme-senior": ["on-call"],
        "globex": ["spark"],
        "weather-pipeline": ["medallion"],
    }
    assert res.tags == ["backend", "fde"]


def test_linkedin_false(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        bullet(d, 0, 1)["linkedin"] = False
        d["experience"][1]["linkedin"] = False
        d["projects"][0]["linkedin"] = False
        d["content"][0]["linkedin"] = False
        d["interests"][1]["linkedin"] = False

    s = source(tmp_path, edit)
    site = resume(s, "extended", "en")
    mirror = resume(s, "extended", "en", channel="linkedin")
    assert bullet_ids(site) == {
        "acme-senior": ["migration", "on-call"],
        "globex": ["spark", "mentoring"],
        "weather-pipeline": ["medallion"],
    }
    assert bullet_ids(mirror) == {"acme-senior": ["migration"]}
    assert [c.id for c in mirror.content] == []
    assert [i.id for i in mirror.interests] == ["hiking"]


def test_lookback_counts_by_end_date(src: Source) -> None:
    # globex ends Feb 2023: kept while Feb 2023 is within 10 years of the build.
    on_edge = resume(
        Source(src.data, src.config, src.translations, date(2033, 2, 28)), "short", "en"
    )
    assert [e.id for e in on_edge.experience] == ["acme-senior", "globex"]
    after = resume(Source(src.data, src.config, src.translations, date(2033, 3, 1)), "short", "en")
    assert [e.id for e in after.experience] == ["acme-senior"]
    assert years_before(date(2024, 2, 29), 1) == date(2023, 2, 28)
    assert years_before(date(2026, 12, 17), 10) == date(2016, 12, 17)


def test_lookback_drops_old_experience(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        old = {
            **d["experience"][1],
            "id": "old-job",
            "start": "2010-01",
            "end": "2016-11",  # ends one month before the window
        }
        old["bullets"] = [{**b, "id": f"old-{b['id']}"} for b in old["bullets"]]
        d["experience"].append(old)

    def translate(t: dict[str, Any]) -> None:
        old = dict(t["experience"]["globex"])
        old["bullets"] = {f"old-{k}": v for k, v in old["bullets"].items()}
        t["experience"]["old-job"] = old

    s = source(tmp_path, edit, translations={"pt-BR": translate, "es-419": translate})
    for size in SIZES:
        for lang in CONFIG.languages:
            assert "old-job" not in [e.id for e in resume(s, size, lang).experience]


def test_dates_per_language(src: Source) -> None:
    def dates(lang: str) -> list[str]:
        return [e.dates for e in resume(src, "short", lang).experience]

    assert dates("en") == ["Mar 2023 – Present", "May 2018 – Feb 2023"]
    assert dates("pt-BR") == ["mar 2023 – atual", "mai 2018 – fev 2023"]
    assert dates("es-419") == ["mar 2023 – actualidad", "may 2018 – feb 2023"]
    assert resume(src, "short", "pt-BR").projects[0].dates == "jun 2024 – atual"
    for words in LABELS.values():
        assert len(words.months) == 12


def test_certification_expiry_at_build(src: Source) -> None:
    def cert(on: date) -> Any:
        s = Source(src.data, src.config, src.translations, on)
        return resume(s, "short", "en").certifications[0]

    assert cert(date(2027, 5, 31)).expired is False
    assert cert(date(2027, 6, 1)).expired is True
    assert cert(BUILD).valid_through == "May 2027"


def test_translated_texts(src: Source) -> None:
    pt = resume(src, "extended", "pt-BR")
    assert pt.identity.headline.startswith("Engenheiro de Dados")
    assert pt.identity.location == "Springfield, Illinois, Estados Unidos · Remoto"
    es = resume(src, "extended", "es-419")
    assert es.identity.location == "Springfield, Illinois, Estados Unidos · Remoto"
    assert pt.experience[0].title == "Engenheiro de Dados Sênior"
    assert pt.experience[0].company == "Acme Data"  # names are not translated
    assert pt.languages[0].name == "Inglês"
    assert pt.content[0].role == "Autor"
    assert pt.interests[0].name == "Trilhas"
    assert pt.education[0].degree == "Bacharelado em Ciência da Computação"
    assert pt.topics["data"][1].topic == "Data Quality"  # a name: the same in every language
    assert pt.topics["data"][1].slug == "data-quality"
    assert (pt.linkedin_about or "").startswith("Oito anos")


def test_translator_errors(src: Source) -> None:
    with pytest.raises(BuildError, match="no translations loaded for 'pt-BR'"):
        select(src.data, CONFIG, {}, size="short", lang="pt-BR", build_date=BUILD)
    t = Translator("pt-BR", CONFIG, {"pt-BR": {}})
    with pytest.raises(BuildError, match=r"pt-BR: summary\.short: not translated"):
        t(("summary", "short"), "x")
    with pytest.raises(BuildError, match="no labels for language 'fr'"):
        labels("fr")


# --- what blocks the build ---------------------------------------------------------------------


def test_todo_blocks_the_build(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        bullet(d, 1, 1)["todo"] = "how many engineers?"  # extended only: still blocks
        d["content"][0]["todo"] = "link?"
        d["interests"][0]["todo"] = "keep it?"

    with pytest.raises(BuildError) as error:
        source(tmp_path, edit)
    assert str(error.value).splitlines()[1:] == [
        "  todo: experience[globex].bullets[mentoring]: how many engineers?",
        "  todo: content[blog]: link?",
        "  todo: interests[hiking]: keep it?",
    ]


def test_missing_translation_blocks_the_build(tmp_path: Path) -> None:
    def edit(t: dict[str, Any]) -> None:
        del t["experience"]["globex"]["bullets"]["spark"]

    with pytest.raises(BuildError, match=r"experience\.globex\.bullets\.spark: not translated"):
        source(tmp_path, translations={"es-419": edit})


def test_data_errors_block_the_build(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        bullet(d)["text"] += " For Umbrella Corp."

    with pytest.raises(BuildError, match="forbidden term"):
        source(tmp_path, edit)


def test_today_is_in_the_data_timezone(src: Source) -> None:
    assert abs((today(src.data) - date.today()).days) <= 1


# --- content/ ----------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def built(src: Source, tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("out")
    build_public(src, out)
    return out


def test_content_files(src: Source, built: Path) -> None:
    # The languages, in the order of cv.toml: the site reads them here, not in cv.toml.
    languages = json.loads((built / "content" / "languages.json").read_text("utf-8"))
    assert languages == CONFIG.languages == ["en", "pt-BR", "es-419"]
    for lang in CONFIG.languages:
        # The words of the generator, for the site.
        words = json.loads((built / "content" / lang / "labels.json").read_text("utf-8"))
        groups = words.pop("groups")
        expected = asdict(LABELS[lang])
        del expected["groups"]  # replaced by the groups of the data, named in this language
        assert words == json.loads(json.dumps(expected))
        assert groups == {key: LABELS[lang].group(key)
                          for key in ("languages", "data", "cloud_infra", "delivery")}  # fmt: skip
        if lang == "es-419":
            assert groups == {"languages": "Lenguajes", "data": "Datos",
                              "cloud_infra": "Nube e infraestructura",
                              "delivery": "Entrega"}  # fmt: skip
        for size in SIZES:
            payload = json.loads((built / "content" / lang / f"{size}.json").read_text("utf-8"))
            assert payload["format"] == CONTENT_FORMAT
            # The version tag of the build, for the footer of the site.
            assert payload["version"] == src.version
            assert (payload["lang"], payload["size"], payload["channel"]) == (lang, size, "site")
            assert payload["build_date"] == "2026-12-17"
            # Exactly the public fields, and the location derived from the address.
            assert set(payload["identity"]) == PUBLIC_IDENTITY_FIELDS | {"location"}
            assert payload["identity"]["location"].startswith(
                "Springfield, Illinois, " + ("United States" if lang == "en" else "Estados Unidos")
            )
            # Education without dates or grade: those are --show options.
            assert set(payload["education"][0]) == {
                "id", "degree", "degree_short", "school", "school_short", "school_url",
                "campus", "location",
            }  # fmt: skip


def test_content_does_not_leak(built: Path, src: Source) -> None:
    """The first leak test: none of the example's non-public identity values in content/ or the
    READMEs."""
    paths = leak.tree(built)
    assert leak.check(built, paths, EXAMPLE) == []
    identity = src.data.identity
    text = "\n".join(leak.text_of(built / p) or "" for p in paths)
    for private in ("alex@example.com", "Example Street", "62701", "1990-01-15", "Downtown"):
        assert private not in text
    assert identity.email not in text


def test_leak_patterns_catch_every_format() -> None:
    # The example's: +15555550123, 62701, 1990-01-15, Example Street.
    leaks = [
        "write to ALEX@example.com",
        "+1 (555) 555-0123",
        "555.555.0123",
        "call 555-0123",
        "15555550123",
        "Example street 100",
        "zip 62701",
        "62-701",
        "born 1990-01-15",
        "15/01/1990",
        "01/15/1990",
        "15.1.1990",
    ]
    rules = leak.personal_rules(EXAMPLE)
    found = {f.path for n, text in enumerate(leaks) for f in leak.find(str(n), text, rules)}
    assert found == {str(n) for n in range(len(leaks))}
    clean = ["5550123456", "627010", "Example Streets", "1990", "2023-03", "Since 1990, 15 years"]
    assert [f for t in clean for f in leak.find(t, t, rules)] == []


def test_content_is_emptied_first(src: Source, tmp_path: Path) -> None:
    stale = tmp_path / "content" / "en" / "linkedin" / "experience-09-gone.txt"
    stale.parent.mkdir(parents=True)
    stale.write_text("old", encoding="utf-8")
    build_public(src, tmp_path)
    assert not stale.exists()


# --- profile README ----------------------------------------------------------------------------


def test_readmes(built: Path) -> None:
    en = (built / "README.md").read_text("utf-8")
    assert en.startswith("# Alex Example\n\n**Data Engineer · Reliable pipelines")
    assert "Springfield, Illinois, United States · Remote · [LinkedIn](" in en
    assert "Read in: [Português (Brasil)](README.pt-BR.md) · [Español (Latinoamérica)]" in en
    assert "Migrated 120 reports" in en
    assert "Cut pipeline failures" not in en  # medium only: the README is short
    assert "Client: Initech" in en
    assert "- **Cloud Infra:** AWS, Docker, Kubernetes\n" in en
    assert "(valid through May 2027)" in en
    assert (
        "- Bachelor's Degree in Computer Science · Springfield University (SU), Riverside campus\n"
        in en
    )
    assert "---\n\n<sub>This resume is built as code. [Make yours from this" in en
    assert en.endswith(".md).</sub>\n\n<sub>Version 20261217.000000.BRT</sub>\n")
    pt = (built / "README.pt-BR.md").read_text("utf-8")
    assert "Leia em: [English](README.md) · [Español (Latinoamérica)](README.es-419.md)" in pt
    assert "## Experiência" in pt
    assert "<sub>Versão 20261217.000000.BRT</sub>" in pt
    assert "Springfield University (SU), campus Riverside\n" in pt
    es = (built / "README.es-419.md").read_text("utf-8")
    assert "Leer en: [English](README.md) · [Português (Brasil)](README.pt-BR.md)" in es
    assert "<sub>Versión 20261217.000000.BRT</sub>" in es
    assert readme_name("en", CONFIG) == "README.md"


def test_readme_variants(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["certifications"][0]["valid_through"] = "2025-01"
        d["certifications"].append(
            {"id": "lifetime", "name": "Forever", "issuer": "X", "issued": "2020-01"}
        )
        d["projects"][0]["version"] = None
        d["projects"][0]["stack"] = []
        d["education"][0].pop("school_short")
        d["education"][0].pop("campus")

    s = source(tmp_path, edit)
    build_public(s, tmp_path)
    en = (tmp_path / "README.md").read_text("utf-8")
    assert "(expired Jan 2025)" in en
    assert "- Forever · X · Jan 2020\n" in en
    assert "· Springfield University\n" in en  # no acronym, no campus
    assert "### [Weather Pipeline](https://alex-example.github.io/weather-pipeline/)\n" in en

    only_en = Source(s.data, CONFIG.model_copy(update={"languages": ["en"]}), {}, BUILD)
    out = tmp_path / "only-en"
    build_public(only_en, out)
    assert "Read in" not in (out / "README.md").read_text("utf-8")


def test_readme_with_empty_sections(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        for key in ("projects", "education", "certifications", "languages", "content"):
            d[key] = []
        d["skills"] = {}
        d["topics"] = {}
        for exp in d["experience"]:
            exp["stack"] = []

    def translate(t: dict[str, Any]) -> None:
        for key in ("projects", "education", "languages", "content"):
            del t[key]

    s = source(tmp_path, edit, translations={"pt-BR": translate, "es-419": translate})
    build_public(s, tmp_path)
    en = (tmp_path / "README.md").read_text("utf-8")
    for title in ("Projects", "Skills", "Education", "Certifications", "Languages"):
        assert f"## {title}" not in en
    # An experience whose bullets are all filtered out still renders cleanly.
    res = resume(s, "short", "en", tags=["fde"])
    from cv import readme

    text = readme.render(res, {"en": "README.md"}, "V")
    assert "### Senior Data Engineer · Acme Data\n\nMar 2023 – Present · Remote\n\n###" in text
    assert "Skills:" not in files(tmp_path, "en")["experience-01-acme-senior.txt"]
    # Every experience outside the window: no Experience section at all.
    later = Source(s.data, s.config, s.translations, date(2040, 1, 1))
    ended = later.data.model_copy(
        update={"experience": [e.model_copy(update={"end": e.start}) for e in s.data.experience]}
    )
    old = resume(Source(ended, s.config, s.translations, later.build_date), "short", "en")
    assert "## Experience" not in readme.render(old, {"en": "README.md"}, "V")


def test_readme_escapes_the_text_of_the_data(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["identity"]["headline"] = "Data *Engineer*"
        d["identity"]["pitch"] = "1. I turn `SELECT *` into List<String>."
        bullet(d)["text"] = "Migrated 120 __init__ and COUNT(*) of [a](b), R&D; &lt; 5~10 to 20~30."
        d["projects"][0]["name"] = "dbt <core>"
        d["skills"]["languages"] = ["C++", "C#", "_private_"]

    build_public(source(tmp_path, edit), tmp_path)
    en = (tmp_path / "README.md").read_text("utf-8")
    assert "\n**Data \\*Engineer\\***\n" in en
    assert "\n1\\. I turn \\`SELECT \\*\\` into List\\<String>.\n" in en
    assert "\n- Migrated 120 \\_\\_init\\_\\_ and COUNT(\\*) of [a\\](b), R&D; " in en
    assert " R&D; \\&lt; 5\\~10 to 20\\~30.\n" in en
    assert "### [dbt \\<core>](https://" in en
    assert ":** C++, C#, \\_private\\_\n" in en


@pytest.mark.parametrize(
    "text",
    [
        "Moved ~250 tables (~30%) in ~4 months, 97%+ of them CI/CD.",
        "5~10 people",
        "R&D, AT&T; C1 - B2 -> C++ / C# #1",
        "SELECT * FROM snake_case_table WHERE a < 5 and b > 3",
        "2.5 years [remote]! (client-facing) | 8–9 engineers: $5",
        r"C:\data",
        "-5% cost",
    ],
)
def test_readme_leaves_ordinary_text_as_typed(text: str) -> None:
    """The committed READMEs are compared byte for byte with a fresh build (cv release)."""
    assert md(text) == text


@pytest.mark.parametrize(
    ("text", "escaped"),
    [
        ("# one", r"\# one"),
        ("- one", r"\- one"),
        ("+ one", r"\+ one"),
        ("> one", r"\> one"),
        ("1) one", r"1\) one"),
        ("---", r"\---"),
        ("~~~ one", r"\~\~\~ one"),
        ("[x] one", r"\[x] one"),
        ("[one]: two", r"\[one]: two"),
        ("one\n- two", "one\n\\- two"),
        ("Developer, C #", r"Developer, C \#"),
        (r"a\*b", r"a\\\*b"),
        ("one\\", "one\\\\"),
        ("~~one~~", r"~~one\~\~"),
        ("&#42; &copy;", r"\&#42; \&copy;"),
        ("<https://example.com>", r"\<https://example.com>"),
    ],
)
def test_readme_escapes_markdown(text: str, escaped: str) -> None:
    assert md(text) == escaped


# --- LinkedIn ----------------------------------------------------------------------------------


def files(built: Path, lang: str) -> dict[str, str]:
    folder = built / "content" / lang / "linkedin"
    return {p.name: p.read_text("utf-8") for p in sorted(folder.iterdir())}


def test_linkedin_files(built: Path) -> None:
    en = files(built, "en")
    assert sorted(en) == [
        "about.txt",
        "certification-01-cloud-cert.txt",
        "education-01-bsc.txt",
        "experience-01-acme-senior.txt",
        "experience-02-globex.txt",
        "featured-01-blog.txt",
        "headline.txt",
        "interests.txt",
        "languages.txt",
        "project-01-weather-pipeline.txt",
        "skills.txt",
    ]
    assert en["headline.txt"] == "Data Engineer · Reliable pipelines, clear documentation\n"
    assert en["experience-02-globex.txt"] == (
        "Title: Data Engineer\n"
        "Company: Globex\n"
        "Location: Springfield, United States\n"
        "Start: May 2018\n"
        "End: Feb 2023\n"
        "Skills: Python, AWS, Spark\n"
        "\n"
        "Description:\n"
        "Client: Initech\n"
        "• Rewrote a nightly Spark job on AWS, from 4 hours to 25 minutes.\n"
        "• Mentored 3 junior engineers through code review and pairing.\n"
    )
    assert en["featured-01-blog.txt"] == (
        "Title: Pipelines in Plain Words\n"
        "Link (blog): https://alex-example.github.io/blog/\n"
        "\n"
        "Description:\n"
        "Author · A blog about data engineering for beginners.\n"
    )
    assert en["languages.txt"] == "English — Native\nPortuguese — B2\n"
    assert en["interests.txt"] == "Hiking\nPiano\n"
    assert "Expiration date: May 2027" in en["certification-01-cloud-cert.txt"]


def test_linkedin_about_and_skills(built: Path, src: Source) -> None:
    en = files(built, "en")
    assert en["about.txt"] == (
        f"{src.data.identity.pitch}\n\n{src.data.linkedin.about}\n\n"
        "Topics\n"
        "Data: Data Engineering | Data Quality | Data Migration | Snowflake | dbt\n"
        "Delivery: AWS | Docker | Kubernetes | Mentoring\n"
    )
    assert en["skills.txt"].splitlines() == [
        "Python", "SQL", "Snowflake", "dbt", "Airflow", "Spark", "PostgreSQL", "AWS", "Docker",
        "Kubernetes",
    ]  # fmt: skip
    pt = files(built, "pt-BR")["about.txt"].splitlines()
    assert pt[-3] == "Tópicos"
    # The group names are in the language of the text too.
    assert pt[-2].startswith("Dados: ") and pt[-1].startswith("Entrega: ")
    assert files(built, "es-419")["about.txt"].splitlines()[-2].startswith("Datos: ")


def test_empty_topic_group_is_left_out(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["topics"]["delivery"] = []

    s = source(tmp_path, edit)
    build_public(s, tmp_path)
    assert "Delivery" not in files(tmp_path, "en")["about.txt"]


def test_linkedin_leaves_out_a_topic_proved_only_off_linkedin(tmp_path: Path) -> None:
    """Mentoring's only evidence ("Mentored") is in globex: with globex off LinkedIn, the About
    does not claim it, while the site, which shows globex, still does."""

    def edit(d: dict[str, Any]) -> None:
        next(e for e in d["experience"] if e["id"] == "globex")["linkedin"] = False

    s = source(tmp_path, edit)
    build_public(s, tmp_path)
    for lang in CONFIG.languages:
        about = files(tmp_path, lang)["about.txt"]
        assert "Mentoring" not in about
        assert "Kubernetes" in about  # the rest of its group stays
        mirror = resume(s, "extended", lang, channel="linkedin")
        assert "Mentoring" not in [t.topic for t in mirror.topics["delivery"]]
        site = resume(s, "extended", lang)
        assert "Mentoring" in [t.topic for t in site.topics["delivery"]]


def test_linkedin_leaves_out_a_topic_proved_only_by_a_hidden_bullet(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        globex = next(e for e in d["experience"] if e["id"] == "globex")
        next(b for b in globex["bullets"] if "Mentored" in b["text"])["linkedin"] = False

    s = source(tmp_path, edit)
    mirror = resume(s, "extended", "en", channel="linkedin")
    assert "Mentoring" not in [t.topic for t in mirror.topics["delivery"]]


def test_linkedin_mirrors_extended(src: Source, built: Path) -> None:
    """LinkedIn is the extended version: same items (only linkedin: false differs), and every
    text of it is in the files."""
    for lang in CONFIG.languages:
        site = resume(src, "extended", lang)
        mirror = resume(src, "extended", lang, channel="linkedin")
        # The example has no linkedin: false, so the two selections are the same.
        assert mirror.model_dump(exclude={"channel"}) == site.model_dump(exclude={"channel"})
        text = "\n".join(files(built, lang).values())
        expected = [
            site.identity.headline,
            site.identity.pitch,
            site.linkedin_about,
            *(x for e in site.experience for x in (e.title, e.company, e.location, e.start, e.end)),
            *(b.text for item in [*site.experience, *site.projects] for b in item.bullets),
            *(p.name for p in site.projects),
            *(c.description for c in site.content),
            *(e.degree for e in site.education),
            *(c.name for c in site.certifications),
            *(s.name for g in site.skills.values() for s in g),
            *(f"{x.name} — {x.level}" for x in site.languages),
            *(i.name for i in site.interests),
        ]
        missing = [t for t in expected if t not in text]
        assert missing == []


def test_linkedin_limits_table() -> None:
    for name, limit in LIMITS.items():
        assert limit.max > 0 and limit.source, name
    assert (LIMITS["headline"].max, LIMITS["about"].max) == (220, 2600)
    assert LIMITS["position_description"].max == 2000
    assert length("abc") == 3
    assert length("😀") == 2  # one emoji, two UTF-16 units


@pytest.mark.parametrize(
    ("edit", "expected"),
    [
        (
            lambda d: d["identity"].update(headline="x" * 221),
            "en/headline.txt: Headline has 221 characters, LinkedIn allows 220",
        ),
        (
            lambda d: d["linkedin"].update(about="x" * 2600),
            "en/about.txt: About has",
        ),
        (
            lambda d: bullet(d).update(text=bullet(d)["text"] + "x" * 2000),
            "en/experience-01-acme-senior.txt: Description has",
        ),
        (
            lambda d: d["skills"]["languages"].append("x" * 81),
            "en/skills.txt: 'xxx",
        ),
        (
            lambda d: d["skills"].update(many=[f"skill {n}" for n in range(91)]),
            "en/skills.txt: 101 skills, LinkedIn allows 100",
        ),
    ],
)
def test_linkedin_limits_fail_the_build(tmp_path: Path, edit: Edit, expected: str) -> None:
    s = source(tmp_path, edit)
    out = tmp_path / "out"
    with pytest.raises(BuildError, match="over LinkedIn's limits") as error:
        linkedin.write(resume(s, "extended", "en", channel="linkedin"), out / "linkedin")
    assert expected in str(error.value)
    assert not out.exists()  # nothing written


def test_linkedin_only_from_extended(src: Source) -> None:
    for wrong in (
        resume(src, "medium", "en", channel="linkedin"),
        resume(src, "extended", "en"),
        resume(src, "extended", "en", tags=["fde"], channel="linkedin"),
    ):
        with pytest.raises(BuildError, match="mirrors the extended version"):
            linkedin.sections(wrong)


# --- the command -------------------------------------------------------------------------------


def cli(*args: str) -> int:
    return main(["build", "--config", str(ROOT / "cv.toml"), "--date", "2026-12-17", *args])


def test_cli_build(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    out = tmp_path / "out"
    assert (
        cli(
            "--data",
            str(EXAMPLE),
            "--size",
            "short",
            "--tags",
            "fde,backend",
            "--lang",
            "pt-BR",
            "--out",
            str(out),
        )
        == 0
    )
    assert "(build date 2026-12-17)" in capsys.readouterr().out
    selection = json.loads((out / "build" / "cv-short-backend-fde.pt-BR.json").read_text("utf-8"))
    assert (selection["size"], selection["lang"], selection["tags"]) == (
        "short",
        "pt-BR",
        ["backend", "fde"],
    )
    assert (out / "README.md").exists() and (out / "content" / "es-419" / "medium.json").exists()

    assert cli("--data", str(EXAMPLE), "--size", "medium", "--out", str(out)) == 0
    assert sorted(p.name for p in (out / "build").glob("cv-medium.*")) == [
        "cv-medium.en.json", "cv-medium.en.pdf", "cv-medium.es-419.json", "cv-medium.es-419.pdf",
        "cv-medium.pt-BR.json", "cv-medium.pt-BR.pdf",
    ]  # fmt: skip


def test_cli_build_real_data_writes_here(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    data = write(tmp_path)  # named data.yml, like the real one
    here = tmp_path / "repo"
    here.mkdir()
    monkeypatch.chdir(here)
    assert cli("--data", str(data), "--size", "short") == 0
    assert (here / "README.md").exists()
    capsys.readouterr()


def test_cli_build_errors(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli("--data", str(EXAMPLE), "--out", str(tmp_path)) == 2
    assert "pass --size" in capsys.readouterr().err
    assert cli("--data", str(EXAMPLE), "--size", "short") == 2
    assert "needs --out" in capsys.readouterr().err
    assert (
        cli("--data", str(EXAMPLE), "--size", "short", "--lang", "fr", "--out", str(tmp_path)) == 1
    )
    assert "--lang fr: not in cv.toml" in capsys.readouterr().err
    assert cli("--data", str(tmp_path / "nope.yml"), "--size", "short", "--out", str(tmp_path)) == 1
    assert "file not found" in capsys.readouterr().err
    with pytest.raises(SystemExit):
        cli("--data", str(EXAMPLE), "--size", "short", "--tags", "manager")
    assert "unknown tag(s) manager" in capsys.readouterr().err


def test_topics_need_proof_inside_the_window(tmp_path: Path) -> None:
    """Mentoring is proved only by the Globex role (ended 2023-02). Ten years later the role is
    out of the window, so the topic would be published with no proof: the build stops."""
    path = write(tmp_path)
    prepare(path, CONFIG, date(2032, 12, 31))  # still inside
    with pytest.raises(BuildError) as error:
        prepare(path, CONFIG, date(2033, 6, 1))
    assert (
        "topics.delivery[Mentoring]: its evidence 'Mentored' is not in any bullet, stack, skill "
        "or summary (inside the lookback window)"
    ) in str(error.value)


def test_the_site_reads_the_content_format_the_build_writes() -> None:
    import re

    from cv.build import CONTENT_FORMAT

    settings = (ROOT / "site" / "settings.mjs").read_text(encoding="utf-8")
    found = re.search(r"export const CONTENT_FORMAT = (\d+);", settings)
    assert found and int(found[1]) == CONTENT_FORMAT


def test_labels_name_the_groups(built: Path) -> None:
    words = json.loads((built / "content" / "en" / "labels.json").read_text("utf-8"))
    assert words["groups"]["cloud_infra"] == "Cloud Infra"
    assert words["size_names"] and words["download"] and words["version"]


# --- linkedin_languages ------------------------------------------------------------------------


def test_linkedin_texts_only_in_linkedin_languages(tmp_path: Path) -> None:
    """This repository's cv.toml: LinkedIn in English only. No LinkedIn folder in the other
    languages (a stale one is removed), no About in their JSON, no LinkedIn selection."""
    s = prepare(EXAMPLE, REPOSITORY_CONFIG, BUILD)
    stale = tmp_path / "content" / "pt-BR" / "linkedin" / "about.txt"
    stale.parent.mkdir(parents=True)
    stale.write_text("old\n", encoding="utf-8")
    written = build_public(s, tmp_path)
    content = tmp_path / "content"
    assert (content / "en" / "linkedin" / "about.txt").is_file()
    assert not (content / "pt-BR" / "linkedin").exists()
    assert not (content / "es-419" / "linkedin").exists()
    assert not [p for p in written if "linkedin" in p.parts and "en" not in p.parts]
    for lang, about in (("en", True), ("pt-BR", False), ("es-419", False)):
        payload = json.loads((content / lang / "extended.json").read_text("utf-8"))
        assert (payload["linkedin_about"] is not None) is about
    with pytest.raises(BuildError, match="pt-BR: no LinkedIn texts"):
        resume(s, "extended", "pt-BR", channel="linkedin")


def test_linkedin_limits_only_in_linkedin_languages(tmp_path: Path) -> None:
    """An About over the limit in pt-BR stops the build only when pt-BR has LinkedIn texts."""

    def long(t: dict[str, Any]) -> None:
        t["linkedin"]["about"] = "x" * LIMITS["about"].max

    path = write(tmp_path, translations={"pt-BR": long})
    with pytest.raises(BuildError, match="over LinkedIn's limits"):
        build_public(prepare(path, CONFIG, BUILD), tmp_path / "every")
    build_public(prepare(path, REPOSITORY_CONFIG, BUILD), tmp_path / "en")
