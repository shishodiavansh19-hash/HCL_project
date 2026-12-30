"""Comprehensive DatasetValidator orchestrating all schema and quality checks."""

from __future__ import annotations

from student_analytics.config.catalog import VALID_DEPARTMENTS
from student_analytics.config.paths import DatasetPaths
from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.grading import calculate_grade
from student_analytics.io.cleaned_loader import load_cleaned_rows, load_student_summaries
from student_analytics.io.raw_loaders import load_raw_attendance, load_raw_marks
from student_analytics.models.validation import ValidationReport
from student_analytics.quality.attendance_auditor import audit_cleaned_attendance
from student_analytics.quality.integrity import check_raw_student_coverage, check_referential_integrity
from student_analytics.quality.marks_auditor import audit_cleaned_marks


class DatasetValidator:
    """Runs full schema, domain, integrity, and grade-consistency validation."""

    def __init__(self, paths: DatasetPaths, policy: GradePolicy = DEFAULT_GRADE_POLICY) -> None:
        self.paths = paths
        self.policy = policy

    def validate_all(self) -> ValidationReport:
        report = ValidationReport()
        cleaned = load_cleaned_rows(self.paths.cleaned_data_csv)
        raw_marks = load_raw_marks(self.paths.raw_marks_csv)
        raw_att = load_raw_attendance(self.paths.raw_attendance_csv)

        report.merge(audit_cleaned_marks(cleaned))
        report.merge(audit_cleaned_attendance(cleaned))
        report.merge(check_referential_integrity(cleaned))
        report.merge(check_raw_student_coverage(raw_marks, raw_att))
        report.merge(self._validate_grades_and_departments(cleaned))
        return report

    def _validate_grades_and_departments(self, cleaned_rows: list[dict[str, str]]) -> ValidationReport:
        report = ValidationReport(checks_run=1)
        summaries = load_student_summaries(self.paths.cleaned_data_csv)
        for s in summaries:
            if s.department not in VALID_DEPARTMENTS:
                report.add("INVALID_DEPARTMENT", "ERROR", "cleaned_student_data.csv", f"{s.student_id}: {s.department}")
            if not (1 <= s.semester <= 8):
                report.add("INVALID_SEMESTER", "ERROR", "cleaned_student_data.csv", f"{s.student_id}: {s.semester}")
            status = "Absent" if s.is_fully_absent else "Present"
            expected = calculate_grade(s.overall_percentage, status, self.policy)
            if expected.grade != s.student_grade:
                report.add(
                    "GRADE_MISMATCH",
                    "ERROR",
                    "cleaned_student_data.csv",
                    f"{s.student_id}: dataset={s.student_grade} vs expected={expected.grade}",
                )
            if expected.pass_status != s.student_pass_status:
                report.add(
                    "PASS_STATUS_MISMATCH",
                    "ERROR",
                    "cleaned_student_data.csv",
                    f"{s.student_id}: dataset={s.student_pass_status} vs expected={expected.pass_status}",
                )
        return report
