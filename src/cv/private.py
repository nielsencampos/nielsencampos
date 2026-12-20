"""The non-public fields chosen with --show, formatted for the local PDF.

They never enter a Resume (select.py): they travel next to it, in a Shown, and only the PDF
renderer reads them. Without --show, Shown is empty and the PDF has nothing that content/ does not
have. Each option fills exactly one field of Shown.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from datetime import date
from pathlib import Path
from typing import Literal, get_args

import phonenumbers
from pydantic import BaseModel, ConfigDict

from cv.errors import BuildError
from cv.labels import labels
from cv.schema import Address, CVData
from cv.select import EN_DASH, span

Show = Literal[
    "email",
    "phone",
    "address",
    "address-full",
    "age",
    "nationality",
    "photo",
    "education-dates",
    "grade",
]
SHOW_OPTIONS: tuple[Show, ...] = get_args(Show)


class Shown(BaseModel):
    """One field per --show option, empty when the option is off."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    email: str | None = None
    phone: str | None = None
    # Neighborhood, city, state and country: street, number, complement and postal code hidden.
    address: str | None = None
    address_full: str | None = None
    age: str | None = None
    nationality: str | None = None
    photo: Path | None = None
    # Education id -> its dates (Feb 2008 - Dec 2011) / its grade (8.1/10).
    education_dates: dict[str, str] = {}
    grade: dict[str, str] = {}


# Country names as people write them -> ISO code, for the formats that depend on the country.
COUNTRIES = {
    "brazil": "BR",
    "brasil": "BR",
    "united states": "US",
    "united states of america": "US",
    "usa": "US",
    "us": "US",
}


def country_code(country: str) -> str | None:
    return COUNTRIES.get(country.strip().lower())


def format_phone(e164: str) -> str:
    """+5511987654321 -> +55 11 98765-4321; +15555550123 -> +1 555-555-0123. The international
    format of the country of the number; the number as stored when it cannot be read."""
    try:
        number = phonenumbers.parse(e164)
    except phonenumbers.NumberParseException:
        return e164
    return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)


def format_postal_code(code: str, country: str) -> str:
    """Stored as text, written as the country writes it: 06000000 -> 06000-000 (BR),
    627011234 -> 62701-1234 (US). Other countries, or an unexpected length: as typed."""
    digits = re.sub(r"\D", "", code)
    match country_code(country):
        case "BR" if len(digits) == 8:
            return f"{digits[:5]}-{digits[5:]}"
        case "US" if len(digits) == 5:
            return digits
        case "US" if len(digits) == 9:
            return f"{digits[:5]}-{digits[5:]}"
        case _:
            return code.strip()


def format_address(address: Address, country: str | None = None) -> str:
    """The whole address, in the order of its country. country: its name in the language of the
    resume (Brasil); the format is chosen from the name in data.yml (Brazil)."""
    a = address
    name = country or a.country
    postal = format_postal_code(a.postal_code, a.country)
    complement = f", {a.complement}" if a.complement else ""
    match country_code(a.country):
        case "BR":
            # Rua Exemplo, 100, apto 12 - Centro, Osasco - SP, 06000-000, Brazil
            return (
                f"{a.street}, {a.number}{complement} {EN_DASH} {a.neighborhood}, "
                f"{a.city} {EN_DASH} {a.state_code}, {postal}, {name}"
            )
        case "US":
            # 100 Example Street, Apt 2, Downtown, Springfield, IL 62701, United States
            return (
                f"{a.number} {a.street}{complement}, {a.neighborhood}, "
                f"{a.city}, {a.state_code} {postal}, {name}"
            )
        case _:
            return (
                f"{a.street} {a.number}{complement}, {a.neighborhood}, "
                f"{postal} {a.city}, {a.state}, {name}"
            )


def age_on(born: date, on: date) -> int:
    """Whole years: the birthday of this year counts once it has come."""
    return on.year - born.year - ((on.month, on.day) < (born.month, born.day))


def shown(
    data: CVData,
    show: set[Show] | frozenset[Show],
    *,
    lang: str,
    build_date: date,
    base: Path,
    countries: Mapping[str, str] | None = None,
) -> Shown:
    """The fields asked for, and only those. base: the folder of data.yml, where the photo path
    starts. countries: each country of identity as typed -> its name in this language
    (i18n.country_keys); None: as in data.yml."""
    unknown = set(show) - set(SHOW_OPTIONS)
    if unknown:
        raise BuildError(f"--show: unknown option(s) {', '.join(sorted(unknown))}")
    words = labels(lang)
    who = data.identity
    named = countries or {}
    country = named.get(who.address.country, who.address.country)
    fields: dict[str, object] = {}
    if "email" in show:
        fields["email"] = who.email
    if "phone" in show:
        fields["phone"] = format_phone(who.phone)
    if "address" in show:
        a = who.address
        fields["address"] = f"{a.neighborhood}, {a.city}, {a.state}, {country}"
    if "address-full" in show:
        fields["address_full"] = format_address(who.address, country)
    if "age" in show:
        fields["age"] = words.age.format(years=age_on(who.birth_date, build_date))
    if "nationality" in show:
        names = [who.birthplace.country, *who.other_citizenships]
        fields["nationality"] = ", ".join(dict.fromkeys(named.get(name, name) for name in names))
    if "photo" in show:
        photo = (base / who.photo).resolve()
        if not photo.is_file():
            raise BuildError(f"--show photo: {photo} not found (identity.photo)")
        fields["photo"] = photo
    if "education-dates" in show:
        fields["education_dates"] = {e.id: span(e.start, e.end, words) for e in data.education}
    if "grade" in show:
        fields["grade"] = {e.id: e.grade for e in data.education if e.grade}
    return Shown.model_validate(fields)
