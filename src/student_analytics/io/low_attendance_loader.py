"""Loader for reports/low_attendance_students.csv."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.schemas import LOW_ATTENDANCE_COLUMNS
from student_analytics.io.csv_reader import read_csv_dicts


def load_low_attendance_report(path: Path | str) -> list[dict[str, str]]:
    """Load low_attendance_students.csv verifying canonical columns."""
    return read_csv_dicts(path, required_columns=LOW_ATTENDANCE_COLUMNS)
