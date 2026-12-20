# pyright: basic
# Tests edit raw YAML (dicts of Any) in lambdas; strict mode would only add noise here.
"""The PDF of Phase 3: page budgets, the public PDF, the --show fields one by one, their formats,
the leak test on PDFs and the interactive build, all on example_data.yml."""

from __future__ import annotations

import builtins
import io
from datetime import date, datetime, time
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import pytest
from pypdf import PdfReader
from test_data import CONFIG, EXAMPLE, ROOT, write
from test_leak import chunk, jpeg, png
from weasyprint import HTML

from cv import leak, pdf, version
from cv.build import RELEASE, Source, build_private, build_public, prepare, public_pdf, resume
from cv.cli import main
from cv.errors import BuildError
from cv.private import (
    SHOW_OPTIONS,
    Show,
    Shown,
    age_on,
    format_address,
    format_phone,
    format_postal_code,
    shown,
)
from cv.schema import SIZES, Address
from cv.select import BulletView, Resume

BUILD = date(2026, 12, 17)
VERSION = "20261217.000000.BRT"  # only the date given: midnight in America/Sao_Paulo


@pytest.fixture(scope="module")
def src() -> Source:
    return prepare(EXAMPLE, CONFIG, BUILD)


@pytest.fixture(scope="module")
def built(src: Source, tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("out")
    build_public(src, out)
    return out


def text_of(data: bytes) -> str:
    reader = PdfReader(io.BytesIO(data))
    return "\n".join(page.extract_text() for page in reader.pages)


def images_of(data: bytes) -> int:
    return sum(len(page.images) for page in PdfReader(io.BytesIO(data)).pages)


# --- page budgets ------------------------------------------------------------------------------


def test_example_fits_its_page_budgets(built: Path) -> None:
    """Counted on the written PDFs: short in 1 A4 page, medium in 2, every language."""
    for lang in CONFIG.languages:
        for size in SIZES:
            reader = PdfReader(built / RELEASE / public_pdf(lang, size))
            budget = pdf.PAGE_BUDGET[size]
            assert budget is None or len(reader.pages) <= budget
            box = reader.pages[0].mediabox  # A4: 210 x 297 mm
            assert (round(float(box.width) / 72 * 25.4), round(float(box.height) / 72 * 25.4)) == (
                210,
                297,
            )


def test_over_budget_fails_and_names_the_size(src: Source, tmp_path: Path) -> None:
    short = resume(src, "short", "en", tags=["backend"])
    long = "Rewrote a nightly job on AWS, from 4 hours to 25 minutes, with tests on every step. "
    bullets = [BulletView(id=f"b{n}", text=long * 3, tags=["backend"]) for n in range(30)]
    first = short.experience[0].model_copy(update={"bullets": bullets})
    bloated = short.model_copy(update={"experience": [first, *short.experience[1:]]})
    with pytest.raises(BuildError) as error:
        pdf.check_budget(bloated, pdf.render(bloated, Shown(), VERSION).pages)
    message = str(error.value)
    assert message.startswith("short (en, tags backend): ")
    assert "pages, over its budget of 1" in message
    assert "the font and the margins do not shrink" in message
    # The same content is fine as extended: no limit.
    pdf.check_budget(bloated.model_copy(update={"size": "extended"}), 9)
    with pytest.raises(BuildError, match=r"^medium \(en\): 3 pages, over its budget of 2"):
        pdf.check_budget(short.model_copy(update={"size": "medium", "tags": []}), 3)


# --- the public PDF ----------------------------------------------------------------------------


def test_public_pdf(built: Path, src: Source) -> None:
    path = built / RELEASE / "cv-short.en.pdf"
    reader = PdfReader(path)
    text = "\n".join(page.extract_text() for page in reader.pages)
    # Real text, standard section titles, one column.
    for line in ("Alex Example", "SUMMARY", "EXPERIENCE", "PROJECTS", "SKILLS", "EDUCATION"):
        assert line in text
    assert "Springfield, Illinois, United States · Remote" in text
    assert "Migrated 120 reports to Snowflake" in text
    assert "· SU, Riverside campus ·" in text  # the one-line background: acronym and campus
    assert "Springfield University" not in text
    assert f"{VERSION} · 1/1" in text  # the footer: version tag and page/pages
    # Clickable links.
    links = leak.pdf_text(path)
    assert "https://www.linkedin.com/in/alex-example/" in links
    assert "https://alex-example.github.io/weather-pipeline/" in links
    assert reader.metadata is not None and reader.metadata.title == "Alex Example – Resume"
    # Nothing private: no --show field, no photo.
    for private in ("alex@example.com", "555", "Downtown", "years old", "Nationality", "8.1"):
        assert private not in text
    assert "2008" not in text and "2011" not in text  # no education dates
    assert images_of(path.read_bytes()) == 0
    # Translated.
    pt = leak.pdf_text(built / RELEASE / "cv-medium.pt-BR.pdf")
    assert "EXPERIÊNCIA" in pt and "mar 2023 – atual" in pt and "INTERESSES" in pt
    assert "SU, campus Riverside" in pt
    extended = leak.pdf_text(built / RELEASE / "cv-extended.en.pdf")
    assert "Springfield University (SU), Riverside campus" in extended


def test_public_pdfs_do_not_leak(built: Path, src: Source) -> None:
    pdfs = sorted(built.rglob("*.pdf"))
    assert len(pdfs) == len(CONFIG.languages) * len(SIZES)
    assert leak.check(built, leak.tree(built), EXAMPLE) == []


def personal(root: Path) -> list[tuple[str, str]]:
    """The files and kinds of the personal findings of the leak test under root, once each."""
    found = leak.check(root, leak.tree(root), EXAMPLE)
    return list(dict.fromkeys((f.path, f.kind) for f in found if not f.sample))


def test_leak_test_reads_pdfs(src: Source, tmp_path: Path) -> None:
    """A private PDF dropped where public files live is caught: in the text, and in a mailto:
    link even when the text does not show the address."""
    selected = resume(src, "short", "en")
    everything = shown(src.data, set(SHOW_OPTIONS), lang="en", build_date=BUILD, base=ROOT)
    (tmp_path / "private.pdf").write_bytes(pdf.render(selected, everything, VERSION).pdf)
    assert personal(tmp_path) == [
        ("private.pdf", name) for name in ("email", "phone", "street", "postal code")
    ]
    # Only the link: a page whose text never says the address.
    (tmp_path / "private.pdf").unlink()
    page = HTML(string='<p><a href="mailto:alex@example.com">write to me</a></p>')
    data = page.write_pdf()
    assert data is not None
    (tmp_path / "link.pdf").write_bytes(data)
    assert "alex@example.com" not in text_of((tmp_path / "link.pdf").read_bytes())
    assert personal(tmp_path) == [("link.pdf", "email")]


# --- --show ------------------------------------------------------------------------------------

# What each option writes in the example (built in English on 2026-12-17).
MARKERS: dict[Show, str] = {
    "email": "alex@example.com",
    "phone": "+1 555-555-0123",
    "address": "Downtown, Springfield, Illinois, United States · Remote",
    "address-full": "100 Example Street, Downtown, Springfield, IL 62701, United States · Remote",
    "age": "36 years old",
    "nationality": "Nationality: United States",
    "photo": "",  # an image, no text
    "education-dates": "Feb 2008 – Dec 2011",
    "grade": "Grade: 8.1/10",
}
FIELDS: dict[Show, str] = {option: option.replace("-", "_") for option in SHOW_OPTIONS}


def test_each_show_option_fills_exactly_its_field(src: Source) -> None:
    assert set(MARKERS) == set(SHOW_OPTIONS)
    assert set(Shown.model_fields) == set(FIELDS.values())
    empty = shown(src.data, set(), lang="en", build_date=BUILD, base=ROOT)
    assert empty == Shown()
    for option in SHOW_OPTIONS:
        fields = shown(src.data, {option}, lang="en", build_date=BUILD, base=ROOT)
        filled = {name for name, value in fields if value}
        assert filled == {FIELDS[option]}, option


@pytest.mark.parametrize("option", SHOW_OPTIONS)
def test_each_show_option_adds_exactly_its_field_to_the_pdf(src: Source, option: Show) -> None:
    selected = resume(src, "short", "en")
    fields = shown(src.data, {option}, lang="en", build_date=BUILD, base=ROOT)
    data = pdf.render(selected, fields, VERSION).pdf
    text = text_of(data)
    if MARKERS[option]:
        assert MARKERS[option] in text
    others = [marker for name, marker in MARKERS.items() if name != option and marker]
    # address is a part of address-full: only the full one may carry the neighborhood.
    if option == "address-full":
        others.remove(MARKERS["address"])
    for marker in others:
        assert marker not in text, (option, marker)
    assert images_of(data) == (1 if option == "photo" else 0)


def test_show_in_another_language(src: Source) -> None:
    fields = shown(src.data, {"age", "education-dates"}, lang="pt-BR", build_date=BUILD, base=ROOT)
    assert fields.age == "36 anos"
    assert fields.education_dates == {"bsc": "fev 2008 – dez 2011"}
    text = text_of(pdf.render(resume(src, "short", "pt-BR"), fields, VERSION).pdf)
    assert "36 anos" in text and "fev 2008 – dez 2011" in text


def test_show_errors(src: Source, tmp_path: Path) -> None:
    with pytest.raises(BuildError, match="unknown option"):
        shown(src.data, {"salary"}, lang="en", build_date=BUILD, base=ROOT)  # type: ignore[arg-type]
    with pytest.raises(BuildError, match=r"--show photo: .* not found"):
        shown(src.data, {"photo"}, lang="en", build_date=BUILD, base=tmp_path)


def test_formats() -> None:
    assert format_phone("+5511987654321") == "+55 11 98765-4321"
    assert format_phone("+551133334444") == "+55 11 3333-4444"
    assert format_phone("+15555550123") == "+1 555-555-0123"
    assert format_phone("+442079460000") == "+44 20 7946 0000"
    assert format_phone("+999123") == "+999123"  # no such country code: as stored
    assert format_postal_code("06000000", "Brazil") == "06000-000"
    assert format_postal_code("06000-000", "Brasil") == "06000-000"
    assert format_postal_code("0600000", "Brazil") == "0600000"
    assert format_postal_code("62701", "United States") == "62701"
    assert format_postal_code("627011234", "USA") == "62701-1234"
    assert format_postal_code(" SW1A 1AA ", "United Kingdom") == "SW1A 1AA"
    assert age_on(date(1990, 1, 15), date(2026, 1, 14)) == 35
    assert age_on(date(1990, 1, 15), date(2026, 1, 15)) == 36


def address(**kw: Any) -> Address:
    base = {
        "street": "Rua Exemplo",
        "number": "100",
        "neighborhood": "Centro",
        "city": "Osasco",
        "state": "São Paulo",
        "state_code": "SP",
        "postal_code": "06000000",
        "country": "Brazil",
    }
    return Address.model_validate({**base, **kw})


def test_address_formats() -> None:
    assert (
        format_address(address(complement="apto 12"))
        == "Rua Exemplo, 100, apto 12 – Centro, Osasco – SP, 06000-000, Brazil"
    )
    assert format_address(address()) == "Rua Exemplo, 100 – Centro, Osasco – SP, 06000-000, Brazil"
    assert (
        format_address(
            address(
                street="Baker Street",
                number="221B",
                neighborhood="Marylebone",
                city="London",
                state="England",
                state_code="ENG",
                postal_code="NW1 6XE",
                country="United Kingdom",
            )
        )
        == "Baker Street 221B, Marylebone, NW1 6XE London, England, United Kingdom"
    )


def test_nationality_adds_other_citizenships(tmp_path: Path) -> None:
    def edit(d: dict[str, Any]) -> None:
        d["identity"]["other_citizenships"] = ["Italy", "United States"]

    s = prepare(write(tmp_path, edit), CONFIG, BUILD)
    fields = shown(s.data, {"nationality"}, lang="en", build_date=BUILD, base=s.base)
    assert fields.nationality == "United States, Italy"


def test_nationality_in_the_language_of_the_resume(tmp_path: Path) -> None:
    def nationality(s: Source, lang: str) -> str:
        path = build_private(
            s, tmp_path, size="short", langs=[lang], show=frozenset({"nationality", "address"})
        )[1]
        return leak.pdf_text(path)

    s = prepare(write(tmp_path), CONFIG, BUILD)
    assert "Nationality: United States, Italy" in nationality(s, "en")
    assert "Nacionalidade: Estados Unidos, Itália" in nationality(s, "pt-BR")
    assert "Nacionalidad: Estados Unidos, Italia" in nationality(s, "es-419")

    def abroad(d: dict[str, Any]) -> None:
        d["identity"]["birthplace"]["country"] = "Italy"
        d["identity"]["other_citizenships"] = ["United States", "Italy"]

    s = prepare(write(tmp_path, abroad), CONFIG, BUILD)
    assert "Nacionalidade: Itália, Estados Unidos" in nationality(s, "pt-BR")


# --- pieces ------------------------------------------------------------------------------------


def test_version_tag_is_one_function(src: Source) -> None:
    midnight = datetime.combine(BUILD, time(), ZoneInfo("America/Sao_Paulo"))
    assert version.tag(midnight, "America/Sao_Paulo", CONFIG) == VERSION
    assert src.version == VERSION


def test_fonts_and_footer(tmp_path: Path) -> None:
    bundled = pdf.font_faces()
    assert bundled.count("@font-face") == len(pdf.FONT_FILES)
    assert (pdf.FONTS / "Inter-Regular.otf").as_uri() in bundled
    assert (pdf.FONTS / "OFL.txt").is_file()
    # Outside the repository: an installed Inter.
    assert "url(" not in pdf.font_faces(tmp_path) and 'local("Inter")' in pdf.font_faces(tmp_path)
    assert pdf.css_string('a "b" \\ c\nd') == '"a \\"b\\" \\\\ c d"'
    assert pdf.footer("1.2") == (
        '@page { @bottom-right { content: "1.2  ·  " counter(page) "/" counter(pages); } }'
    )
    assert pdf.link_text("https://www.linkedin.com/in/alex-example/") == (
        "linkedin.com/in/alex-example"
    )


def test_free_text_is_escaped(src: Source) -> None:
    selected = resume(src, "short", "en")
    who = selected.identity.model_copy(update={"headline": '<b>Data</b> & "pipelines"'})
    page = pdf.html(selected.model_copy(update={"identity": who}), Shown(), VERSION)
    assert "&lt;b&gt;Data&lt;/b&gt; &amp; &#34;pipelines&#34;" in page
    assert "<b>Data</b>" not in page


def test_build_private(src: Source, tmp_path: Path) -> None:
    written = build_private(
        src, tmp_path, size="medium", langs=["pt-BR"], tags=["fde"], show=frozenset({"email"})
    )
    assert [p.relative_to(tmp_path).as_posix() for p in written] == [
        "build/cv-medium-fde.pt-BR.json",
        "build/cv-medium-fde.pt-BR.pdf",
    ]
    assert "alex@example.com" in leak.pdf_text(written[1])
    # Private output never goes where public files live.
    assert not (tmp_path / "content").exists() and not (tmp_path / RELEASE).exists()


def test_private_address_writes_the_country_in_the_language(src: Source, tmp_path: Path) -> None:
    """The country of --show address and address-full is the one the public location writes
    (Estados Unidos in pt-BR); the format still follows the country of data.yml (US)."""
    pt = build_private(src, tmp_path, size="short", langs=["pt-BR"], show=frozenset({"address"}))[1]
    assert "Downtown, Springfield, Illinois, Estados Unidos" in leak.pdf_text(pt)
    full = build_private(src, tmp_path, size="short", langs=["es-419", "en"],
                         show=frozenset({"address-full"}))  # fmt: skip
    assert "Springfield, IL 62701, Estados Unidos" in leak.pdf_text(full[1])
    assert "Springfield, IL 62701, United States" in leak.pdf_text(full[3])
    brazil = address()
    assert format_address(brazil, "Brasil").endswith("06000-000, Brasil")
    other = format_address(address(country="Germany", postal_code="10115"), "Alemania")
    assert other.endswith("10115 Osasco, São Paulo, Alemania") and "Germany" not in other


# --- the command -------------------------------------------------------------------------------


def cli(*args: str) -> int:
    return main(["build", "--config", str(ROOT / "cv.toml"), "--date", "2026-12-17", *args])


def test_cli_show(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    common = ("--data", str(EXAMPLE), "--out", str(tmp_path), "--size", "short", "--lang", "en")
    assert cli(*common, "--show", "email,phone") == 0
    private = leak.pdf_text(tmp_path / "build" / "cv-short.en.pdf")
    assert "alex@example.com" in private and "+1 555-555-0123" in private
    public = leak.pdf_text(tmp_path / RELEASE / "cv-short.en.pdf")
    assert "alex@example.com" not in public
    capsys.readouterr()
    with pytest.raises(SystemExit):
        cli(*common, "--show", "email,salary")
    assert "unknown --show option(s) salary" in capsys.readouterr().err


def test_cli_build_over_budget(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    text = "Rewrote a nightly job on AWS, from 4 hours to 25 minutes, with tests on every step. "

    def edit(d: dict[str, Any]) -> None:
        d["summary"]["short"] = text * 60

    def translate(t: dict[str, Any]) -> None:
        t["summary"]["short"] = text * 60

    data = write(tmp_path, edit, translations={"pt-BR": translate, "es-419": translate})
    assert cli("--data", str(data), "--size", "medium", "--out", str(tmp_path / "out")) == 1
    assert "short (en): 2 pages, over its budget of 1" in capsys.readouterr().err


def test_cli_interactive(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    answers = iter(["long", "medium", "fr", "pt-BR", "manager", "fde", "salary", "email,age"])
    asked: list[str] = []

    def answer(question: str) -> str:
        asked.append(question)
        return next(answers)

    monkeypatch.setattr(builtins, "input", answer)
    monkeypatch.setattr("sys.stdin.isatty", lambda: True)
    assert cli("--data", str(EXAMPLE), "--out", str(tmp_path)) == 0
    assert asked[0] == "Size (short, medium, extended) [short]: "
    assert asked[2] == "Language (en, pt-BR, es-419, or all) [all]: "
    assert asked[6].startswith("Show (email, phone, address, address-full, age,")
    err = capsys.readouterr().err
    assert "choose one of short, medium, extended" in err
    assert "unknown tag(s) manager" in err and "unknown --show option(s) salary" in err
    text = leak.pdf_text(tmp_path / "build" / "cv-medium-fde.pt-BR.pdf")
    assert "alex@example.com" in text and "36 anos" in text

    # Enter takes the defaults: short, every language, no tags, nothing shown.
    monkeypatch.setattr(builtins, "input", lambda question: "")
    out = tmp_path / "defaults"
    assert cli("--data", str(EXAMPLE), "--out", str(out)) == 0
    assert sorted(p.name for p in (out / "build").glob("*.pdf")) == [
        "cv-short.en.pdf",
        "cv-short.es-419.pdf",
        "cv-short.pt-BR.pdf",
    ]
    assert "alex@example.com" not in leak.pdf_text(out / "build" / "cv-short.en.pdf")

    # Given on the command line, a choice is not asked again.
    asked.clear()
    monkeypatch.setattr(builtins, "input", answer)
    answers = iter(["short"])
    assert cli("--data", str(EXAMPLE), "--out", str(out), "--lang", "en", "--tags", "fde",
               "--show", "grade") == 0  # fmt: skip
    assert len(asked) == 1


def test_cli_without_terminal_needs_size(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.stdin.isatty", lambda: False)
    assert cli("--data", str(EXAMPLE), "--out", str(tmp_path)) == 2
    assert "pass --size, or run it in a terminal" in capsys.readouterr().err


def test_closing_line(src: Source, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The last line of every PDF names the repository that builds it and its site, as links, in
    the language of the resume; public and private PDFs alike."""
    monkeypatch.setenv("GITHUB_REPOSITORY", "someone/resume")
    build_public(src, tmp_path)
    en = leak.pdf_text(tmp_path / RELEASE / "cv-short.en.pdf")
    assert "Generated as code by github.com/someone/resume" in en.replace("\n", " ")
    assert "https://github.com/someone/resume" in en  # the link targets
    assert "https://someone.github.io/resume/" in en
    pt = leak.pdf_text(tmp_path / RELEASE / "cv-medium.pt-BR.pdf").replace("\n", " ")
    assert "Gerado como código por" in pt and "Saiba mais em" in pt
    es = leak.pdf_text(tmp_path / RELEASE / "cv-extended.es-419.pdf").replace("\n", " ")
    assert "Generado como código por" in es and "Conoce más en" in es
    private = build_private(src, tmp_path, size="short", langs=["en"])[1]
    assert "https://someone.github.io/resume/" in leak.pdf_text(private)
    # Without an address there is no line at all.
    assert pdf.colophon(None, "en") is None


def test_compact_layout_of_short_and_medium(src: Source) -> None:
    """short and medium: no stack lines, skills one group per line, education, certifications and
    languages in one section, the roles after the last one with a bullet in one line with no
    dates, and a link to the full version; extended keeps the full layout."""
    about = pdf.About(
        repo="https://github.com/someone/resume", site="https://someone.github.io/resume/"
    )
    base = resume(src, "short", "en")
    # The example's last role has a bullet in short: drop it to have an earlier role.
    last = base.experience[-1].model_copy(update={"bullets": []})
    short = base.model_copy(update={"experience": [*base.experience[:-1], last]})
    text = text_of(pdf.render(short, Shown(), VERSION, about).pdf)
    assert "Stack:" not in text
    assert "EDUCATION, CERTIFICATIONS & LANGUAGES" in text
    assert "Languages: English (Native) · Portuguese (B2)" in text
    assert f"Earlier roles: {last.title} · {last.company}" in text
    assert last.dates not in text
    assert "Full version: someone.github.io/resume" in text
    extended = text_of(pdf.render(resume(src, "extended", "en"), Shown(), VERSION, about).pdf)
    assert "Stack:" in extended and "Earlier roles" not in extended
    assert "Full version" not in extended and "EDUCATION\n" in extended
    pt = text_of(pdf.render(resume(src, "medium", "pt-BR"), Shown(), VERSION, about).pdf)
    assert "Versão completa: someone.github.io/resume" in pt
    assert "FORMAÇÃO, CERTIFICAÇÕES E IDIOMAS" in pt


def test_group_names() -> None:
    from cv.labels import LABELS, group_name, labels

    assert group_name("ai") == "AI"
    assert group_name("cloud_infra") == "Cloud Infra"
    assert group_name("sql_and_bi") == "SQL and BI"
    assert group_name("and_more") == "And More"
    assert labels("en").group("product_and_client") == "Product and Client"
    assert labels("pt-BR").group("product_and_client") == "Produto e cliente"
    assert labels("es-419").group("cloud_infra") == "Nube e infraestructura"
    # A key without a name in a language is named by its words.
    assert labels("pt-BR").group("observability") == "Observability"
    # Every translated language names the same groups.
    named = {lang: set(words.groups) for lang, words in LABELS.items() if words.groups}
    assert len(set(map(frozenset, named.values()))) == 1


def test_a_failed_build_leaves_the_previous_output(
    src: Source, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A PDF over its page budget stops the build before anything is removed or written."""
    build_public(src, tmp_path)
    before = {p: p.read_bytes() for p in sorted(tmp_path.rglob("*")) if p.is_file()}

    def over(resume_: Resume, pages: int) -> None:
        raise BuildError(f"{resume_.size}: over")

    monkeypatch.setattr(pdf, "check_budget", over)
    with pytest.raises(BuildError, match="over"):
        build_public(src, tmp_path)
    after = {p: p.read_bytes() for p in sorted(tmp_path.rglob("*")) if p.is_file()}
    assert after == before


def test_a_linkedin_limit_stops_the_build_first(
    src: Source, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from cv import linkedin

    monkeypatch.setattr(linkedin, "problems", lambda resume_, found: ["en/about.txt: too long"])
    with pytest.raises(BuildError, match="over LinkedIn's limits") as error:
        build_public(src, tmp_path)
    assert "en/about.txt: too long" in str(error.value)
    assert list(tmp_path.iterdir()) == []  # nothing written


def test_a_failed_private_build_writes_nothing(tmp_path: Path) -> None:
    """--show photo with no photo file: the command fails before the public output or any file
    of build/ is touched."""
    path = write(tmp_path, lambda d: d["identity"].update(photo="assets/missing.png"))
    out = tmp_path / "out"
    code = main(
        ["build", "--config", str(ROOT / "cv.toml"), "--date", "2026-12-17", "--data", str(path),
         "--out", str(out), "--size", "short", "--lang", "en", "--show", "photo"]
    )  # fmt: skip
    assert code == 1
    assert not out.exists()


def test_pdf_images(tmp_path: Path) -> None:
    """A JPEG keeps its segments in a PDF; also inside a form (opacity), read once."""
    (tmp_path / "photo.jpg").write_bytes(jpeg(comment=b"hi"))
    html = '<img src="photo.jpg"><div style="opacity: .5"><img src="photo.jpg"></div>'
    data = HTML(string=html, base_url=str(tmp_path)).write_pdf()
    assert data is not None
    (tmp_path / "cv.pdf").write_bytes(data)
    assert leak.pdf_image_metadata(tmp_path / "cv.pdf") == ["COM"]
    (tmp_path / "photo.png").write_bytes(png(chunk(b"tEXt", b"Author\0someone")))
    data = HTML(string='<img src="photo.png">', base_url=str(tmp_path)).write_pdf()
    assert data is not None
    (tmp_path / "png.pdf").write_bytes(data)
    assert leak.pdf_image_metadata(tmp_path / "png.pdf") == []  # decoded to bare pixels
