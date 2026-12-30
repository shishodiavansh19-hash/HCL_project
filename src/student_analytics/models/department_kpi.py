"""Semester and attendance-bracket aggregate KPI models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SemesterStats:
    """Semester-level performance summary."""

    semester: int
    student_count: int
    present_count: int
    absent_count: int
    mean_percentage: float | None
    median_percentage: float | None
    pass_rate: float | None
    mean_attendance: float | None
    low_attendance_count: int


@dataclass(frozen=True)
class AttendanceBracketStats:
    """Performance summary for students within an attendance bracket."""

    label: str
    min_pct: float
    max_pct: float
    student_count: int
    mean_marks: float | None
    pass_rate: float | None
    fail_count: int
