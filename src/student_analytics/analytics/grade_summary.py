"""Department-normalized grade distribution share table builder."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.core.distribution import grade_distribution, grade_shares
from student_analytics.models.student import StudentSummary


def grade_shares_by_department(students: Iterable[StudentSummary]) -> dict[str, dict[str, float]]:
    """Return grade percentage shares inside each department."""
    grouped: dict[str, list[str]] = defaultdict(list)
    for s in students:
        grouped[s.department].append(s.student_grade)
    return {dept: grade_shares(grades) for dept, grades in sorted(grouped.items())}


def grade_counts_by_semester(students: Iterable[StudentSummary]) -> dict[str, dict[str, int]]:
    """Return grade counts grouped by semester."""
    grouped: dict[int, list[str]] = defaultdict(list)
    for s in students:
        grouped[s.semester].append(s.student_grade)
    return {f"Sem {sem}": grade_distribution(grades) for sem, grades in sorted(grouped.items())}
