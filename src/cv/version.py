"""The version tag of a build: the one place that writes it.

Phase 5 brings the real tag, YYYYMMDD.HHMMSS.TZ (time of the build in the timezone of data.yml,
TZ written as cv.toml's tz_suffix says). Until then the tag is the build date with a zero time and
the suffix DEV, so every output that shows a version (the PDF footer today; the site, the README and
the release later) already takes it from here.
"""

from __future__ import annotations

from datetime import date

from cv.config import Config

PLACEHOLDER_SUFFIX = "DEV"


def tag(build_date: date, timezone: str, config: Config) -> str:
    """20261217.000000.DEV for now. timezone (IANA) and config.tz_suffix are for Phase 5."""
    del timezone, config  # used by the real tag of Phase 5
    return f"{build_date:%Y%m%d}.000000.{PLACEHOLDER_SUFFIX}"
