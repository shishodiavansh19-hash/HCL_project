"""Early-warning multi-factor student risk scoring engine (0..100 scale)."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.config.constants import (
    RISK_WEIGHT_ABSENCES,
    RISK_WEIGHT_ATTENDANCE,
    RISK_WEIGHT_MARKS,
)
from student_analytics.core.attendance import classes_needed_for_threshold
from student_analytics.core.rounding import round_half_up
from student_analytics.models.risk import RiskAssessment
from student_analytics.models.student import StudentSummary


def _classify_level(score: float) -> str:
    if score >= 65.0:
        return "CRITICAL"
    if score >= 45.0:
        return "HIGH"
    if score >= 25.0:
        return "MODERATE"
    return "LOW"


def score_student_risk(student: StudentSummary) -> RiskAssessment:
    """Compute weighted academic risk score combining attendance, marks, and absences."""
    reasons: list[str] = []

    if student.attendance_percentage is None:
        att_risk = 55.0
        reasons.append("Missing/invalid attendance record")
    elif student.attendance_percentage < 60.0:
        att_risk = 100.0
        reasons.append(f"Critical attendance ({student.attendance_percentage:.1f}% < 60%)")
    elif student.attendance_percentage < 75.0:
        att_risk = round_half_up(((75.0 - student.attendance_percentage) / 15.0) * 60.0 + 30.0, 2)
        reasons.append(f"Low attendance ({student.attendance_percentage:.1f}% < 75%)")
    else:
        att_risk = max(0.0, (90.0 - student.attendance_percentage) * 0.8)

    if student.is_fully_absent:
        marks_risk = 85.0
        reasons.append("Absent in all exam subjects")
    elif student.overall_percentage is None:
        marks_risk = 60.0
        reasons.append("Missing overall marks")
    elif student.overall_percentage < 40.0:
        marks_risk = 100.0
        reasons.append(f"Failing average ({student.overall_percentage:.1f}% < 40%)")
    elif student.overall_percentage < 60.0:
        marks_risk = 60.0
        reasons.append(f"Borderline average ({student.overall_percentage:.1f}%)")
    else:
        marks_risk = max(0.0, (85.0 - student.overall_percentage) * 1.1)

    abs_ratio = (student.absent_subjects / student.total_subjects) if student.total_subjects > 0 else 0.0
    abs_risk = min(100.0, abs_ratio * 100.0)
    if student.absent_subjects > 0:
        reasons.append(f"{student.absent_subjects} absent subject(s)")

    total = round_half_up(
        RISK_WEIGHT_ATTENDANCE * att_risk
        + RISK_WEIGHT_MARKS * marks_risk
        + RISK_WEIGHT_ABSENCES * abs_risk,
        1,
    )
    needed = classes_needed_for_threshold(student.attended_classes, student.total_classes, 75.0)
    if not reasons:
        reasons.append("On track")

    return RiskAssessment(
        student_id=student.student_id,
        student_name=student.student_name,
        department=student.department,
        semester=student.semester,
        overall_percentage=student.overall_percentage,
        student_grade=student.student_grade,
        attendance_percentage=student.attendance_percentage,
        absent_subjects=student.absent_subjects,
        risk_score=total,
        risk_level=_classify_level(total),
        classes_needed_for_75=needed,
        reasons=tuple(reasons),
    )


def assess_all_students(students: Iterable[StudentSummary]) -> list[RiskAssessment]:
    """Score every student and sort highest-risk first."""
    results = [score_student_risk(s) for s in students]
    results.sort(key=lambda r: (-r.risk_score, r.student_id))
    return results
