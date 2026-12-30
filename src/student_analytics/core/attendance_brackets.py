"""Attendance bracket mapping and shortfall helper utilities."""

from __future__ import annotations

from student_analytics.config.constants import ATTENDANCE_BRACKETS


def assign_attendance_bracket(percentage: float | None) -> str:
    """Map an attendance percentage to its reporting bracket label."""
    if percentage is None or percentage < 0 or percentage > 100:
        return "Invalid / Missing"
    for label, low, high in ATTENDANCE_BRACKETS:
        if low <= percentage <= high:
            return label
    return "85-100% (High)" if percentage >= 85.0 else "Invalid / Missing"


def attendance_shortfall(percentage: float | None, threshold: float = 75.0) -> float:
    """Return percentage points below threshold (0.0 if already eligible or invalid)."""
    if percentage is None or percentage < 0 or percentage > 100:
        return 0.0
    return round(max(0.0, threshold - percentage), 2)
