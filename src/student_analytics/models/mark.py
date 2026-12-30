"""Immutable subject-level mark record."""

from __future__ import annotations

from dataclasses import dataclass

from student_analytics.config.constants import VALID_EXAM_STATUSES


@dataclass(frozen=True)
class MarkRecord:
    """Single subject exam record for one student."""

    student_id: str
    student_name: str
    department: str
    semester: int
    subject: str
    marks_obtained: float | None
    maximum_marks: float
    exam_status: str
    marks_quality_flag: str = "VALID"
    subject_percentage: float | None = None

    def __post_init__(self) -> None:
        if not self.student_id:
            raise ValueError("student_id is required")
        if self.maximum_marks <= 0:
            raise ValueError(f"maximum_marks must be > 0, got {self.maximum_marks}")
        if self.exam_status not in VALID_EXAM_STATUSES:
            raise ValueError(f"Invalid exam_status: {self.exam_status!r}")

    @property
    def is_absent(self) -> bool:
        return self.exam_status == "Absent"

    @property
    def is_valid_numeric(self) -> bool:
        return self.marks_obtained is not None and self.marks_quality_flag == "VALID"

    @property
    def computed_percentage(self) -> float | None:
        if self.marks_obtained is None:
            return None
        return round((self.marks_obtained / self.maximum_marks) * 100.0, 2)
