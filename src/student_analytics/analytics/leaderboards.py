"""Structured top-N, bottom-N, and per-department topper summaries."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.core.leaderboard import bottom_students, top_students
from student_analytics.core.partition_ranker import department_toppers
from student_analytics.core.toppers import class_toppers, tied_rank_groups
from student_analytics.models.student import StudentSummary


def build_leaderboard_summary(
    students: Iterable[StudentSummary],
    top_n: int = 10,
    bottom_n: int = 10,
) -> dict[str, object]:
    """Assemble executive leaderboards and tie diagnostics."""
    items = list(students)
    return {
        "class_toppers": [
            {"student_id": s.student_id, "name": s.student_name, "department": s.department, "percentage": s.overall_percentage}
            for s in class_toppers(items)
        ],
        "top_students": [
            {"rank": s.student_rank, "dense_rank": s.student_dense_rank, "student_id": s.student_id, "name": s.student_name, "department": s.department, "percentage": s.overall_percentage, "grade": s.student_grade}
            for s in top_students(items, top_n)
        ],
        "bottom_students": [
            {"rank": s.student_rank, "student_id": s.student_id, "name": s.student_name, "department": s.department, "percentage": s.overall_percentage, "grade": s.student_grade, "attendance": s.attendance_percentage}
            for s in bottom_students(items, bottom_n)
        ],
        "department_toppers": {
            dept: [{"student_id": s.student_id, "name": s.student_name, "percentage": s.overall_percentage} for s in toppers]
            for dept, toppers in department_toppers(items).items()
        },
        "tied_ranks": tied_rank_groups(items),
    }
