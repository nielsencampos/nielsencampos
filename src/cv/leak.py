"""The leak test: nothing private in what the repository makes public.

Two kinds of rules, run over every committed file (`git ls-files`) and over the public PDFs in
build/release/ (their text, metadata and link targets):

- personal: the non-public values of identity in data.yml (e-mail, phone in any formatting,
  street, postal code, birth date in common formats) and every settings.forbidden_terms. Only
  where data.yml exists, that is on the owner's computer. Nothing allows them anywhere.
- generic: anything shaped like an e-mail address, a phone number or a Brazilian or US postal code,
  everywhere, CI included (it has no data.yml). ALLOWED lists the few that may appear, each in
  the files it belongs to only.

Images get a third: the metadata a viewer never shows (EXIF with GPS and the camera's owner, XMP,
text chunks, C2PA manifests) in a committed PNG or JPEG and in the JPEGs embedded in the public
PDFs. Only the chunks and segments that say how to draw the pixels pass; strip the rest.

A finding names the file, the line and the kind of value; a personal one never shows the value,
a generic one only its first characters, so the output itself leaks nothing.
"""

from __future__ import annotations

import fnmatch
import html
import re
import subprocess
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

from pydantic import ValidationError
from pypdf import PdfReader
from pypdf.generic import DictionaryObject, StreamObject

from cv.load import read_yaml
from cv.schema import Identity

_SEP = r"[\s().\-/]*"  # what people put between digits
# The public PDFs: gitignored, attached to each release (cv.build writes them).
RELEASE = Path("build") / "release"


class LeakError(Exception):
    """The leak test cannot run (data.yml unreadable, not a git repository)."""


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


def forbidden(terms: list[str]) -> dict[str, re.Pattern[str]]:
    """settings.forbidden_terms as whole words, case ignored. Named by position, never by the
    term: the name of a finding may end up in a log."""
    return {
        f"forbidden term #{n}": re.compile(rf"(?<!\w){re.escape(term)}(?!\w)", re.IGNORECASE)
        for n, term in enumerate(terms, start=1)
    }


def xmp(holder: DictionaryObject) -> list[str]:
    """The XMP packet of a PDF object (the catalog or a page), with its XML entities read."""
    stream = holder.get("/Metadata")
    if stream is None:
        return []
    data = cast(StreamObject, stream.get_object()).get_data()
    return [html.unescape(data.decode("utf-8", errors="replace"))]


def pdf_text(path: Path) -> str:
    """Everything a reader of the PDF can get at: the text of every page, the metadata (the Info
    dictionary and the XMP packets) and the targets of the links (a mailto: would not show in the
    text)."""
    reader = PdfReader(path)
    parts = [page.extract_text() for page in reader.pages]
    metadata = cast(dict[str, Any], reader.metadata or {})
    parts += [str(value) for value in metadata.values()]
    parts += xmp(reader.root_object)
    for page in reader.pages:
        parts += xmp(page)
        for ref in cast(list[Any], page.annotations or []):
            annotation = cast(DictionaryObject, ref.get_object())
            action = cast(DictionaryObject | None, annotation.get("/A"))
            if action is not None and "/URI" in action:
                parts.append(str(action["/URI"]))
    return "\n".join(parts)


# --- Images: what a viewer never shows ------------------------------------------------------

PNG = b"\x89PNG\r\n\x1a\n"
JPEG = b"\xff\xd8\xff"
# The PNG chunks that only say how to draw the pixels: fixed fields of numbers, with no room for a
# name, a place or a date. Everything else is a finding: tEXt, zTXt and iTXt (free text: author,
# comment, software), eXIf (camera, GPS, date), tIME (a date), iCCP (an ICC profile carries free
# text, its description and copyright), caBX (a C2PA manifest), and any chunk not known here.
PNG_CHUNKS = frozenset(
    (b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA", b"cHRM", b"sRGB", b"sBIT", b"bKGD",
     b"pHYs")
)  # fmt: skip
# Images that cv leak cannot look inside, all able to carry EXIF or XMP: convert them to PNG.
UNREAD_IMAGES = frozenset((".gif", ".webp", ".tif", ".tiff", ".heic", ".heif", ".avif", ".jxl"))


