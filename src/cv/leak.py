"""The leak test, first version: the non-public values of identity, used as patterns against the
public files. Phase 6 runs it on every committed file, in CI (with generic patterns, since CI has
no data.yml) and as a pre-commit hook.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from pathlib import Path

from cv.schema import Identity

_SEP = r"[\s().\-/]*"  # what people put between digits


def _code(code: str) -> str:
    """A postal code as typed in any format: 06000-000, 06000000, SW1A 1AA, sw1a1aa."""
    chars = re.sub(r"[^0-9A-Za-z]", "", code)
    return r"(?<![0-9A-Za-z])" + _SEP.join(map(re.escape, chars)) + r"(?![0-9A-Za-z])"


def _phone(e164: str) -> str:
    """The last 7 digits of the number, with any separators, at the end of a run of digits.
    Every way of writing the number ends with them: +55 11 98765-4321, (011) 98765 4321,
    98765-4321, so one pattern covers them all."""
    return _SEP.join(e164[-7:]) + r"(?!\d)"


def patterns(identity: Identity) -> dict[str, re.Pattern[str]]:
    """What must never be public, by name."""
    born = identity.birth_date
    d, m, y = f"{born.day:02d}", f"{born.month:02d}", f"{born.year:04d}"
    dates = [
        rf"{y}[-/.]{m}[-/.]{d}",
        rf"0?{born.day}[-/.]0?{born.month}[-/.]{y}",  # day first
        rf"0?{born.month}[-/.]0?{born.day}[-/.]{y}",  # month first
    ]
    return {
        "email": re.compile(re.escape(identity.email), re.IGNORECASE),
        "phone": re.compile(_phone(identity.phone)),
        "street": re.compile(rf"(?<!\w){re.escape(identity.address.street)}(?!\w)", re.IGNORECASE),
        "postal code": re.compile(_code(identity.address.postal_code), re.IGNORECASE),
        "birth date": re.compile(r"(?<!\d)(?:" + "|".join(dates) + r")(?!\d)"),
    }


def scan(texts: Iterable[tuple[str, str]], identity: Identity) -> list[str]:
    """(where, text) pairs -> one finding per private value found."""
    found = patterns(identity)
    return [
        f"{where}: {name}" for where, text in texts for name, rx in found.items() if rx.search(text)
    ]


def scan_files(root: Path, identity: Identity) -> list[str]:
    files = sorted(p for p in root.rglob("*") if p.is_file())
    return scan(((str(p), p.read_text(encoding="utf-8")) for p in files), identity)
