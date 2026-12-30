"""Class-wide topper summary preserving ties across equal percentages."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.core.ranking import extract_toppers
from student_analytics.models.student import StudentSummary


def class_toppers(students: Iterable[StudentSummary]) -> list[StudentSummary]:
    """Return all students tied for the highest overall_percentage."""
    return extract_toppers(
        students,
        score_key=lambda s: s.overall_percentage,
        tie_preserving=True,
    )


def tied_rank_groups(students: Iterable[StudentSummary]) -> dict[int, list[str]]:
    """Return mapping of rank -> student_ids for ranks with 2 or more tied students."""
    buckets: dict[int, list[str]] = {}
    for s in students:
        if s.student_rank is not None:
            buckets.setdefault(s.student_rank, []).append(s.student_id)
    return {rank: sorted(ids) for rank, ids in sorted(buckets.items()) if len(ids) > 1}
