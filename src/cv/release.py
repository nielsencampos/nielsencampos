"""cv release: publish, as a GitHub release, the version that the main branch already has.

main is protected: content/ and the READMEs reach it through a pull request, like any other
change. A release only tags what main has and attaches the PDFs of that very version:

1. git: on the default branch, with a clean working tree, up to date with origin.
2. The version: the one written in the committed content/ (content/<main language>/short.json),
   and no tag of it yet, here or on origin.
3. The same build again, at that version's moment, into a temporary folder. It must give the
   committed content/ and READMEs byte for byte: if not, data.yml changed after that build, so
   build, open a pull request, merge, then release. Its PDFs are the assets.
   A certification whose valid_through ended between that build and today is still "valid
   through" in it: a warning says to build again first.
4. The leak test over all of it (cv leak's rules: identity, forbidden terms, the generic e-mail,
   phone and postal code shapes, image metadata): any finding stops the release.
5. After a yes: tag, push the tag, create the release with the PDFs as the latest, then delete
   every older release with its tag. One release is kept: the site and the README link
   releases/latest, and an old PDF is only an outdated resume.

--dry-run runs steps 1 to 4 and prints the commands of step 5 without running any.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from collections.abc import Callable
from datetime import date
from pathlib import Path

from cv import leak, version
from cv.build import RELEASE, Source, build_public, prepare, readme_name, today
from cv.config import Config
from cv.load import load_data

Ask = Callable[[str], str]


class ReleaseError(Exception):
    """A check failed: nothing was tagged or published."""


def run(args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Every git and gh call goes through here (the tests replace it)."""
    return subprocess.run(args, cwd=cwd, check=check, capture_output=True, text=True)


def readmes(src: Source) -> list[str]:
    return [readme_name(lang, src.config) for lang in src.config.languages]


def committed_files(src: Source, root: Path) -> dict[str, bytes]:
    """content/ and the READMEs under root, by path relative to it."""
    files = sorted(p for p in (root / "content").rglob("*") if p.is_file())
    files += [root / name for name in readmes(src) if (root / name).is_file()]
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in files}


def pdfs(out: Path) -> list[Path]:
    return sorted((out / RELEASE).glob("*.pdf"))


def default_branch(repo: Path) -> str:
    """main, or whatever origin's HEAD points to."""
    found = run(
        ["git", "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD"], repo, check=False
    )
    return found.stdout.strip().removeprefix("origin/") if found.returncode == 0 else "main"


def check_git(repo: Path) -> str:
    """The default branch, after checking that HEAD is it, clean and the same as origin's."""
    status = run(["git", "status", "--porcelain"], repo).stdout
    if status.strip():
        raise ReleaseError(f"git: the working tree is not clean, commit first:\n{status.rstrip()}")
    branch = default_branch(repo)
    here = run(
        ["git", "symbolic-ref", "--quiet", "--short", "HEAD"], repo, check=False
    ).stdout.strip()
    if here != branch:
        raise ReleaseError(
            f"git: on {here or 'a detached HEAD'}, not {branch}: a release publishes what {branch} "
            "has (merge the pull request, then release from it)"
        )
    run(["git", "fetch", "--quiet", "origin", branch], repo)
    local = run(["git", "rev-parse", "HEAD"], repo).stdout.strip()
    remote = run(["git", "rev-parse", f"origin/{branch}"], repo).stdout.strip()
    if local != remote:
        raise ReleaseError(f"git: {branch} is not the same as origin/{branch}: pull or push first")
    return branch


def check_tag(repo: Path, tag: str) -> None:
    found = run(["git", "rev-parse", "--verify", "--quiet", f"refs/tags/{tag}"], repo, check=False)
    remote = run(["git", "ls-remote", "--tags", "origin", f"refs/tags/{tag}"], repo).stdout
    if found.returncode == 0 or remote.strip():
        raise ReleaseError(f"git: the tag {tag} already exists")


def committed_version(repo: Path, config: Config) -> str:
    path = repo / "content" / config.main_language / "short.json"
    if not path.is_file():
        raise ReleaseError(
            f"no {path.relative_to(repo)}: build, commit content/ and merge it first"
        )
    return str(json.loads(path.read_text(encoding="utf-8"))["version"])


