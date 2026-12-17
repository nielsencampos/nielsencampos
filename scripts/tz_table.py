"""Write src/cv/tz_table.json: every (abbreviation, IANA name, offset) of the official tzdata.

Never edit the JSON by hand: run `uv run python scripts/tz_table.py` after upgrading `tzdata` or
`babel`; tests/test_version.py fails while the file differs from what this script writes.

- Zones, offsets and abbreviations come from the `tzdata` package only (not from the system's
  /usr/share/zoneinfo), so every machine writes the same file.
- One row per state (zone, tzdata abbreviation, UTC offset, daylight saving) seen from WINDOW_START
  to WINDOW_END, sampled every day at noon UTC: the years a build can happen in.
- tzdata writes many abbreviations as numbers (-03 for America/Sao_Paulo since 2017). For those the
  letters come from CLDR (through babel): the short name of the zone's metazone in the language of
  the zone's own country (pt_BR for Brazil: BRT), accepted only when every zone of that metazone and
  country has the same offset and daylight saving at that moment. Otherwise the numeric form stays.
  See docs/adr/0002-version-by-timestamp.md.
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from datetime import UTC, datetime, timedelta
from importlib import resources
from pathlib import Path
from typing import Any, cast
from zoneinfo import ZoneInfo

import babel
import tzdata
from babel.core import Locale, UnknownLocaleError, get_global
from babel.languages import get_official_languages

OUT = Path(__file__).parent.parent / "src" / "cv" / "tz_table.json"
WINDOW_START = datetime(2020, 1, 1, 12, tzinfo=UTC)
WINDOW_END = datetime(2040, 1, 1, 12, tzinfo=UTC)
LETTERS = re.compile(r"[A-Z]{2,5}")

# (zone, tzdata abbreviation, offset in seconds, daylight saving)
State = tuple[str, str, int, bool]


def zones() -> list[str]:
    """Every zone of the tzdata package, links (Brazil/East) included."""
    return sorted(resources.files("tzdata").joinpath("zones").read_text().split())


def zone(name: str) -> ZoneInfo:
    with resources.files("tzdata.zoneinfo").joinpath(*name.split("/")).open("rb") as file:
        return ZoneInfo.from_file(file, key=name)


def states(names: list[str]) -> dict[State, datetime]:
    """Every state of every zone in the window, with the first moment it was seen."""
    seen: dict[State, datetime] = {}
    for name in names:
        tz = zone(name)
        moment = WINDOW_START
        while moment < WINDOW_END:
            local = moment.astimezone(tz)
            offset = local.utcoffset()
            assert offset is not None
            key = (name, str(local.tzname()), int(offset.total_seconds()), bool(local.dst()))
            seen.setdefault(key, moment)
            moment += timedelta(days=1)
    return seen


class Cldr:
    """The CLDR data babel ships: metazones, the territory of each zone, short names."""

    def __init__(self) -> None:
        self.aliases = cast(dict[str, str], get_global("zone_aliases"))
        self.metazones = cast(dict[str, str], get_global("meta_zones"))
        self.territories = cast(dict[str, str], get_global("zone_territories"))
        self.members: dict[tuple[str, str], list[str]] = defaultdict(list)

    def canonical(self, name: str) -> str:
        return self.aliases.get(name, name)

    def index(self, names: list[str]) -> None:
        """Zones by (metazone, territory), to check that a short name means one offset."""
        for name in names:
            canonical = self.canonical(name)
            meta, territory = self.metazones.get(canonical), self.territories.get(canonical)
            if meta and territory and canonical == name:
                self.members[meta, territory].append(name)

    def short_name(self, name: str, moment: datetime, dst: bool) -> str | None:
        canonical = self.canonical(name)
        meta, territory = self.metazones.get(canonical), self.territories.get(canonical)
        if not meta or not territory:
            return None
        local = moment.astimezone(zone(name))
        for other in self.members[meta, territory]:
            there = moment.astimezone(zone(other))
            if (there.utcoffset(), bool(there.dst())) != (local.utcoffset(), dst):
                return None  # the metazone's name would claim an offset this zone does not have
        locales = [
            f"{lang}_{territory}" for lang in get_official_languages(territory, de_facto=True)
        ]
        for locale_name in [*locales, "en"]:
            try:
                locale = Locale.parse(locale_name)
            except (UnknownLocaleError, ValueError):
                continue
            metazones = cast(dict[str, dict[str, dict[str, str]]], locale.meta_zones)
            short = metazones.get(meta, {}).get("short", {}).get("daylight" if dst else "standard")
            if short and LETTERS.fullmatch(short):
                return short
        return None


def offset(seconds: int) -> str:
    sign = "-" if seconds < 0 else "+"
    hours, minutes = divmod(abs(seconds) // 60, 60)
    return f"{sign}{hours:02d}{minutes:02d}"


def table() -> dict[str, Any]:
    names = zones()
    cldr = Cldr()
    cldr.index(names)
    rows: list[dict[str, Any]] = []
    for (name, abbr, seconds, dst), moment in sorted(states(names).items()):
        letters = abbr if abbr.isalpha() else cldr.short_name(name, moment, dst)
        rows.append(
            {
                "abbr": letters or abbr,
                "zone": name,
                "offset": offset(seconds),
                "dst": dst,
                "tzdata": abbr,
            }
        )
    return {
        "source": {
            "tzdata": tzdata.IANA_VERSION,
            "babel": babel.__version__,
            "window": [WINDOW_START.date().isoformat(), WINDOW_END.date().isoformat()],
        },
        "zones": rows,
    }


def render() -> str:
    """One row per line, so a tzdata update reads well in a diff."""
    data = table()
    lines = ["{", f'  "source": {json.dumps(data["source"])},', '  "zones": [']
    rows = [f"    {json.dumps(row, ensure_ascii=True)}" for row in data["zones"]]
    lines += [",\n".join(rows), "  ]", "}"]
    return "\n".join(lines) + "\n"


def main() -> int:
    OUT.write_text(render(), encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
