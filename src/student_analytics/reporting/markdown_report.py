"""Markdown executive audit report generator from live analytics bundle."""

from __future__ import annotations

from student_analytics.analytics.bundle import build_analytics_bundle
from student_analytics.config.paths import DatasetPaths
from student_analytics.quality.validator import DatasetValidator
from student_analytics.sql.audit import audit_oracle_sql
from student_analytics.sql.parity import check_sqlite_csv_parity


def render_audit_markdown(paths: DatasetPaths) -> str:
    """Render comprehensive Markdown audit report with live metrics and tables."""
    bundle = build_analytics_bundle(paths)
    kpis = bundle["executive_kpis"]
    data_report = DatasetValidator(paths).validate_all()
    sql_report = audit_oracle_sql(paths)
    parity = check_sqlite_csv_parity(paths.cleaned_data_csv)
    reg = kpis["attendance_marks_regression"] or {}

    lines = [
        "# Automated Analytics & Integrity Audit Report",
        "",
        "Generated automatically by `student-analytics build` from live repository datasets.",
        "",
        "## Validation Summary",
        "",
        "| Layer | Status | Details |",
        "|---|---|---|",
        f"| CSV Schema & Quality | {'PASS' if data_report.is_valid else 'FAIL'} | {data_report.checks_run} checks, {len(data_report.errors)} errors, {len(data_report.warnings)} warnings |",
        f"| Oracle SQL Static Audit | {'PASS' if sql_report.is_valid else 'FAIL'} | {sql_report.checks_run} checks, {len(sql_report.errors)} errors, {len(sql_report.warnings)} warnings |",
        f"| SQLite vs Python Parity | {'PASS' if parity.ok else 'FAIL'} | {parity.checks_passed} passed, {parity.checks_failed} failed |",
        "",
        "## Executive KPIs",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total Students | {kpis['total_students']} |",
        f"| Appeared (Non-Absent) | {kpis['present_students']} |",
        f"| Fully Absent (`AB`) | {kpis['absent_students']} |",
        f"| Pass Rate (Excluding AB) | {kpis['pass_rate_pct']}% |",
        f"| Mean Overall Percentage | {kpis['mean_percentage']}% |",
        f"| Median Overall Percentage | {kpis['median_percentage']}% |",
        f"| Mean Attendance | {kpis['mean_attendance']}% |",
        f"| Low Attendance (`<75%`) Students | {kpis['low_attendance_count']} |",
        f"| Attendance vs Marks Correlation (`r`) | {reg.get('r', 'N/A')} |",
        "",
        "## Department Breakdown",
        "",
        "| Department | Students | Present | Absent | Pass Rate | Mean Marks | Mean Att. | Low Att. |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for d in bundle["departments"]:
        lines.append(
            f"| {d['department']} | {d['student_count']} | {d['present_count']} | {d['absent_count']} "
            f"| {d['pass_rate']}% | {d['mean_percentage']}% | {d['mean_attendance']}% | {d['low_attendance_count']} |"
        )
    lines.extend([
        "",
        "## Early-Warning Risk Levels",
        "",
        "| Risk Level | Students |",
        "|---|---|",
    ])
    for lvl, cnt in bundle["risk_level_counts"].items():
        lines.append(f"| {lvl} | {cnt} |")
    lines.extend([
        "",
        "## Absent-Student Impact Analysis",
        "",
        f"- Accurate Mean (AB excluded): **{bundle['absent_impact']['accurate_mean_pct']}%**",
        f"- Naive Mean (AB forced to 0): **{bundle['absent_impact']['naive_zero_mean_pct']}%**",
        f"- Distortion Avoided: **+{bundle['absent_impact']['mean_distortion_pts']} percentage points**",
        "",
    ])
    return "\n".join(lines)
