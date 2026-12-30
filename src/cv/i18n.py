"""Translations: data.yml is written in the main language, and data.<lang>.yml holds the same
texts in another one, keyed by the ids of the items, in the same nesting:

    experience:
      acme-senior:
        title: Engenheira de Dados Sênior
        bullets:
          migration: Migrei ...
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from cv.schema import CVData, Identity

KeyPath = tuple[str, ...]


LINKEDIN_ONLY: tuple[KeyPath, ...] = (("linkedin", "about"),)


def country_keys(identity: Identity) -> dict[str, KeyPath]:
    """The countries a resume writes, by name as typed -> key path. The one of the address is in
    the public location; the others, only in --show nationality, are keyed by their name."""
    others = [identity.birthplace.country, *identity.other_citizenships]
    keys: dict[str, KeyPath] = {name: ("identity", "countries", name) for name in others}
    return keys | {identity.address.country: ("identity", "address", "country")}


def source_texts(data: CVData, linkedin: bool = True) -> dict[KeyPath, str]:
    """Every text that is translated, by its key path. Names (companies, schools, products,
    technologies) are not: they are written the same in every language, but for optional_texts().
    linkedin: False for a language without LinkedIn texts (cv.toml's linkedin_languages), which
    needs no LINKEDIN_ONLY text."""
    texts: dict[KeyPath, str] = {}
    identity = data.identity
    for field in ("headline", "tagline", "pitch", "work_mode"):
        texts[("identity", field)] = getattr(identity, field)
    # Countries (Brazil, Brasil). City and state are names: never translated, like the rest of the
    # address, which is private.
    for name, key in country_keys(identity).items():
        texts[key] = name
    for size in ("short", "medium", "extended"):
        texts[("summary", size)] = getattr(data.summary, size)
    for exp in data.experience:
        texts[("experience", exp.id, "title")] = exp.title
        texts[("experience", exp.id, "location")] = exp.location
        for bullet in exp.bullets:
            texts[("experience", exp.id, "bullets", bullet.id)] = bullet.text
    for project in data.projects:
        for bullet in project.bullets:
            texts[("projects", project.id, "bullets", bullet.id)] = bullet.text
    for edu in data.education:
        texts[("education", edu.id, "degree")] = edu.degree
        texts[("education", edu.id, "degree_short")] = edu.degree_short
        texts[("education", edu.id, "location")] = edu.location
    for lang in data.languages:
        texts[("languages", lang.name, "name")] = lang.name
        texts[("languages", lang.name, "level")] = lang.level
    for item in data.content:
        texts[("content", item.id, "role")] = item.role
        texts[("content", item.id, "description")] = item.description
    for interest in data.interests:
        texts[("interests", interest.id, "name")] = interest.name
    if linkedin:
        texts[("linkedin", "about")] = data.linkedin.about
    return texts


def optional_texts(data: CVData) -> dict[KeyPath, str]:
    """The names that a translation may write in its language, and need not: a company that is a
    description ("Independent"), a skill that is a common noun ("AI agents"). Without a
    translation, they are written as in the main file."""
    texts: dict[KeyPath, str] = {
        ("experience", exp.id, "company"): exp.company for exp in data.experience
    }
    for group in data.skills.values():
        texts |= {("skills", skill.name): skill.name for skill in group}
    return texts


def flatten(raw: Any, prefix: KeyPath = ()) -> dict[KeyPath, str]:
    """The nested YAML of a translation file as key path -> text."""
    if isinstance(raw, str):
        if not raw.strip():
            raise ValueError(f"{dotted(prefix)}: empty text")
        return {prefix: raw.strip()}
    if isinstance(raw, dict) and raw:
        flat: dict[KeyPath, str] = {}
        for key, value in raw.items():  # pyright: ignore[reportUnknownVariableType]
            flat |= flatten(value, (*prefix, str(key)))  # pyright: ignore[reportUnknownArgumentType]
        return flat
    raise ValueError(f"{dotted(prefix) or 'the file'}: expected text or a mapping")


def dotted(path: KeyPath) -> str:
    return ".".join(path)


def translation_file(data_path: Path, lang: str) -> Path:
    """data.yml -> data.pt-BR.yml; example_data.yml -> example_data.pt-BR.yml."""
    return data_path.with_name(f"{data_path.stem}.{lang}{data_path.suffix}")
