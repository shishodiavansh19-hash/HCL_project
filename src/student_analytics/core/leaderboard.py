"""Leaderboard slicing utilities for top-N and bottom-N views."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.models.student import StudentSummary


def top_students(students: Iterable[StudentSummary], limit: int = 10) -> list[StudentSummary]:
    """Return top-N scored students ordered by percentage descending, then student_id."""
    scored = [s for s in students if s.overall_percentage is not None]
    scored.sort(key=lambda s: (-s.overall_percentage, s.student_id))
    return scored[:limit]


def bottom_students(students: Iterable[StudentSummary], limit: int = 10) -> list[StudentSummary]:
    """Return bottom-N scored students ordered by percentage ascending, then student_id."""
    scored = [s for s in students if s.overall_percentage is not None]
    scored.sort(key=lambda s: (s.overall_percentage, s.student_id))
    return scored[:limit]
