"""Argparse CLI entrypoint exposing validate, summary, verify, at-risk, student, build, pipeline."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from student_analytics.cli.cmd_at_risk import register_at_risk
from student_analytics.cli.cmd_build import register_build
from student_analytics.cli.cmd_pipeline import register_pipeline
from student_analytics.cli.cmd_student import register_student
from student_analytics.cli.cmd_summary import register_summary
from student_analytics.cli.cmd_validate import register_validate
from student_analytics.cli.cmd_verify import register_verify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="student-analytics",
        description="Student Performance and Attendance Analytics CLI (v2.0.0)",
    )
    parser.add_argument("--root", default=None, help="Repository root path (auto-detected if omitted)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output where supported")
    sub = parser.add_subparsers(dest="command", required=True)
    register_validate(sub)
    register_summary(sub)
    register_verify(sub)
    register_at_risk(sub)
    register_student(sub)
    register_build(sub)
    register_pipeline(sub)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
