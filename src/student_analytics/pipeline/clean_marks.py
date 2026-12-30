"""Deterministic marks cleaning and anomaly quarantine step."""

from __future__ import annotations

from student_analytics.config.schemas import RAW_MARKS_COLUMNS
from student_analytics.core.rounding import safe_percentage
from student_analytics.io.csv_reader import parse_optional_float, parse_optional_int
from student_analytics.models.quarantine import QuarantineEvent
from student_analytics.pipeline.normalize import normalize_department, normalize_name, normalize_subject
from student_analytics.quality.duplicates import find_exact_duplicates


def clean_marks_rows(raw_rows: list[dict[str, str]]) -> tuple[list[dict[str, object]], list[QuarantineEvent]]:
    """Deduplicate, normalize, and flag marks rows without silently dropping data."""
    unique_rows, events = find_exact_duplicates(raw_rows, "students_marks.csv", RAW_MARKS_COLUMNS)
    cleaned: list[dict[str, object]] = []

    for row in unique_rows:
        sid = row["student_id"].strip().upper()
        name = normalize_name(row.get("student_name"))
        if not (row.get("student_name") or "").strip():
            events.append(
                QuarantineEvent("students_marks.csv", sid, row.get("subject", ""), "MISSING", "MISSING_STUDENT_NAME", "Imputed later from peer rows")
            )
        dept = normalize_department(row.get("department"))
        if not (row.get("department") or "").strip():
            events.append(
                QuarantineEvent("students_marks.csv", sid, row.get("subject", ""), "MISSING", "MISSING_DEPARTMENT", "Imputed later from peer rows")
            )
        sem = parse_optional_int(row.get("semester")) or 0
        subj = normalize_subject(row.get("subject"))
        status = (row.get("exam_status") or "Present").strip().title()
        max_marks = parse_optional_float(row.get("maximum_marks")) or 100.0
        marks = parse_optional_float(row.get("marks_obtained"))

        if status == "Absent":
            if marks is not None:
                events.append(
                    QuarantineEvent("students_marks.csv", sid, subj, f"marks={marks}", "ABSENT_WITH_NUMERIC_MARK", "Cleared marks to NULL for Absent status")
                )
            marks = None
            qflag = "ABSENT"
        elif marks is None:
            events.append(
                QuarantineEvent("students_marks.csv", sid, subj, "marks=NULL", "MISSING_MARKS_PRESENT", "Flagged as MISSING_MARKS_QUARANTINED")
            )
            qflag = "MISSING_MARKS_QUARANTINED"
        elif marks < 0 or marks > max_marks:
            events.append(
                QuarantineEvent("students_marks.csv", sid, subj, f"marks={marks}", "OUT_OF_RANGE_MARKS", "Quarantined marks to NULL")
            )
            marks = None
            qflag = "INVALID_MARKS_QUARANTINED"
        else:
            qflag = "VALID"

        cleaned.append(
            {
                "student_id": sid,
                "student_name": name,
                "department": dept,
                "semester": sem,
                "subject": subj,
                "marks_obtained": marks,
                "maximum_marks": int(max_marks) if max_marks.is_integer() else max_marks,
                "exam_status": status,
                "marks_quality_flag": qflag,
                "subject_percentage": safe_percentage(marks, max_marks) if qflag == "VALID" else None,
            }
        )
    return cleaned, events
