"""The Claude Code skills in .claude/skills/: their frontmatter parses, each name is its folder,
and every cv command they tell Claude to run exists, with every option it uses."""

from __future__ import annotations

import contextlib
import io
import re
from functools import cache
from pathlib import Path
from typing import Any, cast

import pytest
import yaml
from test_data import ROOT

from cv.cli import parser

SKILLS = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
CV_SKILLS = {"cv-write", "cv-review", "cv-tailor", "cv-translate", "cv-release", "cv-explain"}

FENCED = re.compile(r"^[ \t]*```[^\n]*\n(.*?)^[ \t]*```", re.DOTALL | re.MULTILINE)
INLINE = re.compile(r"`([^`\n]+)`")
# "cv build --size short", also after "uv run"; not "cv.checks", "from cv import" or "/cv-write".
# The command ends at a pipe, a semicolon, && or ||, or a comment.
COMMAND = re.compile(r"(?:^|(?<=[\s(]))(?<!from )cv ([a-z][a-z-]*)([^|;&#\n]*)", re.MULTILINE)
OPTION = re.compile(r"(?<![\w-])--[a-z][a-z-]*")


def frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path}: no frontmatter"
    meta = yaml.safe_load(text.split("---\n", 2)[1])
    assert isinstance(meta, dict), f"{path}: the frontmatter is not a mapping"
    return cast(dict[str, Any], meta)


def code(text: str) -> list[str]:
    """The fenced blocks and the inline code spans: where a command is written to be run."""
    blocks = FENCED.findall(text)
    return [*blocks, *INLINE.findall(FENCED.sub("", text))]


def commands(text: str) -> list[tuple[str, list[str]]]:
    """Every cv command in the code of a skill, as (command, options)."""
    return [
        (name, OPTION.findall(rest))
        for snippet in code(text)
        for name, rest in COMMAND.findall(snippet)
    ]


@cache
def options(command: str) -> frozenset[str] | None:
    """The options of a cv command, from its --help; None if the command does not exist."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        try:
            parser().parse_args([command, "--help"])
        except SystemExit as stop:
            if stop.code != 0:
                return None
    return frozenset(OPTION.findall(out.getvalue()))


def test_every_cv_skill_is_here() -> None:
    assert {p.parent.name for p in SKILLS} >= CV_SKILLS


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_frontmatter(path: Path) -> None:
    meta = frontmatter(path)
    assert meta.get("name") == path.parent.name
    description = meta.get("description")
    assert isinstance(description, str) and len(description) > 50, "say when to use it"


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_cv_commands_exist(path: Path) -> None:
    found = commands(path.read_text(encoding="utf-8"))
    if path.parent.name in CV_SKILLS:
        assert found, "a cv skill that runs no cv command: is the parser broken?"
    for name, used in found:
        known = options(name)
        assert known is not None, f"cv {name}: no such command"
        assert set(used) <= known, f"cv {name}: unknown option(s) {sorted(set(used) - known)}"


def test_the_parser_finds_commands_and_options() -> None:
    text = (
        "Run `uv run cv build --size short --out <tmp>` then\n"
        "```bash\nOUT=$(mktemp -d); cv leak --tree | tee x  # --not-an-option\n```\n"
        "but not `from cv.checks import mentions`, `from cv import i18n` or `/cv-write`."
    )
    assert commands(text) == [("leak", ["--tree"]), ("build", ["--size", "--out"])]
    assert options("build") is not None and "--tags" in (options("build") or ())
    assert options("deploy") is None
