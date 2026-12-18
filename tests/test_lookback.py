"""No dated experience outside lookback_years, read back from what the build wrote: the committed
content/ (when the repository has one) and builds of the example. By END date, against the build
date of each file, the whole end month counting, as cv.select.in_window does."""

from __future__ import annotations

import calendar
import json
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from test_data import CONFIG, EXAMPLE, ROOT, write

from cv import build
from cv.build import build_public, prepare
from cv.config import load_config
from cv.schema import SIZES
from cv.select import years_before


def end_of(written: str, words: dict[str, Any]) -> date | None:
    """ "Nov 2026" in the words of its language -> 30 Nov 2026; "Present" -> None."""
    if written == words["present"]:
        return None
    name, year = written.rsplit(" ", 1)
    month = list(words["months"]).index(name) + 1
    return date(int(year), month, calendar.monthrange(int(year), month)[1])


def outside(content: Path, lookback_years: int) -> list[str]:
    """Every experience of content/ that ended before the window of its build."""
    found: list[str] = []
    # One folder per language; content/logos/ holds the logos of the topics.
    for folder in sorted(p for p in content.iterdir() if (p / "labels.json").is_file()):
        words = json.loads((folder / "labels.json").read_text(encoding="utf-8"))
        for size in SIZES:
            path = folder / f"{size}.json"
            resume = json.loads(path.read_text(encoding="utf-8"))
            limit = years_before(date.fromisoformat(resume["build_date"]), lookback_years)
            for exp in resume["experience"]:
                end = end_of(exp["end"], words)
                if end is not None and end < limit:
                    found.append(f"{path}: {exp['id']} ended {exp['end']}, before {limit}")
    return found


@pytest.fixture
def no_pdfs(monkeypatch: pytest.MonkeyPatch) -> None:
    """Only content/ is read here: the PDFs have tests of their own."""

    def render(*_: object) -> build.pdf.Rendered:
        return build.pdf.Rendered(pdf=b"", pages=1)

    monkeypatch.setattr(build.pdf, "render", render)


def build_example(out: Path, on: date) -> Path:
    """The example, built on that day. Once Globex (the only proof of Mentoring) leaves the window
    the topic would have no proof and the build would stop: it goes with the role."""
    data = EXAMPLE
    if on > date(2033, 2, 28):
        (out / "data").mkdir()
        data = write(
            out / "data",
            lambda d: d["topics"]["delivery"].remove(
                {"topic": "Mentoring", "evidence": "Mentored"}
            ),
        )
    build_public(prepare(data, CONFIG, on), out)
    return out / "content"


def ids(content: Path) -> set[str]:
    resume = json.loads((content / "en" / "extended.json").read_text(encoding="utf-8"))
    return {exp["id"] for exp in resume["experience"]}


def test_committed_content() -> None:
    content = ROOT / "content"
    if not content.is_dir():
        pytest.skip("no content/ committed (a fresh copy of the template)")
    assert outside(content, load_config(ROOT / "cv.toml").lookback_years) == []


@pytest.mark.usefixtures("no_pdfs")
@pytest.mark.parametrize("on", [date(2026, 12, 17), date(2033, 2, 28), date(2033, 3, 1)])
def test_example_builds(tmp_path: Path, on: date) -> None:
    content = build_example(tmp_path, on)
    assert outside(content, CONFIG.lookback_years) == []
    # The experience that ended in Feb 2023 is in the window through 28 Feb 2033, then out.
    assert ("globex" in ids(content)) == (on <= date(2033, 2, 28))


@pytest.mark.usefixtures("no_pdfs")
def test_the_check_sees_an_old_item(tmp_path: Path) -> None:
    content = build_example(tmp_path, date(2026, 12, 17))
    path = content / "pt-BR" / "medium.json"
    resume = json.loads(path.read_text(encoding="utf-8"))
    resume["build_date"] = "2040-01-01"  # as if the selection had kept it
    path.write_text(json.dumps(resume), encoding="utf-8")
    (found,) = outside(content, CONFIG.lookback_years)
    assert "pt-BR/medium.json: globex ended fev 2023, before 2030-01-01" in found
