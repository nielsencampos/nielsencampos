"""Rules that look at the whole file at once, after the schema has accepted every item."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any, Literal

from cv.schema import CVData, Experience, Project, Sized, Topic


@dataclass(frozen=True)
class Problem:
    level: Literal["error", "warning"]
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level}: {self.where}: {self.message}"


# Between two words of a phrase: any whitespace, and after a line break also what starts a quoted or
# commented line (>, #, //). Not - or *: they start the next item of a list.
_GAP = r"(?:\s+|[^\S\n]*(?:\n(?:[^\S\n]|[>#/])*)+)"


def phrase(term: str) -> re.Pattern[str]:
    """The term as a whole word or phrase, case ignored: "Go" is in "Python or Go", not "Google".
    Wrapped text counts: a line break between two words is as good as a space."""
    words = _GAP.join(map(re.escape, term.split()))
    return re.compile(rf"(?<!\w){words}(?!\w)", re.IGNORECASE)


def mentions(text: str, term: str) -> bool:
    return phrase(term).search(text) is not None


def evidence_corpus(
    data: CVData, experience: list[Experience] | None = None, *, linkedin: bool = False
) -> str:
    """What may prove a topic: the work itself. Not the topics, and not the About, which would
    prove itself. experience: only these roles (the ones a build shows), by default all.
    linkedin: only what goes to LinkedIn (no item or bullet with linkedin: false)."""

    def shown(item: Sized | Experience | Project) -> bool:
        return item.linkedin or not linkedin

    parts: list[str] = [data.summary.short, data.summary.medium, data.summary.extended]
    for exp in data.experience if experience is None else experience:
        if shown(exp):
            parts += [exp.title, exp.company, *exp.stack]
            parts += [b.text for b in exp.bullets if shown(b)]
    for project in data.projects:
        if shown(project):
            parts += [project.name, *project.stack]
            parts += [b.text for b in project.bullets if shown(b)]
    for item in data.content:
        if shown(item):
            parts += [item.description, *item.stack]
    for edu in data.education:
        parts.append(edu.degree)
    parts += [c.name for c in data.certifications]
    parts += [s.name for group in data.skills.values() for s in group]
    # Not a whitespace: a phrase must be in one text, not in two neighbours of a stack.
    return "\0".join(parts)


def proved(topic: Topic, corpus: str) -> bool:
    """Its evidence phrase, or the topic itself, is in the corpus."""
    return mentions(corpus, topic.evidence or topic.topic)


def topic_evidence(data: CVData, experience: list[Experience] | None = None) -> list[Problem]:
    """Every topic proved by the work: its evidence phrase, or the topic itself, in a bullet,
    stack, skill or summary. experience: only these roles count (a build passes the ones inside
    the lookback window, so the published topics never outlive their proof)."""
    corpus = evidence_corpus(data, experience)
    problems: list[Problem] = []
    for group, topics in data.topics.items():
        for topic in topics:
            if not proved(topic, corpus):
                proof = topic.evidence or topic.topic
                kind = "its evidence" if topic.evidence else "the topic"
                problems.append(
                    Problem(
                        "error",
                        f"topics.{group}[{topic.topic}]",
                        f"{kind} {proof!r} is not in any bullet, stack, skill or summary",
                    )
                )
    return problems


def _strings(value: Any, where: str) -> Iterable[tuple[str, str]]:
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, dict):
        for key, item in value.items():  # pyright: ignore[reportUnknownVariableType]
            yield from _strings(item, f"{where}.{key}" if where else str(key))  # pyright: ignore[reportUnknownArgumentType]
    elif isinstance(value, list):
        for index, item in enumerate(value):  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
            # Name a list item by its id when it has one: experience[acme], not experience[0].
            name = item.get("id") if isinstance(item, dict) else None  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
            yield from _strings(item, f"{where}[{name or index}]")


def forbidden(texts: Iterable[tuple[str, str]], terms: list[str]) -> list[Problem]:
    """Named by position, never by the term, as cv leak does: a message ends up in a terminal, a
    log or an assistant's context, and the list is private on purpose."""
    return [
        Problem("error", where, f"mentions forbidden term #{n}")
        for where, text in texts
        for n, term in enumerate(terms, start=1)
        if mentions(text, term)
    ]


def check(data: CVData) -> list[Problem]:
    problems: list[Problem] = []

    # Forbidden terms, anywhere but in the list itself.
    dumped = data.model_dump(mode="json", exclude={"settings"})
    problems += forbidden(_strings(dumped, ""), data.settings.forbidden_terms)

    # Every topic needs evidence in the work.
    problems += topic_evidence(data)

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
            kind = "content" if item in data.content else "interests"
            problems.append(Problem("warning", f"{kind}[{item.id}]", f"todo: {item.todo}"))

    return problems
