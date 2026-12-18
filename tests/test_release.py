"""cv release with git and gh mocked: no network, no tag, no release, ever."""

from __future__ import annotations

import subprocess
from dataclasses import replace
from datetime import UTC, date, datetime
from pathlib import Path

import pytest
from test_data import CONFIG, EXAMPLE, ROOT

from cv import build, release, version
from cv.build import Source, build_public, prepare
from cv.cli import main
from cv.release import ReleaseError

TAG = "20261217.081100.BRT"
MOMENT = datetime(2026, 12, 17, 11, 11, tzinfo=UTC)  # 08:11 in São Paulo
OLD = ["20261101.090000.BRT", "20261020.120000.BRT"]
WRITES = ("tag", "push")


class Git:
    """A fake git and gh: answers the read-only calls, records everything."""

    def __init__(
        self,
        *,
        dirty: str = "",
        branch: str = "main",
        behind: bool = False,
        tags: tuple[str, ...] = (),
        remote_tags: tuple[str, ...] = (),
        releases: tuple[str, ...] = tuple(OLD),
    ) -> None:
        self.calls: list[list[str]] = []
        self.dirty, self.branch, self.behind = dirty, branch, behind
        self.tags, self.remote_tags, self.releases = set(tags), set(remote_tags), releases

    def __call__(
        self, args: list[str], cwd: Path, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        self.calls.append(args)
        out, code = "", 0
        match args:
            case ["git", "status", *_]:
                out = self.dirty
            case ["git", "symbolic-ref", *_, "refs/remotes/origin/HEAD"]:
                out = "origin/main\n"
            case ["git", "symbolic-ref", *_, "HEAD"]:
                out, code = (f"{self.branch}\n", 0) if self.branch else ("", 1)
            case ["git", "rev-parse", "--verify", "--quiet", ref]:
                code = 0 if ref.removeprefix("refs/tags/") in self.tags else 1
            case ["git", "rev-parse", "origin/main"]:
                out = "bbb\n" if self.behind else "aaa\n"
            case ["git", "rev-parse", "HEAD"]:
                out = "aaa\n"
            case ["git", "ls-remote", *_, ref]:
                out = f"sha\t{ref}\n" if ref.removeprefix("refs/tags/") in self.remote_tags else ""
            case ["gh", "release", "list", *_]:
                out = "".join(f"{t}\n" for t in self.releases)
            case ["gh", "release", "create", tag, *_]:
                out = f"https://github.com/owner/repo/releases/tag/{tag}"
            case _:
                pass
        return subprocess.CompletedProcess(args, code, out, "")

    @property
    def writes(self) -> list[list[str]]:
        reads = (["gh", "release", "list"],)
        return [
            c
            for c in self.calls
            if (c[0] == "gh" and c[:3] not in reads) or (c[0] == "git" and c[1] in WRITES)
        ]


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A checkout of main with the committed build of TAG (from the example)."""
    build_public(prepare(EXAMPLE, CONFIG, MOMENT), tmp_path)
    return tmp_path


@pytest.fixture
def git(monkeypatch: pytest.MonkeyPatch) -> Git:
    fake = Git()
    monkeypatch.setattr(release, "run", fake)
    return fake


def never(question: str) -> str:
    raise AssertionError(f"asked {question!r}")


def leaky(monkeypatch: pytest.MonkeyPatch, repo: Path, what: str = "email") -> None:
    """The build writes the e-mail (or the first forbidden term) into the README, and the
    committed README has it too: the build matches main, and the leak test must catch it."""
    data = build.prepare(EXAMPLE, CONFIG, MOMENT).data
    value = data.identity.email if what == "email" else data.settings.forbidden_terms[0]

    def append(readme: Path) -> None:
        with readme.open("a", encoding="utf-8") as file:
            file.write(f"\n{value}\n")

    def build_public_(src: Source, out: Path) -> list[Path]:
        written = build.build_public(src, out)
        append(out / "README.md")
        return written

    append(repo / "README.md")
    monkeypatch.setattr(release, "build_public", build_public_)


def test_version_moment() -> None:
    assert version.moment(TAG, "America/Sao_Paulo") == MOMENT
    assert version.tag(version.moment(TAG, "America/Sao_Paulo"), "America/Sao_Paulo", CONFIG) == TAG
    with pytest.raises(ValueError, match="not a version tag"):
        version.moment("v1.0.0", "America/Sao_Paulo")


def test_dry_run_publishes_nothing(
    git: Git, repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    before = sorted(p for p in repo.rglob("*"))
    assert main(["release", "--dry-run", "--data", str(EXAMPLE), "--out", str(repo)]) == 0
    assert sorted(p for p in repo.rglob("*")) == before  # built elsewhere
    assert git.writes == []
    assert ["git", "fetch", "--quiet", "origin", "main"] in git.calls
    out = capsys.readouterr().out
    assert "dry run: 1. git: on main, clean, the same as origin/main" in out
    assert f"dry run: 2. version {TAG}, from content/, not tagged yet" in out
    assert "dry run: 3. the build of" in out and "dry run: 4. leak test: " in out
    assert f"git tag -a {TAG} -m {TAG}" in out
    assert f"git push --atomic origin refs/tags/{TAG}" in out
    assert out.count(".pdf") == 9 and "--verify-tag --latest" in out
    for old in OLD:
        assert f"gh release delete {old} --cleanup-tag --yes" in out


def test_release_runs_every_step_after_a_yes(git: Git, repo: Path) -> None:
    said: list[str] = []
    asked: list[str] = []

    def yes(question: str) -> str:
        asked.append(question)
        assert git.writes == []  # nothing before the answer
        return "y"

    tag = release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=yes, say=said.append)
    assert tag == TAG
    assert asked == [f"Release {TAG}, and delete {', '.join(OLD)}? [y/N] "]
    assert git.writes[:2] == [
        ["git", "tag", "-a", TAG, "-m", TAG],
        ["git", "push", "--atomic", "origin", f"refs/tags/{TAG}"],
    ]
    create = git.writes[2]
    assert create[:4] == ["gh", "release", "create", TAG]
    assert [Path(a).name for a in create[4:13]] == sorted(Path(a).name for a in create[4:13])
    assert all(Path(a).name.startswith("cv-") for a in create[4:13])
    assert create[13:] == ["--title", TAG, "--generate-notes", "--verify-tag", "--latest"]
    assert git.writes[3:] == [
        ["gh", "release", "delete", old, "--cleanup-tag", "--yes"] for old in OLD
    ]
    assert said[-1] == f"released {TAG}"


def test_the_first_release_deletes_nothing(monkeypatch: pytest.MonkeyPatch, repo: Path) -> None:
    fake = Git(releases=())
    monkeypatch.setattr(release, "run", fake)
    release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=lambda q: "yes", say=print)
    assert [c[:3] for c in fake.writes] == [
        ["git", "tag", "-a"], ["git", "push", "--atomic"], ["gh", "release", "create"],
    ]  # fmt: skip


@pytest.mark.parametrize(
    ("fake", "message"),
    [
        (Git(dirty=" M data.py\n"), "not clean"),
        (Git(branch="feature"), "on feature, not main"),
        (Git(branch=""), "on a detached HEAD, not main"),
        (Git(behind=True), "main is not the same as origin/main"),
        (Git(tags=(TAG,)), "already exists"),
        (Git(remote_tags=(TAG,)), "already exists"),
    ],
)
def test_git_checks_stop_before_anything(
    monkeypatch: pytest.MonkeyPatch, repo: Path, fake: Git, message: str
) -> None:
    monkeypatch.setattr(release, "run", fake)
    with pytest.raises(ReleaseError, match=message):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=never)
    assert fake.writes == []


def test_no_committed_content_stops(git: Git, tmp_path: Path) -> None:
    with pytest.raises(ReleaseError, match=r"no content/en/short\.json"):
        release.release(EXAMPLE, CONFIG, tmp_path, dry_run=True, say=print)


def test_data_changed_after_the_committed_build(git: Git, repo: Path) -> None:
    readme = repo / "README.md"
    readme.write_text(readme.read_text(encoding="utf-8") + "\nedited\n", encoding="utf-8")
    with pytest.raises(ReleaseError, match=r"(?s)data\.yml changed.*README\.md"):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=never)
    assert git.writes == []


def test_release_stops_on_a_leak_before_asking(
    git: Git, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    leaky(monkeypatch, repo)
    with pytest.raises(ReleaseError, match=r"README\.md:\d+: email"):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=never)
    assert git.writes == []


def test_release_stops_on_a_forbidden_term(
    git: Git, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    leaky(monkeypatch, repo, "term")
    with pytest.raises(ReleaseError, match=r"README\.md:\d+: forbidden term #1"):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=never)
    assert git.writes == []


@pytest.mark.parametrize("answer", ["", "n", "no", "maybe"])
def test_anything_but_yes_publishes_nothing(git: Git, repo: Path, answer: str) -> None:
    with pytest.raises(ReleaseError, match="not confirmed"):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=lambda q: answer)
    assert git.writes == []


def test_no_pdf_stops(git: Git, repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def no_pdfs(src: Source, out: Path) -> list[Path]:
        written = build.build_public(src, out)
        for pdf in (out / "build" / "release").glob("*.pdf"):
            pdf.unlink()
        return written

    monkeypatch.setattr(release, "build_public", no_pdfs)
    with pytest.raises(ReleaseError, match="no PDF"):
        release.release(EXAMPLE, CONFIG, repo, dry_run=False, ask=never)


def test_default_branch_falls_back_to_main(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fails(args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(args, 1, "", "")

    monkeypatch.setattr(release, "run", fails)
    assert release.default_branch(tmp_path) == "main"


# --- the command line ----------------------------------------------------------------------------


def test_cli_example_data_needs_out(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["release", "--dry-run", "--data", str(EXAMPLE)]) == 2
    assert "needs --out" in capsys.readouterr().err


def test_cli_no_answer(
    git: Git, repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def eof(question: str) -> str:
        raise EOFError

    monkeypatch.setattr("builtins.input", eof)
    assert main(["release", "--data", str(EXAMPLE), "--out", str(repo)]) == 1
    assert "no answer, nothing tagged or published" in capsys.readouterr().err
    assert git.writes == []


def test_cli_a_failing_command(
    git: Git, repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def push_fails(
        args: list[str], cwd: Path, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        if args[:2] == ["git", "push"]:
            raise subprocess.CalledProcessError(1, args, "", "rejected")
        return git(args, cwd, check)

    monkeypatch.setattr(release, "run", push_fails)
    monkeypatch.setattr("builtins.input", lambda q: "y")  # pyright: ignore[reportUnknownLambdaType, reportUnknownArgumentType]
    assert main(["release", "--data", str(EXAMPLE), "--out", str(repo)]) == 1
    err = capsys.readouterr().err
    assert f"git push --atomic origin refs/tags/{TAG} failed" in err and "rejected" in err
    assert not any(c[:3] == ["gh", "release", "create"] for c in git.calls)


def test_cli_missing_data(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)  # the default: data.yml here, the repository here
    monkeypatch.setattr(release, "run", Git())
    (tmp_path / "content" / "en").mkdir(parents=True)
    (tmp_path / "content" / "en" / "short.json").write_text(f'{{"version": "{TAG}"}}', "utf-8")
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


@pytest.mark.parametrize(
    ("on", "warned"),
    [
        (date(2027, 5, 31), False),  # the last day of valid_through: still valid
        (date(2027, 6, 1), True),
        (date(2030, 1, 1), True),
    ],
)
def test_a_certification_expired_since_the_build_warns(
    git: Git, repo: Path, on: date, warned: bool
) -> None:
    """The example's certification is valid through 2027-05; the version was built in 2026-12."""
    said: list[str] = []
    release.release(EXAMPLE, CONFIG, repo, dry_run=True, say=said.append, on=on)
    warnings = [line for line in said if "warning" in line]
    if warned:
        assert warnings == [
            "dry run: warning: the certification 'Example Cloud Data Engineer' (valid through "
            f"2027-05) expired after the build of {TAG}: the release would still say it is "
            "valid. Run cv build again, open a pull request, merge it, then release."
        ]
    else:
        assert warnings == []
    assert said[-1].startswith("   gh release delete")  # a warning, never a stop


def test_a_certification_expired_at_the_build_does_not_warn() -> None:
    """The build already wrote it as expired: nothing changed since."""
    src = prepare(EXAMPLE, CONFIG, MOMENT)
    assert release.expired_since(src, date(2027, 6, 1)) != []
    assert release.expired_since(replace(src, build_date=date(2027, 6, 1)), date(2030, 1, 1)) == []
