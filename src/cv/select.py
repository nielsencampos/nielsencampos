"""The selection layer: from the whole data to the resume of one build.

Given a size, optional tags, a language, a channel and the build date, select() picks the items,
translates them, writes the dates and computes what is computed at build (certification expiry).
What comes out is a Resume: public data only. No field of identity outside
PUBLIC_IDENTITY_FIELDS can reach it, because PublicIdentity has no place for one; the private
fields chosen with --show are in cv.private.Shown, next to the Resume, never inside it.

Rules:
- bullets, content and interests by sizes; bullets also by tags (any tag in common);
- the LinkedIn channel leaves out every item with linkedin: false, and every topic whose only
  proof is in such an item (nothing is claimed there without proof there);
- dated experience only if it ends within lookback_years of the build date ("present" always
  does); older experience is dropped from the dated list, the summary tells it without dates;
- an experience in the window is kept even when no bullet matches, so the dated history has no
  gaps; a project with no bullet left is dropped, since it is only a showcase;
- education without dates or grade (those are --show options).
"""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict

from cv.checks import evidence_corpus, proved
from cv.config import Config
from cv.errors import BuildError
from cv.i18n import KeyPath
from cv.labels import Labels, labels
from cv.schema import (
    PUBLIC_ADDRESS_FIELDS,
    PUBLIC_IDENTITY_FIELDS,
    Bullet,
    CVData,
    Experience,
    Size,
    Tag,
    YearMonth,
)
from cv.topics import slug

EN_DASH = "\u2013"
Channel = Literal["site", "linkedin"]
Translations = dict[str, dict[KeyPath, str]]