def png_metadata(data: bytes) -> list[str]:
    """The chunks of a PNG that are not in PNG_CHUNKS, by type."""
    found: list[str] = []
    at = len(PNG)
    while at + 8 <= len(data):
        size, kind = int.from_bytes(data[at : at + 4]), data[at + 4 : at + 8]
        if kind not in PNG_CHUNKS:
            found.append(kind.decode("latin-1"))
        at += 12 + size  # length, type, data, CRC
    return found


def jpeg_metadata(data: bytes) -> list[str]:
    """The segments of a JPEG that hold metadata: APP1 to APP15 (EXIF, XMP, ICC, IPTC, ...), COM
    (a comment) and an APP0 that is not JFIF. The compressed scans between them are skipped."""
    found: list[str] = []
    at = 2  # after SOI
    while (at := data.find(b"\xff", at)) != -1 and at + 1 < len(data):
        marker = data[at + 1]
        # Fill bytes, a stuffed 0xFF in a scan, restart markers: no segment, no length.
        if marker in (0x00, 0x01, 0xFF) or 0xD0 <= marker <= 0xD7:
            at += 1 if marker == 0xFF else 2
            continue
        if marker == 0xD9:  # EOI
            break
        length = int.from_bytes(data[at + 2 : at + 4])
        body = data[at + 4 : at + 2 + length]
        if marker == 0xFE:
            found.append("COM")
        elif 0xE1 <= marker <= 0xEF or (marker == 0xE0 and not body.startswith(b"JFIF\0")):
            found.append(f"APP{marker - 0xE0}")
        at += 2 + length
    return found


def _filters(stream: DictionaryObject) -> list[str]:
    names = stream.get("/Filter")
    return [str(n) for n in cast(list[Any], names)] if isinstance(names, list) else [str(names)]


def pdf_image_metadata(path: Path) -> list[str]:
    """The metadata of the JPEGs a PDF embeds as they are (DCTDecode): a PNG is decoded to bare
    pixels on the way in, a JPEG keeps its every segment."""
    found: list[str] = []
    seen: set[int] = set()

    def walk(resources: DictionaryObject | None) -> None:
        if resources is None:
            return
        xobjects = cast(DictionaryObject, resources.get("/XObject") or DictionaryObject())
        for ref in xobjects.values():
            obj = cast(StreamObject, ref.get_object())
            if id(obj) in seen:
                continue
            seen.add(id(obj))
            if obj.get("/Subtype") == "/Form":
                walk(cast(DictionaryObject | None, obj.get("/Resources")))
            elif "/DCTDecode" in _filters(obj):
                found.extend(jpeg_metadata(obj.get_data()))

    for page in PdfReader(path).pages:
        walk(cast(DictionaryObject | None, page.get("/Resources")))
    return found


def image_metadata(path: Path) -> list[str]:
    """What an image (or the images of a PDF) carries besides its pixels; one name each."""
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return pdf_image_metadata(path)
    if suffix in UNREAD_IMAGES:
        return [f"{suffix} not read, convert to PNG"]
    with path.open("rb") as file:
        head = file.read(len(PNG))
    if head.startswith(PNG):
        return png_metadata(path.read_bytes())
    if head.startswith(JPEG):
        return jpeg_metadata(path.read_bytes())
    return []


# --- The whole repository: cv leak -----------------------------------------------------------


def _digits(count: range) -> Callable[[str], bool]:
    return lambda text: len(re.sub(r"\D", "", text)) in count


@dataclass(frozen=True)
class Rule:
    kind: str
    rx: re.Pattern[str]
    # Personal rules come from data.yml and are never allowed anywhere.
    personal: bool = False
    # A second look at what rx found (a phone has 10 to 15 digits).
    accept: Callable[[str], bool] = lambda _: True


