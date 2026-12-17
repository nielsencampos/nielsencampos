"""The cv command."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pydantic import ValidationError

from cv.config import load_config
from cv.load import DataError, validate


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

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
