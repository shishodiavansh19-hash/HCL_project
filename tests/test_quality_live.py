"""Integration test confirming live repository datasets pass DatasetValidator."""

import unittest

from student_analytics.quality.validator import DatasetValidator
from tests.helpers import PATHS


class TestLiveQuality(unittest.TestCase):
    def test_repository_datasets_valid(self) -> None:
        report = DatasetValidator(PATHS).validate_all()
        self.assertTrue(report.is_valid, msg=str(report.errors))
        self.assertEqual(len(report.errors), 0)