def _not_years(text: str) -> bool:
    """2016-2023 is a span of years, not a phone number."""
    return re.fullmatch(r"(?:19|20)\d\d-(?:19|20)\d\d", text) is None


_NOT_BEFORE = r"(?<![\w.+-])"
_NOT_AFTER = r"(?![\w-])"
GENERIC: tuple[Rule, ...] = (
    Rule(
        "email",
        re.compile(rf"{_NOT_BEFORE}[\w.%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{{2,}}\b"),
    ),
    # International, 10 to 15 digits: +55 11 98765-4321, +1 (555) 555-0123, +15555550123.
    Rule(
        "phone",
        re.compile(rf"(?<![\w+])\+[1-9][\d\s().-]{{6,20}}\d{_NOT_AFTER}"),
        accept=_digits(range(10, 16)),
    ),
    # National, with the area code in brackets: (11) 98765-4321, (555) 555-0123.
    Rule("phone", re.compile(rf"(?<![\w)])\(\d{{2,3}}\)\s?\d{{3,5}}[\s.-]?\d{{4}}{_NOT_AFTER}")),
    # 98765-4321 is a Brazilian phone number and 62701-1234 a US ZIP+4: one shape, one rule.
    Rule(
        "phone or ZIP+4",
        re.compile(rf"{_NOT_BEFORE}\d{{4,5}}-\d{{4}}{_NOT_AFTER}"),
        accept=_not_years,
    ),
    # Brazilian CEP: 06000-000, 06.000-000.
    Rule(
        "postal code", re.compile(rf"{_NOT_BEFORE}(?:\d{{5}}|\d{{2}}\.\d{{3}})-\d{{3}}{_NOT_AFTER}")
    ),
)


@dataclass(frozen=True)
class Allowed:
    """Generic findings that may appear, in these files only (globs on the path from the root of
    the repository; empty: in any file)."""

    kinds: tuple[str, ...]
    value: re.Pattern[str]  # the whole text found
    files: tuple[str, ...]
    why: str


# Where fictitious values belong: the example data, and the code, tests and docs that show a
# format. Never content/ or the READMEs, the public output of a real resume.
FICTION = ("example_data*.yml", "tests/*", "src/*", "docs/*", "scripts/*")
_PHONES = ("phone", "phone or ZIP+4")
ALLOWED: tuple[Allowed, ...] = (
    Allowed(
        ("email",),
        re.compile(
            r"[^@]+@(?:[\w-]+\.)*(?:example\.(?:com|net|org)|[\w-]+\.(?:example|test|invalid))",
            re.I,
        ),
        FICTION,
        "domains reserved for examples (RFC 2606): nobody's address",
    ),
    Allowed(
        ("email",),
        re.compile(r"noreply@anthropic\.com|[\w.+-]+@users\.noreply\.github\.com", re.I),
        (),
        "the no-reply addresses of commit trailers: nobody's inbox",
    ),
    Allowed(
        ("email",),
        re.compile(r"git@(?:github\.com|gitlab\.com|bitbucket\.org)", re.I),
        (),
        "the user of SSH remotes (git@github.com:owner/repo): nobody's inbox",
    ),
    Allowed(
        _PHONES,
        re.compile(r"(?:\+?1\D*)?(?:\(?555\)?\D*)?555\D?01\d\d"),
        FICTION,
        "US numbers 555-0100 to 555-0199 are kept for fiction",
    ),
    Allowed(
        _PHONES,
        re.compile(r"(?:\+?44\D*)?(?:\(?0?20\)?\D*)?7946\D?0\d\d\d"),
        FICTION,
        "London 020 7946 0000 to 0999 is kept for drama by Ofcom",
    ),
    Allowed(
        _PHONES,
        re.compile(r"(?:\+?55\D*)?(?:\(?0?11\)?\D*)?(?:98765\D?4321|3333\D?4444)"),
        FICTION,
        "the placeholders of the Brazilian formats, in code, docs and tests",
    ),
    Allowed(
        ("postal code", "phone or ZIP+4"),
        re.compile(r"06\.?000-000|62701-1234"),
        FICTION,
        "the placeholders of the postal code formats: 06000-000 is the generic CEP of a city",
    ),
)


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    kind: str
    sample: str  # empty for a personal value

    def __str__(self) -> str:
        shown = f" ({self.sample})" if self.sample else ""
        where = f"{self.path}:{self.line}" if self.line else self.path  # an image has no line
        return f"{where}: {self.kind}{shown}"


