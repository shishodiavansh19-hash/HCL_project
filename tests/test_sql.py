"""Integration tests for SQLite mirror schema, PL/SQL mirror, and Oracle static audit."""

import unittest

from student_analytics.errors import InvalidMarksError, StudentNotFoundError
from student_analytics.sql.audit import audit_oracle_sql
from student_analytics.sql.benchmark import benchmark_views
from student_analytics.sql.parity import check_sqlite_csv_parity
from student_analytics.sql.sqlite_loader import load_mirror_database
from student_analytics.sql.sqlite_procedure import calculate_student_grade_db, recalculate_all_grades_db
from tests.helpers import PATHS


class TestSQL(unittest.TestCase):
    def test_oracle_static_audit_passes(self) -> None:
        report = audit_oracle_sql(PATHS)
        self.assertTrue(report.is_valid, msg=str(report.errors))

    def test_sqlite_view_parity_passes(self) -> None:
        result = check_sqlite_csv_parity(PATHS.cleaned_data_csv)
        self.assertTrue(result.ok, msg=str(result.failures))
        self.assertEqual(result.checks_passed, 8)

    def test_sqlite_procedure_and_benchmark(self) -> None:
        conn = load_mirror_database(PATHS.cleaned_data_csv)
        try:
            self.assertEqual(calculate_student_grade_db(conn, "STU1001", 96.0), "A+")
            self.assertEqual(calculate_student_grade_db(conn, "STU1028", None, "Absent"), "AB")
            with self.assertRaises(InvalidMarksError):
                calculate_student_grade_db(conn, "STU1001", 112.0)
            with self.assertRaises(StudentNotFoundError):
                calculate_student_grade_db(conn, "STU9999", 75.0)
            self.assertEqual(recalculate_all_grades_db(conn), 120)
        finally:
            conn.close()
        timings = benchmark_views(PATHS.cleaned_data_csv, iterations=2)
        self.assertEqual(len(timings), 6)
