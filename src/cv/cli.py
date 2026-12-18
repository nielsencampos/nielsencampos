"""The cv command."""

from __future__ import annotations

import argparse
import subprocess
import sys
from collections.abc import Callable, Sequence
from datetime import date
from pathlib import Path
from typing import cast, get_args

from pydantic import ValidationError

from cv import leak
from cv.build import build_public, prepare, render_private, write_private
from cv.config import Config, load_config
from cv.errors import BuildError
from cv.load import DataError, validate
from cv.private import SHOW_OPTIONS, Show
from cv.release import ReleaseError, release
from cv.schema import SIZES, Size, Tag


def _validate(args: argparse.Namespace) -> int:
    try:
        config = load_config(args.config)
        report = validate(args.data, config, strict=args.strict)
    except (DataError, ValidationError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    for problem in report.problems:
        print(problem, file=sys.stderr)
    if report.errors:
        print(
            f"{args.data}: {len(report.errors)} error(s), {len(report.warnings)} warning(s)",
            file=sys.stderr,
        )
        return 1
    print(f"{args.data}: valid ({len(report.warnings)} warning(s))")
    return 0


def _tags(value: str) -> list[Tag]:
    tags = [t.strip() for t in value.split(",") if t.strip()]
    unknown = [t for t in tags if t not in get_args(Tag)]
    if unknown:
        raise argparse.ArgumentTypeError(
            f"unknown tag(s) {', '.join(unknown)}; choose from {', '.join(get_args(Tag))}"
        )
    return cast(list[Tag], tags)


def _show(value: str) -> list[Show]:
    options = [o.strip() for o in value.split(",") if o.strip()]
    unknown = [o for o in options if o not in SHOW_OPTIONS]
    if unknown:
        raise argparse.ArgumentTypeError(
            f"unknown --show option(s) {', '.join(unknown)}; choose from {', '.join(SHOW_OPTIONS)}"
        )
    return cast(list[Show], options)


def _ask[T](question: str, parse: Callable[[str], T], default: str) -> T:
    """Ask until the answer parses. An empty answer takes the default."""
    while True:
        answer = input(f"{question} [{default}]: ").strip() or default
        try:
            return parse(answer)
        except (argparse.ArgumentTypeError, ValueError) as error:
            print(error, file=sys.stderr)


def _choice(options: Sequence[str]) -> Callable[[str], str]:
    def parse(answer: str) -> str:
        if answer not in options:
            raise ValueError(f"choose one of {', '.join(options)}")
        return answer

    return parse


def _none[T](parse: Callable[[str], list[T]]) -> Callable[[str], list[T]]:
    """In the questions, "none" is the empty list."""
    return lambda value: [] if value.strip().lower() == "none" else parse(value)


def _interactive(args: argparse.Namespace, config: Config) -> None:
    """cv build with no --size: ask for size, language, tags and what to show."""
    args.size = cast(Size, _ask(f"Size ({', '.join(SIZES)})", _choice(SIZES), "short"))
    if args.lang is None:
        lang = _ask(
            f"Language ({', '.join(config.languages)}, or all)",
            _choice([*config.languages, "all"]),
            "all",
        )
        args.lang = None if lang == "all" else lang
    if args.tags is None:
        tags = ", ".join(get_args(Tag))
        args.tags = _ask(f"Tags ({tags}, comma separated)", _none(_tags), "none")
    if args.show is None:
        options = ", ".join(SHOW_OPTIONS)
        args.show = _ask(f"Show ({options}, comma separated)", _none(_show), "none")


def _build(args: argparse.Namespace) -> int:
    out: Path | None = args.out
    if out is None:
        if args.data.name.startswith("example"):
            print(
                "cv build: the example data needs --out, so it never replaces your README.md",
                file=sys.stderr,
            )
            return 2
        out = Path()
    try:
        config = load_config(args.config)
        if args.size is None:
            if not sys.stdin.isatty():
                print("cv build: pass --size, or run it in a terminal to be asked", file=sys.stderr)
                return 2
            _interactive(args, config)
        if args.lang is not None and args.lang not in config.languages:
            raise BuildError(f"--lang {args.lang}: not in cv.toml ({', '.join(config.languages)})")
        src = prepare(args.data, config, args.date)
        # The resume asked for: JSON and PDF, with the --show fields, in build/ (not committed).
        # Rendered and checked first, so a failure leaves both outputs as they were.
        private = render_private(
            src,
            out,
            size=cast(Size, args.size),
            langs=[args.lang] if args.lang else config.languages,
            tags=args.tags or None,
            show=frozenset(args.show or []),
        )
        written = build_public(src, out)
        written += write_private(src, private)
    except (DataError, BuildError, ValidationError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"built {len(written)} file(s) in {out} (build date {src.build_date})")
    return 0


def _release(args: argparse.Namespace) -> int:
    repo: Path | None = args.out
    if repo is None:
        if args.data.name.startswith("example"):
            print(
                "cv release: the example data needs --out, so it never replaces your README.md",
                file=sys.stderr,
            )
            return 2
        repo = Path()
    try:
        release(args.data, load_config(args.config), repo, dry_run=args.dry_run)
    except EOFError:
        print("\ncv release: no answer, nothing tagged or published", file=sys.stderr)
        return 1
    except (DataError, BuildError, ReleaseError, ValidationError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as error:
        print(f"cv release: {' '.join(error.cmd)} failed\n{error.stderr or ''}", file=sys.stderr)
        return 1
    return 0


def _leak(args: argparse.Namespace) -> int:
    root: Path = args.root
    data: Path | None = args.data if args.data.is_file() else None
    try:
        paths = [p.resolve().relative_to(root.resolve()) for p in args.paths] or (
            leak.tree(root) if args.tree else leak.files(root)
        )
        found = leak.check(root, paths, data)
    except (leak.LeakError, DataError, OSError, ValueError) as error:
        print(f"cv leak: {error}", file=sys.stderr)
        return 2
    rules = (
        f"the values of {args.data} and generic shapes"
        if data
        else f"generic shapes, no {args.data}"
    )
    for finding in found:
        print(finding, file=sys.stderr)
    if found:
        print(
            f"cv leak: {len(found)} finding(s) in {len(paths)} file(s) ({rules})",
            file=sys.stderr,
        )
        return 1
    print(f"cv leak: {len(paths)} file(s), no finding ({rules})")
    return 0


def parser() -> argparse.ArgumentParser:
    """Every command and option (also read by tests/test_skills.py)."""
    parser = argparse.ArgumentParser(prog="cv", description="Resume as code.")
    commands = parser.add_subparsers(dest="command", required=True)

    check = commands.add_parser("validate", help="check data.yml and its translations")
    check.add_argument("--data", type=Path, default=Path("data.yml"), help="default: data.yml")
    check.add_argument("--config", type=Path, default=Path("cv.toml"), help="default: cv.toml")
    check.add_argument(
        "--strict", action="store_true", help="a missing translation is an error, not a warning"
    )
    check.set_defaults(run=_validate)

    build = commands.add_parser(
        "build",
        help="build content/, the profile READMEs, the LinkedIn texts and the PDFs "
        "(with no --size, asks)",
    )
    build.add_argument("--size", choices=SIZES, help="short, medium or extended")
    build.add_argument("--tags", type=_tags, help="job types, comma separated: fde,backend")
    build.add_argument("--lang", help="one language of cv.toml (default: all)")
    build.add_argument(
        "--show",
        type=_show,
        help=f"private fields for the local PDF, comma separated: {','.join(SHOW_OPTIONS)}",
    )
    build.add_argument("--data", type=Path, default=Path("data.yml"), help="default: data.yml")
    build.add_argument("--config", type=Path, default=Path("cv.toml"), help="default: cv.toml")
    build.add_argument(
        "--out", type=Path, help="where to write (default: here; required with example data)"
    )
    build.add_argument(
        "--date", type=date.fromisoformat, help="build as of YYYY-MM-DD (default: today)"
    )
    build.set_defaults(run=_build)

    publish = commands.add_parser(
        "release",
        help="tag the version main has, attach its PDFs to a GitHub release, delete the older ones",
    )
    publish.add_argument(
        "--dry-run",
        action="store_true",
        help="every check, then print the git and gh commands only",
    )
    publish.add_argument("--data", type=Path, default=Path("data.yml"), help="default: data.yml")
    publish.add_argument("--config", type=Path, default=Path("cv.toml"), help="default: cv.toml")
    publish.add_argument(
        "--out", type=Path, help="the repository (default: here; required with example data)"
    )
    publish.set_defaults(run=_release)

    scan = commands.add_parser(
        "leak",
        help="scan every committed file and the public PDFs for private values "
        "(those of data.yml when it exists, and generic e-mail, phone and postal code shapes)",
    )
    scan.add_argument(
        "paths", nargs="*", type=Path, help="only these files (default: git ls-files + PDFs)"
    )
    scan.add_argument(
        "--data", type=Path, default=Path("data.yml"), help="default: data.yml, when it exists"
    )
    scan.add_argument("--root", type=Path, default=Path(), help="the repository (default: here)")
    scan.add_argument(
        "--tree",
        action="store_true",
        help="every file under --root, not the committed ones (a build folder, such as --out's)",
    )
    scan.set_defaults(run=_leak)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    return args.run(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
