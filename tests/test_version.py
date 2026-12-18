"""The version tag and the timezone table: pinned moments, never the wall clock."""

from __future__ import annotations

import importlib.util
import json
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import pytest
from test_data import CONFIG, EXAMPLE, ROOT

from cv import build, version
from cv.build import prepare
from cv.config import Config
from cv.errors import BuildError

SP = "America/Sao_Paulo"
# 2026-12-17 08:11:00 in São Paulo (UTC-3).
MOMENT = datetime(2026, 12, 17, 11, 11, tzinfo=UTC)


def config(suffix: str) -> Config:
    return CONFIG.model_copy(update={"tz_suffix": suffix})


def test_the_tag_of_the_plan() -> None:
    assert version.tag(MOMENT, SP, CONFIG) == "20261217.081100.BRT"
    assert version.tag(MOMENT, SP, config("name")) == "20261217.081100.America-Sao_Paulo"
    assert version.tag(MOMENT, SP, config("offset")) == "20261217.081100.-0300"


def test_the_moment_is_seen_in_the_timezone_of_the_data() -> None:
    # 01:30 UTC on the 18th is still the 17th in São Paulo.
    late = datetime(2026, 12, 18, 1, 30, 5, tzinfo=UTC)
    assert version.tag(late, SP, CONFIG) == "20261217.223005.BRT"
    assert version.tag(late, "Asia/Kolkata", config("offset")) == "20261218.070005.+0530"


@pytest.mark.parametrize(
    ("zone", "moment", "abbr"),
    [
        ("Europe/Berlin", datetime(2026, 1, 15, tzinfo=UTC), "CET"),
        ("Europe/Berlin", datetime(2026, 7, 15, tzinfo=UTC), "CEST"),  # daylight saving
        ("America/New_York", datetime(2026, 7, 15, tzinfo=UTC), "EDT"),
        ("Australia/Lord_Howe", datetime(2026, 1, 15, tzinfo=UTC), "LHDT"),  # from CLDR
        ("Brazil/East", MOMENT, "BRT"),  # a link: the same as America/Sao_Paulo
        ("UTC", MOMENT, "UTC"),
        ("Etc/GMT+3", MOMENT, "-03"),  # no letters anywhere: tzdata's numeric form
        ("America/Argentina/Buenos_Aires", MOMENT, "ART"),  # CLDR es_AR
    ],
)
def test_abbreviations_follow_the_date(zone: str, moment: datetime, abbr: str) -> None:
    assert version.tag(moment, zone, CONFIG).endswith(f".{abbr}")


def test_offsets_follow_daylight_saving() -> None:
    assert version.tag(datetime(2026, 1, 15, tzinfo=UTC), "Europe/Berlin", config("offset")) == (
        "20260115.010000.+0100"
    )
    assert version.tag(datetime(2026, 7, 15, tzinfo=UTC), "Europe/Berlin", config("offset")) == (
        "20260715.020000.+0200"
    )


def test_a_state_missing_from_the_table_keeps_tzdata(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(version, "table", dict)
    assert version.tag(MOMENT, SP, CONFIG) == "20261217.081100.-03"


def test_tags_are_safe_for_git_and_urls() -> None:
    allowed = set("0123456789.ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_-+")
    for zone in (
        "America/Sao_Paulo",
        "America/Argentina/Buenos_Aires",
        "Etc/GMT+3",
        "Asia/Kolkata",
    ):
        for suffix in ("abbr", "name", "offset"):
            assert set(version.tag(MOMENT, zone, config(suffix))) <= allowed


@pytest.mark.parametrize("suffix", ["abbr", "name", "offset"])
def test_the_repeated_hour_comes_back_from_its_tag(suffix: str) -> None:
    """Berlin, 2026-10-25: 02:30 happens twice, in CEST (+0200) and then in CET (+0100). The tag
    gives back the moment it was made from, so a release in that hour builds the same tag."""
    berlin = "Europe/Berlin"
    for moment in (
        datetime(2026, 10, 25, 0, 30, tzinfo=UTC),
        datetime(2026, 10, 25, 1, 30, tzinfo=UTC),
        datetime(2026, 7, 1, 12, tzinfo=UTC),
    ):
        tag = version.tag(moment, berlin, config(suffix))
        back = version.moment(tag, berlin)
        assert version.tag(back, berlin, config(suffix)) == tag
        if suffix != "name":  # the name does not tell the two hours apart: same tag either way
            assert back.timestamp() == moment.timestamp()  # == is False for a repeated hour
    assert version.tag(datetime(2026, 10, 25, 1, 30, tzinfo=UTC), berlin, CONFIG).endswith(".CET")
    # A suffix that names neither hour: the first one.
    assert version.moment("20261025.023000.XYZ", berlin).utcoffset() == timedelta(hours=2)


def test_a_naive_moment_is_refused() -> None:
    with pytest.raises(ValueError, match="no timezone"):
        version.tag(datetime(2026, 12, 17, 8, 11), SP, CONFIG)


# --- the build -----------------------------------------------------------------------------------


def test_prepare_takes_the_moment() -> None:
    src = prepare(EXAMPLE, CONFIG, MOMENT)
    assert src.build_date == date(2026, 12, 17)
    assert src.version == "20261217.081100.BRT"


def test_prepare_takes_a_date_as_midnight() -> None:
    assert prepare(EXAMPLE, CONFIG, date(2026, 12, 17)).version == "20261217.000000.BRT"


def test_prepare_defaults_to_now(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(build, "now", lambda data: MOMENT.astimezone(ZoneInfo(SP)))  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    assert prepare(EXAMPLE, CONFIG).version == "20261217.081100.BRT"


def test_prepare_refuses_a_naive_moment() -> None:
    with pytest.raises(BuildError, match="no timezone"):
        prepare(EXAMPLE, CONFIG, datetime(2026, 12, 17, 8, 11))


def test_now_is_aware_and_in_the_data_timezone() -> None:
    src = prepare(EXAMPLE, CONFIG, MOMENT)
    moment = build.now(src.data)
    assert isinstance(moment.tzinfo, ZoneInfo) and moment.tzinfo.key == SP


# --- the table -----------------------------------------------------------------------------------


def generator() -> Any:
    spec = importlib.util.spec_from_file_location("tz_table", ROOT / "scripts" / "tz_table.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_table_is_what_the_script_writes() -> None:
    """Never edited by hand: after upgrading tzdata or babel, run scripts/tz_table.py."""
    path = Path(version.__file__).parent / version.TABLE
    assert path.read_text(encoding="utf-8") == generator().render(), (
        "src/cv/tz_table.json is stale: run `uv run python scripts/tz_table.py`"
    )


def test_the_table_has_every_column() -> None:
    data = json.loads((Path(version.__file__).parent / version.TABLE).read_text(encoding="utf-8"))
    rows = {(r["zone"], r["dst"]): r for r in data["zones"]}
    assert rows[SP, False] == {
        "abbr": "BRT", "zone": SP, "offset": "-0300", "dst": False, "tzdata": "-03",
    }  # fmt: skip
    assert data["source"]["window"] == ["2020-01-01", "2040-01-01"]


def test_offset_format() -> None:
    script = generator()
    assert (script.offset(-10800), script.offset(19800), script.offset(0)) == (
        "-0300",
        "+0530",
        "+0000",
    )
