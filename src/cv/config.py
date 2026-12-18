"""cv.toml: the settings of the project, versioned, the same for every build."""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Annotated, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

Lang = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$")]


class Config(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    tz_suffix: Literal["abbr", "name", "offset"] = "abbr"
    # The first language is the main one, the one data.yml is written in.
    languages: Annotated[list[Lang], Field(min_length=1)] = ["en"]
    lookback_years: Annotated[int, Field(gt=0)] = 10
    # The languages whose LinkedIn texts are built and checked (a profile in English only: ["en"]).
    # None: every language.
    linkedin_languages: list[Lang] | None = None

    @field_validator("languages", "linkedin_languages")
    @classmethod
    def _unique(cls, value: list[str] | None) -> list[str] | None:
        if value is not None and len(set(value)) != len(value):
            raise ValueError("a language is listed twice")
        return value

    @model_validator(mode="after")
    def _linkedin_in_languages(self) -> Config:
        if unknown := [x for x in self.linkedin_languages or [] if x not in self.languages]:
            raise ValueError(f"linkedin_languages: {', '.join(unknown)} not in languages")
        return self

    @property
    def linkedin(self) -> list[str]:
        """The languages of the LinkedIn texts, in the order of languages."""
        chosen = self.languages if self.linkedin_languages is None else self.linkedin_languages
        return [lang for lang in self.languages if lang in chosen]

    @property
    def main_language(self) -> str:
        return self.languages[0]

    @property
    def translations(self) -> list[str]:
        return self.languages[1:]


def load_config(path: Path) -> Config:
    with path.open("rb") as file:
        return Config.model_validate(tomllib.load(file))
