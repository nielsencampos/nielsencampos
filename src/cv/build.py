"""Everything a build needs before it writes anything: the data, checked strictly, its translations
and the build date. Then build_public() writes the public outputs: content/ (the JSON and the
LinkedIn texts), the profile READMEs and the public PDFs in build/release/ (attached to the
release, never committed; the leak test covers them too); and
build_private() writes the resume asked for, with its --show fields, in the gitignored build/.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import asdict, dataclass
from datetime import date, datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

from cv import checks, i18n, linkedin, pdf, readme, repository, topics, version
from cv.config import Config
from cv.errors import BuildError
from cv.labels import labels
from cv.leak import RELEASE
from cv.load import read_yaml, validate
from cv.private import Show, Shown, shown
from cv.schema import SIZES, CVData, Size, Tag
from cv.select import Channel, Resume, Translations, Translator, in_window, select

# Bumped when the shape of the JSON in content/ changes, so the site can tell.
# 2: "version", the tag of the build (the site shows it in its footer).
# 3: topics have a "slug" and no "explain"; their explanations are in <lang>/topics/<slug>.json.
# 4: languages.json, the languages of cv.toml in their order (the site no longer reads cv.toml).
CONTENT_FORMAT = 4
# The checkout this package runs from: where docs/ is.
REPOSITORY = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Source:
    data: CVData
    config: Config
    translations: Translations
    build_date: date
    # The folder of data.yml: identity.photo is relative to it.
    base: Path = Path()
    # The moment of the build (timezone-aware), for the version tag. None: midnight of build_date.
    built_at: datetime | None = None

    @property
    def moment(self) -> datetime:
        zone = ZoneInfo(self.data.settings.timezone)
        return self.built_at or datetime.combine(self.build_date, time(), zone)

    @property
    def version(self) -> str:
        return version.tag(self.moment, self.data.settings.timezone, self.config)


def now(data: CVData) -> datetime:
    """The moment of the build, in the timezone of the data."""
    return datetime.now(ZoneInfo(data.settings.timezone))


def today(data: CVData) -> date:
    """The build date, in the timezone of the data."""
    return now(data).date()


def prepare(data_path: Path, config: Config, when: date | datetime | None = None) -> Source:
    """Read and check everything. Any error, any todo and any missing translation stops here.

    when: the moment of the build (timezone-aware), or only its date (the tag then says 000000),
    or None for now."""
    report = validate(data_path, config, strict=True)
    assert report.data is not None  # validate raises when the file cannot be read
    data = report.data
    moment = now(data) if when is None else when
    if isinstance(moment, datetime) and moment.tzinfo is None:
        raise BuildError(f"the build moment {moment} has no timezone")
    day = (
        moment.astimezone(ZoneInfo(data.settings.timezone)).date()
        if isinstance(moment, datetime)
        else moment
    )
    problems = [str(p) for p in report.errors]
    # An open question (todo) is a warning for cv validate and a stop for a build.
    problems += [
        f"todo: {p.where}: {p.message.removeprefix('todo: ')}"
        for p in report.warnings
        if p.message.startswith("todo: ")
    ]
    # The topics a build publishes need proof in the roles it shows, inside the lookback window.
    shown_roles = [e for e in data.experience if in_window(e, day, config.lookback_years)]
    problems += [
        f"{p.where}: {p.message} (inside the lookback window)"
        for p in checks.topic_evidence(data, shown_roles)
    ]
    if problems:
        raise BuildError(f"{data_path}: cannot build\n  " + "\n  ".join(problems))
    translations: Translations = {}
    for lang in config.translations:
        # Checked strictly above: every key is there and none is unknown.
        translations[lang] = i18n.flatten(read_yaml(i18n.translation_file(data_path, lang)))
    if isinstance(moment, datetime):
        local = moment.astimezone(ZoneInfo(data.settings.timezone))
        return Source(data, config, translations, local.date(), data_path.parent, local)
    return Source(data, config, translations, moment, data_path.parent)


def resume(
    src: Source,
    size: Size,
    lang: str,
    tags: list[Tag] | None = None,
    channel: Channel = "site",
) -> Resume:
    return select(
        src.data,
        src.config,
        src.translations,
        size=size,
        lang=lang,
        build_date=src.build_date,
        tags=tags,
        channel=channel,
    )


def write_json(path: Path, resume_: Resume, version_: str) -> None:
    """The selection, plus its shape ("format") and the version tag of the build."""
    payload = {"format": CONTENT_FORMAT, "version": version_, **resume_.model_dump(mode="json")}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def about_of(src: Source) -> pdf.About:
    """The repository and the site the PDF names in its closing line."""
    where = repository.slug(src.base)
    return pdf.About(repo=repository.home(where), site=repository.pages(where))


def template_doc(lang: str) -> str:
    """The guide to making a resume from this repository, in this language when it has one."""
    translated = f"docs/template.{lang}.md"
    return translated if (REPOSITORY / translated).exists() else "docs/template.md"


def readme_name(lang: str, config: Config) -> str:
    return "README.md" if lang == config.main_language else f"README.{lang}.md"


# The public PDFs (build/release/): gitignored, attached to the release of each version, linked
# from the site and the README through the latest release. Defined in cv.leak, which scans them.


def public_pdf(lang: str, size: Size) -> str:
    """The name of a public PDF, in build/release/ and as a release asset."""
    return f"cv-{size}.{lang}.pdf"


def build_public(src: Source, out: Path) -> list[Path]:
    """content/<lang>/<size>.json, content/<lang>/labels.json, content/<lang>/linkedin/*.txt (the
    languages of linkedin_languages),
    content/<lang>/topics/<slug>.json with content/logos/ (cv.topics), content/languages.json,
    README[.<lang>].md and
    build/release/cv-<size>.<lang>.pdf (no tags, no --show).

    content/ and build/release/ are generated: they are emptied first, so nothing stale (a removed
    item) stays. Every check that can stop the build (a PDF over its page budget, a LinkedIn text
    over its limit) runs before that, so a failed build leaves the previous output as it was."""
    about = about_of(src)
    rendered: dict[tuple[str, Size], tuple[Resume, pdf.Rendered]] = {}
    mirrors: dict[str, Resume] = {}
    for lang in src.config.languages:
        for size in SIZES:
            selected = resume(src, size=size, lang=lang)
            done = pdf.render(selected, Shown(), src.version, about)
            pdf.check_budget(selected, done.pages)
            rendered[lang, size] = (selected, done)
    for lang in src.config.linkedin:
        mirror = mirrors[lang] = resume(src, size="extended", lang=lang, channel="linkedin")
        if errors := linkedin.problems(mirror, linkedin.sections(mirror)):
            raise BuildError("over LinkedIn's limits:\n  " + "\n  ".join(errors))
    content = out / "content"
    release = out / RELEASE
    for folder in (content, release):
        if folder.exists():
            shutil.rmtree(folder)
    written: list[Path] = []
    # The README links the PDFs through the latest release of this repository.
    where = repository.slug(src.base)
    for lang in src.config.languages:
        for size in SIZES:
            selected, done = rendered[lang, size]
            path = content / lang / f"{size}.json"
            write_json(path, selected, src.version)
            written.append(path)
            path = release / public_pdf(lang, size)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(done.pdf)
            written.append(path)
        # The words of the generator (section titles, "expired", the group names...), so the site
        # uses the same.
        path = content / lang / "labels.json"
        words = labels(lang)
        groups = {key: words.group(key) for key in [*src.data.skills, *src.data.topics]}
        path.write_text(
            json.dumps({**asdict(words), "groups": groups}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        written.append(path)
        if lang in mirrors:
            written += linkedin.write(mirrors[lang], content / lang / "linkedin")
        short = resume(src, size="short", lang=lang)
        links = {other: readme_name(other, src.config) for other in src.config.languages}
        path = out / readme_name(lang, src.config)
        pdfs: dict[Size, str] = {
            size: repository.latest_download(where, public_pdf(lang, size)) for size in SIZES
        }
        guide = repository.blob(where, template_doc(lang))
        path.write_text(readme.render(short, links, src.version, pdfs, guide), encoding="utf-8")
        written.append(path)
    written += topics.write(src.data, src.config, content)
    # The languages in the order of cv.toml: the site shows the first one at its root.
    path = content / "languages.json"
    path.write_text(json.dumps(src.config.languages) + "\n", encoding="utf-8")
    written.append(path)
    return written


def build_private(
    src: Source,
    out: Path,
    *,
    size: Size,
    langs: list[str],
    tags: list[Tag] | None = None,
    show: frozenset[Show] = frozenset(),
) -> list[Path]:
    """The resume asked for, in build/ (gitignored): build/cv-<size>[-<tags>].<lang>.json (the
    selection) and .pdf (the selection plus the --show fields). Never in content/."""
    return write_private(
        src, render_private(src, out, size=size, langs=langs, tags=tags, show=show)
    )


@dataclass(frozen=True)
class Private:
    """One rendered private resume, checked and not yet written."""

    json_path: Path
    pdf_path: Path
    selected: Resume
    pdf: bytes


def render_private(
    src: Source,
    out: Path,
    *,
    size: Size,
    langs: list[str],
    tags: list[Tag] | None = None,
    show: frozenset[Show] = frozenset(),
) -> list[Private]:
    """Everything that can stop a private build (a --show field that cannot be shown, a page
    budget), with nothing written yet."""
    suffix = "-" + "-".join(sorted(tags)) if tags else ""
    about = about_of(src)
    found: list[Private] = []
    for lang in langs:
        selected = resume(src, size=size, lang=lang, tags=tags)
        t = Translator(lang, src.config, src.translations)
        keys = i18n.country_keys(src.data.identity)
        countries = {name: t(key, name) for name, key in keys.items()}
        fields = shown(
            src.data, show, lang=lang, build_date=src.build_date, base=src.base, countries=countries
        )
        done = pdf.render(selected, fields, src.version, about)
        pdf.check_budget(selected, done.pages)
        # Not Path.with_suffix: the language (pt-BR) would be taken for a suffix.
        name = f"cv-{size}{suffix}.{lang}"
        found.append(
            Private(
                out / "build" / f"{name}.json", out / "build" / f"{name}.pdf", selected, done.pdf
            )
        )
    return found


def write_private(src: Source, found: list[Private]) -> list[Path]:
    written: list[Path] = []
    for item in found:
        write_json(item.json_path, item.selected, src.version)
        item.pdf_path.write_bytes(item.pdf)
        written += [item.json_path, item.pdf_path]
    return written
