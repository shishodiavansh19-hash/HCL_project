"""Grading calculation mirroring PL/SQL CALCULATE_STUDENT_GRADE."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.rounding import round_half_up
from student_analytics.errors import (
    GradePolicyError,
    InvalidExamStatusError,
    InvalidMarksError,
)


@dataclass(frozen=True)
class GradeResult:
    """Resolved grade output for a single student or subject score."""

    percentage: float | None
    grade: str
    pass_status: str
    grade_points: float | None


def normalize_exam_status(exam_status: str | None) -> str:
    """Normalize exam_status string and enforce Present/Absent domain."""
    norm = (exam_status or "Present").strip().title()
    if norm not in ("Present", "Absent"):
        raise InvalidExamStatusError(
            f"Invalid exam_status {exam_status!r}. Expected Present or Absent."
        )
    return norm


def calculate_grade(
    percentage: float | None,
    exam_status: str = "Present",
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> GradeResult:
    """Assign grade, pass status, and grade points matching PL/SQL logic."""
    norm_status = normalize_exam_status(exam_status)
    if norm_status == "Absent":
        return GradeResult(
            percentage=None,
            grade=policy.absent_grade,
            pass_status=policy.absent_status,
            grade_points=None,
        )
    if percentage is None or percentage < 0 or percentage > 100:
        raise InvalidMarksError(
            f"Invalid marks percentage ({percentage}). Must be between 0 and 100."
        )
    rounded = round_half_up(percentage, 2)
    try:
        band = policy.lookup(rounded)
    except ValueError as exc:
        raise GradePolicyError(str(exc)) from exc
    return GradeResult(
        percentage=rounded,
        grade=band.grade_code,
        pass_status="Pass" if band.pass_flag else "Fail",
        grade_points=band.grade_points,
    )
