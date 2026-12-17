"""cv.toml: the settings of the project, versioned, the same for every build."""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

Lang = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$")]


class Config(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    version_format: Literal["YYYYMMDD.HHMMSS.TZ"] = "YYYYMMDD.HHMMSS.TZ"
    tz_suffix: Literal["abbr", "name", "offset"] = "abbr"
    # The first language is the main one, the one data.yml is written in.
    languages: Annotated[list[Lang], Field(min_length=1)] = ["en"]
    lookback_years: Annotated[int, Field(gt=0)] = 10
    date_format: Literal["year-month"] = "year-month"

    @field_validator("languages")
    @classmethod
    def _unique(cls, value: list[str]) -> list[str]:
        if len(set(value)) != len(value):
            raise ValueError("a language is listed twice")
        return value

    @property
    def main_language(self) -> str:
        return self.languages[0]

    @property
    def translations(self) -> list[str]:
        return self.languages[1:]


def load_config(path: Path) -> Config:
    with path.open("rb") as file:
        return Config.model_validate(tomllib.load(file))
