"""Integration tests verifying loaders against live repository CSV files."""

import unittest

from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.io.low_attendance_loader import load_low_attendance_report
from student_analytics.io.quarantine_loader import load_quarantine_events
from student_analytics.io.raw_loaders import load_raw_attendance, load_raw_marks
from student_analytics.io.verification_loader import load_manual_verification
from tests.helpers import PATHS


class TestDatasetLoaders(unittest.TestCase):
    def test_live_dataset_counts(self) -> None:
        self.assertEqual(len(load_raw_marks(PATHS.raw_marks_csv)), 605)
        self.assertEqual(len(load_raw_attendance(PATHS.raw_attendance_csv)), 124)
        self.assertEqual(len(load_cleaned_marks(PATHS.cleaned_data_csv)), 600)
        self.assertEqual(len(load_student_summaries(PATHS.cleaned_data_csv)), 120)
        self.assertEqual(len(load_quarantine_events(PATHS.quarantined_csv)), 34)
        self.assertEqual(len(load_manual_verification(PATHS.manual_verification_csv)), 20)
        self.assertEqual(len(load_low_attendance_report(PATHS.low_attendance_csv)), 19)
