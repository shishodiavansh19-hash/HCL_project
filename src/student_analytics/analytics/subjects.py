"""Subject-level difficulty, spread, and failure-rate analyzer."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none, median_or_none, stdev_or_none
from student_analytics.core.rounding import round_half_up
from student_analytics.models.mark import MarkRecord
from student_analytics.models.stats import SubjectStats


def analyze_subjects(marks: Iterable[MarkRecord], pass_threshold: float = 40.0) -> list[SubjectStats]:
    """Compute per-subject statistics sorted by mean marks ascending (hardest first)."""
    grouped: dict[tuple[str, str, int], list[MarkRecord]] = defaultdict(list)
    for rec in marks:
        grouped[(rec.subject, rec.department, rec.semester)].append(rec)

    results: list[SubjectStats] = []
    for (subject, dept, sem), items in grouped.items():
        valid_pcts = [
            r.subject_percentage if r.subject_percentage is not None else r.computed_percentage
            for r in items
            if r.is_valid_numeric
        ]
        nums = [v for v in valid_pcts if v is not None]
        absent_count = sum(1 for r in items if r.is_absent)
        quarantined_count = sum(
            1 for r in items if r.marks_quality_flag not in ("VALID", "ABSENT")
        )
        pass_count = sum(1 for v in nums if v >= pass_threshold)
        fail_count = len(nums) - pass_count
        results.append(
            SubjectStats(
                subject=subject,
                department=dept,
                semester=sem,
                enrolled_count=len(items),
                present_valid_count=len(nums),
                absent_count=absent_count,
                quarantined_count=quarantined_count,
                mean_marks=mean_or_none(nums),
                median_marks=median_or_none(nums),
                min_marks=round_half_up(min(nums), 2) if nums else None,
                max_marks=round_half_up(max(nums), 2) if nums else None,
                std_dev=stdev_or_none(nums),
                pass_count=pass_count,
                fail_count=fail_count,
                pass_rate=round_half_up((pass_count / len(nums)) * 100.0, 2) if nums else None,
            )
        )
    results.sort(key=lambda s: (s.mean_marks is None, s.mean_marks or 0.0, s.subject))
    return results
