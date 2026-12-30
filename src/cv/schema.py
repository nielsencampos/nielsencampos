"""The shape of data.yml (and of example_data.yml): every field, its type and the rules of one item.

Rules that compare items with each other (evidence of topics, forbidden terms, the pitch)
are in checks.py; translations are in i18n.py.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from typing import Annotated, Any, Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import (
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    HttpUrl,
    StringConstraints,
    field_validator,
    model_validator,
)

Size = Literal["short", "medium", "extended"]
SIZES: tuple[Size, ...] = ("short", "medium", "extended")
Tag = Literal["architect", "fde", "backend", "analytics"]

Id = Annotated[str, StringConstraints(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")]
Key = Annotated[str, StringConstraints(pattern=r"^[a-z0-9]+(_[a-z0-9]+)*$")]
Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

# The identity fields that may be published. Everything else in identity only appears in a local
# PDF, when chosen with --show. The public location is derived from the address (city, state,
# country), never typed again.
PUBLIC_IDENTITY_FIELDS = frozenset(
    {"name", "headline", "tagline", "pitch", "work_mode", "photo", "links"}
)
# The public parts of the address, in the order the location writes them (city, state, country).
PUBLIC_ADDRESS_FIELDS = ("city", "state", "country")


@dataclass(frozen=True, order=True)
class YearMonth:
    """A month of a year, written 2025-02 in the YAML."""

    year: int
    month: int

    @classmethod
    def parse(cls, value: Any) -> Any:
        if isinstance(value, YearMonth):
            return value
        if isinstance(value, str) and (match := re.fullmatch(r"(\d{4})-(\d{2})", value.strip())):
            year, month = int(match[1]), int(match[2])
            if 1 <= month <= 12:
                return cls(year, month)
        raise ValueError(f"expected a year and month like 2025-02, got {value!r}")

    @property
    def last_day(self) -> date:
        """The last day of the month: a month counts as a whole."""
        if self.month == 12:
            return date(self.year, 12, 31)
        return date.fromordinal(date(self.year, self.month + 1, 1).toordinal() - 1)

    def __str__(self) -> str:
        return f"{self.year:04d}-{self.month:02d}"


Month = Annotated[YearMonth, BeforeValidator(YearMonth.parse)]
End = Annotated[
    YearMonth | Literal["present"],
    BeforeValidator(lambda v: v if v == "present" else YearMonth.parse(v)),
]


class Model(BaseModel):
    """Every block: unknown fields are an error, so a typo never goes silently unused."""

    model_config = ConfigDict(extra="forbid", frozen=True)


def _check_sizes(sizes: list[Size]) -> list[Size]:
    if len(set(sizes)) != len(sizes):
        raise ValueError("a size is listed twice")
    # short is a cut of medium, and medium a cut of extended: an item in a shorter version is
    # in every longer one.
    smallest = min(SIZES.index(s) for s in sizes)
    expected = set(SIZES[smallest:])
    if set(sizes) != expected:
        raise ValueError(
            f"an item in {SIZES[smallest]} must also be in every longer version: "
            f"use {list(SIZES[smallest:])}"
        )
    return sizes


class Sized(Model):
    sizes: Annotated[list[Size], Field(min_length=1)]
    linkedin: bool = True
    # A question still open about the item, such as a missing number. Blocks the build.
    todo: str | None = None

    @field_validator("sizes")
    @classmethod
    def _sizes(cls, value: list[Size]) -> list[Size]:
        return _check_sizes(value)


class Bullet(Sized):
    id: Id
    text: Text
    tags: Annotated[list[Tag], Field(min_length=1)]


def _unique_ids(items: list[Any], what: str) -> None:
    seen: set[str] = set()
    for item in items:
        if item.id in seen:
            raise ValueError(f"{what} id {item.id!r} is used twice")
        seen.add(item.id)


class Dated(Model):
    start: Month
    end: End

    @model_validator(mode="after")
    def _start_before_end(self) -> Dated:
        if self.end != "present" and self.end < self.start:
            raise ValueError(f"end {self.end} is before start {self.start}")
        return self


class Experience(Dated):
    id: Id
    company: Text
    title: Text
    client: Text | None = None
    location: Text
    stack: list[Text] = []
    bullets: Annotated[list[Bullet], Field(min_length=1)]
    linkedin: bool = True

    @model_validator(mode="after")
    def _bullet_ids(self) -> Experience:
        _unique_ids(self.bullets, "bullet")
        return self


class Project(Dated):
    id: Id
    name: Text
    url: HttpUrl
    version: Text | None = None
    stack: list[Text] = []
    bullets: Annotated[list[Bullet], Field(min_length=1)]
    linkedin: bool = True

    @model_validator(mode="after")
    def _bullet_ids(self) -> Project:
        _unique_ids(self.bullets, "bullet")
        return self


class Links(Model):
    linkedin: HttpUrl
    github: HttpUrl
    website: HttpUrl | None = None


class Place(Model):
    city: Text
    state: Text
    country: Text


class Address(Model):
    street: Text
    number: Text
    complement: Text | None = None
    neighborhood: Text
    city: Text
    state: Text
    state_code: Text
    postal_code: Text  # text, formatted per country at build
    country: Text


class Identity(Model):
    name: Text
    headline: Text
    tagline: Text
    pitch: Text
    work_mode: Literal["Remote", "Hybrid", "On-site"]
    photo: Text
    links: Links
    email: Annotated[str, StringConstraints(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")]
    phone: Annotated[str, StringConstraints(pattern=r"^\+[1-9]\d{6,14}$")]  # E.164
    birth_date: date
    birthplace: Place
    other_citizenships: list[Text] = []
    address: Address


class Summary(Model):
    short: Text
    medium: Text
    extended: Text


class Education(Dated):
    id: Id
    degree: Text
    degree_short: Text
    school: Text
    school_short: Text | None = None
    school_url: HttpUrl | None = None
    campus: Text | None = None
    location: Text
    end: Month  # pyright: ignore[reportIncompatibleVariableOverride]  # a degree has ended
    degree_conferred: Month | None = None
    graduation: Month | None = None
    grade: Text | None = None


class Certification(Model):
    id: Id
    name: Text
    issuer: Text
    issued: Month
    valid_through: Month | None = None
    # The day it ended, inside the month of valid_through, has passed: expired from that month on.
    lapsed: bool = False

    def expired(self, on: date) -> bool:
        """Computed at build: valid through the last day of valid_through or, when lapsed, until
        that month."""
        end = self.valid_through
        if end is None:
            return False
        return on > end.last_day or (self.lapsed and (on.year, on.month) == (end.year, end.month))


class LanguageSkill(Model):
    name: Text
    level: Text


class Skill(Model):
    name: Text


SkillEntry = Annotated[Skill, BeforeValidator(lambda v: {"name": v} if isinstance(v, str) else v)]


class Topic(Model):
    topic: Text
    # The phrase in a bullet, stack or skill that proves an abstract topic. A plain topic is its
    # own evidence.
    evidence: Text | None = None
    tier: Literal["primary", "secondary"] | None = None
    # The explanation is general knowledge, not data: topics/<slug>.md (cv.topics).


TopicEntry = Annotated[Topic, BeforeValidator(lambda v: {"topic": v} if isinstance(v, str) else v)]


class Content(Sized):
    id: Id
    name: Text
    role: Text
    description: Text
    stack: list[Text] = []
    links: dict[Key, HttpUrl] = {}


class Interest(Sized):
    id: Id
    name: Text


class LinkedIn(Model):
    about: Text


class Settings(Model):
    timezone: Text
    # Names that must never appear anywhere (former clients, companies). Private on purpose: a
    # list in the repository would itself publish the link.
    forbidden_terms: list[Text] = []

    @field_validator("timezone")
    @classmethod
    def _iana(cls, value: str) -> str:
        try:
            ZoneInfo(value)
        except (ZoneInfoNotFoundError, ValueError):
            raise ValueError(
                f"{value!r} is not an IANA timezone, such as America/Sao_Paulo"
            ) from None
        return value


class CVData(Model):
    settings: Settings
    identity: Identity
    summary: Summary
    experience: Annotated[list[Experience], Field(min_length=1)]
    projects: list[Project] = []
    education: list[Education] = []
    certifications: list[Certification] = []
    languages: list[LanguageSkill] = []
    skills: dict[Key, list[SkillEntry]] = {}
    content: list[Content] = []
    interests: list[Interest] = []
    topics: dict[Key, list[TopicEntry]] = {}
    linkedin: LinkedIn

    @model_validator(mode="after")
    def _ids(self) -> CVData:
        for items, what in (
            (self.experience, "experience"),
            (self.projects, "project"),
            (self.education, "education"),
            (self.certifications, "certification"),
            (self.content, "content"),
            (self.interests, "interest"),
        ):
            _unique_ids(items, what)
        names = [lang.name for lang in self.languages]
        if len(set(names)) != len(names):
            raise ValueError("a language is listed twice")
        topics = [t.topic for group in self.topics.values() for t in group]
        if len(set(topics)) != len(topics):
            raise ValueError("a topic is listed twice")
        return self

    def all_bullets(self) -> list[tuple[str, Bullet]]:
        """Every bullet with the path of its item, for checks that look at all of them."""
        return [(f"experience[{e.id}]", b) for e in self.experience for b in e.bullets] + [
            (f"projects[{p.id}]", b) for p in self.projects for b in p.bullets
        ]
