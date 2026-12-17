"""Everything a build needs before it writes anything: the data, checked strictly, its translations
and the build date. Then build_public() writes the public outputs: content/, the profile READMEs
and the LinkedIn texts (inside content/, so the leak test covers them).
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from cv import i18n, linkedin, readme
from cv.config import Config
from cv.errors import BuildError
from cv.load import read_yaml, validate
from cv.schema import SIZES, CVData, Size, Tag
from cv.select import Channel, Resume, Translations, select

# Bumped when the shape of the JSON in content/ changes, so the site can tell.
CONTENT_FORMAT = 1


@dataclass(frozen=True)
class Source:
    data: CVData
    config: Config
    translations: Translations
    build_date: date


def todos(data: CVData) -> list[str]:
    """Every open question. Any one of them blocks the build, whatever the size."""
    found = [f"{where}.bullets[{b.id}]: {b.todo}" for where, b in data.all_bullets() if b.todo]
    found += [f"content[{c.id}]: {c.todo}" for c in data.content if c.todo]
    found += [f"interests[{i.id}]: {i.todo}" for i in data.interests if i.todo]
    return found


def today(data: CVData) -> date:
    """The build date, in the timezone of the data."""
    return datetime.now(ZoneInfo(data.settings.timezone)).date()


def prepare(data_path: Path, config: Config, build_date: date | None = None) -> Source:
    """Read and check everything. Any error, any todo and any missing translation stops here."""
    report = validate(data_path, config, strict=True)
    assert report.data is not None  # validate raises when the file cannot be read
    data = report.data
    problems = [str(p) for p in report.errors]
    problems += [f"todo: {t}" for t in todos(data)]
    if problems:
        raise BuildError(f"{data_path}: cannot build\n  " + "\n  ".join(problems))
    translations: Translations = {}
    for lang in config.translations:
        # Checked strictly above: every key is there and none is unknown.
        translations[lang] = i18n.flatten(read_yaml(i18n.translation_file(data_path, lang)))
    return Source(data, config, translations, build_date or today(data))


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


def write_json(path: Path, resume_: Resume) -> None:
    payload = {"format": CONTENT_FORMAT, **resume_.model_dump(mode="json")}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def readme_name(lang: str, config: Config) -> str:
    return "README.md" if lang == config.main_language else f"README.{lang}.md"


def build_public(src: Source, out: Path) -> list[Path]:
    """content/<lang>/<size>.json, content/<lang>/linkedin/*.txt and README[.<lang>].md.

    content/ is generated: it is emptied first, so nothing stale (a removed item) stays."""
    content = out / "content"
    if content.exists():
        shutil.rmtree(content)
    written: list[Path] = []
    for lang in src.config.languages:
        for size in SIZES:
            path = content / lang / f"{size}.json"
            write_json(path, resume(src, size=size, lang=lang))
            written.append(path)
        mirror = resume(src, size="extended", lang=lang, channel="linkedin")
        written += linkedin.write(mirror, content / lang / "linkedin")
        short = resume(src, size="short", lang=lang)
        links = {other: readme_name(other, src.config) for other in src.config.languages}
        path = out / readme_name(lang, src.config)
        path.write_text(readme.render(short, links), encoding="utf-8")
        written.append(path)
    return written
