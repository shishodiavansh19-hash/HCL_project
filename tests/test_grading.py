"""Unit tests for rounding, grade calculation, absent separation, GPA, and simulator."""

import unittest

from student_analytics.core.absent import partition_present_absent, student_is_fully_absent
from student_analytics.core.distribution import grade_distribution, grade_shares
from student_analytics.core.gpa import compute_student_gpa
from student_analytics.core.grading import calculate_grade
from student_analytics.core.rounding import round_half_up
from student_analytics.core.simulator import marks_needed_for_grade, simulate_score_change
from student_analytics.errors import InvalidExamStatusError, InvalidMarksError
from tests.helpers import make_mark


class TestGrading(unittest.TestCase):
    def test_round_half_up(self) -> None:
        self.assertEqual(round_half_up(2.345, 2), 2.35)
        self.assertEqual(round_half_up(89.995, 2), 90.0)

    def test_calculate_grade_bands_and_errors(self) -> None:
        self.assertEqual(calculate_grade(90.0).grade, "A+")
        self.assertEqual(calculate_grade(80.0).grade, "A")
        self.assertEqual(calculate_grade(70.0).grade, "B")
        self.assertEqual(calculate_grade(60.0).grade, "C")
        self.assertEqual(calculate_grade(40.0).grade, "D")
        self.assertEqual(calculate_grade(39.99).grade, "F")
        self.assertEqual(calculate_grade(None, "Absent").grade, "AB")
        with self.assertRaises(InvalidMarksError):
            calculate_grade(105.0)
        with self.assertRaises(InvalidMarksError):
            calculate_grade(-1.0)
        with self.assertRaises(InvalidExamStatusError):
            calculate_grade(70.0, "Maybe")

    def test_absent_partition_and_gpa(self) -> None:
        marks = [make_mark(marks_obtained=None, exam_status="Absent", quality_flag="ABSENT")]
        present, absent = partition_present_absent(marks)
        self.assertEqual(len(present), 0)
        self.assertEqual(len(absent), 1)
        self.assertTrue(student_is_fully_absent(marks))
        self.assertEqual(compute_student_gpa([95.0, 85.0, None]), 9.5)

    def test_distribution_and_simulator(self) -> None:
        dist = grade_distribution(["A+", "A", "A", "F"])
        self.assertEqual(dist["A"], 2)
        self.assertEqual(grade_shares(["A", "F"])["A"], 50.0)
        sim = simulate_score_change([78.0, 78.0], 5.0)
        self.assertTrue(sim.grade_changed)
        self.assertEqual(sim.simulated_grade, "A")
        self.assertEqual(marks_needed_for_grade([70.0, 70.0], 2, "A"), 90.0)
