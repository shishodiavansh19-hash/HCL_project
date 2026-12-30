"""What-if grade simulator estimating impact of marks adjustments."""

from __future__ import annotations

from dataclasses import dataclass

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.grading import calculate_grade
from student_analytics.core.rounding import round_half_up


@dataclass(frozen=True)
class WhatIfResult:
    """Comparison of current vs simulated overall score and grade."""

    current_percentage: float
    simulated_percentage: float
    current_grade: str
    simulated_grade: str
    delta_percentage: float
    grade_changed: bool


def simulate_score_change(
    subject_scores: list[float],
    score_delta: float,
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> WhatIfResult:
    """Apply a uniform delta (clamped to 0..100) across valid subjects."""
    if not subject_scores:
        raise ValueError("subject_scores must be non-empty")
    current_pct = round_half_up(sum(subject_scores) / len(subject_scores), 2)
    adjusted = [max(0.0, min(100.0, s + score_delta)) for s in subject_scores]
    simulated_pct = round_half_up(sum(adjusted) / len(adjusted), 2)
    curr_grade = calculate_grade(current_pct, "Present", policy).grade
    sim_grade = calculate_grade(simulated_pct, "Present", policy).grade
    return WhatIfResult(
        current_percentage=current_pct,
        simulated_percentage=simulated_pct,
        current_grade=curr_grade,
        simulated_grade=sim_grade,
        delta_percentage=round_half_up(simulated_pct - current_pct, 2),
        grade_changed=curr_grade != sim_grade,
    )


def marks_needed_for_grade(
    current_scores: list[float],
    remaining_subjects: int,
    target_grade: str,
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> float | None:
    """Compute required average score in remaining subjects to reach target_grade."""
    if remaining_subjects <= 0:
        return None
    target_band = next((b for b in policy.bands if b.grade_code == target_grade), None)
    if target_band is None:
        raise ValueError(f"Unknown target grade: {target_grade!r}")
    total_subjects = len(current_scores) + remaining_subjects
    required_total = target_band.min_percentage * total_subjects
    needed_each = (required_total - sum(current_scores)) / remaining_subjects
    return round_half_up(needed_each, 2)
