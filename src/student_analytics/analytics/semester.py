"""Semester-level progression and performance comparison analyzer."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none, median_or_none
from student_analytics.core.rounding import round_half_up
from student_analytics.models.department_kpi import SemesterStats
from student_analytics.models.student import StudentSummary


def analyze_semesters(students: Iterable[StudentSummary]) -> list[SemesterStats]:
    """Compute SemesterStats ordered ascending by semester."""
    grouped: dict[int, list[StudentSummary]] = defaultdict(list)
    for s in students:
        grouped[s.semester].append(s)

    results: list[SemesterStats] = []
    for sem in sorted(grouped):
        items = grouped[sem]
        present = [s for s in items if not s.is_fully_absent and s.overall_percentage is not None]
        passed = [s for s in present if s.student_pass_status == "Pass"]
        scores = [s.overall_percentage for s in present if s.overall_percentage is not None]
        att = [s.attendance_percentage for s in items if s.attendance_percentage is not None]
        results.append(
            SemesterStats(
                semester=sem,
                student_count=len(items),
                present_count=len(present),
                absent_count=len(items) - len(present),
                mean_percentage=mean_or_none(scores),
                median_percentage=median_or_none(scores),
                pass_rate=round_half_up((len(passed) / len(present)) * 100.0, 2) if present else None,
                mean_attendance=mean_or_none(att),
                low_attendance_count=sum(1 for s in items if s.is_low_attendance),
            )
        )
    return results
