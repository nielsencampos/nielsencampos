# pyright: basic
# Tests edit raw YAML (dicts of Any) in lambdas; strict mode would only add noise here.
"""The schema, the cross-item checks and the translations, on example_data.yml and broken copies."""

from __future__ import annotations

import copy
import re
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Any

import pytest
import yaml

from cv.build import prepare, resume
from cv.cli import main
from cv.config import Config, load_config
from cv.i18n import flatten, source_texts, translation_file
from cv.load import DataError, Report, load_data, validate
from cv.schema import YearMonth

ROOT = Path(__file__).parent.parent
EXAMPLE = ROOT / "example_data.yml"
CONFIG = load_config(ROOT / "cv.toml")
LANGS = ("pt-BR", "es-419")


def raw_example() -> dict[str, Any]:
    return yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))


def raw_translation(lang: str) -> dict[str, Any]:
    return yaml.safe_load(translation_file(EXAMPLE, lang).read_text(encoding="utf-8"))


Edit = Callable[[dict[str, Any]], object]


def write(
    tmp_path: Path,
    edit: Edit | None = None,
    translations: dict[str, Edit] | None = None,
) -> Path:
    """A copy of the example in tmp_path, with edits to the main file and to the translations."""
    data = copy.deepcopy(raw_example())
    if edit:
        edit(data)
    path = tmp_path / "data.yml"
    path.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    for lang in LANGS:
        translated = raw_translation(lang)
        if translations and lang in translations:
            translations[lang](translated)
        translation_file(path, lang).write_text(
            yaml.safe_dump(translated, allow_unicode=True), encoding="utf-8"
        )
    return path


def run(tmp_path: Path, edit: Edit | None = None, strict: bool = True, **kw: Any) -> Report:
    return validate(write(tmp_path, edit, **kw), CONFIG, strict=strict)


def messages(report: Report) -> list[str]:
    return [str(p) for p in report.problems]


# --- the example -------------------------------------------------------------------------------


def test_example_is_valid_and_fully_translated() -> None:
    report = validate(EXAMPLE, CONFIG, strict=True)
    assert report.problems == []
    assert report.data is not None
    assert report.data.identity.name == "Alex Example"


def test_config() -> None:
    assert CONFIG.main_language == "en"
    assert CONFIG.translations == ["pt-BR", "es-419"]
    assert CONFIG.lookback_years == 10
    with pytest.raises(ValueError, match="listed twice"):
        Config(languages=["en", "en"])


def test_linkedin_languages() -> None:
    assert CONFIG.linkedin == ["en"]  # this repository's profile is in English only
    everything = ["en", "pt-BR", "es-419"]
    assert Config(languages=everything).linkedin == everything  # the default: every language
    # In the order of languages, whatever the order written.
    assert Config(languages=everything, linkedin_languages=["es-419", "en"]).linkedin == [
        "en",
        "es-419",
    ]
    with pytest.raises(ValueError, match="fr not in languages"):
        Config(languages=everything, linkedin_languages=["fr"])
    with pytest.raises(ValueError, match="listed twice"):
        Config(languages=everything, linkedin_languages=["en", "en"])


def test_a_language_without_linkedin_needs_no_linkedin_about(tmp_path: Path) -> None:
    def edit(t: dict[str, Any]) -> None:
        del t["linkedin"]

    path = write(tmp_path, translations={"pt-BR": edit})
    assert validate(path, CONFIG, strict=True).problems == []
    every = CONFIG.model_copy(update={"linkedin_languages": None})
    assert messages(validate(path, every, strict=True)) == [
        "error: data.pt-BR.yml: linkedin.about: not translated"
    ]


# --- schema ------------------------------------------------------------------------------------


def test_year_month() -> None:
    assert YearMonth.parse("2025-02") == YearMonth(2025, 2)
    assert YearMonth.parse(YearMonth(2025, 2)) == YearMonth(2025, 2)
    assert str(YearMonth(2025, 2)) == "2025-02"
    assert YearMonth(2024, 2).last_day == date(2024, 2, 29)
    assert YearMonth(2026, 12).last_day == date(2026, 12, 31)
    for bad in ("2025-13", "2025", 2025, "Feb 2025"):
        with pytest.raises(ValueError, match="year and month"):
            YearMonth.parse(bad)


