"""Rules that look at the whole file at once, after the schema has accepted every item."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any, Literal

from cv.schema import CVData


@dataclass(frozen=True)
class Problem:
    level: Literal["error", "warning"]
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level}: {self.where}: {self.message}"


def mentions(text: str, term: str) -> bool:
    """The term as a whole word or phrase, case ignored: "Go" is in "Python or Go", not "Google"."""
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE) is not None


def evidence_corpus(data: CVData) -> str:
    """What may prove a topic: the work itself. Not the topics, and not the About, which would
    prove itself."""
    parts: list[str] = [data.summary.short, data.summary.medium, data.summary.extended]
    for exp in data.experience:
        parts += [exp.title, exp.company, *exp.stack, *(b.text for b in exp.bullets)]
    for project in data.projects:
        parts += [project.name, *project.stack, *(b.text for b in project.bullets)]
    for item in data.content:
        parts += [item.description, *item.stack]
    for edu in data.education:
        parts.append(edu.degree)
    parts += [c.name for c in data.certifications]
    parts += [s.name for group in data.skills.values() for s in group]
    return "\n".join(parts)


def _strings(value: Any, where: str) -> Iterable[tuple[str, str]]:
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, dict):
        for key, item in value.items():  # pyright: ignore[reportUnknownVariableType]
            yield from _strings(item, f"{where}.{key}" if where else str(key))  # pyright: ignore[reportUnknownArgumentType]
    elif isinstance(value, list):
        for index, item in enumerate(value):  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
            yield from _strings(item, f"{where}[{index}]")


def forbidden(texts: Iterable[tuple[str, str]], terms: list[str]) -> list[Problem]:
    return [
        Problem("error", where, f"mentions a forbidden term ({term!r})")
        for where, text in texts
        for term in terms
        if mentions(text, term)
    ]


def check(data: CVData) -> list[Problem]:
    problems: list[Problem] = []

    # Forbidden terms, anywhere but in the list itself.
    dumped = data.model_dump(mode="json", exclude={"settings"})
    problems += forbidden(_strings(dumped, ""), data.settings.forbidden_terms)

    # Every topic needs evidence in the work.
    corpus = evidence_corpus(data)
    for group, topics in data.topics.items():
        for topic in topics:
            proof = topic.evidence or topic.topic
            if not mentions(corpus, proof):
                kind = "its evidence" if topic.evidence else "the topic"
                problems.append(
                    Problem(
                        "error",
                        f"topics.{group}[{topic.topic}]",
                        f"{kind} {proof!r} is not in any bullet, stack, skill or summary",
                    )
                )

    # What is still being studied is marked as such everywhere it is claimed as a skill. Projects
    # and the About may still name it as a fact of the work ("the same API in Python or Go"); the
    # generated skill and topic lists keep it out (Phase 2).
    learning = {t.topic for g in data.topics.values() for t in g if t.learning}
    learning |= {s.name for g in data.skills.values() for s in g if s.learning}
    for group, skills in data.skills.items():
        for skill in skills:
            if skill.name in learning and not skill.learning:
                problems.append(
                    Problem(
                        "error",
                        f"skills.{group}[{skill.name}]",
                        "still learning it: add learning: true",
                    )
                )
    for group, topics in data.topics.items():
        for topic in topics:
            if topic.topic in learning and not topic.learning:
                problems.append(
                    Problem(
                        "error",
                        f"topics.{group}[{topic.topic}]",
                        "still learning it: add learning: true",
                    )
                )

    # The pitch opens the About at build: typed again, it would show twice.
    if data.linkedin.about.startswith(data.identity.pitch):
        problems.append(
            Problem(
                "error",
                "linkedin.about",
                "starts with identity.pitch, which the build already adds",
            )
        )

    # Open questions.
    for where, bullet in data.all_bullets():
        if bullet.todo:
            problems.append(
                Problem("warning", f"{where}.bullets[{bullet.id}]", f"todo: {bullet.todo}")
            )
    for item in [*data.content, *data.interests]:
        if item.todo:
            problems.append(Problem("warning", item.id, f"todo: {item.todo}"))

    return problems
