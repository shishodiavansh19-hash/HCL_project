"""10-point CBCS GPA calculation from subject marks and GradePolicy."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.grading import calculate_grade
from student_analytics.core.rounding import round_half_up


def grade_to_points(grade_code: str, policy: GradePolicy = DEFAULT_GRADE_POLICY) -> float | None:
    """Map letter grade to 10-point CBCS grade points; AB returns None."""
    if grade_code == policy.absent_grade:
        return None
    for band in policy.bands:
        if band.grade_code == grade_code:
            return band.grade_points
    return None


def compute_student_gpa(
    subject_percentages: Iterable[float | None],
    credits: Iterable[float] | None = None,
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> float | None:
    """Compute weighted (or equal-credit) GPA on a 10-point scale, ignoring None."""
    pcts = list(subject_percentages)
    if credits is None:
        cred_list = [1.0] * len(pcts)
    else:
        cred_list = list(credits)
        if len(cred_list) != len(pcts):
            raise ValueError("credits length must match subject_percentages length")
    total_points = 0.0
    total_credits = 0.0
    for pct, cred in zip(pcts, cred_list):
        if pct is None or cred <= 0:
            continue
        res = calculate_grade(pct, "Present", policy=policy)
        if res.grade_points is not None:
            total_points += res.grade_points * cred
            total_credits += cred
    if total_credits == 0:
        return None
    return round_half_up(total_points / total_credits, 2)
