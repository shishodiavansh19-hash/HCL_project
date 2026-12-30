"""Aggregate statistical models for subjects and departments."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SubjectStats:
    """Per-subject performance summary across valid present exam records."""

    subject: str
    department: str
    semester: int
    enrolled_count: int
    present_valid_count: int
    absent_count: int
    quarantined_count: int
    mean_marks: float | None
    median_marks: float | None
    min_marks: float | None
    max_marks: float | None
    std_dev: float | None
    pass_count: int
    fail_count: int
    pass_rate: float | None


@dataclass(frozen=True)
class DepartmentStats:
    """Department-level student-grain KPI summary."""

    department: str
    full_name: str
    student_count: int
    present_count: int
    absent_count: int
    pass_count: int
    fail_count: int
    pass_rate: float | None
    mean_percentage: float | None
    median_percentage: float | None
    mean_attendance: float | None
    low_attendance_count: int
    top_score: float | None
    grade_counts: dict[str, int]
