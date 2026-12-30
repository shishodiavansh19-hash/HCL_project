"""Low-attendance (<75%) student export builder matching report CSV."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.models.student import StudentSummary


def build_low_attendance_rows(students: Iterable[StudentSummary]) -> list[dict[str, str]]:
    """Build sorted rows for students flagged as Low Attendance (<75%)."""
    flagged = [s for s in students if s.is_low_attendance]
    flagged.sort(key=lambda s: (s.attendance_percentage or 0.0, s.student_id))
    return [
        {
            "student_id": s.student_id,
            "student_name": s.student_name,
            "department": s.department,
            "semester": str(s.semester),
            "total_classes": "" if s.total_classes is None else str(s.total_classes),
            "attended_classes": "" if s.attended_classes is None else str(int(s.attended_classes)),
            "attendance_percentage": "" if s.attendance_percentage is None else f"{s.attendance_percentage:g}",
            "attendance_status": s.attendance_status,
            "student_overall_percentage": "" if s.overall_percentage is None else f"{s.overall_percentage:g}",
            "student_grade": s.student_grade,
            "student_pass_status": s.student_pass_status,
        }
        for s in flagged
    ]
