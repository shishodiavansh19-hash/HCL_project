"""Attendance-bracket vs academic marks impact analyzer."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none
from student_analytics.config.constants import ATTENDANCE_BRACKETS
from student_analytics.core.attendance_brackets import assign_attendance_bracket
from student_analytics.core.rounding import round_half_up
from student_analytics.models.department_kpi import AttendanceBracketStats
from student_analytics.models.student import StudentSummary


def analyze_attendance_brackets(students: Iterable[StudentSummary]) -> list[AttendanceBracketStats]:
    """Group students into attendance brackets and compute average marks & pass rate."""
    buckets: dict[str, list[StudentSummary]] = defaultdict(list)
    for s in students:
        label = assign_attendance_bracket(s.attendance_percentage)
        buckets[label].append(s)

    results: list[AttendanceBracketStats] = []
    for label, lo, hi in ATTENDANCE_BRACKETS:
        items = buckets.get(label, [])
        present = [s for s in items if not s.is_fully_absent and s.overall_percentage is not None]
        passed = [s for s in present if s.student_pass_status == "Pass"]
        failed = [s for s in present if s.student_pass_status == "Fail"]
        scores = [s.overall_percentage for s in present if s.overall_percentage is not None]
        results.append(
            AttendanceBracketStats(
                label=label,
                min_pct=lo,
                max_pct=hi,
                student_count=len(items),
                mean_marks=mean_or_none(scores),
                pass_rate=round_half_up((len(passed) / len(present)) * 100.0, 2) if present else None,
                fail_count=len(failed),
            )
        )
    return results
