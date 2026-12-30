"""Immutable student-level attendance summary record."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AttendanceRecord:
    """Aggregated attendance record for one student."""

    student_id: str
    total_classes: int
    attended_classes: float | None
    attendance_percentage: float | None
    attendance_quality_flag: str = "VALID"
    attendance_status: str = "Eligible (>=75%)"

    def __post_init__(self) -> None:
        if not self.student_id:
            raise ValueError("student_id is required")
        if self.total_classes <= 0:
            raise ValueError(f"total_classes must be > 0, got {self.total_classes}")

    @property
    def recalculated_percentage(self) -> float | None:
        if self.attended_classes is None:
            return None
        if self.attended_classes < 0 or self.attended_classes > self.total_classes:
            return None
        return round((self.attended_classes / self.total_classes) * 100.0, 2)

    @property
    def is_low(self) -> bool:
        return (
            self.attendance_percentage is not None
            and self.attendance_percentage < 75.0
        )

    @property
    def is_valid(self) -> bool:
        return self.attendance_status != "Invalid / Missing"
