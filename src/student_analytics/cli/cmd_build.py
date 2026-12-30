"""CLI subcommand: build SVG charts, JSON snapshot, HTML dashboard, and reports."""

from __future__ import annotations

import argparse
from pathlib import Path

from student_analytics.analytics.attendance_impact import analyze_attendance_brackets
from student_analytics.analytics.bundle import build_analytics_bundle
from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.risk_scoring import assess_all_students
from student_analytics.analytics.subjects import analyze_subjects
from student_analytics.config.paths import DatasetPaths
from student_analytics.config.schemas import RISK_ASSESSMENT_COLUMNS
from student_analytics.core.distribution import grade_distribution
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.io.csv_writer import write_csv_dicts
from student_analytics.io.json_io import write_json
from student_analytics.reporting.html_dashboard import render_dashboard_html
from student_analytics.reporting.markdown_report import render_audit_markdown
from student_analytics.viz.bracket_chart import render_attendance_brackets_svg
from student_analytics.viz.department_chart import render_department_bar_svg
from student_analytics.viz.grade_chart import render_grade_distribution_svg
from student_analytics.viz.scatter_chart import render_attendance_vs_marks_svg
from student_analytics.viz.subject_chart import render_subject_difficulty_svg


def run_build(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    students = load_student_summaries(paths.cleaned_data_csv)
    marks = load_cleaned_marks(paths.cleaned_data_csv)
    paths.charts_dir.mkdir(parents=True, exist_ok=True)

    (paths.charts_dir / "department_performance.svg").write_text(render_department_bar_svg(analyze_departments(students)), encoding="utf-8")
    (paths.charts_dir / "grade_distribution.svg").write_text(render_grade_distribution_svg(grade_distribution(s.student_grade for s in students)), encoding="utf-8")
    (paths.charts_dir / "attendance_vs_marks.svg").write_text(render_attendance_vs_marks_svg(students), encoding="utf-8")
    (paths.charts_dir / "subject_difficulty.svg").write_text(render_subject_difficulty_svg(analyze_subjects(marks), 10), encoding="utf-8")
    (paths.charts_dir / "attendance_brackets.svg").write_text(render_attendance_brackets_svg(analyze_attendance_brackets(students)), encoding="utf-8")

    write_json(paths.analytics_snapshot_json, build_analytics_bundle(paths))
    Path(paths.dashboard_html).write_text(render_dashboard_html(paths), encoding="utf-8")
    Path(paths.audit_report_md).write_text(render_audit_markdown(paths), encoding="utf-8")
    write_csv_dicts(paths.risk_assessment_csv, [r.to_row() for r in assess_all_students(students)], RISK_ASSESSMENT_COLUMNS)
    print(f"Built 5 SVG charts, dashboard.html, analytics_snapshot.json, automated_audit_report.md, and risk_assessment.csv")
    return 0


def register_build(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("build", help="Generate SVG charts, JSON snapshot, and HTML dashboard")
    p.set_defaults(func=run_build)
