"""Typed AttendanceRecord extraction from raw or cleaned attendance rows."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.schemas import RAW_ATTENDANCE_COLUMNS
from student_analytics.core.attendance import calculate_attendance_percentage, classify_attendance_status
from student_analytics.io.csv_reader import parse_optional_float, parse_optional_int, read_csv_dicts
from student_analytics.models.attendance import AttendanceRecord


def load_attendance_records(path: Path | str) -> list[AttendanceRecord]:
    """Load attendance.csv rows into immutable AttendanceRecord objects."""
    rows = read_csv_dicts(path, required_columns=RAW_ATTENDANCE_COLUMNS)
    records: list[AttendanceRecord] = []
    for row in rows:
        total = parse_optional_int(row["total_classes"]) or 1
        attended = parse_optional_float(row["attended_classes"])
        pct = parse_optional_float(row["attendance_percentage"])
        status = classify_attendance_status(
            pct if pct is not None else calculate_attendance_percentage(attended, total)
        )
        records.append(
            AttendanceRecord(
                student_id=row["student_id"].strip(),
                total_classes=max(total, 1),
                attended_classes=attended,
                attendance_percentage=pct,
                attendance_status=status,
            )
        )
    return records
