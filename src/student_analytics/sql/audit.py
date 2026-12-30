"""Cross-layer SQL audit combining DDL, INSERT, query, view, and PL/SQL checks."""

from __future__ import annotations

from student_analytics.config.paths import DatasetPaths
from student_analytics.config.policies import DEFAULT_GRADE_POLICY
from student_analytics.io.cleaned_loader import load_cleaned_rows, load_student_summaries
from student_analytics.models.validation import ValidationReport
from student_analytics.sql.ddl_checker import validate_ddl
from student_analytics.sql.insert_checker import validate_insert_counts
from student_analytics.sql.procedure_checker import validate_procedures
from student_analytics.sql.query_checker import validate_analytical_queries
from student_analytics.sql.view_checker import validate_views


def audit_oracle_sql(paths: DatasetPaths) -> ValidationReport:
    """Run every static check across all five oracle_sql scripts."""
    report = ValidationReport()
    cleaned_rows = load_cleaned_rows(paths.cleaned_data_csv)
    students = load_student_summaries(paths.cleaned_data_csv)

    report.merge(validate_ddl(paths.sql_create_tables))
    report.merge(
        validate_insert_counts(
            paths.sql_insert_data,
            expected_students=len(students),
            expected_marks=len(cleaned_rows),
            expected_policy_bands=len(DEFAULT_GRADE_POLICY.bands),
        )
    )
    report.merge(validate_analytical_queries(paths.sql_analytics_queries))
    report.merge(validate_views(paths.sql_create_views))
    report.merge(validate_procedures(paths.sql_grade_procedure))
    return report
