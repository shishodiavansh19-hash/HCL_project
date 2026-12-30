"""Individual student transcript and peer-percentile builder."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.analytics.risk_scoring import score_student_risk
from student_analytics.core.gpa import compute_student_gpa
from student_analytics.core.rounding import round_half_up
from student_analytics.errors import StudentNotFoundError
from student_analytics.models.mark import MarkRecord
from student_analytics.models.student import StudentSummary


def build_student_transcript(
    student_id: str,
    students: Iterable[StudentSummary],
    marks: Iterable[MarkRecord],
) -> dict[str, object]:
    """Build complete academic transcript for a single student_id."""
    sid = student_id.strip().upper()
    all_students = list(students)
    student = next((s for s in all_students if s.student_id == sid), None)
    if student is None:
        raise StudentNotFoundError(f"Student ID {sid!r} not found")

    sub_marks = [m for m in marks if m.student_id == sid]
    peer_scores = [s.overall_percentage for s in all_students if s.overall_percentage is not None]
    pct_rank = None
    if student.overall_percentage is not None and peer_scores:
        at_or_below = sum(1 for v in peer_scores if v <= student.overall_percentage)
        pct_rank = round_half_up((at_or_below / len(peer_scores)) * 100.0, 1)

    gpa = compute_student_gpa(m.subject_percentage for m in sub_marks if m.is_valid_numeric)
    risk = score_student_risk(student)
    return {
        "student_id": student.student_id,
        "student_name": student.student_name,
        "department": student.department,
        "semester": student.semester,
        "overall_percentage": student.overall_percentage,
        "student_grade": student.student_grade,
        "student_pass_status": student.student_pass_status,
        "gpa_10_point": gpa,
        "student_rank": student.student_rank,
        "student_dense_rank": student.student_dense_rank,
        "peer_percentile": pct_rank,
        "attendance_percentage": student.attendance_percentage,
        "attendance_status": student.attendance_status,
        "risk_score": risk.risk_score,
        "risk_level": risk.risk_level,
        "classes_needed_for_75": risk.classes_needed_for_75,
        "subjects": [
            {
                "subject": m.subject,
                "marks_obtained": m.marks_obtained,
                "maximum_marks": m.maximum_marks,
                "exam_status": m.exam_status,
                "quality_flag": m.marks_quality_flag,
            }
            for m in sorted(sub_marks, key=lambda x: x.subject)
        ],
    }
