"""Loader for reports/manual_verification_20_students.csv."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from student_analytics.config.schemas import MANUAL_VERIFICATION_COLUMNS
from student_analytics.io.csv_reader import parse_optional_float, parse_optional_int, read_csv_dicts


@dataclass(frozen=True)
class ManualVerificationRow:
    """Single row from manual 20-student grade cross-verification report."""

    student_id: str
    student_name: str
    department: str
    semester: int
    subject_scores: str
    valid_subjects: int
    absent_subjects: int
    manual_total_marks: float | None
    manual_percentage: float | None
    manual_grade: str
    plsql_grade: str
    dataset_grade: str
    attendance_percentage: float | None
    verification_status: str


def load_manual_verification(path: Path | str) -> list[ManualVerificationRow]:
    """Load manual_verification_20_students.csv into typed dataclass rows."""
    rows = read_csv_dicts(path, required_columns=MANUAL_VERIFICATION_COLUMNS)
    return [
        ManualVerificationRow(
            student_id=r["student_id"].strip(),
            student_name=r["student_name"].strip(),
            department=r["department"].strip(),
            semester=parse_optional_int(r["semester"]) or 0,
            subject_scores=r["subject_scores"].strip(),
            valid_subjects=parse_optional_int(r["valid_subjects"]) or 0,
            absent_subjects=parse_optional_int(r["absent_subjects"]) or 0,
            manual_total_marks=parse_optional_float(r["manual_total_marks"]),
            manual_percentage=parse_optional_float(r["manual_percentage"]),
            manual_grade=r["manual_grade"].strip(),
            plsql_grade=r["plsql_grade"].strip(),
            dataset_grade=r["dataset_grade"].strip(),
            attendance_percentage=parse_optional_float(r["attendance_percentage"]),
            verification_status=r["verification_status"].strip(),
        )
        for r in rows
    ]
