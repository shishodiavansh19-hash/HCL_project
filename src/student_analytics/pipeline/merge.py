"""Left merge combining cleaned marks rows with student-level attendance."""

from __future__ import annotations

from student_analytics.models.quarantine import QuarantineEvent


def merge_marks_and_attendance(
    marks_rows: list[dict[str, object]],
    attendance_map: dict[str, dict[str, object]],
) -> tuple[list[dict[str, object]], list[QuarantineEvent]]:
    """Left-join marks rows with attendance summary by student_id."""
    merged: list[dict[str, object]] = []
    events: list[QuarantineEvent] = []
    missing_reported: set[str] = set()

    for row in marks_rows:
        sid = str(row["student_id"])
        att = attendance_map.get(sid)
        if att is None:
            if sid not in missing_reported:
                missing_reported.add(sid)
                events.append(
                    QuarantineEvent("attendance.csv", sid, "ALL", "NO_RECORD", "MISSING_ATTENDANCE_DATA", "Filled with Invalid / Missing")
                )
            att = {
                "total_classes": 60,
                "attended_classes": None,
                "attendance_percentage": None,
                "attendance_quality_flag": "MISSING_ATTENDANCE_QUARANTINED",
                "attendance_status": "Invalid / Missing",
            }
        merged.append({**row, **att})
    return merged, events
