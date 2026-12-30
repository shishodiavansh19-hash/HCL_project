"""Loaders converting cleaned_student_data.csv into MarkRecord and StudentSummary."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from student_analytics.config.schemas import CLEANED_DATA_COLUMNS
from student_analytics.io.csv_reader import parse_optional_float, parse_optional_int, read_csv_dicts
from student_analytics.models.mark import MarkRecord
from student_analytics.models.student import StudentSummary


def load_cleaned_rows(path: Path | str) -> list[dict[str, str]]:
    """Read raw dict rows from cleaned_student_data.csv."""
    return read_csv_dicts(path, required_columns=CLEANED_DATA_COLUMNS)


def load_cleaned_marks(path: Path | str) -> list[MarkRecord]:
    """Load cleaned_student_data.csv into typed MarkRecord objects."""
    records: list[MarkRecord] = []
    for row in load_cleaned_rows(path):
        records.append(
            MarkRecord(
                student_id=row["student_id"].strip(),
                student_name=row["student_name"].strip(),
                department=row["department"].strip(),
                semester=parse_optional_int(row["semester"]) or 0,
                subject=row["subject"].strip(),
                marks_obtained=parse_optional_float(row["marks_obtained"]),
                maximum_marks=parse_optional_float(row["maximum_marks"]) or 100.0,
                exam_status=row["exam_status"].strip(),
                marks_quality_flag=row["marks_quality_flag"].strip(),
                subject_percentage=parse_optional_float(row["subject_percentage"]),
            )
        )
    return records


def load_student_summaries(path: Path | str) -> list[StudentSummary]:
    """Aggregate cleaned_student_data.csv into one StudentSummary per student."""
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in load_cleaned_rows(path):
        grouped[row["student_id"].strip()].append(row)

    summaries: list[StudentSummary] = []
    for sid in sorted(grouped):
        rows = grouped[sid]
        first = rows[0]
        valid_subjects = sum(
            1 for r in rows if r["marks_quality_flag"].strip() == "VALID" and r["marks_obtained"].strip() != ""
        )
        absent_subjects = sum(1 for r in rows if r["exam_status"].strip() == "Absent")
        summaries.append(
            StudentSummary(
                student_id=sid,
                student_name=first["student_name"].strip(),
                department=first["department"].strip(),
                semester=parse_optional_int(first["semester"]) or 0,
                valid_subjects=valid_subjects,
                absent_subjects=absent_subjects,
                total_subjects=len(rows),
                overall_percentage=parse_optional_float(first["student_overall_percentage"]),
                student_grade=first["student_grade"].strip(),
                student_pass_status=first["student_pass_status"].strip(),
                student_rank=parse_optional_int(first["student_rank"]),
                student_dense_rank=parse_optional_int(first["student_dense_rank"]),
                total_classes=parse_optional_int(first["total_classes"]),
                attended_classes=parse_optional_float(first["attended_classes"]),
                attendance_percentage=parse_optional_float(first["attendance_percentage"]),
                attendance_status=first["attendance_status"].strip(),
                attendance_quality_flag=first["attendance_quality_flag"].strip(),
            )
        )
    return summaries