class View(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class PublicIdentity(View):
    """Exactly PUBLIC_IDENTITY_FIELDS, plus the location derived from the address."""

    name: str
    headline: str
    tagline: str
    pitch: str
    work_mode: str
    photo: str
    links: dict[str, str]
    # "City, State, Country · Remote": city, state and country of the address, and work_mode.
    location: str


class BulletView(View):
    id: str
    text: str
    tags: list[Tag]


class ExperienceView(View):
    id: str
    company: str
    title: str
    client: str | None
    location: str
    start: str
    end: str
    dates: str
    stack: list[str]
    bullets: list[BulletView]


class ProjectView(View):
    id: str
    name: str
    url: str
    version: str | None
    start: str
    end: str
    dates: str
    stack: list[str]
    bullets: list[BulletView]


class EducationView(View):
    id: str
    degree: str
    degree_short: str
    school: str
    school_short: str | None
    school_url: str | None
    campus: str | None
    location: str


class CertificationView(View):
    id: str
    name: str
    issuer: str
    issued: str
    valid_through: str | None
    expired: bool


class LanguageView(View):
    name: str
    level: str


class SkillView(View):
    name: str


class ContentView(View):
    id: str
    name: str
    role: str
    description: str
    stack: list[str]
    links: dict[str, str]


class InterestView(View):
    id: str
    name: str


class TopicView(View):
    topic: str
    # The name of its explanation in content/<lang>/topics/ (cv.topics.slug).
    slug: str
    tier: Literal["primary", "secondary"] | None


class Resume(View):
    lang: str
    size: Size
    tags: list[Tag]
    channel: Channel
    build_date: date
    identity: PublicIdentity
    summary: str
    experience: list[ExperienceView]
    projects: list[ProjectView]
    education: list[EducationView]
    certifications: list[CertificationView]
    languages: list[LanguageView]
    skills: dict[str, list[SkillView]]
    content: list[ContentView]
    interests: list[InterestView]
    topics: dict[str, list[TopicView]]
    # None in a language without LinkedIn texts (cv.toml's linkedin_languages).
    linkedin_about: str | None


def years_before(day: date, years: int) -> date:
    """The same day, some years earlier; 29 Feb falls back to 28 Feb."""
    try:
        return day.replace(year=day.year - years)
    except ValueError:
        return day.replace(year=day.year - years, day=28)


def in_window(exp: Experience, build_date: date, lookback_years: int) -> bool:
    """An experience counts if it ends within lookback_years of the build (the whole end month
    counts)."""
    if exp.end == "present":
        return True
    return exp.end.last_day >= years_before(build_date, lookback_years)


def month(value: YearMonth | Literal["present"], words: Labels) -> str:
    if value == "present":
        return words.present
    return f"{words.months[value.month - 1]} {value.year}"


def span(start: YearMonth, end: YearMonth | Literal["present"], words: Labels) -> str:
    """Mar 2024 - Nov 2026, or Mar 2024 - Present, joined by an en dash."""
    return f"{month(start, words)} {EN_DASH} {month(end, words)}"


class Translator:
    """Texts of the main language as written; of any other, from data.<lang>.yml. A missing text
    stops the build."""

    def __init__(self, lang: str, config: Config, translations: Translations) -> None:
        self.lang = lang
        self.main = lang == config.main_language
        if not self.main and lang not in translations:
            raise BuildError(f"no translations loaded for {lang!r}")
        self.texts = {} if self.main else translations[lang]

    def __call__(self, key: KeyPath, text: str) -> str:
        if self.main:
            return text
        try:
            return self.texts[key]
        except KeyError:
            raise BuildError(f"{self.lang}: {'.'.join(key)}: not translated") from None

    def optional(self, key: KeyPath, text: str) -> str:
        """A name of i18n.optional_texts(): as in the main file when it has no translation."""
        return self.texts.get(key, text)


def public_identity(data: CVData, t: Translator) -> PublicIdentity:
    identity = data.identity
    # Read field by field from the fixed list, never the whole model: nothing else can leak.
    raw = {field: getattr(identity, field) for field in sorted(PUBLIC_IDENTITY_FIELDS)}
    address = identity.address
    work_mode = t(("identity", "work_mode"), identity.work_mode)
    return PublicIdentity(
        name=raw["name"],
        headline=t(("identity", "headline"), raw["headline"]),
        tagline=t(("identity", "tagline"), raw["tagline"]),
        pitch=t(("identity", "pitch"), raw["pitch"]),
        work_mode=work_mode,
        photo=raw["photo"],
        links={k: str(v) for k, v in raw["links"].model_dump().items() if v is not None},
        location=", ".join(
            t(("identity", "address", part), getattr(address, part))
            if part == "country"
            else getattr(address, part)
            for part in PUBLIC_ADDRESS_FIELDS
        )
        + f" · {work_mode}",
    )


def select(
    data: CVData,
    config: Config,
    translations: Translations,
    *,
    size: Size,
    lang: str,
    build_date: date,
    tags: list[Tag] | None = None,
    channel: Channel = "site",
) -> Resume:
    words = labels(lang)
    t = Translator(lang, config, translations)
    wanted = set(tags or [])
    linkedin = channel == "linkedin"
    if linkedin and lang not in config.linkedin:
        raise BuildError(f"{lang}: no LinkedIn texts in this language (linkedin_languages)")

    def pick_bullets(section: str, item_id: str, source: list[Bullet]) -> list[BulletView]:
        out: list[BulletView] = []
        for bullet in source:
            if size not in bullet.sizes:
                continue
            if wanted and not wanted & set(bullet.tags):
                continue
            if linkedin and not bullet.linkedin:
                continue
            key = (section, item_id, "bullets", bullet.id)
            out.append(BulletView(id=bullet.id, text=t(key, bullet.text), tags=bullet.tags))
        return out

    experience: list[ExperienceView] = []
    for exp in data.experience:
        if linkedin and not exp.linkedin:
            continue
        if not in_window(exp, build_date, config.lookback_years):
            continue
        experience.append(
            ExperienceView(
                id=exp.id,
                company=t.optional(("experience", exp.id, "company"), exp.company),
                title=t(("experience", exp.id, "title"), exp.title),
                client=exp.client,
                location=t(("experience", exp.id, "location"), exp.location),
                start=month(exp.start, words),
                end=month(exp.end, words),
                dates=span(exp.start, exp.end, words),
                stack=list(exp.stack),
                bullets=pick_bullets("experience", exp.id, exp.bullets),
            )
        )

    projects: list[ProjectView] = []
    for project in data.projects:
        if linkedin and not project.linkedin:
            continue
        chosen = pick_bullets("projects", project.id, project.bullets)
        if not chosen:
            continue
        projects.append(
            ProjectView(
                id=project.id,
                name=project.name,
                url=str(project.url),
                version=project.version,
                start=month(project.start, words),
                end=month(project.end, words),
                dates=span(project.start, project.end, words),
                stack=list(project.stack),
                bullets=chosen,
            )
        )

    education = [
        EducationView(
            id=edu.id,
            degree=t(("education", edu.id, "degree"), edu.degree),
            degree_short=t(("education", edu.id, "degree_short"), edu.degree_short),
            school=edu.school,
            school_short=edu.school_short,
            school_url=str(edu.school_url) if edu.school_url else None,
            campus=edu.campus,
            location=t(("education", edu.id, "location"), edu.location),
        )
        for edu in data.education
    ]

    certifications = [
        CertificationView(
            id=cert.id,
            name=cert.name,
            issuer=cert.issuer,
            issued=month(cert.issued, words),
            valid_through=month(cert.valid_through, words) if cert.valid_through else None,
            expired=cert.expired(build_date),
        )
        for cert in data.certifications
    ]

    def keep(sizes: list[Size], on_linkedin: bool) -> bool:
        return size in sizes and (on_linkedin or not linkedin)

    # The build has checked that every topic is proved by the roles in the window; LinkedIn shows
    # fewer items, so there a topic stays only if what goes to LinkedIn proves it.
    if linkedin:
        roles = [e for e in data.experience if in_window(e, build_date, config.lookback_years)]
        corpus = evidence_corpus(data, roles, linkedin=True)
        topics = {g: [x for x in group if proved(x, corpus)] for g, group in data.topics.items()}
    else:
        topics = data.topics

    return Resume(
        lang=lang,
        size=size,
        tags=sorted(wanted),
        channel=channel,
        build_date=build_date,
        identity=public_identity(data, t),
        summary=t(("summary", size), getattr(data.summary, size)),
        experience=experience,
        projects=projects,
        education=education,
        certifications=certifications,
        languages=[
            LanguageView(
                name=t(("languages", lang_.name, "name"), lang_.name),
                level=t(("languages", lang_.name, "level"), lang_.level),
            )
            for lang_ in data.languages
        ],
        skills={
            group: [SkillView(name=t.optional(("skills", s.name), s.name)) for s in skills]
            for group, skills in data.skills.items()
        },
        content=[
            ContentView(
                id=item.id,
                name=item.name,
                role=t(("content", item.id, "role"), item.role),
                description=t(("content", item.id, "description"), item.description),
                stack=list(item.stack),
                links={k: str(v) for k, v in item.links.items()},
            )
            for item in data.content
            if keep(item.sizes, item.linkedin)
        ],
        interests=[
            InterestView(id=item.id, name=t(("interests", item.id, "name"), item.name))
            for item in data.interests
            if keep(item.sizes, item.linkedin)
        ],
        topics={
            group: [
                TopicView(topic=topic.topic, slug=slug(topic.topic), tier=topic.tier)
                for topic in chosen
            ]
            for group, chosen in topics.items()
        },
        linkedin_about=(
            t(("linkedin", "about"), data.linkedin.about) if lang in config.linkedin else None
        ),
    )
