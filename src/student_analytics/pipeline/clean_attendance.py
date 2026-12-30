"""Attendance cleaning, recalculation, and quarantine step."""

from __future__ import annotations

from student_analytics.config.policies import DEFAULT_ATTENDANCE_POLICY, AttendancePolicy
from student_analytics.core.attendance import calculate_attendance_percentage, classify_attendance_status
from student_analytics.io.csv_reader import parse_optional_float, parse_optional_int
from student_analytics.models.quarantine import QuarantineEvent
from student_analytics.quality.duplicates import find_exact_duplicates


def clean_attendance_rows(
    raw_rows: list[dict[str, str]],
    policy: AttendancePolicy = DEFAULT_ATTENDANCE_POLICY,
) -> tuple[dict[str, dict[str, object]], list[QuarantineEvent]]:
    """Clean and index attendance records by student_id."""
    unique_rows, events = find_exact_duplicates(raw_rows, "attendance.csv")
    by_student: dict[str, dict[str, object]] = {}

    for row in unique_rows:
        sid = row["student_id"].strip().upper()
        total = parse_optional_int(row.get("total_classes")) or 60
        attended = parse_optional_float(row.get("attended_classes"))
        raw_pct = parse_optional_float(row.get("attendance_percentage"))

        qflag = "VALID"
        if attended is not None and (attended < 0 or attended > total):
            events.append(
                QuarantineEvent("attendance.csv", sid, "ALL", f"attended={attended}/{total}", "OUT_OF_RANGE_ATTENDED_CLASSES", "Quarantined invalid attendance")
            )
            attended = None
            pct = None
            qflag = "INVALID_ATTENDANCE_QUARANTINED"
        elif attended is None and raw_pct is not None and 0 <= raw_pct <= 100:
            attended = round((raw_pct / 100.0) * total)
            pct = calculate_attendance_percentage(attended, total)
            qflag = "IMPUTED"
            events.append(
                QuarantineEvent("attendance.csv", sid, "ALL", f"pct={raw_pct}", "MISSING_ATTENDED_CLASSES", f"Imputed attended={attended}")
            )
        elif attended is None:
            pct = None
            qflag = "MISSING_ATTENDANCE_QUARANTINED"
        else:
            calc = calculate_attendance_percentage(attended, total)
            if raw_pct is None:
                pct = calc
                qflag = "RECALCULATED"
                events.append(
                    QuarantineEvent("attendance.csv", sid, "ALL", "pct=NULL", "MISSING_ATTENDANCE_PERCENTAGE", f"Recalculated pct={calc}")
                )
            elif abs(raw_pct - (calc or 0.0)) > policy.mismatch_tolerance:
                pct = calc
                qflag = "RECALCULATED"
                events.append(
                    QuarantineEvent("attendance.csv", sid, "ALL", f"raw_pct={raw_pct}", "ATTENDANCE_PERCENTAGE_MISMATCH", f"Recalculated pct={calc}")
                )
            else:
                pct = calc

        by_student[sid] = {
            "total_classes": total,
            "attended_classes": int(attended) if attended is not None else None,
            "attendance_percentage": pct,
            "attendance_quality_flag": qflag,
            "attendance_status": classify_attendance_status(pct, policy),
        }
    return by_student, events
