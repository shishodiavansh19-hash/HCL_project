"""Unit tests for descriptive statistics, outliers, and linear correlation."""

import unittest

from student_analytics.analytics.correlation import linear_regression, pearson_r
from student_analytics.analytics.descriptive import describe, iqr_or_none
from student_analytics.analytics.outliers import detect_outliers, percentile


class TestAnalyticsMath(unittest.TestCase):
    def test_descriptive_and_outliers(self) -> None:
        sample = [10.0, 20.0, 30.0, 40.0, 50.0]
        summary = describe(sample)
        self.assertEqual(summary["mean"], 30.0)
        self.assertEqual(summary["median"], 30.0)
        self.assertEqual(percentile(sample, 50.0), 30.0)
        self.assertIsNotNone(iqr_or_none(sample))
        self.assertIn(200.0, detect_outliers([10.0, 11.0, 12.0, 13.0, 200.0]))

    def test_correlation_and_regression(self) -> None:
        self.assertEqual(pearson_r([1, 2, 3, 4], [2, 4, 6, 8]), 1.0)
        reg = linear_regression([1, 2, 3], [3, 5, 7])
        self.assertEqual(reg["slope"], 2.0)
        self.assertEqual(reg["intercept"], 1.0)
