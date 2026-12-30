"""Canonical CSV column schemas for raw, cleaned, and report datasets."""

from __future__ import annotations

RAW_MARKS_COLUMNS: tuple[str, ...] = (
    "student_id",
    "student_name",
    "department",
    "semester",
    "subject",
    "marks_obtained",
    "maximum_marks",
    "exam_status",
)

RAW_ATTENDANCE_COLUMNS: tuple[str, ...] = (
    "student_id",
    "total_classes",
    "attended_classes",
    "attendance_percentage",
)

CLEANED_DATA_COLUMNS: tuple[str, ...] = (
    "student_id",
    "student_name",
    "department",
    "semester",
    "subject",
    "marks_obtained",
    "maximum_marks",
    "exam_status",
    "marks_quality_flag",
    "subject_percentage",
    "total_classes",
    "attended_classes",
    "attendance_percentage",
    "attendance_quality_flag",
    "attendance_status",
    "student_overall_percentage",
    "student_grade",
    "student_pass_status",
    "student_rank",
    "student_dense_rank",
)

QUARANTINE_COLUMNS: tuple[str, ...] = (
    "source_dataset",
    "student_id",
    "subject",
    "raw_value",
    "issue_type",
    "action_taken",
)

LOW_ATTENDANCE_COLUMNS: tuple[str, ...] = (
    "student_id",
    "student_name",
    "department",
    "semester",
    "total_classes",
    "attended_classes",
    "attendance_percentage",
    "attendance_status",
    "student_overall_percentage",
    "student_grade",
    "student_pass_status",
)

MANUAL_VERIFICATION_COLUMNS: tuple[str, ...] = (
    "student_id",
    "student_name",
    "department",
    "semester",
    "subject_scores",
    "valid_subjects",
    "absent_subjects",
    "manual_total_marks",
    "manual_percentage",
    "manual_grade",
    "plsql_grade",
    "dataset_grade",
    "attendance_percentage",
    "verification_status",
)

RISK_ASSESSMENT_COLUMNS: tuple[str, ...] = (
    "student_id",
    "student_name",
    "department",
    "semester",
    "overall_percentage",
    "student_grade",
    "attendance_percentage",
    "absent_subjects",
    "risk_score",
    "risk_level",
    "classes_needed_for_75",
    "reasons",
)
