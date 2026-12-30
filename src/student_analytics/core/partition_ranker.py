"""Convenience helpers for department-level and semester-level ranking."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.core.ranking import compute_partition_ranks, extract_toppers
from student_analytics.models.student import StudentSummary


def rank_within_department(students: Iterable[StudentSummary]) -> dict[str, tuple[int | None, int | None]]:
    """Compute (RANK, DENSE_RANK) within each department."""
    return compute_partition_ranks(
        students,
        partition_key=lambda s: s.department,
        item_key=lambda s: s.student_id,
        score_key=lambda s: s.overall_percentage,
    )


def rank_within_semester(students: Iterable[StudentSummary]) -> dict[str, tuple[int | None, int | None]]:
    """Compute (RANK, DENSE_RANK) within each semester."""
    return compute_partition_ranks(
        students,
        partition_key=lambda s: s.semester,
        item_key=lambda s: s.student_id,
        score_key=lambda s: s.overall_percentage,
    )


def department_toppers(students: Iterable[StudentSummary]) -> dict[str, list[StudentSummary]]:
    """Return tie-preserving topper(s) for each department."""
    items = list(students)
    depts = sorted({s.department for s in items})
    return {
        dept: extract_toppers(
            [s for s in items if s.department == dept],
            score_key=lambda s: s.overall_percentage,
            tie_preserving=True,
        )
        for dept in depts
    }