def bullet(data: dict[str, Any], exp: int = 0, index: int = 0) -> dict[str, Any]:
    return data["experience"][exp]["bullets"][index]


@pytest.mark.parametrize(
    ("edit", "expected"),
    [
        (lambda d: bullet(d).update(sizes=["short", "extended"]), "must also be in every longer"),
        (lambda d: bullet(d).update(sizes=["medium", "medium"]), "listed twice"),
        (lambda d: bullet(d).update(sizes=[]), "at least 1"),
        (
            lambda d: bullet(d).update(tags=["manager"]),
            "experience[acme-senior].bullets[migration].tags",
        ),
        (lambda d: bullet(d).update(color="blue"), "Extra inputs are not permitted"),
        (lambda d: bullet(d).update(id="Not An Id"), "should match pattern"),
        (lambda d: bullet(d, 0, 1).update(id="migration"), "bullet id 'migration' is used twice"),
        (lambda d: d["experience"][1].update(id="acme-senior"), "experience id 'acme-senior'"),
        (lambda d: d["experience"][0].update(start="2023-14"), "year and month"),
        (lambda d: d["experience"][1].update(end="2017-01"), "is before start"),
        (lambda d: d["education"][0].update(end="present"), "education[bsc].end"),
        (lambda d: d["identity"].update(phone="11 98765-4321"), "identity.phone"),
        (lambda d: d["identity"].update(headline={"en": "x"}), "identity.headline"),
        (lambda d: d["settings"].update(timezone="Brazil/Nowhere"), "is not an IANA timezone"),
        (
            lambda d: d["languages"].append({"name": "English", "level": "C1"}),
            "language is listed twice",
        ),
        (lambda d: d["topics"]["data"].append("dbt"), "topic is listed twice"),
        (lambda d: d.pop("linkedin"), "linkedin: Field required"),
    ],
)
def test_schema_errors(tmp_path: Path, edit: Edit, expected: str) -> None:
    with pytest.raises(DataError, match=re.escape(expected)):
        run(tmp_path, edit)


def test_certification_expiry() -> None:
    data = load_data(EXAMPLE)
    cert = data.certifications[0]
    assert not cert.expired(date(2027, 5, 31))
    assert cert.expired(date(2027, 6, 1))
    assert not cert.model_copy(update={"valid_through": None}).expired(date(2100, 1, 1))
    lapsed = cert.model_copy(update={"lapsed": True})
    assert not lapsed.expired(date(2027, 4, 30))
    assert lapsed.expired(date(2027, 5, 1))
    assert lapsed.expired(date(2027, 6, 1))
    assert not lapsed.model_copy(update={"valid_through": None}).expired(date(2100, 1, 1))


# --- load errors -------------------------------------------------------------------------------


def test_load_errors(tmp_path: Path) -> None:
    with pytest.raises(DataError, match="file not found"):
        load_data(tmp_path / "missing.yml")
    broken = tmp_path / "broken.yml"
    broken.write_text("a: [", encoding="utf-8")
    with pytest.raises(DataError, match="not valid YAML"):
        load_data(broken)
    broken.write_text("- a list", encoding="utf-8")
    with pytest.raises(DataError, match="mapping of sections"):
        load_data(broken)


# --- cross-item checks -------------------------------------------------------------------------


def test_forbidden_terms_in_data_and_translations(tmp_path: Path) -> None:
    def in_data(d: dict[str, Any]) -> None:
        bullet(d)["text"] += " Client: umbrella corp."

    def in_translation(t: dict[str, Any]) -> None:
        t["identity"]["pitch"] += " Umbrella Corp"

    report = run(tmp_path, in_data, translations={"pt-BR": in_translation})
    assert messages(report) == [
        "error: experience[acme-senior].bullets[migration].text: mentions forbidden term #1",
        "error: data.pt-BR.yml: identity.pitch: mentions forbidden term #1",
    ]


