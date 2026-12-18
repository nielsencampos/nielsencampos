"""Where the README's PDF links point: the latest release of this repository, never a hard-coded
owner."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from test_data import CONFIG, EXAMPLE

from cv import build, repository
from cv.build import build_public, prepare


@pytest.fixture
def no_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GITHUB_REPOSITORY", raising=False)


def remote(repo: Path, url: str) -> Path:
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "remote", "add", "origin", url], cwd=repo, check=True)
    return repo


def test_from_github_actions(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("GITHUB_REPOSITORY", "someone/resume")
    assert repository.slug(tmp_path) == "someone/resume"


@pytest.mark.usefixtures("no_env")
@pytest.mark.parametrize(
    "url",
    [
        "git@github.com:someone/resume.git",
        "https://github.com/someone/resume.git",
        "https://github.com/someone/resume",
        "ssh://git@github.com/someone/resume/",
    ],
)
def test_from_the_origin_remote(tmp_path: Path, url: str) -> None:
    assert repository.slug(remote(tmp_path, url)) == "someone/resume"


@pytest.mark.usefixtures("no_env")
def test_no_remote(tmp_path: Path) -> None:
    assert repository.slug(tmp_path) == repository.PLACEHOLDER
    assert repository.slug(remote(tmp_path, "nothing")) == repository.PLACEHOLDER


def test_readme_links_the_pdfs(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("GITHUB_REPOSITORY", "someone/resume")

    def render(*_: object) -> build.pdf.Rendered:  # the PDFs have tests of their own
        return build.pdf.Rendered(pdf=b"", pages=1)

    monkeypatch.setattr(build.pdf, "render", render)
    build_public(prepare(EXAMPLE, CONFIG), tmp_path)
    url = "https://github.com/someone/resume/releases/latest/download"
    en = (tmp_path / "README.md").read_text("utf-8")
    assert (
        f"**Download PDF:** [Short]({url}/cv-short.en.pdf) · [Medium]({url}/cv-medium.en.pdf)"
        f" · [Extended]({url}/cv-extended.en.pdf)\n" in en
    )
    pt = (tmp_path / "README.pt-BR.md").read_text("utf-8")
    assert f"**Baixar PDF:** [Curto]({url}/cv-short.pt-BR.pdf) · [Médio](" in pt
    es = (tmp_path / "README.es-419.md").read_text("utf-8")
    assert f"[Completo]({url}/cv-extended.es-419.pdf)" in es


def test_readme_links_the_template_guide(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("GITHUB_REPOSITORY", "someone/resume")

    def render(*_: object) -> build.pdf.Rendered:  # the PDFs have tests of their own
        return build.pdf.Rendered(pdf=b"", pages=1)

    monkeypatch.setattr(build.pdf, "render", render)
    build_public(prepare(EXAMPLE, CONFIG), tmp_path)
    url = "https://github.com/someone/resume/blob/HEAD/docs"
    en = (tmp_path / "README.md").read_text("utf-8")
    assert (
        "---\n\n<sub>This resume is built as code. "
        f"[Make yours from this repository]({url}/template.md).</sub>\n\n<sub>Version " in en
    )
    pt = (tmp_path / "README.pt-BR.md").read_text("utf-8")
    assert f"[Faça o seu a partir deste repositório]({url}/template.pt-BR.md)" in pt
    es = (tmp_path / "README.es-419.md").read_text("utf-8")
    assert f"[Haz el tuyo a partir de este repositorio]({url}/template.es-419.md)" in es
    # A language with no translation of the guide links the English one.
    assert build.template_doc("fr") == "docs/template.md"


@pytest.mark.parametrize(
    ("slug", "site"),
    [
        ("someone/resume", "https://someone.github.io/resume/"),
        ("SomeOne/resume", "https://someone.github.io/resume/"),
        ("someone/someone.github.io", "https://someone.github.io/"),
        (repository.PLACEHOLDER, "https://owner.github.io/repository/"),
    ],
)
def test_pages_and_home(slug: str, site: str) -> None:
    assert repository.pages(slug) == site
    assert repository.home(slug) == f"https://github.com/{slug}"
