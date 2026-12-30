"""Absent-exam impact analyzer quantifying distortion if AB were treated as 0."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.analytics.descriptive import mean_or_none
from student_analytics.core.rounding import round_half_up
from student_analytics.models.mark import MarkRecord


def analyze_absent_impact(marks: Iterable[MarkRecord], pass_threshold: float = 40.0) -> dict[str, object]:
    """Compare accurate metrics (AB excluded) vs naive metrics (AB coerced to 0)."""
    items = list(marks)
    valid_scores = [r.computed_percentage for r in items if r.is_valid_numeric and r.computed_percentage is not None]
    absent_count = sum(1 for r in items if r.is_absent)
    naive_scores = valid_scores + [0.0] * absent_count

    clean_mean = mean_or_none(valid_scores)
    naive_mean = mean_or_none(naive_scores)
    clean_pass = round_half_up(sum(1 for s in valid_scores if s >= pass_threshold) / len(valid_scores) * 100.0, 2) if valid_scores else None
    naive_pass = round_half_up(sum(1 for s in naive_scores if s >= pass_threshold) / len(naive_scores) * 100.0, 2) if naive_scores else None

    return {
        "valid_subject_records": len(valid_scores),
        "absent_subject_records": absent_count,
        "accurate_mean_pct": clean_mean,
        "naive_zero_mean_pct": naive_mean,
        "mean_distortion_pts": round_half_up((clean_mean - naive_mean), 2) if clean_mean is not None and naive_mean is not None else None,
        "accurate_pass_rate_pct": clean_pass,
        "naive_zero_pass_rate_pct": naive_pass,
        "pass_rate_distortion_pts": round_half_up((clean_pass - naive_pass), 2) if clean_pass is not None and naive_pass is not None else None,
    }
