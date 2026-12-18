"""The version tag of a build: the one place that writes it.

YYYYMMDD.HHMMSS.TZ: the moment of the build in the timezone of data.yml (settings.timezone, an IANA
name), TZ written as cv.toml's tz_suffix says:

- abbr (default): the abbreviation in force at that moment (BRT, CET or CEST), from tz_table.json,
  which scripts/tz_table.py generates from the official tzdata (and CLDR, where tzdata only has a
  number such as -03); the numeric form when there are no letters for it.
- name: the IANA name with / as - (America-Sao_Paulo), so it fits in a git tag and a URL.
- offset: the UTC offset at that moment (-0300).

See docs/adr/0002-version-by-timestamp.md.
"""

from __future__ import annotations

import json
from datetime import datetime
from functools import cache
from importlib import resources
from typing import Any, cast
from zoneinfo import ZoneInfo

from cv.config import Config

FORMAT = "%Y%m%d.%H%M%S"
TABLE = "tz_table.json"


@cache
def table() -> dict[tuple[str, str, bool], str]:
    """(zone, tzdata abbreviation, daylight saving) -> the abbreviation of the tag."""
    data = json.loads(resources.files("cv").joinpath(TABLE).read_text(encoding="utf-8"))
    rows = cast(list[dict[str, Any]], data["zones"])
    return {(r["zone"], r["tzdata"], r["dst"]): r["abbr"] for r in rows}


def offset(local: datetime) -> str:
    """-0300, +0530."""
    return local.strftime("%z")


def abbreviation(local: datetime) -> str:
    """BRT for America/Sao_Paulo, where tzdata says -03; tzdata's own when the table lacks it (a
    system tzdata newer than the table)."""
    zone = cast(ZoneInfo, local.tzinfo).key
    tzdata = str(local.tzname())
    return table().get((zone, tzdata, bool(local.dst())), tzdata)


def suffix(local: datetime, config: Config) -> str:
    match config.tz_suffix:
        case "abbr":
            return abbreviation(local)
        case "name":
            return cast(ZoneInfo, local.tzinfo).key.replace("/", "-")
        case "offset":
            return offset(local)


def tag(moment: datetime, timezone: str, config: Config) -> str:
    """20261217.081100.BRT: moment (timezone-aware) as seen in timezone (IANA)."""
    if moment.tzinfo is None:
        raise ValueError(f"the build moment {moment} has no timezone")
    local = moment.astimezone(ZoneInfo(timezone))
    return f"{local.strftime(FORMAT)}.{suffix(local, config)}"


def moment(tag_: str, timezone: str) -> datetime:
    """The build moment a tag was made from: 20261217.081100.BRT -> 2026-12-17 08:11:00 in the
    timezone of data.yml.

    The hour repeated when daylight saving time ends happens twice: the suffix says which one
    (CEST or CET, +0200 or +0100). A suffix that cannot tell them apart (the zone's name) gives
    the first, which makes the same tag."""
    try:
        local = datetime.strptime(tag_[:15], FORMAT)
    except ValueError:
        raise ValueError(f"{tag_!r} is not a version tag (YYYYMMDD.HHMMSS.TZ)") from None
    zone = ZoneInfo(timezone)
    first, second = (local.replace(tzinfo=zone, fold=fold) for fold in (0, 1))
    written = tag_[16:]
    if written in (abbreviation(first), offset(first)):
        return first
    return second if written in (abbreviation(second), offset(second)) else first
