"""Department-level student-grain performance and pass-rate analyzer."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none, median_or_none
from student_analytics.config.catalog import department_label
from student_analytics.core.distribution import grade_distribution
from student_analytics.core.rounding import round_half_up
from student_analytics.models.stats import DepartmentStats
from student_analytics.models.student import StudentSummary


def analyze_departments(students: Iterable[StudentSummary]) -> list[DepartmentStats]:
    """Compute DepartmentStats ordered by department code."""
    grouped: dict[str, list[StudentSummary]] = defaultdict(list)
    for s in students:
        grouped[s.department].append(s)

    results: list[DepartmentStats] = []
    for dept in sorted(grouped):
        items = grouped[dept]
        present = [s for s in items if not s.is_fully_absent and s.overall_percentage is not None]
        passed = [s for s in present if s.student_pass_status == "Pass"]
        failed = [s for s in present if s.student_pass_status == "Fail"]
        scores = [s.overall_percentage for s in present if s.overall_percentage is not None]
        att = [s.attendance_percentage for s in items if s.attendance_percentage is not None]
        results.append(
            DepartmentStats(
                department=dept,
                full_name=department_label(dept),
                student_count=len(items),
                present_count=len(present),
                absent_count=len(items) - len(present),
                pass_count=len(passed),
                fail_count=len(failed),
                pass_rate=round_half_up((len(passed) / len(present)) * 100.0, 2) if present else None,
                mean_percentage=mean_or_none(scores),
                median_percentage=median_or_none(scores),
                mean_attendance=mean_or_none(att),
                low_attendance_count=sum(1 for s in items if s.is_low_attendance),
                top_score=round_half_up(max(scores), 2) if scores else None,
                grade_counts=grade_distribution(s.student_grade for s in items),
            )
        )
    return results