def check_same(src: Source, out: Path, repo: Path) -> None:
    """The fresh build gives what main has, byte for byte."""
    built, committed = committed_files(src, out), committed_files(src, repo)
    differ = sorted(k for k in built.keys() | committed.keys() if built.get(k) != committed.get(k))
    if differ:
        shown = "\n  ".join(differ[:10]) + ("\n  ..." if len(differ) > 10 else "")
        raise ReleaseError(
            "data.yml changed after the committed build: these files differ. Run cv build, open a "
            f"pull request with them, merge it, then release.\n  {shown}"
        )


def expired_since(src: Source, on: date) -> list[str]:
    """A warning for each certification valid at the build of the version and expired on `on`:
    the release would publish it as still valid."""
    return [
        f"warning: the certification {cert.name!r} (valid through {cert.valid_through}) expired "
        f"after the build of {src.version}: the release would still say it is valid. Run cv "
        "build again, open a pull request, merge it, then release."
        for cert in src.data.certifications
        if not cert.expired(src.build_date) and cert.expired(on)
    ]


def check_leaks(data: Path, out: Path) -> int:
    """The number of public files, after the whole leak test (data.yml's values and forbidden
    terms, the generic e-mail, phone and postal code rules, image metadata) found nothing."""
    if not pdfs(out):
        raise ReleaseError(f"no PDF in {out / RELEASE}")
    paths = leak.tree(out)
    if findings := leak.check(out, paths, data):
        found = "\n  ".join(map(str, findings))
        raise ReleaseError(f"leak test: private values found, nothing released\n  {found}")
    return len(paths)


def older_releases(repo: Path, tag: str) -> list[str]:
    listed = run(["gh", "release", "list", "--json", "tagName", "--jq", ".[].tagName"], repo).stdout
    return [t for t in listed.split() if t != tag]


def commands(tag: str, assets: list[Path], older: list[str]) -> list[list[str]]:
    """Step 5, in order."""
    return [
        ["git", "tag", "-a", tag, "-m", tag],
        ["git", "push", "--atomic", "origin", f"refs/tags/{tag}"],
        ["gh", "release", "create", tag, *map(str, assets), "--title", tag,
         "--generate-notes", "--verify-tag", "--latest"],
        *(["gh", "release", "delete", old, "--cleanup-tag", "--yes"] for old in older),
    ]  # fmt: skip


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
    on: date | None = None,
) -> str:
    """The tag released (or that would be). Raises ReleaseError when a check fails. on: today,
    in the timezone of the data (None: the clock), for the certifications that expired since."""
    prefix = "dry run: " if dry_run else ""
    branch = check_git(repo)
    say(f"{prefix}1. git: on {branch}, clean, the same as origin/{branch}")
    tag = committed_version(repo, config)
    check_tag(repo, tag)
    say(f"{prefix}2. version {tag}, from content/, not tagged yet")
    timezone = load_data(data).settings.timezone
    src = prepare(data, config, version.moment(tag, timezone))
    with tempfile.TemporaryDirectory(prefix="cv-release-") as tmp:
        out = Path(tmp)
        build_public(src, out)
        check_same(src, out, repo)
        say(f"{prefix}3. the build of {tag} gives the committed content/ and READMEs")
        for warning in expired_since(src, today(src.data) if on is None else on):
            say(f"{prefix}{warning}")
        count = check_leaks(data, out)
        say(f"{prefix}4. leak test: {count} file(s), no finding")
        older = older_releases(repo, tag)
        steps = commands(tag, pdfs(out), older)
        say(f"{prefix}5. {'would run' if dry_run else 'about to run'}:")
        for step in steps:
            say(f"   {show(step)}")
        if dry_run:
            return tag
        gone = f", and delete {', '.join(older)}" if older else ""
        answer = (ask or input)(f"Release {tag}{gone}? [y/N] ")
        if answer.strip().lower() not in {"y", "yes"}:
            raise ReleaseError("not confirmed: nothing tagged or published")
        for step in steps:
            say(f"$ {show(step)}")
            result = run(step, repo)
            if result.stdout.strip():
                say(result.stdout.rstrip())
    say(f"released {tag}")
    return tag
