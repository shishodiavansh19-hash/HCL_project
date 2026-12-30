"""Executive student-grain KPI summary calculator."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.analytics.correlation import linear_regression
from student_analytics.analytics.descriptive import mean_or_none, median_or_none, stdev_or_none
from student_analytics.core.distribution import grade_distribution
from student_analytics.core.rounding import round_half_up
from student_analytics.models.student import StudentSummary


def compute_executive_kpis(students: Iterable[StudentSummary]) -> dict[str, object]:
    """Compute top-level KPIs matching formal definitions in reports/kpi_definitions.md."""
    items = list(students)
    present = [s for s in items if not s.is_fully_absent and s.overall_percentage is not None]
    absent = [s for s in items if s.is_fully_absent]
    passed = [s for s in present if s.student_pass_status == "Pass"]
    failed = [s for s in present if s.student_pass_status == "Fail"]
    scores = [s.overall_percentage for s in present if s.overall_percentage is not None]
    att_vals = [s.attendance_percentage for s in items if s.attendance_percentage is not None]
    paired = [
        (s.attendance_percentage, s.overall_percentage)
        for s in present
        if s.attendance_percentage is not None and s.overall_percentage is not None
    ]
    reg = linear_regression([p[0] for p in paired], [p[1] for p in paired]) if paired else None
    low_att = sum(1 for s in items if s.is_low_attendance)
    invalid_att = sum(1 for s in items if s.attendance_status == "Invalid / Missing")

    return {
        "total_students": len(items),
        "present_students": len(present),
        "absent_students": len(absent),
        "passed_students": len(passed),
        "failed_students": len(failed),
        "pass_rate_pct": round_half_up((len(passed) / len(present)) * 100.0, 2) if present else None,
        "mean_percentage": mean_or_none(scores),
        "median_percentage": median_or_none(scores),
        "stdev_percentage": stdev_or_none(scores),
        "highest_percentage": round_half_up(max(scores), 2) if scores else None,
        "lowest_percentage": round_half_up(min(scores), 2) if scores else None,
        "mean_attendance": mean_or_none(att_vals),
        "low_attendance_count": low_att,
        "invalid_attendance_count": invalid_att,
        "attendance_marks_regression": reg,
        "grade_distribution": grade_distribution(s.student_grade for s in items),
    }
