"""Unit and integration tests for cleaning pipeline, normalization, and reconciliation."""

import unittest

from student_analytics.pipeline.manual_verify import verify_manual_20_students
from student_analytics.pipeline.normalize import normalize_department, normalize_name, normalize_subject
from student_analytics.pipeline.reconcile import reconcile_against_cleaned_csv
from student_analytics.pipeline.runner import PipelineRunner
from tests.helpers import PATHS


class TestPipeline(unittest.TestCase):
    def test_normalizers(self) -> None:
        self.assertEqual(normalize_name("  sai   saxena "), "Sai Saxena")
        self.assertEqual(normalize_department("computer science"), "CSE")
        self.assertEqual(normalize_subject("Data   Structures"), "Data Structures")

    def test_end_to_end_pipeline_reconciles(self) -> None:
        output = PipelineRunner(PATHS).run()
        self.assertEqual(output.metrics.cleaned_rows, 600)
        self.assertEqual(output.metrics.unique_students, 120)
        recon = reconcile_against_cleaned_csv(output.cleaned_rows, str(PATHS.cleaned_data_csv))
        self.assertTrue(recon.is_reconciled, msg=str(recon.grade_mismatches))

    def test_manual_20_verification_passes(self) -> None:
        summary = verify_manual_20_students(PATHS.manual_verification_csv, PATHS.cleaned_data_csv)
        self.assertTrue(summary.all_passed, msg=str(summary.failures))
        self.assertEqual(summary.passed, 20)
