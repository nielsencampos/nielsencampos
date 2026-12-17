"""The LinkedIn texts: an exact mirror of the extended version, one plain-text file per section,
ready to paste, within LinkedIn's character limits.

The About is its own field: identity.pitch, a blank line, linkedin.about, a blank line and a
Topics block generated from `topics`. What is still being studied (learning: true) stays out of
the Topics block and of the skills; it may still be named as a fact inside a bullet.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from cv.errors import BuildError
from cv.labels import labels
from cv.readme import group_name
from cv.select import BulletView, Resume


@dataclass(frozen=True)
class Limit:
    max: int
    source: str
    # False: no source states it; a conservative bound to confirm in the profile editor.
    verified: bool


_GUIDES = (
    "unil.ink/ua/blog/linkedin-character-limits-2026 (May 2026); "
    "authoredup.com/blog/linkedin-character-limit (updated Nov 2026); "
    "lettercounter.org/blog/linkedin-character-limit-guide (Jan 2026)"
)
_UNVERIFIED = "no source found (Dec 2026); conservative bound, confirm in the profile editor"

# LinkedIn publishes no help page with these numbers: the figures agreed across the third-party
# guides above, checked in Dec 2026. Counted in UTF-16 units, as a browser counts a text field.
LIMITS: dict[str, Limit] = {
    "headline": Limit(220, _GUIDES, True),
    "about": Limit(2600, _GUIDES, True),
    "position_title": Limit(100, "unil.ink and lettercounter.org (2026)", True),
    "company": Limit(100, "unil.ink and lettercounter.org (2026)", True),
    "location": Limit(100, "unil.ink (May 2026)", True),
    "position_description": Limit(2000, _GUIDES, True),
    "skill": Limit(80, "lettercounter.org (Jan 2026)", True),
    "skills_count": Limit(100, _UNVERIFIED, False),
    "project_name": Limit(100, _UNVERIFIED, False),
    "project_description": Limit(2000, _UNVERIFIED + " (same as a position)", False),
    "featured_title": Limit(100, _UNVERIFIED, False),
    "featured_description": Limit(300, _UNVERIFIED, False),
    "school": Limit(100, _UNVERIFIED, False),
    "degree": Limit(100, _UNVERIFIED, False),
    "certification_name": Limit(100, _UNVERIFIED, False),
}


def length(text: str) -> int:
    """Characters as LinkedIn's text fields count them: UTF-16 units (an emoji counts 2)."""
    return len(text.encode("utf-16-le")) // 2


@dataclass(frozen=True)
class Field:
    name: str
    text: str
    limit: str | None = None  # a key of LIMITS

    @property
    def block(self) -> bool:
        """Written under its name rather than after it: descriptions and anything multi-line."""
        return self.name == "Description" or "\n" in self.text


@dataclass(frozen=True)
class Section:
    file: str
    fields: tuple[Field, ...]

    def render(self) -> str:
        if len(self.fields) == 1:
            return self.fields[0].text + "\n"
        short = [f"{f.name}: {f.text}" for f in self.fields if not f.block]
        long = [f"{f.name}:\n{f.text}" for f in self.fields if f.block]
        return "\n\n".join(["\n".join(short), *long]) + "\n"


def topics_block(resume: Resume) -> str:
    words = labels(resume.lang)
    lines = [words.topics]
    for key, topics in resume.topics.items():
        shown = [t.topic for t in topics if not t.learning]
        if shown:
            lines.append(f"{group_name(key)}: {' | '.join(shown)}")
    return "\n".join(lines)


def about(resume: Resume) -> str:
    return f"{resume.identity.pitch}\n\n{resume.linkedin_about}\n\n{topics_block(resume)}"


def _description(bullets: list[BulletView], first: list[str]) -> str:
    return "\n".join([*first, *(f"• {b.text}" for b in bullets)])


