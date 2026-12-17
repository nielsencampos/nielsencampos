"""The explanations of the topics: general knowledge, not the owner's data, so they are public
files of the repository, one per topic and language, in topics/:

    topics/snowflake.md          the main language of cv.toml
    topics/snowflake.pt-BR.md    every other one
    topics/logos/snowflake.svg   its logo, when it has one (topics/logos/NOTICE says from where)

Each file is a small front matter and one to three paragraphs of Markdown:

    ---
    topic: Snowflake                  # exactly as in data.yml
    logo: logos/snowflake.svg         # main file only, optional
    links:                            # optional; a translation without them uses the main ones
      - {title: Snowflake documentation, url: "https://docs.snowflake.com/"}
    ---
    Snowflake is ...

`cv build` copies the explanation of every topic of the data into content/<lang>/topics/ and its
logo into content/logos/, so the site, like the rest of it, is made from content/ only
(ADR 0007).
"""

from __future__ import annotations

import json
import re
import shutil
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Any

import yaml
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, StringConstraints, ValidationError

from cv.checks import Problem
from cv.config import Config
from cv.schema import CVData

# The folder of the explanations in this checkout.
FOLDER = Path(__file__).resolve().parents[2] / "topics"
MAX_PARAGRAPHS = 3
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.DOTALL)

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Logo = Annotated[str, StringConstraints(pattern=r"^logos/[a-z0-9-]+\.svg$")]


def slug(topic: str) -> str:
    """The file name of a topic: "CI/CD" -> ci-cd, "Client-Facing Delivery" ->
    client-facing-delivery, "C++" -> c-plus-plus, "Fundação" -> fundacao. The only place that
    turns a topic into a name."""
    text = topic.replace("+", " plus ").replace("#", " sharp ")
    ascii_ = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    name = re.sub(r"[^a-z0-9]+", "-", ascii_.lower()).strip("-")
    if not name:
        raise ValueError(f"the topic {topic!r} has no letter or digit to name its file")
    return name


class Link(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    title: Text
    url: HttpUrl


class Front(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    topic: Text
    logo: Logo | None = None
    links: list[Link] = Field(default_factory=list[Link])


@dataclass(frozen=True)
class Explanation:
    topic: str
    logo: str | None
    links: list[Link]
    body: str

    @property
    def paragraphs(self) -> int:
        return len([p for p in re.split(r"\n\s*\n", self.body) if p.strip()])


class TopicFileError(ValueError):
    """An explanation file that cannot be read. The message says which and why."""


def file(folder: Path, topic: str, lang: str, config: Config) -> Path:
    """topics/<slug>.md in the main language, topics/<slug>.<lang>.md in any other."""
    suffix = "" if lang == config.main_language else f".{lang}"
    return folder / f"{slug(topic)}{suffix}.md"


def read(path: Path) -> Explanation:
    match = FRONT_MATTER.match(path.read_text(encoding="utf-8"))
    if not match:
        raise TopicFileError(f"{path.name}: no front matter between --- lines at the top")
    try:
        raw: Any = yaml.safe_load(match[1])
        front = Front.model_validate(raw)
    except (yaml.YAMLError, ValidationError) as error:
        raise TopicFileError(f"{path.name}: bad front matter: {error}") from None
    return Explanation(front.topic, front.logo, front.links, match[2].strip())


def explanation(folder: Path, topic: str, lang: str, config: Config) -> Explanation:
    """The explanation in a language, with the logo of the main file and its links when the
    translation has none of its own."""
    found = read(file(folder, topic, lang, config))
    if lang == config.main_language:
        return found
    main = read(file(folder, topic, config.main_language, config))
    return Explanation(found.topic, main.logo, found.links or main.links, found.body)


def check_file(folder: Path, topic: str, lang: str, config: Config) -> list[str]:
    """What is wrong with one explanation file that exists; empty when nothing is."""
    path = file(folder, topic, lang, config)
    try:
        found = read(path)
    except TopicFileError as error:
        return [str(error)]
    problems: list[str] = []
    if found.topic != topic:
        problems.append(f"{path.name}: its topic is {found.topic!r}, not {topic!r}")
    if not 1 <= found.paragraphs <= MAX_PARAGRAPHS:
        problems.append(f"{path.name}: {found.paragraphs} paragraphs, expected 1 to 3")
    if found.logo is not None:
        if lang != config.main_language:
            problems.append(f"{path.name}: the logo belongs in the main file only")
        elif not (folder / found.logo).is_file():
            problems.append(f"{path.name}: the logo {found.logo} is not in {folder.name}/")
    return problems


def check(data: CVData, config: Config, strict: bool, folder: Path = FOLDER) -> list[Problem]:
    """Every topic of the data explained in every language: a missing file is a warning, or an
    error when strict; a file that is there and wrong is always an error."""
    level = "error" if strict else "warning"
    problems: list[Problem] = []
    for group, topics in data.topics.items():
        for topic in topics:
            where = f"topics.{group}[{topic.topic}]"
            for lang in config.languages:
                path = file(folder, topic.topic, lang, config)
                if not path.is_file():
                    problems.append(
                        Problem(level, where, f"no explanation in {folder.name}/{path.name}")
                    )
                    continue
                problems += [
                    Problem("error", where, message)
                    for message in check_file(folder, topic.topic, lang, config)
                ]
    return problems


def write(data: CVData, config: Config, content: Path, folder: Path = FOLDER) -> list[Path]:
    """content/<lang>/topics/<slug>.json for every topic of the data that has an explanation in
    that language, and content/logos/<file> for its logo."""
    written: list[Path] = []
    names = [topic.topic for group in data.topics.values() for topic in group]
    for lang in config.languages:
        for name in names:
            if not file(folder, name, lang, config).is_file():
                continue
            found = explanation(folder, name, lang, config)
            path = content / lang / "topics" / f"{slug(name)}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            payload = {
                "topic": found.topic,
                "slug": slug(name),
                "logo": found.logo,
                "links": [link.model_dump(mode="json") for link in found.links],
                "body": found.body,
            }
            text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
            path.write_text(text, encoding="utf-8")
            written.append(path)
            if found.logo and lang == config.main_language:
                logo = content / found.logo
                logo.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(folder / found.logo, logo)
                written.append(logo)
    return written
