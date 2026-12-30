"""CLI subcommand: student transcript lookup."""

from __future__ import annotations

import argparse
import json

from student_analytics.analytics.transcript import build_student_transcript
from student_analytics.config.paths import DatasetPaths
from student_analytics.errors import StudentNotFoundError
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries


def run_student(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    students = load_student_summaries(paths.cleaned_data_csv)
    marks = load_cleaned_marks(paths.cleaned_data_csv)
    try:
        tx = build_student_transcript(args.student_id, students, marks)
    except StudentNotFoundError as exc:
        print(f"Error: {exc}")
        return 1
    if args.json:
        print(json.dumps(tx, indent=2))
        return 0
    print(f"{tx['student_id']} - {tx['student_name']} ({tx['department']}, Sem {tx['semester']})")
    print(f"Grade: {tx['student_grade']} ({tx['student_pass_status']}) | Overall: {tx['overall_percentage']} | GPA: {tx['gpa_10_point']} | Rank: {tx['student_rank']}")
    print(f"Attendance: {tx['attendance_percentage']}% ({tx['attendance_status']}) | Risk: {tx['risk_level']} ({tx['risk_score']})")
    for s in tx["subjects"]:
        score = "AB" if s["exam_status"] == "Absent" else s["marks_obtained"]
        print(f"  - {s['subject']}: {score}/{s['maximum_marks']} [{s['quality_flag']}]")
    return 0


def register_student(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("student", help="Display transcript for a single student ID")
    p.add_argument("student_id", help="Student ID, e.g. STU1001")
    p.set_defaults(func=run_student)
