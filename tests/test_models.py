"""Unit tests for immutable domain models."""

import unittest

from student_analytics.models.attendance import AttendanceRecord
from student_analytics.models.mark import MarkRecord
from tests.helpers import make_student


class TestModels(unittest.TestCase):
    def test_mark_record_computed_percentage(self) -> None:
        rec = MarkRecord("STU1", "A", "CSE", 3, "DSA", 42.5, 50.0, "Present")
        self.assertEqual(rec.computed_percentage, 85.0)
        self.assertFalse(rec.is_absent)

    def test_mark_record_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            MarkRecord("STU1", "A", "CSE", 3, "DSA", 50.0, 100.0, "Excused")

    def test_attendance_record_helpers(self) -> None:
        att = AttendanceRecord("STU1", 60, 42.0, 70.0, "VALID", "Low Attendance (<75%)")
        self.assertEqual(att.recalculated_percentage, 70.0)
        self.assertTrue(att.is_low)

    def test_student_summary_flags(self) -> None:
        absent = make_student(overall_percentage=None, grade="AB", pass_status="Absent")
        self.assertTrue(absent.is_fully_absent)
        self.assertFalse(absent.is_pass)
