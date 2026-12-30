"""Student-grain summary combining marks, grade, rank, and attendance."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StudentSummary:
    """Unified student-level record matching Power BI student grain."""

    student_id: str
    student_name: str
    department: str
    semester: int
    valid_subjects: int
    absent_subjects: int
    total_subjects: int
    overall_percentage: float | None
    student_grade: str
    student_pass_status: str
    student_rank: int | None
    student_dense_rank: int | None
    total_classes: int | None = None
    attended_classes: float | None = None
    attendance_percentage: float | None = None
    attendance_status: str = "Invalid / Missing"
    attendance_quality_flag: str = "VALID"

    @property
    def is_fully_absent(self) -> bool:
        return self.student_grade == "AB" or self.student_pass_status == "Absent"

    @property
    def is_pass(self) -> bool:
        return self.student_pass_status == "Pass"

    @property
    def is_low_attendance(self) -> bool:
        return self.attendance_status == "Low Attendance (<75%)"
