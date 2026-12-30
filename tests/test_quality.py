"""Unit tests for duplicate detection, marks/attendance auditors, and integrity checks."""

import unittest

from student_analytics.quality.duplicates import find_exact_duplicates
from student_analytics.quality.integrity import check_referential_integrity
from student_analytics.quality.marks_auditor import audit_cleaned_marks


class TestQuality(unittest.TestCase):
    def test_duplicate_detection(self) -> None:
        rows = [{"student_id": "S1", "subject": "Math"}, {"student_id": "S1", "subject": "Math"}]
        unique, events = find_exact_duplicates(rows, "test.csv")
        self.assertEqual(len(unique), 1)
        self.assertEqual(len(events), 1)

    def test_absent_with_marks_flagged(self) -> None:
        rows = [{"student_id": "S1", "subject": "Math", "exam_status": "Absent", "marks_obtained": "50", "maximum_marks": "100"}]
        report = audit_cleaned_marks(rows)
        self.assertFalse(report.is_valid)

    def test_duplicate_pair_flagged(self) -> None:
        rows = [
            {"student_id": "S1", "student_name": "A", "department": "CSE", "semester": "3", "subject": "Math"},
            {"student_id": "S1", "student_name": "A", "department": "CSE", "semester": "3", "subject": "Math"},
        ]
        report = check_referential_integrity(rows)
        self.assertFalse(report.is_valid)
