"""Attendance percentage bounds, status label, and mismatch auditor."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.config.policies import DEFAULT_ATTENDANCE_POLICY, AttendancePolicy
from student_analytics.core.attendance import calculate_attendance_percentage, classify_attendance_status
from student_analytics.io.csv_reader import parse_optional_float
from student_analytics.models.validation import ValidationReport


def audit_cleaned_attendance(
    rows: Iterable[dict[str, str]],
    policy: AttendancePolicy = DEFAULT_ATTENDANCE_POLICY,
    source: str = "cleaned_student_data.csv",
) -> ValidationReport:
    """Validate attendance totals, attended bounds, percentages, and status labels."""
    report = ValidationReport(checks_run=1)
    seen_students: set[str] = set()
    for idx, row in enumerate(rows, start=2):
        sid = row.get("student_id", "").strip()
        if sid in seen_students:
            continue
        seen_students.add(sid)
        total = parse_optional_float(row.get("total_classes"))
        attended = parse_optional_float(row.get("attended_classes"))
        pct = parse_optional_float(row.get("attendance_percentage"))
        status = row.get("attendance_status", "").strip()
        ref = f"row={idx},student={sid}"

        if total is None or total <= 0:
            report.add("INVALID_TOTAL_CLASSES", "ERROR", source, f"total_classes={total}", ref)
        elif attended is not None and (attended < 0 or attended > total):
            report.add("INVALID_ATTENDED_CLASSES", "ERROR", source, f"attended={attended} > total={total}", ref)
        if pct is not None:
            if pct < 0 or pct > 100:
                report.add("ATT_PCT_OUT_OF_RANGE", "ERROR", source, f"attendance_percentage={pct}", ref)
            expected = calculate_attendance_percentage(attended, int(total)) if total else None
            if expected is not None and abs(pct - expected) > policy.mismatch_tolerance:
                report.add("ATT_PCT_MISMATCH", "WARNING", source, f"pct={pct} vs calc={expected}", ref)
        expected_status = classify_attendance_status(pct, policy)
        if status != expected_status:
            report.add("ATT_STATUS_MISMATCH", "ERROR", source, f"status={status!r} vs expected={expected_status!r}", ref)
    return report
