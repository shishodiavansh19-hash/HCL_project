"""Marks range, missing-value, and absent-consistency auditor."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.config.constants import VALID_EXAM_STATUSES
from student_analytics.io.csv_reader import parse_optional_float
from student_analytics.models.validation import ValidationReport


def audit_cleaned_marks(rows: Iterable[dict[str, str]], source: str = "cleaned_student_data.csv") -> ValidationReport:
    """Validate marks bounds, exam_status domain, and Absent-must-be-NULL rule."""
    report = ValidationReport(checks_run=1)
    for idx, row in enumerate(rows, start=2):
        sid = row.get("student_id", "").strip()
        subj = row.get("subject", "").strip()
        status = row.get("exam_status", "").strip()
        marks = parse_optional_float(row.get("marks_obtained"))
        max_marks = parse_optional_float(row.get("maximum_marks"))
        ref = f"row={idx},student={sid},subject={subj}"

        if status not in VALID_EXAM_STATUSES:
            report.add("INVALID_EXAM_STATUS", "ERROR", source, f"Invalid exam_status: {status!r}", ref)
        if max_marks is None or max_marks <= 0:
            report.add("INVALID_MAX_MARKS", "ERROR", source, f"Invalid maximum_marks: {max_marks}", ref)
        elif marks is not None and (marks < 0 or marks > max_marks):
            report.add("MARKS_OUT_OF_RANGE", "ERROR", source, f"marks={marks} outside [0, {max_marks}]", ref)
        if status == "Absent" and marks is not None:
            report.add("ABSENT_HAS_MARKS", "ERROR", source, f"Absent record has numeric marks={marks}", ref)
    return report
