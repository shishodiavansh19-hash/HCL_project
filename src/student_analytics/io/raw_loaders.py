"""Loaders for raw students_marks.csv and attendance.csv files."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.schemas import RAW_ATTENDANCE_COLUMNS, RAW_MARKS_COLUMNS
from student_analytics.io.csv_reader import read_csv_dicts


def load_raw_marks(path: Path | str) -> list[dict[str, str]]:
    """Load raw marks CSV as string dicts after verifying required headers."""
    return read_csv_dicts(path, required_columns=RAW_MARKS_COLUMNS)


def load_raw_attendance(path: Path | str) -> list[dict[str, str]]:
    """Load raw attendance CSV as string dicts after verifying required headers."""
    return read_csv_dicts(path, required_columns=RAW_ATTENDANCE_COLUMNS)
