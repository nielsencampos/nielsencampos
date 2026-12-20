"""cv leak: every committed file and the public PDFs, with the generic rules everywhere and the
values of data.yml where it exists. Repositories made in tmp_path; the real one at the end."""

from __future__ import annotations

import io
import re
import shutil
import subprocess
import zlib
from pathlib import Path

import pytest
import yaml
from PIL import Image
from test_data import EXAMPLE, ROOT

from cv import leak
from cv.build import build_public, prepare
from cv.cli import main
from cv.config import load_config


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    git(tmp_path, "init", "-q")
    return tmp_path


@pytest.fixture(scope="module")
def built(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The public build of the example."""
    out = tmp_path_factory.mktemp("built")
    build_public(prepare(EXAMPLE, load_config(ROOT / "cv.toml")), out)
    return out


def commit(repo: Path, files: dict[str, str | bytes]) -> None:
    for name, content in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
    git(repo, "add", "--", *files)


def run(repo: Path, capsys: pytest.CaptureFixture[str], *args: str) -> tuple[int, str]:
    code = main(["leak", "--root", str(repo), "--data", str(repo / "data.yml"), *args])
    out = capsys.readouterr()
    return code, out.out + out.err


# Real-looking values are put together here, so this file has none: cv leak scans it too.
AT = "@"
N = "34-5678"
JANE, JOE, ANN = (f"{name}{AT}mail.com" for name in ("jane", "joe", "ann"))


def kinds(text: str, name: str = "README.md") -> list[str]:
    return [f.kind for f in leak.find(name, text, leak.GENERIC)]


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        (f"mail me: jane.doe+cv{AT}mail.co.uk", "email"),
        (f"+55 11 912{N}", "phone"),
        ("+1 (312) 555" + "-7788", "phone"),
        ("+5511912" + "345678", "phone"),
        (f"(21) 912{N}", "phone"),
        (f"call 912{N}", "phone or ZIP+4"),
        ("Springfield, IL 62704" + "-5501", "phone or ZIP+4"),
        ("CEP 01311" + "-000", "postal code"),
        ("CEP 01.311" + "-000", "postal code"),
    ],
)
def test_generic_rules(text: str, kind: str) -> None:
    assert kind in kinds(text)


@pytest.mark.parametrize(
    "text",
    [
        "Copyright 2016-2023 The Inter Project Authors",  # years, not a phone
        "version 20261217.000000.BRT",
        "sha512-AbCd12345-6789",  # inside a token
        "uuid 123e4567-e89b-12d3-a456-426614174000",
        "chars +0123456789",  # no country code starts with 0
        "@astrojs/starlight and user@localhost",
        "+123 4567",  # too few digits for a phone
    ],
)
def test_generic_rules_leave_alone(text: str) -> None:
    assert kinds(text) == []


def test_allowlist_is_per_file() -> None:
    fiction = "alex@example.com, +1 555-555-0123, +55 11 98765-4321, 06000-000, 62701-1234"
    assert leak.find("example_data.yml", fiction, leak.GENERIC) == []
    assert leak.find("tests/test_x.py", fiction, leak.GENERIC) == []
    assert leak.find("docs/pdf.md", fiction, leak.GENERIC) == []
    # The public output of a real resume allows none of them.
    found = leak.find("content/en/short.json", fiction, leak.GENERIC)
    assert {f.kind for f in found} == {"email", "phone", "phone or ZIP+4", "postal code"}
    # Commit trailers: anywhere.
    trailer = "Co-Authored-By: Claude <noreply@anthropic.com>, 1+me@users.noreply.github.com"
    trailer += ", git@github.com:someone/resume.git"
    assert leak.find("README.md", trailer, leak.GENERIC) == []


def test_finding_hides_the_value() -> None:
    (generic,) = leak.find("README.md", f"x {JANE}", leak.GENERIC)
    assert str(generic) == "README.md:1: email (jan…)"
    rules = [leak.Rule("email", re.compile(JANE), personal=True)]
    (personal,) = leak.find("a.txt", f"\n\n{JANE}", rules)
    assert str(personal) == "a.txt:3: email"


def test_clean_repository(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    commit(repo, {"README.md": "# Alex\n", "font.otf": b"\0\1" + JANE.encode()})
    code, out = run(repo, capsys)
    assert code == 0
    assert "cv leak: 2 file(s), no finding (generic shapes, no " in out


def test_only_committed_files_and_release_pdfs(
    repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    commit(repo, {"README.md": JANE, "gone.md": JOE})
    (repo / "untracked.md").write_text(ANN, encoding="utf-8")
    (repo / "gone.md").unlink()
    code, out = run(repo, capsys)
    assert code == 1
    assert "README.md:1: email (jan…)" in out
    assert "gone.md" not in out and "untracked.md" not in out
    assert "1 finding(s) in 1 file(s)" in out


def test_reads_the_release_pdfs(
    repo: Path, capsys: pytest.CaptureFixture[str], built: Path
) -> None:
    release = repo / leak.RELEASE
    shutil.copytree(built / leak.RELEASE, release)
    commit(repo, {"README.md": "# Alex\n"})
    assert leak.files(repo)[1:] == sorted(p.relative_to(repo) for p in release.glob("*.pdf"))
    # The example's own values are in no public PDF.
    shutil.copy(EXAMPLE, repo / "data.yml")
    code, out = run(repo, capsys)
    assert code == 0, out
    assert "10 file(s), no finding (the values of " in out


def test_personal_values(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    raw = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    raw["settings"]["forbidden_terms"] = ["Umbrella Corp", "Initech"]
    (repo / "data.yml").write_text(yaml.safe_dump(raw), encoding="utf-8")
    commit(
        repo,
        {
            # Allowed as a generic finding in tests/, never as a value of data.yml.
            "tests/test_x.py": "EMAIL = 'alex@example.com'\n",
            "docs/a.md": "Born 15/01/1990 on Example Street.\n",
            "README.md": "Worked for INITECH.\n",
        },
    )
    code, out = run(repo, capsys)
    assert code == 1
    assert "tests/test_x.py:1: email\n" in out
    assert "docs/a.md:1: street\n" in out and "docs/a.md:1: birth date\n" in out
    assert "README.md:1: forbidden term #2\n" in out
    assert "Initech" not in out and "INITECH" not in out
    assert "(the values of " in out


@pytest.mark.parametrize(
    "gap",
    ["\n", "  ", "\t", "\r\n", " \n    ", "\u00a0", "\n> ", "\n> > ", "\n# ", "\n    # ", "\n// "],
)
def test_wrapped_personal_values(repo: Path, capsys: pytest.CaptureFixture[str], gap: str) -> None:
    """A line break between the words hides nothing, and the line is where the value starts."""
    shutil.copy(EXAMPLE, repo / "data.yml")
    text = f"One\ntwo Umbrella{gap}Corp.\n\nOn Example{gap}Street.\n"
    (repo / "docs").mkdir()
    (repo / "docs/a.md").write_bytes(text.encode())
    git(repo, "add", "--", "docs/a.md")
    code, out = run(repo, capsys)
    assert code == 1
    street = text[: text.index("Example")].count("\n") + 1
    assert "docs/a.md:2: forbidden term #1\n" in out
    assert f"docs/a.md:{street}: street\n" in out
    assert "2 finding(s) in 1 file(s)" in out
    assert not re.search("umbrella|corp|example|street,", out, re.IGNORECASE)


@pytest.mark.parametrize(
    "text",
    [
        "UmbrellaCorp",
        "Umbrella\nCorporation",
        "Umbrella, Corp",
        "Umbrella > Corp",  # a prefix counts at the start of a line only
        "- Umbrella\n- Corp",  # two items of a list
        "| Umbrella | Corp |",
    ],
)
def test_words_that_are_not_the_term(text: str) -> None:
    (rx,) = leak.forbidden(["Umbrella Corp"]).values()
    assert rx.search(text) is None


def test_term_with_symbols_after_a_line_break() -> None:
    """A word that starts like a line prefix is still a word of the term."""
    (rx,) = leak.forbidden(["Umbrella #1 (Corp)"]).values()
    assert rx.search("Umbrella\n#1\n(Corp)") and rx.search("Umbrella\n> #1 (Corp)")


def test_a_build_folder(tmp_path: Path, capsys: pytest.CaptureFixture[str], built: Path) -> None:
    """--tree: what cv build --out wrote, with the example's own values as personal rules."""
    shutil.copytree(built, tmp_path, dirs_exist_ok=True)
    code = main(["leak", "--tree", "--root", str(tmp_path), "--data", str(EXAMPLE)])
    out = capsys.readouterr().out
    assert code == 0 and "file(s), no finding (the values of " in out
    (tmp_path / "content" / "en" / "extra.txt").write_text("born 15/01/1990", encoding="utf-8")
    assert main(["leak", "--tree", "--root", str(tmp_path), "--data", str(EXAMPLE)]) == 1
    assert "content/en/extra.txt:1: birth date" in capsys.readouterr().err


def test_explicit_paths(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    commit(repo, {"a.md": JANE, "b.md": "clean\n"})
    code, out = run(repo, capsys, str(repo / "b.md"))
    assert code == 0 and "1 file(s), no finding" in out


@pytest.mark.parametrize(
    ("data", "message"),
    [
        ("name: only\n", "no identity block"),
        ("identity: {name: x}\n", "identity is not valid"),
        ("identity: [\n", "not valid YAML"),
    ],
)
def test_unreadable_data(
    repo: Path, capsys: pytest.CaptureFixture[str], data: str, message: str
) -> None:
    (repo / "data.yml").write_text(data, encoding="utf-8")
    commit(repo, {"README.md": "x\n"})
    code, out = run(repo, capsys)
    assert code == 2 and message in out


def test_not_a_repository(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out = run(tmp_path, capsys)
    assert code == 2 and "cannot list the committed files" in out


def test_this_repository(capsys: pytest.CaptureFixture[str]) -> None:
    """What CI runs: the generic rules over this repository."""
    code = main(["leak", "--root", str(ROOT), "--data", str(ROOT / "no-such-data.yml")])
    out = capsys.readouterr()
    assert code == 0, out.err


# --- Images --------------------------------------------------------------------------------


def chunk(kind: bytes, data: bytes = b"") -> bytes:
    return len(data).to_bytes(4) + kind + data + zlib.crc32(kind + data).to_bytes(4)


def png(*extra: bytes) -> bytes:
    """A 1x1 PNG with the given chunks before its pixels."""
    header = chunk(b"IHDR", (1).to_bytes(4) * 2 + bytes((8, 2, 0, 0, 0)))
    pixels = chunk(b"IDAT", zlib.compress(b"\0\0\0\0"))
    return leak.PNG + header + b"".join(extra) + pixels + chunk(b"IEND")


def jpeg(**options: object) -> bytes:
    out = io.BytesIO()
    Image.new("RGB", (8, 8), "blue").save(out, "JPEG", **options)
    return out.getvalue()


def exif() -> Image.Exif:
    tags = Image.Exif()
    tags[0x010E] = "a photo"  # ImageDescription
    return tags


def test_png_chunks() -> None:
    drawing = (chunk(b"gAMA", (45455).to_bytes(4)), chunk(b"pHYs", bytes(9)), chunk(b"sRGB", b"\0"))
    assert leak.png_metadata(png(*drawing)) == []
    text = chunk(b"tEXt", b"Author\0someone")
    assert leak.png_metadata(png(text, chunk(b"caBX", b"c2pa"), chunk(b"iCCP"))) == [
        "tEXt", "caBX", "iCCP",
    ]  # fmt: skip
    # Pillow, as a photo editor would write one.
    out = io.BytesIO()
    Image.new("RGB", (1, 1)).save(out, "PNG", exif=exif())
    assert leak.png_metadata(out.getvalue()) == ["eXIf"]


def test_jpeg_segments() -> None:
    assert leak.jpeg_metadata(jpeg()) == []  # Pillow writes APP0 JFIF: allowed
    assert leak.jpeg_metadata(jpeg(exif=exif(), comment=b"hi")) == ["APP1", "COM"]
    # By hand: a fill byte, a JFXX APP0, a restart marker and APP13 after a scan, no EOI.
    segment = b"\xff\xe0" + (7).to_bytes(2) + b"JFXX\0"
    scan = b"\xff\xda" + (2).to_bytes(2) + b"\x12\xff\x00\x34\xff\xd0\x56"
    late = b"\xff\xed" + (6).to_bytes(2) + b"IPTC"
    assert leak.jpeg_metadata(b"\xff\xd8\xff" + segment + scan + late) == ["APP0", "APP13"]
    # Nothing after EOI is read.
    assert leak.jpeg_metadata(jpeg() + b"\xff\xe1\0\x04ab") == []


def test_image_metadata_fails_the_test(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    commit(
        repo,
        {
            "assets/photo.png": png(chunk(b"caBX", b"c2pa")),
            "assets/clean.png": png(),
            "assets/photo.jpg": jpeg(exif=exif()),
            "assets/clean.jpg": jpeg(),
            "assets/photo.webp": b"RIFF",
        },
    )
    code, out = run(repo, capsys)
    assert code == 1
    assert "assets/photo.png: image metadata (caBX)" in out
    assert "assets/photo.jpg: image metadata (APP1)" in out
    assert "assets/photo.webp: image metadata (.webp not read, convert to PNG)" in out
    assert "clean" not in out
    assert "3 finding(s) in 5 file(s)" in out


def test_pdf_text_reads_the_xmp_metadata(tmp_path: Path) -> None:
    """The Info dictionary is not the only metadata: the XMP packets of the catalog and of a page
    are read too, with their XML entities."""
    from pypdf import PdfWriter
    from pypdf.generic import DecodedStreamObject, NameObject

    def packet(text: str) -> DecodedStreamObject:
        stream = DecodedStreamObject()
        stream.set_data(f"<x:xmpmeta><dc:creator>{text}</dc:creator></x:xmpmeta>".encode())
        return stream

    writer = PdfWriter()
    page = writer.add_blank_page(100, 100)
    writer.root_object[NameObject("/Metadata")] = writer._add_object(packet("Initech &amp; Co"))  # pyright: ignore[reportPrivateUsage]
    page[NameObject("/Metadata")] = writer._add_object(packet("Umbrella Corp"))  # pyright: ignore[reportPrivateUsage]
    path = tmp_path / "x.pdf"
    writer.write(path)
    text = leak.pdf_text(path)
    assert "Initech & Co" in text and "Umbrella Corp" in text
    plain = tmp_path / "plain.pdf"
    blank = PdfWriter()
    blank.add_blank_page(100, 100)
    blank.write(plain)
    assert "xmpmeta" not in leak.pdf_text(plain)
