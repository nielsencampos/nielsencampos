"""The cv command."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path
from typing import cast, get_args

from pydantic import ValidationError

from cv.build import build_public, prepare, resume, write_json
from cv.config import load_config
from cv.errors import BuildError
from cv.load import DataError, validate
from cv.schema import SIZES, Tag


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


def _build(args: argparse.Namespace) -> int:
    if args.size is None:
        print("cv build: pass --size (the interactive mode comes later)", file=sys.stderr)
        return 2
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
        if args.lang is not None and args.lang not in config.languages:
            raise BuildError(f"--lang {args.lang}: not in cv.toml ({', '.join(config.languages)})")
        src = prepare(args.data, config, args.date)
        written = build_public(src, out)
        # The selection asked for: what the PDF of Phase 3 renders. build/ is not committed.
        suffix = "-" + "-".join(sorted(args.tags)) if args.tags else ""
        for lang in [args.lang] if args.lang else config.languages:
            path = out / "build" / f"cv-{args.size}{suffix}.{lang}.json"
            write_json(path, resume(src, size=args.size, lang=lang, tags=args.tags))
            written.append(path)
    except (DataError, BuildError, ValidationError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"built {len(written)} file(s) in {out} (build date {src.build_date})")
    return 0


def main(argv: list[str] | None = None) -> int:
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
        "build", help="build content/, the profile READMEs and the LinkedIn texts"
    )
    build.add_argument("--size", choices=SIZES, help="short, medium or extended")
    build.add_argument("--tags", type=_tags, help="job types, comma separated: fde,backend")
    build.add_argument("--lang", help="one language of cv.toml (default: all)")
    build.add_argument("--data", type=Path, default=Path("data.yml"), help="default: data.yml")
    build.add_argument("--config", type=Path, default=Path("cv.toml"), help="default: cv.toml")
    build.add_argument(
        "--out", type=Path, help="where to write (default: here; required with example data)"
    )
    build.add_argument(
        "--date", type=date.fromisoformat, help="build as of YYYY-MM-DD (default: today)"
    )
    build.set_defaults(run=_build)

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