def test_forbidden_terms_match_whole_words(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["settings"]["forbidden_terms"] = ["Acme"]
        d["experience"][0]["company"] = "Acmesoft"  # not a whole word
        d["experience"][0]["id"] = "acme-senior"  # a whole word: ids end up in file names
        d["experience"][0]["stack"].append("Acme")  # only this one

    # Not strict: Leadership has no explanation in topics/ either, a warning here.
    assert [m for m in messages(run(tmp_path, edit, strict=False)) if m.startswith("error")] == [
        "error: experience[acme-senior].id: mentions forbidden term #1",
        "error: experience[acme-senior].stack[4]: mentions forbidden term #1",
    ]


def test_forbidden_term_across_a_line_break(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        bullet(d)["text"] += " Client: Umbrella\nCorp."

    assert messages(run(tmp_path, edit, strict=False)) == [
        "error: experience[acme-senior].bullets[migration].text: mentions forbidden term #1",
    ]


def test_topic_evidence_across_a_line_break(tmp_path: Path) -> None:
    """A phrase wrapped inside one text proves a topic; two neighbours of a stack do not."""

    def edit(d: dict[str, Any]) -> None:
        bullet(d)["text"] += " Led a\nteam."
        d["experience"][0]["stack"] += ["Blue", "Green"]
        d["topics"]["data"] += [
            {"topic": "Leadership", "evidence": "Led a team"},
            {"topic": "Deploys", "evidence": "Blue Green"},
        ]

    assert [m for m in messages(run(tmp_path, edit, strict=False)) if m.startswith("error")] == [
        "error: topics.data[Deploys]: its evidence 'Blue Green' is not in any bullet, stack, "
        "skill or summary",
    ]


def test_topic_without_evidence(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["topics"]["data"] += ["Kafka", {"topic": "Leadership", "evidence": "Led a team"}]
        d["linkedin"]["about"] += "\nKafka"  # the About does not prove anything

    # Not strict: Leadership has no explanation in topics/ either, a warning here.
    assert [m for m in messages(run(tmp_path, edit, strict=False)) if m.startswith("error")] == [
        "error: topics.data[Kafka]: the topic 'Kafka' is not in any bullet, stack, skill or "
        "summary",
        "error: topics.data[Leadership]: its evidence 'Led a team' is not in any bullet, stack, "
        "skill or summary",
    ]


def test_learning_is_gone(tmp_path: Path) -> None:
    """There is no learning mark any more: a file that still has one says where."""

    def edit(d: dict[str, Any]) -> None:
        d["skills"]["languages"].append({"name": "Go", "learning": True})
        d["topics"]["delivery"][2] = {"topic": "Kubernetes", "learning": True}

    with pytest.raises(DataError) as error:
        run(tmp_path, edit)
    assert "skills.languages[Go].learning: Extra inputs are not permitted" in str(error.value)
    assert "topics.delivery[2].learning: Extra inputs are not permitted" in str(error.value)


def test_about_does_not_repeat_the_pitch(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["linkedin"]["about"] = d["identity"]["pitch"] + "\n\n" + d["linkedin"]["about"]

    # Not strict: Leadership has no explanation in topics/ either, a warning here.
    assert [m for m in messages(run(tmp_path, edit, strict=False)) if m.startswith("error")] == [
        "error: linkedin.about: starts with identity.pitch, which the build already adds"
    ]


def test_todo_is_a_warning(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        bullet(d, 1, 1)["todo"] = "how many engineers?"
        d["interests"][0]["todo"] = "keep it?"

    report = run(tmp_path, edit)
    assert report.errors == []
    assert messages(report) == [
        "warning: experience[globex].bullets[mentoring]: todo: how many engineers?",
        "warning: interests[hiking]: todo: keep it?",
    ]


# --- translations ------------------------------------------------------------------------------


def test_translation_missing_and_unknown_keys(tmp_path: Path) -> None:
    def edit(t: dict[str, Any]) -> None:
        del t["experience"]["globex"]["bullets"]["spark"]
        t["experience"]["globex"]["bullets"]["old-bullet"] = "Texto antigo."

    strict = run(tmp_path, translations={"pt-BR": edit})
    assert messages(strict) == [
        "error: data.pt-BR.yml: experience.globex.bullets.old-bullet: not in the main file "
        "(renamed or removed?)",
        "error: data.pt-BR.yml: experience.globex.bullets.spark: not translated",
    ]
    loose = run(tmp_path, translations={"pt-BR": edit}, strict=False)
    assert [p.level for p in loose.problems] == ["error", "warning"]


def test_the_country_of_the_location_is_translated(tmp_path: Path) -> None:
    """The country of the public location is a text like the headline; the rest of the address
    (city, state and the private fields) is not."""
    sources = source_texts(load_data(EXAMPLE))
    assert sources[("identity", "address", "country")] == "United States"
    assert [k for k in sources if k[:2] == ("identity", "address")] == [
        ("identity", "address", "country")
    ]

    def edit(t: dict[str, Any]) -> None:
        del t["identity"]["address"]

    assert messages(run(tmp_path, translations={"es-419": edit})) == [
        "error: data.es-419.yml: identity.address.country: not translated"
    ]


def test_the_other_countries_of_the_nationality_are_translated(tmp_path: Path) -> None:
    """Only those that differ from the country of the address, which has its own key."""
    sources = source_texts(load_data(EXAMPLE))
    assert [k for k in sources if k[:2] == ("identity", "countries")] == [
        ("identity", "countries", "Italy")
    ]

    def untranslated(t: dict[str, Any]) -> None:
        del t["identity"]["countries"]

    assert messages(run(tmp_path, translations={"pt-BR": untranslated})) == [
        "error: data.pt-BR.yml: identity.countries.Italy: not translated"
    ]

    def home(d: dict[str, Any]) -> None:
        d["identity"]["other_citizenships"] = ["United States"]

    both = {"pt-BR": untranslated, "es-419": untranslated}
    assert messages(run(tmp_path, home, translations=both)) == []


def test_a_company_and_a_skill_may_be_translated(tmp_path: Path) -> None:
    """Optional: the example translates none and is valid. A key of no item is still an error."""

    def edit(t: dict[str, Any]) -> None:
        t["experience"]["globex"]["company"] = "Autônomo"
        t["skills"] = {"Python": "Píton"}

    assert messages(run(tmp_path, translations={"pt-BR": edit})) == []
    src = prepare(tmp_path / "data.yml", CONFIG)
    translated = resume(src, size="extended", lang="pt-BR")
    assert "Autônomo" in [e.company for e in translated.experience]
    assert [s.name for s in translated.skills["languages"]] == ["Píton", "SQL"]
    for lang in ("en", "es-419"):
        other = resume(src, size="extended", lang=lang)
        assert "Autônomo" not in [e.company for e in other.experience]
        assert other.skills["languages"][0].name == "Python"

    def unknown(t: dict[str, Any]) -> None:
        t["skills"] = {"COBOL": "COBOL"}

    assert messages(run(tmp_path, translations={"pt-BR": unknown})) == [
        "error: data.pt-BR.yml: skills.COBOL: not in the main file (renamed or removed?)"
    ]


def test_translation_file_missing_or_malformed(tmp_path: Path) -> None:
    path = write(tmp_path)
    translation_file(path, "pt-BR").unlink()
    translation_file(path, "es-419").write_text("identity:\n  pitch: ''\n", encoding="utf-8")
    report = validate(path, CONFIG, strict=False)
    assert messages(report) == [
        "warning: data.pt-BR.yml: no translation file",
        "error: data.es-419.yml: identity.pitch: empty text",
    ]


def test_flatten() -> None:
    assert flatten({"a": {"b": " x "}, "c": "y"}) == {("a", "b"): "x", ("c",): "y"}
    for bad in ({"a": 1}, {"a": {}}, None):
        with pytest.raises(ValueError, match="expected text or a mapping"):
            flatten(bad)


def test_translation_file_name() -> None:
    assert translation_file(Path("x/data.yml"), "pt-BR") == Path("x/data.pt-BR.yml")


# --- the command -------------------------------------------------------------------------------


def test_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    config = str(ROOT / "cv.toml")
    assert main(["validate", "--data", str(EXAMPLE), "--config", config, "--strict"]) == 0
    assert "valid (0 warning(s))" in capsys.readouterr().out

    path = write(tmp_path, lambda d: bullet(d).update(todo="a number?"))
    translation_file(path, "pt-BR").unlink()
    assert main(["validate", "--data", str(path), "--config", config]) == 0
    assert "valid (2 warning(s))" in capsys.readouterr().out
    assert main(["validate", "--data", str(path), "--config", config, "--strict"]) == 1
    assert "1 error(s), 1 warning(s)" in capsys.readouterr().err

    assert main(["validate", "--data", str(tmp_path / "nope.yml"), "--config", config]) == 1
    assert "file not found" in capsys.readouterr().err