def sections(resume: Resume) -> list[Section]:
    if resume.channel != "linkedin" or resume.size != "extended" or resume.tags:
        raise BuildError("LinkedIn mirrors the extended version, without tags")
    words = labels(resume.lang)
    out = [
        Section("headline.txt", (Field("Headline", resume.identity.headline, "headline"),)),
        Section("about.txt", (Field("About", about(resume), "about"),)),
    ]
    for n, exp in enumerate(resume.experience, 1):
        first = [f"{words.client}: {exp.client}"] if exp.client else []
        fields = [
            Field("Title", exp.title, "position_title"),
            Field("Company", exp.company, "company"),
            Field("Location", exp.location, "location"),
            Field("Start", exp.start),
            Field("End", exp.end),
            Field("Description", _description(exp.bullets, first), "position_description"),
        ]
        if exp.stack:
            fields.append(Field("Skills", ", ".join(exp.stack)))
        out.append(Section(f"experience-{n:02d}-{exp.id}.txt", tuple(fields)))
    for n, project in enumerate(resume.projects, 1):
        fields = [
            Field("Name", project.name, "project_name"),
            Field("Start", project.start),
            Field("End", project.end),
            Field("URL", project.url),
            Field("Description", _description(project.bullets, []), "project_description"),
        ]
        if project.stack:
            fields.append(Field("Skills", ", ".join(project.stack)))
        out.append(Section(f"project-{n:02d}-{project.id}.txt", tuple(fields)))
    for n, item in enumerate(resume.content, 1):
        fields = [
            Field("Title", item.name, "featured_title"),
            Field("Description", f"{item.role} · {item.description}", "featured_description"),
            *(Field(f"Link ({key})", url) for key, url in item.links.items()),
        ]
        out.append(Section(f"featured-{n:02d}-{item.id}.txt", tuple(fields)))
    for n, edu in enumerate(resume.education, 1):
        fields = [
            Field("School", edu.school, "school"),
            Field("Degree", edu.degree, "degree"),
            Field("Location", edu.location, "location"),
        ]
        out.append(Section(f"education-{n:02d}-{edu.id}.txt", tuple(fields)))
    for n, cert in enumerate(resume.certifications, 1):
        fields = [
            Field("Name", cert.name, "certification_name"),
            Field("Issuing organization", cert.issuer, "company"),
            Field("Issue date", cert.issued),
        ]
        if cert.valid_through:
            fields.append(Field("Expiration date", cert.valid_through))
        out.append(Section(f"certification-{n:02d}-{cert.id}.txt", tuple(fields)))
    skills = [s.name for group in resume.skills.values() for s in group if not s.learning]
    out.append(Section("skills.txt", (Field("Skills", "\n".join(skills)),)))
    out.append(
        Section(
            "languages.txt",
            (Field("Languages", "\n".join(f"{x.name} — {x.level}" for x in resume.languages)),),
        )
    )
    out.append(
        Section("interests.txt", (Field("Interests", "\n".join(i.name for i in resume.interests)),))
    )
    return out


def problems(resume: Resume, found: list[Section]) -> list[str]:
    """Every field over its limit, and too many skills."""
    out = [
        f"{resume.lang}/{s.file}: {f.name} has {length(f.text)} characters, "
        f"LinkedIn allows {LIMITS[f.limit].max}"
        for s in found
        for f in s.fields
        if f.limit and length(f.text) > LIMITS[f.limit].max
    ]
    skills = [s.name for group in resume.skills.values() for s in group if not s.learning]
    out += [
        f"{resume.lang}/skills.txt: {name!r} has {length(name)} characters, "
        f"LinkedIn allows {LIMITS['skill'].max}"
        for name in skills
        if length(name) > LIMITS["skill"].max
    ]
    if len(skills) > LIMITS["skills_count"].max:
        out.append(
            f"{resume.lang}/skills.txt: {len(skills)} skills, "
            f"LinkedIn allows {LIMITS['skills_count'].max}"
        )
    return out


def write(resume: Resume, folder: Path) -> list[Path]:
    """Check every limit, then write one file per section. Nothing is written when a limit is
    exceeded."""
    found = sections(resume)
    if errors := problems(resume, found):
        raise BuildError("over LinkedIn's limits:\n  " + "\n  ".join(errors))
    folder.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for section in found:
        path = folder / section.file
        path.write_text(section.render(), encoding="utf-8")
        paths.append(path)
    return paths