def personal_rules(data: Path) -> list[Rule]:
    """The rules of data.yml: its identity and its forbidden terms."""
    raw = read_yaml(data)
    if not isinstance(raw, dict) or "identity" not in raw:
        raise LeakError(f"{data}: no identity block")
    raw = cast(dict[str, Any], raw)
    try:
        identity = Identity.model_validate(raw["identity"])
    except ValidationError as error:
        raise LeakError(f"{data}: identity is not valid, run cv validate\n{error}") from None
    settings = cast(dict[str, Any], raw.get("settings") or {})
    terms = [str(t) for t in cast(list[Any], settings.get("forbidden_terms") or [])]
    found = patterns(identity) | forbidden(terms)
    return [Rule(kind, rx, personal=True) for kind, rx in found.items()]


def allowed(kind: str, text: str, path: str) -> bool:
    return any(
        kind in a.kinds
        and a.value.fullmatch(text)
        and (not a.files or any(fnmatch.fnmatch(path, glob) for glob in a.files))
        for a in ALLOWED
    )


def _mask(text: str) -> str:
    return text[:3] + "…"


def find(path: str, text: str, rules: Iterable[Rule]) -> list[Finding]:
    """Every finding in one file. path: from the root of the repository, with slashes."""
    found: list[Finding] = []
    for rule in rules:
        for match in rule.rx.finditer(text):
            value = match.group()
            if not rule.accept(value):
                continue
            if not rule.personal and allowed(rule.kind, value, path):
                continue
            line = text.count("\n", 0, match.start()) + 1
            found.append(Finding(path, line, rule.kind, "" if rule.personal else _mask(value)))
    return found


def text_of(path: Path) -> str | None:
    """What a reader gets from a file; None for a binary one (a font, an image)."""
    if path.suffix.lower() == ".pdf":
        return pdf_text(path)
    content = path.read_bytes()
    if b"\0" in content[:8192]:
        return None
    return content.decode("utf-8", errors="replace")


def committed(root: Path) -> list[Path]:
    """Every file of the index (the commit about to be made, in a pre-commit hook), as a path
    from root; a file deleted from the working tree is gone."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True, text=True
        ).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        raise LeakError(f"{root}: cannot list the committed files ({error})") from None
    return [Path(name) for name in out.split("\0") if name and (root / name).is_file()]


def tree(root: Path) -> list[Path]:
    """Every file under root, as a path from it: a build folder, which git does not know."""
    return sorted(p.relative_to(root) for p in root.rglob("*") if p.is_file())


def files(root: Path) -> list[Path]:
    """What the test covers: the committed files and the public PDFs, when built."""
    return [
        *committed(root),
        *(p.relative_to(root) for p in sorted((root / RELEASE).glob("*.pdf"))),
    ]


def check(root: Path, paths: Iterable[Path], data: Path | None) -> list[Finding]:
    """paths: from root. data: data.yml, for the personal rules; None for the generic ones only."""
    rules = [*GENERIC, *(personal_rules(data) if data is not None else [])]
    found: list[Finding] = []
    for path in paths:
        name = path.as_posix()
        found += [Finding(name, 0, "image metadata", m) for m in image_metadata(root / path)]
        text = text_of(root / path)
        if text is not None:
            found += find(name, text, rules)
    return found
