"""Referential integrity and uniqueness checks across marks and attendance."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.models.validation import ValidationReport


def check_referential_integrity(
    cleaned_rows: Iterable[dict[str, str]],
    source: str = "cleaned_student_data.csv",
) -> ValidationReport:
    """Verify unique (student_id, subject) pairs and consistent student metadata."""
    report = ValidationReport(checks_run=1)
    seen_pairs: set[tuple[str, str]] = set()
    student_meta: dict[str, tuple[str, str, str]] = {}

    for idx, row in enumerate(cleaned_rows, start=2):
        sid = row.get("student_id", "").strip()
        subj = row.get("subject", "").strip()
        meta = (
            row.get("student_name", "").strip(),
            row.get("department", "").strip(),
            row.get("semester", "").strip(),
        )
        ref = f"row={idx},student={sid},subject={subj}"
        if not sid or not subj:
            report.add("MISSING_KEY", "ERROR", source, "Blank student_id or subject", ref)
            continue
        pair = (sid, subj)
        if pair in seen_pairs:
            report.add("DUPLICATE_KEY", "ERROR", source, f"Duplicate (student_id, subject): {pair}", ref)
        seen_pairs.add(pair)
        if sid in student_meta and student_meta[sid] != meta:
            report.add("INCONSISTENT_STUDENT_META", "ERROR", source, f"{meta} != {student_meta[sid]}", ref)
        student_meta[sid] = meta
    return report


def check_raw_student_coverage(
    raw_marks_rows: Iterable[dict[str, str]],
    raw_attendance_rows: Iterable[dict[str, str]],
) -> ValidationReport:
    """Report students present in marks but missing in attendance or vice versa."""
    report = ValidationReport(checks_run=1)
    mark_ids = {r.get("student_id", "").strip() for r in raw_marks_rows if r.get("student_id", "").strip()}
    att_ids = {r.get("student_id", "").strip() for r in raw_attendance_rows if r.get("student_id", "").strip()}
    for sid in sorted(mark_ids - att_ids):
        report.add("MISSING_ATTENDANCE_FOR_STUDENT", "WARNING", "attendance.csv", f"No attendance row for {sid}")
    for sid in sorted(att_ids - mark_ids):
        report.add("ORPHAN_ATTENDANCE_ROW", "WARNING", "attendance.csv", f"No marks rows for {sid}")
    return report
