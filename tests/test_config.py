"""Unit tests for GradeBand, GradePolicy, catalog, and JSON config loader."""

import unittest

from student_analytics.config.catalog import department_color, department_label
from student_analytics.config.loader import load_config
from student_analytics.config.policies import DEFAULT_ATTENDANCE_POLICY, DEFAULT_GRADE_POLICY, GradeBand, GradePolicy
from tests.helpers import PATHS


class TestConfig(unittest.TestCase):
    def test_default_policy_lookup_boundaries(self) -> None:
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(100.0).grade_code, "A+")
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(90.0).grade_code, "A+")
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(89.99).grade_code, "A")
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(40.0).grade_code, "D")
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(39.99).grade_code, "F")
        self.assertEqual(DEFAULT_GRADE_POLICY.lookup(0.0).grade_code, "F")

    def test_invalid_band_rejected(self) -> None:
        with self.assertRaises(ValueError):
            GradeBand("X", 80.0, 70.0, True, 5.0, "Broken")

    def test_duplicate_grade_code_rejected(self) -> None:
        with self.assertRaises(ValueError):
            GradePolicy((GradeBand("A", 80, 100, True, 9, ""), GradeBand("A", 60, 79, True, 8, "")))

    def test_load_default_json_config(self) -> None:
        cfg = load_config(PATHS.default_config_json)
        self.assertEqual(len(cfg.grade_policy.bands), 6)
        self.assertEqual(cfg.attendance_policy.eligibility_threshold, DEFAULT_ATTENDANCE_POLICY.eligibility_threshold)

    def test_catalog_helpers(self) -> None:
        self.assertIn("Computer Science", department_label("CSE"))
        self.assertTrue(department_color("ECE").startswith("#"))
