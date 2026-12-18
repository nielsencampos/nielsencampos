"""The GitHub profile README: the short version, public, one file per language."""

from __future__ import annotations

from collections.abc import Mapping

from cv.labels import labels
from cv.schema import SIZES, Size
from cv.select import Resume

LINK_NAMES = {"linkedin": "LinkedIn", "github": "GitHub", "website": "Website"}


# Words of a group key written in capitals, not capitalized: ai -> AI, not Ai.
ACRONYMS = frozenset({"ai", "api", "bi", "ci", "cd", "ml", "sql", "ui", "ux"})


def group_name(key: str) -> str:
    """cloud_infra -> Cloud Infra, ai -> AI. Group keys are not translated yet."""
    return " ".join(w.upper() if w in ACRONYMS else w.capitalize() for w in key.split("_"))


def render(
    resume: Resume,
    readmes: dict[str, str],
    version: str,
    pdfs: Mapping[Size, str] | None = None,
    template: str | None = None,
) -> str:
    """readmes: language -> file name of every README, this one included. version: the tag of
    the build, on the last line. pdfs: size -> URL of the public PDF in this language. template:
    URL of the guide to making a resume from this repository (docs/template.md), in a line above
    the version."""
    words = labels(resume.lang)
    who = resume.identity
    links = " · ".join(f"[{LINK_NAMES.get(name, name)}]({url})" for name, url in who.links.items())
    others = " · ".join(
        f"[{labels(lang).self_name}]({name})"
        for lang, name in readmes.items()
        if lang != resume.lang
    )
    lines = [
        f"# {who.name}",
        "",
        f"**{who.headline}**",
        "",
        f"{who.location} · {links}",
        "",
    ]
    if pdfs:
        sizes = " · ".join(
            f"[{name}]({pdfs[size]})"
            for size, name in zip(SIZES, words.size_names, strict=True)
            if size in pdfs
        )
        lines += [f"**{words.download}:** {sizes}", ""]
    if others:
        lines += [f"{words.read_in}: {others}", ""]
    lines += [who.pitch, "", resume.summary, ""]

    if resume.experience:
        lines += [f"## {words.experience}", ""]
        for exp in resume.experience:
            lines += [f"### {exp.title} · {exp.company}", "", f"{exp.dates} · {exp.location}"]
            if exp.client:
                lines += ["", f"{words.client}: {exp.client}"]
            lines.append("")
            lines += [f"- {b.text}" for b in exp.bullets]
            if exp.bullets:
                lines.append("")

    if resume.projects:
        lines += [f"## {words.projects}", ""]
        for project in resume.projects:
            release = f" · {project.version}" if project.version else ""
            lines += [f"### [{project.name}]({project.url}){release}", "", project.dates, ""]
            lines += [f"- {b.text}" for b in project.bullets]
            lines.append("")
            if project.stack:
                lines += [f"{words.stack}: {', '.join(project.stack)}", ""]

    if resume.skills:
        lines += [f"## {words.skills}", ""]
        for key, skills in resume.skills.items():
            names = ", ".join(s.name for s in skills)
            lines.append(f"- **{group_name(key)}:** {names}")
        lines.append("")

    if resume.education:
        lines += [f"## {words.education}", ""]
        for e in resume.education:
            school = f"{e.school} ({e.school_short})" if e.school_short else e.school
            if e.campus:
                school += ", " + words.campus.format(name=e.campus)
            lines.append(f"- {e.degree} · {school}")
        lines.append("")

    if resume.certifications:
        lines += [f"## {words.certifications}", ""]
        for cert in resume.certifications:
            line = f"- {cert.name} · {cert.issuer} · {cert.issued}"
            if cert.valid_through:
                state = words.expired if cert.expired else words.valid_through
                line += f" ({state} {cert.valid_through})"
            lines.append(line)
        lines.append("")

    if resume.languages:
        lines += [f"## {words.languages}", ""]
        lines.append(" · ".join(f"{lang.name} ({lang.level})" for lang in resume.languages))
        lines.append("")

    lines += ["---", ""]
    if template:
        lines += [f"<sub>{words.template.format(url=template)}</sub>", ""]
    lines += [f"<sub>{words.version} {version}</sub>", ""]
    return "\n".join(lines).rstrip("\n") + "\n"
