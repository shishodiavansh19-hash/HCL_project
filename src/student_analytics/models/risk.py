"""Early-warning student risk assessment model."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RiskAssessment:
    """Multi-factor academic risk score for a single student."""

    student_id: str
    student_name: str
    department: str
    semester: int
    overall_percentage: float | None
    student_grade: str
    attendance_percentage: float | None
    absent_subjects: int
    risk_score: float
    risk_level: str  # "CRITICAL", "HIGH", "MODERATE", "LOW"
    classes_needed_for_75: int
    reasons: tuple[str, ...]

    def to_row(self) -> dict[str, str]:
        return {
            "student_id": self.student_id,
            "student_name": self.student_name,
            "department": self.department,
            "semester": str(self.semester),
            "overall_percentage": (
                "" if self.overall_percentage is None else f"{self.overall_percentage:.2f}"
            ),
            "student_grade": self.student_grade,
            "attendance_percentage": (
                ""
                if self.attendance_percentage is None
                else f"{self.attendance_percentage:.2f}"
            ),
            "absent_subjects": str(self.absent_subjects),
            "risk_score": f"{self.risk_score:.1f}",
            "risk_level": self.risk_level,
            "classes_needed_for_75": str(self.classes_needed_for_75),
            "reasons": "; ".join(self.reasons),
        }
