"""The Claude Code subagents in .claude/agents/: their frontmatter parses, each name is its file,
they get only the tools a read-only reviewer needs, and the skill they follow exists."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from test_data import ROOT
from test_skills import frontmatter

AGENTS = sorted((ROOT / ".claude" / "agents").glob("*.md"))
# A reviewer reads and runs checks; it never edits. Bash is there for cv validate, cv leak and
# builds into a temporary folder, as its instructions say.
READ_ONLY = {"Read", "Grep", "Glob", "Bash"}


def test_there_is_a_reviewer() -> None:
    assert [a.stem for a in AGENTS] == ["cv-reviewer"]


@pytest.mark.parametrize("path", AGENTS, ids=lambda p: p.stem)
def test_agent(path: Path) -> None:
    meta = frontmatter(path)
    assert meta["name"] == path.stem
    assert len(meta["description"]) > 100
    tools = {t.strip() for t in str(meta["tools"]).split(",")}
    assert tools <= READ_ONLY, f"{path.stem} may only read: {sorted(tools - READ_ONLY)}"
    body = path.read_text(encoding="utf-8").split("---\n", 2)[2]
    skills = re.findall(r"\.claude/skills/([a-z-]+)/SKILL\.md", body)
    assert skills, f"{path.stem} names no skill to follow"
    for skill in skills:
        assert (ROOT / ".claude" / "skills" / skill / "SKILL.md").is_file(), skill
