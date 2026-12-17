"""cv release with git and gh mocked: no network, no tag, no release, ever."""

from __future__ import annotations

import subprocess
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from test_data import CONFIG, EXAMPLE, ROOT

from cv import build, release
from cv.build import Source
from cv.cli import main
from cv.release import ReleaseError

TAG = "20261217.081100.BRT"
MOMENT = datetime(2026, 12, 17, 11, 11, tzinfo=UTC)
WRITES = ("add", "commit", "tag", "push")


class Git:
    """A fake git and gh: answers the read-only calls, records everything."""

    def __init__(self, *, dirty_before: str = "", dirty_after: str = " M README.md\n") -> None:
        self.calls: list[list[str]] = []
        self.status = [dirty_before, dirty_after]
        self.tags: set[str] = set()

    def __call__(
        self, args: list[str], cwd: Path, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        self.calls.append(args)
        out, code = "", 0
        if args[:2] == ["git", "status"]:
            out = self.status.pop(0)
        elif args[:2] == ["git", "rev-parse"]:
            code = 0 if args[-1].removeprefix("refs/tags/") in self.tags else 1
        elif args[:3] == ["gh", "release", "create"]:
            out = f"https://github.com/owner/repo/releases/tag/{args[3]}"
        return subprocess.CompletedProcess(args, code, out, "")

    @property
    def writes(self) -> list[list[str]]:
        return [c for c in self.calls if c[0] == "gh" or (c[0] == "git" and c[1] in WRITES)]


@pytest.fixture
def git(monkeypatch: pytest.MonkeyPatch) -> Git:
    fake = Git()
    monkeypatch.setattr(release, "run", fake)
    monkeypatch.setattr(build, "now", lambda data: MOMENT.astimezone(ZoneInfo("America/Sao_Paulo")))  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    return fake


def never(question: str) -> str:
    raise AssertionError(f"asked {question!r}")


def leaky(monkeypatch: pytest.MonkeyPatch, what: str = "email") -> None:
    """The build writes the e-mail (or the first forbidden term) into the README."""

    def build_public(src: Source, out: Path) -> list[Path]:
        written = build.build_public(src, out)
        value = src.data.identity.email if what == "email" else src.data.settings.forbidden_terms[0]
        with (out / "README.md").open("a", encoding="utf-8") as readme:
            readme.write(f"\n{value}\n")
        return written

    monkeypatch.setattr(release, "build_public", build_public)


def test_dry_run_touches_nothing(
    git: Git, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(["release", "--dry-run", "--data", str(EXAMPLE), "--out", str(tmp_path)]) == 0
    assert list(tmp_path.iterdir()) == []  # built elsewhere, and removed
    assert git.writes == []
    assert git.calls == [
        ["git", "status", "--porcelain"],
        ["git", "rev-parse", "--verify", "--quiet", f"refs/tags/{TAG}"],
    ]
    out = capsys.readouterr().out
    assert f"dry run: version {TAG}" in out
    assert "dry run: 3. leak test: " in out
    assert f"git commit -m 'release: {TAG}'" in out
    assert f"git tag -a {TAG} -m {TAG}" in out
    assert f"git push origin HEAD refs/tags/{TAG}" in out
    assert (
        f"gh release create {TAG} build/release/cv-extended.en.pdf" in out
        and "build/release/cv-short.pt-BR.pdf" in out
        and out.count(".pdf") == 9
        and f"--title {TAG} --generate-notes --verify-tag" in out
    )


def test_dry_run_stops_on_a_leak(
    git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    leaky(monkeypatch)
    assert main(["release", "--dry-run", "--data", str(EXAMPLE), "--out", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert "leak test: private values found" in err and "README.md: email" in err
    assert git.writes == []


def test_release_stops_on_a_leak_before_asking(
    git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    leaky(monkeypatch)
    with pytest.raises(ReleaseError, match=r"README\.md: email"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=never)
    assert git.writes == []


def test_release_stops_on_a_forbidden_term(
    git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    leaky(monkeypatch, "term")
    with pytest.raises(ReleaseError, match=r"README\.md: forbidden term #1"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=never)
    assert git.writes == []


def test_release_runs_every_step_after_a_yes(git: Git, tmp_path: Path) -> None:
    said: list[str] = []
    asked: list[str] = []

    def yes(question: str) -> str:
        asked.append(question)
        assert git.writes == []  # nothing before the answer
        return "y"

    tag = release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=yes, say=said.append)
    assert tag == TAG and asked == [f"Release {TAG}? [y/N] "]
    assert (tmp_path / "build" / "release" / "cv-short.en.pdf").is_file()
    assert git.writes[:4] == [
        ["git", "add", "--", "content", "README.md", "README.pt-BR.md", "README.es-419.md"],
        ["git", "commit", "-m", f"release: {TAG}"],
        ["git", "tag", "-a", TAG, "-m", TAG],
        ["git", "push", "origin", "HEAD", f"refs/tags/{TAG}"],
    ]
    gh = git.writes[4]
    assert gh[:4] == ["gh", "release", "create", TAG] and len(git.writes) == 5
    assert gh[4:13] == sorted(gh[4:13]) and all(a.startswith("build/release/cv-") for a in gh[4:13])
    assert gh[13:] == ["--title", TAG, "--generate-notes", "--verify-tag"]
    assert said[-2:] == [f"https://github.com/owner/repo/releases/tag/{TAG}", f"released {TAG}"]


def test_nothing_to_commit_skips_the_commit(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = Git(dirty_after="")
    monkeypatch.setattr(release, "run", fake)
    release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=lambda q: "yes", say=print)
    assert [c[1] for c in fake.writes] == ["tag", "push", "release"]


@pytest.mark.parametrize("answer", ["", "n", "no", "maybe"])
def test_anything_but_yes_publishes_nothing(git: Git, tmp_path: Path, answer: str) -> None:
    with pytest.raises(ReleaseError, match="not confirmed"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=lambda q: answer)
    assert git.writes == []


def test_a_dirty_tree_stops_before_the_build(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake = Git(dirty_before=" M data.py\n")
    monkeypatch.setattr(release, "run", fake)
    with pytest.raises(ReleaseError, match="not clean"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=True, say=print)
    assert list(tmp_path.iterdir()) == []


def test_an_existing_tag_stops(git: Git, tmp_path: Path) -> None:
    git.tags.add(TAG)
    with pytest.raises(ReleaseError, match="already exists"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=True, say=print)


def test_no_pdf_stops(git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(release, "build_public", lambda src, out: [])  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    with pytest.raises(ReleaseError, match="no PDF"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=False, ask=never)


# --- the command line ----------------------------------------------------------------------------


def test_cli_example_data_needs_out(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["release", "--dry-run", "--data", str(EXAMPLE)]) == 2
    assert "needs --out" in capsys.readouterr().err


def test_cli_no_answer(
    git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def eof(question: str) -> str:
        raise EOFError

    monkeypatch.setattr("builtins.input", eof)
    assert main(["release", "--data", str(EXAMPLE), "--out", str(tmp_path)]) == 1
    assert "no answer, nothing tagged or published" in capsys.readouterr().err
    assert git.writes == []


def test_cli_a_failing_command(
    git: Git, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def push_fails(
        args: list[str], cwd: Path, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        if args[:2] == ["git", "push"]:
            raise subprocess.CalledProcessError(1, args, "", "rejected")
        return git(args, cwd, check)

    monkeypatch.setattr(release, "run", push_fails)
    monkeypatch.setattr("builtins.input", lambda q: "y")  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    assert main(["release", "--data", str(EXAMPLE), "--out", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert f"git push origin HEAD refs/tags/{TAG} failed" in err and "rejected" in err
    assert not any(c[0] == "gh" for c in git.calls)


def test_cli_missing_data(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)  # the default: data.yml here, the repository here
    assert main(["release", "--dry-run", "--config", str(ROOT / "cv.toml")]) == 1
    assert "data.yml" in capsys.readouterr().err


def test_run_calls_the_program(tmp_path: Path) -> None:
    """The real runner, on a harmless command."""
    result = release.run(["git", "--version"], tmp_path)
    assert result.stdout.startswith("git version")
    assert (
        release.run(
            ["git", "rev-parse", "--verify", "--quiet", "x"], tmp_path, check=False
        ).returncode
        != 0
    )
