"""Attendance recovery planner showing consecutive classes needed for 75%."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.core.attendance import classes_needed_for_threshold
from student_analytics.core.attendance_brackets import attendance_shortfall
from student_analytics.models.student import StudentSummary


def build_recovery_plan(students: Iterable[StudentSummary], threshold: float = 75.0) -> list[dict[str, object]]:
    """Build actionable attendance recovery list sorted by shortfall descending."""
    plan: list[dict[str, object]] = []
    for s in students:
        if s.attendance_percentage is None or s.attendance_percentage >= threshold:
            continue
        needed = classes_needed_for_threshold(s.attended_classes, s.total_classes, threshold)
        plan.append(
            {
                "student_id": s.student_id,
                "student_name": s.student_name,
                "department": s.department,
                "semester": s.semester,
                "attended": int(s.attended_classes) if s.attended_classes is not None else None,
                "total": s.total_classes,
                "attendance_percentage": s.attendance_percentage,
                "shortfall_pts": attendance_shortfall(s.attendance_percentage, threshold),
                "classes_needed": needed,
            }
        )
    plan.sort(key=lambda item: (-float(item["shortfall_pts"]), str(item["student_id"])))
    return plan
