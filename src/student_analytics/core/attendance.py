"""Attendance percentage calculation, classification, and recovery deficit."""

from __future__ import annotations

import math

from student_analytics.config.policies import DEFAULT_ATTENDANCE_POLICY, AttendancePolicy
from student_analytics.core.rounding import round_half_up


def calculate_attendance_percentage(
    attended_classes: float | None,
    total_classes: int | None,
) -> float | None:
    """Compute attendance percentage when attended/total bounds are valid."""
    if attended_classes is None or total_classes is None or total_classes <= 0:
        return None
    if attended_classes < 0 or attended_classes > total_classes:
        return None
    return round_half_up((attended_classes / total_classes) * 100.0, 2)


def classify_attendance_status(
    percentage: float | None,
    policy: AttendancePolicy = DEFAULT_ATTENDANCE_POLICY,
) -> str:
    """Classify attendance percentage into Eligible, Low Attendance, or Invalid."""
    if percentage is None or percentage < 0 or percentage > 100:
        return policy.invalid_label
    if percentage >= policy.eligibility_threshold:
        return policy.eligible_label
    return policy.low_label


def classes_needed_for_threshold(
    attended_classes: float | None,
    total_classes: int | None,
    threshold_pct: float = 75.0,
) -> int:
    """Compute minimum consecutive future classes needed to reach threshold_pct.

    Solves (attended + k) / (total + k) >= t  =>  k >= (t * total - attended) / (1 - t).
    """
    if attended_classes is None or total_classes is None or total_classes <= 0:
        return 0
    if attended_classes < 0 or attended_classes > total_classes:
        return 0
    t = threshold_pct / 100.0
    if t >= 1.0:
        return 0
    if (attended_classes / total_classes) >= t:
        return 0
    raw = (t * total_classes - attended_classes) / (1.0 - t)
    return max(0, math.ceil(raw - 1e-9))
