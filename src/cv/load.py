"""Reading data.yml and its translations, with errors that say where and what."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, cast

import yaml
from pydantic import ValidationError

from cv import checks, i18n, topics
from cv.checks import Problem
from cv.config import Config
from cv.schema import CVData


class DataError(Exception):
    """The file cannot be read as resume data. The message lists every problem."""


def read_yaml(path: Path) -> Any:
    try:
        with path.open(encoding="utf-8") as file:
            return yaml.safe_load(file)
    except FileNotFoundError:
        raise DataError(f"{path}: file not found") from None
    except yaml.YAMLError as error:
        raise DataError(f"{path}: not valid YAML: {error}") from None


def _child(node: Any, part: int | str) -> Any:
    if isinstance(part, int):
        return cast(list[Any], node)[part] if isinstance(node, list) else None
    return cast(dict[str, Any], node).get(part) if isinstance(node, dict) else None


def _where(raw: Any, loc: tuple[int | str, ...]) -> str:
    """A pydantic location as a path, naming list items by their id: experience[acme].title."""
    out = ""
    node = raw
    for part in loc:
        node = _child(node, part)
        if isinstance(part, int):
            item = cast(dict[str, Any], node) if isinstance(node, dict) else {}
            out += f"[{item.get('id') or item.get('name') or part}]"
        else:
            out += f".{part}" if out else part
    return out or "(top)"


# The tags pydantic adds to a location for each member of a union or validator.
_TAGS = ("function-", "literal[")


def _path(raw: Any, loc: tuple[int | str, ...]) -> str:
    return _where(raw, tuple(p for p in loc if not str(p).startswith(_TAGS)))


def load_data(path: Path) -> CVData:
    raw = read_yaml(path)
    if not isinstance(raw, dict):
        raise DataError(f"{path}: expected a mapping of sections at the top")
    try:
        return CVData.model_validate(raw)
    except ValidationError as error:
        lines = [f"  {_path(raw, e['loc'])}: {e['msg']}" for e in error.errors()]
        raise DataError(f"{path}: {len(lines)} problem(s)\n" + "\n".join(lines)) from None


@dataclass
class Report:
    data: CVData | None = None
    problems: list[Problem] = field(default_factory=list[Problem])

    @property
    def errors(self) -> list[Problem]:
        return [p for p in self.problems if p.level == "error"]

    @property
    def warnings(self) -> list[Problem]:
        return [p for p in self.problems if p.level == "warning"]


def check_translation(
    data: CVData, path: Path, strict: bool, linkedin: bool = True
) -> list[Problem]:
    """Every key of the main file translated, and nothing the main file does not have. linkedin:
    False for a language without LinkedIn texts, which needs no LinkedIn-only text."""
    level = "error" if strict else "warning"
    if not path.exists():
        return [Problem(level, path.name, "no translation file")]
    raw = read_yaml(path)
    try:
        translated = i18n.flatten(raw)
    except ValueError as error:
        return [Problem("error", path.name, str(error))]
    source = i18n.source_texts(data, linkedin)
    # A LinkedIn-only text may stay in a language without LinkedIn texts: it is only not used.
    allowed = {*i18n.LINKEDIN_ONLY, *i18n.optional_texts(data)}
    problems = [
        Problem(
            "error",
            f"{path.name}: {i18n.dotted(key)}",
            "not in the main file (renamed or removed?)",
        )
        for key in translated.keys() - source.keys() - allowed
    ]
    problems += [
        Problem(level, f"{path.name}: {i18n.dotted(key)}", "not translated")
        for key in source.keys() - translated.keys()
    ]
    problems += checks.forbidden(
        ((f"{path.name}: {i18n.dotted(k)}", v) for k, v in translated.items()),
        data.settings.forbidden_terms,
    )
    return sorted(problems, key=lambda p: p.where)


def validate(path: Path, config: Config, strict: bool = False) -> Report:
    """The whole check: schema, cross-item rules, translations and the explanations of the topics.
    Raises DataError when the main file cannot be read at all."""
    data = load_data(path)
    report = Report(data, checks.check(data))
    for lang in config.translations:
        report.problems += check_translation(
            data, i18n.translation_file(path, lang), strict, lang in config.linkedin
        )
    report.problems += topics.check(data, config, strict)
    return report
