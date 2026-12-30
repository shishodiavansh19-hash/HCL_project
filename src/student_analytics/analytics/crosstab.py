"""Department-grade and department-semester cross-tabulation builders."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none
from student_analytics.config.constants import VALID_GRADES
from student_analytics.models.student import StudentSummary


def department_grade_matrix(students: Iterable[StudentSummary]) -> dict[str, dict[str, int]]:
    """Build department -> grade -> student count matrix."""
    grouped: dict[str, dict[str, int]] = defaultdict(lambda: {g: 0 for g in VALID_GRADES})
    for s in students:
        grouped[s.department][s.student_grade] = grouped[s.department].get(s.student_grade, 0) + 1
    return {dept: dict(grouped[dept]) for dept in sorted(grouped)}


def department_semester_mean_matrix(students: Iterable[StudentSummary]) -> dict[str, dict[str, float | None]]:
    """Build department -> semester label -> mean overall percentage matrix."""
    buckets: dict[tuple[str, int], list[float]] = defaultdict(list)
    for s in students:
        if s.overall_percentage is not None:
            buckets[(s.department, s.semester)].append(s.overall_percentage)
    depts = sorted({d for d, _ in buckets})
    sems = sorted({sem for _, sem in buckets})
    return {
        dept: {f"Sem {sem}": mean_or_none(buckets.get((dept, sem), [])) for sem in sems}
        for dept in depts
    }
