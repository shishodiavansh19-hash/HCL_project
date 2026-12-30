"""CLI subcommand: summary printing executive KPIs and department breakdown."""

from __future__ import annotations

import argparse
import json

from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.executive_kpi import compute_executive_kpis
from student_analytics.config.paths import DatasetPaths
from student_analytics.io.cleaned_loader import load_student_summaries


def run_summary(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    students = load_student_summaries(paths.cleaned_data_csv)
    kpis = compute_executive_kpis(students)
    depts = analyze_departments(students)
    if args.json:
        print(json.dumps({"kpis": kpis, "departments": [d.__dict__ for d in depts]}, indent=2))
        return 0
    print(f"Students: {kpis['total_students']} | Present: {kpis['present_students']} | Absent (AB): {kpis['absent_students']}")
    print(f"Pass Rate: {kpis['pass_rate_pct']}% | Mean Marks: {kpis['mean_percentage']}% | Mean Att: {kpis['mean_attendance']}%")
    print(f"Low Attendance (<75%): {kpis['low_attendance_count']}")
    print("\nDepartment Summary:")
    for d in depts:
        print(f"  {d.department:<5} n={d.student_count:>2}  mean={d.mean_percentage:>5}%  pass={d.pass_rate:>5}%  att={d.mean_attendance:>5}%")
    return 0


def register_summary(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("summary", help="Print executive KPIs and department summary")
    p.set_defaults(func=run_summary)
