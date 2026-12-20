"""The GitHub profile README: the short version, public, one file per language."""

from __future__ import annotations

import re
from collections.abc import Mapping
from html import unescape

from cv.labels import labels
from cv.schema import SIZES, Size
from cv.select import Resume

LINK_NAMES = {"linkedin": "LinkedIn", "github": "GitHub", "website": "Website"}

# What GitHub reads as Markdown or HTML in plain text, and only that: the committed READMEs are
# compared byte for byte with a fresh build, so ordinary text (~250, C++, a_b) stays as typed.
MARKUP = re.compile(
    r"""
      \\(?=[!-/:-@\[-`{-~]|$)            # a backslash that escapes what follows
    | `
    | (?<!\s)\*|\*(?!\s)                 # emphasis; not the * of "SELECT * FROM"
    | (?<!\w)_+(?=\S)|(?<=\S)_+(?!\w)    # emphasis; not snake_case
    | (?P<strike>(?<=\w)~|(?<=[^\w\s])~(?=\W|_|$))  # the end of a strikethrough; not (~30%)
    | <(?=[A-Za-z/!?])                   # a tag or an autolink; not "a < 5"
    | &(?=(?P<entity>\#?\w+;))           # maybe an entity: &lt; is, the one of "R&D;" is not
    | \](?=\()                           # a link or an image
    | ^\[(?=[ xX]\]\s|[^\]]+\]:)         # a task, a link definition
    | ^[ \t]*(?:                         # at the start of a line:
          [-+](?=\s|$)|[-=](?=[-=\s]*$)    #   a list, a rule, the underline of a title
        | \#(?=\#{0,5}(?:\s|$))|>|~(?=~~)  # a title, a quote, a code fence
        | \d{1,9}[.)](?=\s|$)            #   a numbered list
      )
    | (?<=\s)\#(?=\#*$)                  # the # that closes a title
    """,
    re.VERBOSE | re.MULTILINE,
)


def md(text: str) -> str:
    """Text of the data in Markdown, shown as typed: a backslash before each sign that GitHub
    would read as markup, and before no other."""

    def escape(match: re.Match[str]) -> str:
        entity = match["entity"]
        if entity and unescape(f"&{entity}") == f"&{entity}":
            return match[0]
        if match["strike"] and text.count("~") < 2:  # 5~10: nothing to strike
            return match[0]
        return re.sub(r"([^\w\s]|_)", r"\\\1", match[0])

    return MARKUP.sub(escape, text)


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
        f"# {md(who.name)}",
        "",
        f"**{md(who.headline)}**",
        "",
        f"{md(who.location)} · {links}",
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
    lines += [md(who.pitch), "", md(resume.summary), ""]

    if resume.experience:
        lines += [f"## {words.experience}", ""]
        for exp in resume.experience:
            lines += [f"### {md(f'{exp.title} · {exp.company}')}", ""]
            lines.append(md(f"{exp.dates} · {exp.location}"))
            if exp.client:
                lines += ["", md(f"{words.client}: {exp.client}")]
            lines.append("")
            lines += [f"- {md(b.text)}" for b in exp.bullets]
            if exp.bullets:
                lines.append("")

    if resume.projects:
        lines += [f"## {words.projects}", ""]
        for project in resume.projects:
            release = md(f" · {project.version}") if project.version else ""
            lines += [f"### [{md(project.name)}]({project.url}){release}", "", project.dates, ""]
            lines += [f"- {md(b.text)}" for b in project.bullets]
            lines.append("")
            if project.stack:
                lines += [md(f"{words.stack}: {', '.join(project.stack)}"), ""]

    if resume.skills:
        lines += [f"## {words.skills}", ""]
        for key, skills in resume.skills.items():
            names = ", ".join(s.name for s in skills)
            lines.append(f"- **{words.group(key)}:** {md(names)}")
        lines.append("")

    if resume.education:
        lines += [f"## {words.education}", ""]
        for e in resume.education:
            school = f"{e.school} ({e.school_short})" if e.school_short else e.school
            if e.campus:
                school += ", " + words.campus.format(name=e.campus)
            lines.append(f"- {md(f'{e.degree} · {school}')}")
        lines.append("")

    if resume.certifications:
        lines += [f"## {words.certifications}", ""]
        for cert in resume.certifications:
            line = f"{cert.name} · {cert.issuer} · {cert.issued}"
            if cert.valid_through:
                state = words.expired if cert.expired else words.valid_through
                line += f" ({state} {cert.valid_through})"
            lines.append(f"- {md(line)}")
        lines.append("")

    if resume.languages:
        lines += [f"## {words.languages}", ""]
        lines.append(md(" · ".join(f"{lang.name} ({lang.level})" for lang in resume.languages)))
        lines.append("")

    lines += ["---", ""]
    if template:
        lines += [f"<sub>{words.template.format(url=template)}</sub>", ""]
    lines += [f"<sub>{words.version} {version}</sub>", ""]
    return "\n".join(lines).rstrip("\n") + "\n"
