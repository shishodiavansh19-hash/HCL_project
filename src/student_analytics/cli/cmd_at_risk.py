"""CLI subcommand: at-risk student list with recovery classes needed."""

from __future__ import annotations

import argparse
import json

from student_analytics.analytics.risk_scoring import assess_all_students
from student_analytics.config.paths import DatasetPaths
from student_analytics.io.cleaned_loader import load_student_summaries


def run_at_risk(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    students = load_student_summaries(paths.cleaned_data_csv)
    risks = assess_all_students(students)
    if args.level:
        risks = [r for r in risks if r.risk_level == args.level.upper()]
    risks = risks[: args.limit]
    if args.json:
        print(json.dumps([r.to_row() for r in risks], indent=2))
        return 0
    for r in risks:
        pct = f"{r.overall_percentage:.1f}%" if r.overall_percentage is not None else "AB"
        att = f"{r.attendance_percentage:.1f}%" if r.attendance_percentage is not None else "N/A"
        print(f"{r.student_id} [{r.risk_level:<8}] score={r.risk_score:>5.1f}  marks={pct:<6} att={att:<6} need={r.classes_needed_for_75:>2}  {r.student_name} ({r.department})")
    return 0


def register_at_risk(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("at-risk", help="List students flagged by early-warning risk engine")
    p.add_argument("--level", choices=["CRITICAL", "HIGH", "MODERATE", "LOW"], default=None)
    p.add_argument("--limit", type=int, default=15)
    p.set_defaults(func=run_at_risk)
