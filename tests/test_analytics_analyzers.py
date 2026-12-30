"""Integration tests for department, semester, subject, absent, and risk analyzers."""

import unittest

from student_analytics.analytics.absent_impact import analyze_absent_impact
from student_analytics.analytics.attendance_impact import analyze_attendance_brackets
from student_analytics.analytics.bundle import build_analytics_bundle
from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.risk_scoring import assess_all_students
from student_analytics.analytics.semester import analyze_semesters
from student_analytics.analytics.subjects import analyze_subjects
from student_analytics.analytics.transcript import build_student_transcript
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from tests.helpers import PATHS


class TestAnalyzers(unittest.TestCase):
    def setUp(self) -> None:
        self.students = load_student_summaries(PATHS.cleaned_data_csv)
        self.marks = load_cleaned_marks(PATHS.cleaned_data_csv)

    def test_departments_and_semesters(self) -> None:
        depts = analyze_departments(self.students)
        sems = analyze_semesters(self.students)
        self.assertEqual(len(depts), 4)
        self.assertEqual(len(sems), 2)

    def test_subjects_absent_and_brackets(self) -> None:
        self.assertGreater(len(analyze_subjects(self.marks)), 30)
        impact = analyze_absent_impact(self.marks)
        self.assertGreater(impact["mean_distortion_pts"], 0)
        self.assertEqual(len(analyze_attendance_brackets(self.students)), 4)

    def test_risk_transcript_and_bundle(self) -> None:
        risks = assess_all_students(self.students)
        self.assertEqual(len(risks), 120)
        self.assertGreaterEqual(risks[0].risk_score, risks[-1].risk_score)
        tx = build_student_transcript("STU1001", self.students, self.marks)
        self.assertEqual(tx["student_grade"], "A+")
        bundle = build_analytics_bundle(PATHS)
        self.assertIn("executive_kpis", bundle)
