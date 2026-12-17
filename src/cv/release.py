"""cv release: build everything public, check it for leaks, then tag the version and publish it.

1. git: the working tree is clean and the tag of this build does not exist yet.
2. The full public build (content/, the READMEs, build/release/*.pdf) from the real data.yml.
3. The leak test over all of it (identity and forbidden terms): any finding stops the release.
4. After a yes: commit what the build changed in content/ and the READMEs, tag the version, push
   the branch and the tag, and create the GitHub release with the PDFs and generated notes.

--dry-run builds into a temporary folder, runs the checks and prints every command of step 4
without running any: nothing in the repository, git or GitHub changes.
"""

from __future__ import annotations

import subprocess
import tempfile
from collections.abc import Callable
from pathlib import Path

from cv import leak
from cv.build import RELEASE, Source, build_public, prepare, public_pdf, readme_name
from cv.config import Config
from cv.schema import SIZES

Ask = Callable[[str], str]


class ReleaseError(Exception):
    """A check failed: nothing was tagged or published."""


def run(args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Every git and gh call goes through here (the tests replace it)."""
    return subprocess.run(args, cwd=cwd, check=check, capture_output=True, text=True)


def readmes(src: Source) -> list[str]:
    return [readme_name(lang, src.config) for lang in src.config.languages]


def public_files(src: Source, out: Path) -> list[Path]:
    """What the release makes public: content/, the READMEs and the PDFs."""
    content = sorted(p for p in (out / "content").rglob("*") if p.is_file())
    return [*content, *(out / name for name in readmes(src)), *pdfs(out)]


def pdfs(out: Path) -> list[Path]:
    return sorted((out / RELEASE).glob("*.pdf"))


def check_git(repo: Path, tag: str) -> None:
    status = run(["git", "status", "--porcelain"], repo).stdout
    if status.strip():
        raise ReleaseError(f"git: the working tree is not clean, commit first:\n{status.rstrip()}")
    found = run(["git", "rev-parse", "--verify", "--quiet", f"refs/tags/{tag}"], repo, check=False)
    if found.returncode == 0:
        raise ReleaseError(f"git: the tag {tag} already exists")


def check_leaks(src: Source, out: Path) -> list[Path]:
    """The public files, after checking that none of them has a private value."""
    files = public_files(src, out)
    if not pdfs(out):
        raise ReleaseError(f"no PDF in {out / RELEASE}")
    identity, terms = src.data.identity, src.data.settings.forbidden_terms
    findings = leak.scan(((str(p), leak.read(p)) for p in files), identity, terms)
    if findings:
        found = "\n  ".join(findings)
        raise ReleaseError(f"leak test: private values found, nothing released\n  {found}")
    return files


def commands(src: Source, tag: str, changed: bool) -> list[list[str]]:
    """Step 4, in order. changed: the build changed committed files (content/, the READMEs)."""
    steps: list[list[str]] = []
    if changed:
        steps += [
            ["git", "add", "--", "content", *readmes(src)],
            ["git", "commit", "-m", f"release: {tag}"],
        ]
    names = sorted(public_pdf(lang, size) for lang in src.config.languages for size in SIZES)
    assets = [str(RELEASE / name) for name in names]
    steps += [
        ["git", "tag", "-a", tag, "-m", tag],
        ["git", "push", "origin", "HEAD", f"refs/tags/{tag}"],
        [
            "gh",
            "release",
            "create",
            tag,
            *assets,
            "--title",
            tag,
            "--generate-notes",
            "--verify-tag",
        ],
    ]
    return steps


def show(args: list[str]) -> str:
    return " ".join(a if a and " " not in a else repr(a) for a in args)


def release(
    data: Path,
    config: Config,
    repo: Path,
    *,
    dry_run: bool,
    ask: Ask | None = None,
    say: Callable[[str], None] = print,
) -> str:
    """The tag released (or that would be). Raises ReleaseError when a check fails."""
    src = prepare(data, config)
    tag = src.version
    prefix = "dry run: " if dry_run else ""
    say(f"{prefix}version {tag}")
    say(f"{prefix}1. git: clean working tree, no tag {tag} yet")
    check_git(repo, tag)
    if dry_run:
        with tempfile.TemporaryDirectory(prefix="cv-release-") as tmp:
            out = Path(tmp)
            say(f"{prefix}2. build from {data} (into {out}, not into {repo})")
            build_public(src, out)
            files = check_leaks(src, out)
            say(f"{prefix}3. leak test: {len(files)} file(s), no finding")
        say(f"{prefix}4. would run, after a yes (the commit only if the build changed content/):")
        for step in commands(src, tag, changed=True):
            say(f"   {show(step)}")
        return tag

    say(f"2. build from {data} into {repo}")
    build_public(src, repo)
    files = check_leaks(src, repo)
    say(f"3. leak test: {len(files)} file(s), no finding")
    changed = bool(run(["git", "status", "--porcelain"], repo).stdout.strip())
    steps = commands(src, tag, changed)
    say("4. about to run:")
    for step in steps:
        say(f"   {show(step)}")
    answer = (ask or input)(f"Release {tag}? [y/N] ")
    if answer.strip().lower() not in {"y", "yes"}:
        raise ReleaseError("not confirmed: nothing tagged or published (the build stays)")
    for step in steps:
        say(f"$ {show(step)}")
        result = run(step, repo)
        if result.stdout.strip():
            say(result.stdout.rstrip())
    say(f"released {tag}")
    return tag
