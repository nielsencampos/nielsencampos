# pyright: basic
"""The explanations of the topics in topics/: the files of the repository, the checks of
`cv validate` and what `cv build` copies into content/."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from test_data import CONFIG, EXAMPLE, ROOT, messages, run

from cv import topics
from cv.load import load_data
from cv.topics import FOLDER, TopicFileError, check, explanation, read, slug

LANGS = CONFIG.languages
GOOD = """---
topic: {topic}
{extra}---
One paragraph.

Another one.
"""


def put(folder: Path, name: str, topic: str, extra: str = "", body: str | None = None) -> Path:
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    text = GOOD.format(topic=topic, extra=extra) if body is None else body
    path.write_text(text, encoding="utf-8")
    return path


def explain_all(folder: Path, names: list[str]) -> None:
    """Every topic of the list explained in every language, the main file with a logo."""
    put(folder, "logos/x.svg", "", body="<svg/>")
    for name in names:
        put(folder, f"{slug(name)}.md", name, "logo: logos/x.svg\n")
        for lang in CONFIG.translations:
            put(folder, f"{slug(name)}.{lang}.md", name)


# --- names -------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("topic", "expected"),
    [
        ("Snowflake", "snowflake"),
        ("CI/CD", "ci-cd"),
        ("Client-Facing Delivery", "client-facing-delivery"),
        ("C++", "c-plus-plus"),
        ("C#", "c-sharp"),
        ("Fundação de Dados", "fundacao-de-dados"),
        ("  dbt  ", "dbt"),
    ],
)
def test_slug(topic: str, expected: str) -> None:
    assert slug(topic) == expected


def test_slug_needs_a_letter() -> None:
    with pytest.raises(ValueError, match="no letter or digit"):
        slug("/ —")


# --- the files of the repository ---------------------------------------------------------------


MAIN_FILES = sorted(p for p in FOLDER.glob("*.md") if p.name.count(".") == 1)


@pytest.mark.parametrize("path", MAIN_FILES, ids=lambda p: p.stem)
def test_every_explanation_is_complete(path: Path) -> None:
    """Named after its topic, in every language, 1 to 3 paragraphs, the same count in each."""
    main = read(path)
    assert slug(main.topic) == path.stem
    counts = set()
    for lang in LANGS:
        assert topics.check_file(FOLDER, main.topic, lang, CONFIG) == []
        counts.add(explanation(FOLDER, main.topic, lang, CONFIG).paragraphs)
    assert len(counts) == 1, "the translations say it in the same number of paragraphs"


def test_no_stray_files() -> None:
    """Every translation has its main file, every logo is used and listed in the NOTICE."""
    mains = {p.stem for p in MAIN_FILES}
    for path in FOLDER.glob("*.*.md"):
        stem, lang, _ = path.name.rsplit(".", 2)
        assert lang in CONFIG.translations and stem in mains, path.name
    used = {read(p).logo for p in MAIN_FILES} - {None}
    logos = {f"logos/{p.name}" for p in (FOLDER / "logos").glob("*.svg")}
    assert used == logos
    notice = (FOLDER / "logos" / "NOTICE").read_text(encoding="utf-8")
    for logo in logos:
        assert f"\n{logo.removeprefix('logos/')}  " in notice, logo


def test_the_example_is_explained() -> None:
    data = load_data(EXAMPLE)
    assert check(data, CONFIG, strict=True) == []


# --- reading and checking ----------------------------------------------------------------------


def test_read_errors(tmp_path: Path) -> None:
    with pytest.raises(TopicFileError, match="no front matter"):
        read(put(tmp_path, "a.md", "", body="Just text.\n"))
    with pytest.raises(TopicFileError, match="bad front matter"):
        read(put(tmp_path, "b.md", "B", "colour: red\n"))
    with pytest.raises(TopicFileError, match="bad front matter"):
        read(put(tmp_path, "c.md", "", body="---\n[unclosed\n---\nText.\n"))


def test_translation_uses_the_main_logo_and_links(tmp_path: Path) -> None:
    link = '  - {title: Docs, url: "https://example.com/docs"}\n'
    put(tmp_path, "logos/s.svg", "", body="<svg/>")
    put(tmp_path, "snowflake.md", "Snowflake", f"logo: logos/s.svg\nlinks:\n{link}")
    put(tmp_path, "snowflake.pt-BR.md", "Snowflake")
    own = '  - {title: Documentação, url: "https://example.com/pt"}\n'
    put(tmp_path, "snowflake.es-419.md", "Snowflake", f"links:\n{own}")
    pt = explanation(tmp_path, "Snowflake", "pt-BR", CONFIG)
    assert pt.logo == "logos/s.svg"
    assert [str(link.url) for link in pt.links] == ["https://example.com/docs"]
    es = explanation(tmp_path, "Snowflake", "es-419", CONFIG)
    assert [link.title for link in es.links] == ["Documentação"]


def test_check_file_problems(tmp_path: Path) -> None:
    put(tmp_path, "a.md", "Other")
    put(tmp_path, "b.md", "B", body="---\ntopic: B\n---\n\n")
    put(tmp_path, "c.md", "C", body="---\ntopic: C\n---\n1\n\n2\n\n3\n\n4\n")
    put(tmp_path, "d.md", "D", "logo: logos/none.svg\n")
    put(tmp_path, "d.pt-BR.md", "D", "logo: logos/none.svg\n")
    put(tmp_path, "e.md", "E", body="nothing")

    def problems(topic: str, lang: str = "en") -> list[str]:
        return topics.check_file(tmp_path, topic, lang, CONFIG)

    assert problems("A") == ["a.md: its topic is 'Other', not 'A'"]
    assert problems("B") == ["b.md: 0 paragraphs, expected 1 to 3"]
    assert problems("C") == ["c.md: 4 paragraphs, expected 1 to 3"]
    assert problems("D") == [f"d.md: the logo logos/none.svg is not in {tmp_path.name}/"]
    assert problems("D", "pt-BR") == ["d.pt-BR.md: the logo belongs in the main file only"]
    assert problems("E") == ["e.md: no front matter between --- lines at the top"]


def test_check_missing_is_a_warning_or_an_error(tmp_path: Path) -> None:
    data = load_data(EXAMPLE)
    names = [t.topic for group in data.topics.values() for t in group]
    explain_all(tmp_path, names)
    assert check(data, CONFIG, strict=True, folder=tmp_path) == []
    (tmp_path / "dbt.pt-BR.md").unlink()
    put(tmp_path, "aws.md", "AWS", body="no front matter")
    lenient = [str(p) for p in check(data, CONFIG, strict=False, folder=tmp_path)]
    assert lenient == [
        f"warning: topics.data[dbt]: no explanation in {tmp_path.name}/dbt.pt-BR.md",
        "error: topics.delivery[AWS]: aws.md: no front matter between --- lines at the top",
    ]
    strict = [str(p) for p in check(data, CONFIG, strict=True, folder=tmp_path)]
    assert strict[0].startswith("error: topics.data[dbt]: no explanation")


def test_validate_checks_the_explanations(tmp_path: Path) -> None:
    def add(d):
        d["topics"]["data"].append({"topic": "Data Lakehouse", "evidence": "Data Engineer"})

    missing = "topics.data[Data Lakehouse]: no explanation in topics/data-lakehouse.md"
    assert f"error: {missing}" in messages(run(tmp_path, add))
    assert f"warning: {missing}" in messages(run(tmp_path, add, strict=False))


# --- what the build copies ---------------------------------------------------------------------


def test_write(tmp_path: Path) -> None:
    data = load_data(EXAMPLE)
    names = [t.topic for group in data.topics.values() for t in group]
    folder = tmp_path / "topics"
    explain_all(folder, names)
    (folder / "dbt.es-419.md").unlink()  # not explained there: no page in that language
    content = tmp_path / "content"
    written = topics.write(data, CONFIG, content, folder)
    assert content / "logos" / "x.svg" in written
    assert not (content / "es-419" / "topics" / "dbt.json").exists()
    payload = json.loads((content / "pt-BR" / "topics" / "data-quality.json").read_text("utf-8"))
    assert payload == {
        "topic": "Data Quality",
        "slug": "data-quality",
        "logo": "logos/x.svg",
        "links": [],
        "body": "One paragraph.\n\nAnother one.",
    }


def test_the_build_copies_the_explanations(tmp_path: Path) -> None:
    from test_build import BUILD

    from cv.build import build_public, prepare

    build_public(prepare(EXAMPLE, CONFIG, BUILD), tmp_path)
    for lang in LANGS:
        found = json.loads((tmp_path / "content" / lang / "topics" / "snowflake.json").read_text())
        assert found["logo"] == "logos/snowflake.svg"
        assert found["links"]
    assert (tmp_path / "content" / "logos" / "snowflake.svg").is_file()
    assert ROOT / "topics" == FOLDER
