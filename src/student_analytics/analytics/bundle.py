"""Full AnalyticsReport bundle aggregating all analyzers into one snapshot."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from student_analytics.analytics.absent_impact import analyze_absent_impact
from student_analytics.analytics.attendance_impact import analyze_attendance_brackets
from student_analytics.analytics.crosstab import department_grade_matrix, department_semester_mean_matrix
from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.executive_kpi import compute_executive_kpis
from student_analytics.analytics.grade_summary import grade_counts_by_semester, grade_shares_by_department
from student_analytics.analytics.leaderboards import build_leaderboard_summary
from student_analytics.analytics.recovery import build_recovery_plan
from student_analytics.analytics.risk_scoring import assess_all_students
from student_analytics.analytics.semester import analyze_semesters
from student_analytics.analytics.subjects import analyze_subjects
from student_analytics.config.paths import DatasetPaths
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.io.quarantine_loader import load_quarantine_events
from student_analytics.pipeline.quarantine_summary import summarize_quarantine_events


def build_analytics_bundle(paths: DatasetPaths) -> dict[str, object]:
    """Generate complete JSON-ready analytics snapshot from repository datasets."""
    students = load_student_summaries(paths.cleaned_data_csv)
    marks = load_cleaned_marks(paths.cleaned_data_csv)
    quarantine = load_quarantine_events(paths.quarantined_csv)
    risks = assess_all_students(students)

    return {
        "executive_kpis": compute_executive_kpis(students),
        "departments": [asdict(d) for d in analyze_departments(students)],
        "semesters": [asdict(s) for s in analyze_semesters(students)],
        "subjects_hardest_10": [asdict(s) for s in analyze_subjects(marks)[:10]],
        "subjects_easiest_10": [asdict(s) for s in reversed(analyze_subjects(marks)[-10:])],
        "absent_impact": analyze_absent_impact(marks),
        "attendance_brackets": [asdict(b) for b in analyze_attendance_brackets(students)],
        "department_grade_matrix": department_grade_matrix(students),
        "department_semester_means": department_semester_mean_matrix(students),
        "grade_shares_by_department": grade_shares_by_department(students),
        "grade_counts_by_semester": grade_counts_by_semester(students),
        "leaderboards": build_leaderboard_summary(students),
        "recovery_plan_count": len(build_recovery_plan(students)),
        "quarantine_summary": asdict(summarize_quarantine_events(quarantine)),
        "risk_level_counts": {
            level: sum(1 for r in risks if r.risk_level == level)
            for level in ("CRITICAL", "HIGH", "MODERATE", "LOW")
        },
        "top_risk_students": [asdict(r) for r in risks[:15]],
        "source_cleaned_csv": Path(paths.cleaned_data_csv).name,
    }
