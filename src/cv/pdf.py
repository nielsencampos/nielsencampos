"""The resume PDF: a Resume (public, from select.py) plus a Shown (the --show fields, empty by
default) -> HTML (Jinja2, autoescaped) -> PDF (WeasyPrint). See docs/adr/0001-pdf-engine.md.

Page budgets: short fits in 1 A4 page, medium in 2, extended has no limit. A PDF over its budget
is not written: the build stops and says which, since the fix is in the content (fewer words, or
bullets moved to extended), never in the font or the margins.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol, cast
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape
from weasyprint import CSS, HTML  # pyright: ignore[reportMissingTypeStubs]
from weasyprint.text.fonts import (  # pyright: ignore[reportMissingTypeStubs]
    FontConfiguration,
)

from cv.errors import BuildError
from cv.labels import labels
from cv.private import Shown
from cv.readme import group_name
from cv.schema import Size
from cv.select import Resume

TEMPLATES = Path(__file__).parent / "templates"
# The fonts live in the repository (assets/fonts, with OFL.txt). Outside it, an installed Inter is
# used, then any sans-serif.
FONTS = Path(__file__).resolve().parents[2] / "assets" / "fonts"
FONT_FILES = {
    ("normal", 400): "Inter-Regular.otf",
    ("italic", 400): "Inter-Italic.otf",
    ("normal", 500): "Inter-Medium.otf",
    ("normal", 600): "Inter-SemiBold.otf",
    ("normal", 700): "Inter-Bold.otf",
}
PAGE_BUDGET: dict[Size, int | None] = {"short": 1, "medium": 2, "extended": None}

_env = Environment(
    loader=FileSystemLoader(TEMPLATES),
    autoescape=select_autoescape(["html", "j2"]),
    trim_blocks=False,
    keep_trailing_newline=True,
)


def css_string(text: str) -> str:
    """A CSS string literal: the footer text goes into a stylesheet, not into the HTML."""
    escaped = text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return f'"{escaped}"'


def font_faces(fonts: Path = FONTS) -> str:
    rules: list[str] = []
    for (style, weight), name in FONT_FILES.items():
        path = fonts / name
        sources = [f'url("{path.as_uri()}")'] if path.is_file() else []
        sources.append('local("Inter")')
        rules.append(
            f'@font-face {{ font-family: "Inter"; font-style: {style}; font-weight: {weight}; '
            f"src: {', '.join(sources)}; }}"
        )
    return "\n".join(rules)


def footer(version: str) -> str:
    return (
        "@page { @bottom-right { content: "
        + css_string(f"{version}  ·  ")
        + ' counter(page) "/" counter(pages); } }'
    )


def link_text(url: str) -> str:
    """https://www.linkedin.com/in/alex-example/ -> linkedin.com/in/alex-example"""
    parts = urlsplit(url)
    host = parts.netloc.removeprefix("www.")
    return (host + parts.path).rstrip("/")


def contact(resume: Resume, shown: Shown) -> list[tuple[str, str | None]]:
    """The contact line: place and work mode, then e-mail and phone when shown, then the links.
    (text, href) pairs; href None for plain text."""
    who = resume.identity
    place = shown.address_full or shown.address
    items: list[tuple[str, str | None]] = [
        (f"{place} · {who.work_mode}" if place else who.location, None)
    ]
    if shown.email:
        items.append((shown.email, f"mailto:{shown.email}"))
    if shown.phone:
        items.append((shown.phone, "tel:" + "".join(c for c in shown.phone if c in "+0123456789")))
    items += [(link_text(url), url) for url in who.links.values()]
    return items


def details(shown: Shown, lang: str) -> list[str]:
    words = labels(lang)
    out: list[str] = []
    if shown.age:
        out.append(shown.age)
    if shown.nationality:
        out.append(f"{words.nationality}: {shown.nationality}")
    return out


@dataclass(frozen=True)
class About:
    """Where the resume comes from: the repository that builds it and its site."""

    repo: str
    site: str


def colophon(about: About | None, lang: str) -> Markup | None:
    """The closing line of the PDF, with both addresses as links."""
    if about is None:
        return None

    def anchor(url: str) -> Markup:
        return Markup('<a href="{}">{}</a>').format(url, link_text(url))

    return Markup(escape(labels(lang).made_as_code)).format(
        repo=anchor(about.repo), site=anchor(about.site)
    )


def full_version(resume: Resume, about: About | None) -> list[tuple[str, str | None]]:
    """short and medium point to the complete resume on the site, in the contact line."""
    if about is None or resume.size == "extended":
        return []
    return [(f"{labels(resume.lang).full_version}: {link_text(about.site)}", about.site)]


def html(resume: Resume, shown: Shown, version: str, about: About | None = None) -> str:
    template = _env.get_template("resume.html.j2")
    context: dict[str, Any] = {
        "r": resume,
        "s": shown,
        "w": labels(resume.lang),
        "version": version,
        "contact": contact(resume, shown) + full_version(resume, about),
        "details": details(shown, resume.lang),
        "colophon": colophon(about, resume.lang),
        "link_text": link_text,
        "group_name": group_name,
    }
    return template.render(context)


class _Document(Protocol):
    """The part of weasyprint.Document used here (WeasyPrint ships no type hints)."""

    @property
    def pages(self) -> list[object]: ...

    def write_pdf(self, **options: Any) -> bytes | None: ...


class _Html(Protocol):
    def render(self, **options: Any) -> _Document: ...


@dataclass(frozen=True)
class Rendered:
    pdf: bytes
    pages: int


def render(resume: Resume, shown: Shown, version: str, about: About | None = None) -> Rendered:
    fonts = FontConfiguration()
    stylesheets = [
        CSS(string=font_faces(), font_config=fonts),
        CSS(filename=str(TEMPLATES / "resume.css"), font_config=fonts),
        CSS(string=footer(version), font_config=fonts),
    ]
    page = cast(_Html, HTML(string=html(resume, shown, version, about), base_url=str(TEMPLATES)))
    document = page.render(stylesheets=stylesheets, font_config=fonts)
    # PDF/UA: a tagged PDF, with the structure (titles, lists, links) that screen readers and
    # parsers read.
    pdf = document.write_pdf(pdf_variant="pdf/ua-1")
    assert isinstance(pdf, bytes)  # write_pdf() with no target returns the bytes
    return Rendered(pdf=pdf, pages=len(document.pages))


def check_budget(resume: Resume, pages: int) -> None:
    budget = PAGE_BUDGET[resume.size]
    if budget is not None and pages > budget:
        tags = f", tags {','.join(resume.tags)}" if resume.tags else ""
        raise BuildError(
            f"{resume.size} ({resume.lang}{tags}): {pages} pages, over its budget of {budget}. "
            "Cut words or move bullets to extended; the font and the margins do not shrink."
        )


def write(
    path: Path, resume: Resume, shown: Shown, version: str, about: About | None = None
) -> int:
    """Render, check the page budget, write. Returns the page count."""
    rendered = render(resume, shown, version, about)
    check_budget(resume, rendered.pages)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(rendered.pdf)
    return rendered.pages
