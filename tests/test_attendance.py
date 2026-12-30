"""Unit tests for attendance percentages, statuses, brackets, and recovery math."""

import unittest

from student_analytics.core.attendance import (
    calculate_attendance_percentage,
    classes_needed_for_threshold,
    classify_attendance_status,
)
from student_analytics.core.attendance_brackets import assign_attendance_bracket, attendance_shortfall


class TestAttendance(unittest.TestCase):
    def test_percentage_bounds(self) -> None:
        self.assertEqual(calculate_attendance_percentage(45, 60), 75.0)
        self.assertIsNone(calculate_attendance_percentage(65, 60))
        self.assertIsNone(calculate_attendance_percentage(-1, 60))

    def test_status_and_brackets(self) -> None:
        self.assertEqual(classify_attendance_status(75.0), "Eligible (>=75%)")
        self.assertEqual(classify_attendance_status(74.9), "Low Attendance (<75%)")
        self.assertEqual(classify_attendance_status(None), "Invalid / Missing")
        self.assertEqual(assign_attendance_bracket(55.0), "<60% (Critical)")
        self.assertEqual(attendance_shortfall(65.0), 10.0)

    def test_classes_needed_for_75(self) -> None:
        self.assertEqual(classes_needed_for_threshold(45, 60, 75.0), 0)
        # (30 + 60) / (60 + 60) = 90/120 = 75%
        self.assertEqual(classes_needed_for_threshold(30, 60, 75.0), 60)
