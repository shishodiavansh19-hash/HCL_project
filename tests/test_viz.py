"""Unit and smoke tests for SVG chart generators and HTML dashboard."""

import unittest

from student_analytics.analytics.attendance_impact import analyze_attendance_brackets
from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.subjects import analyze_subjects
from student_analytics.core.distribution import grade_distribution
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.reporting.html_dashboard import render_dashboard_html
from student_analytics.viz.bracket_chart import render_attendance_brackets_svg
from student_analytics.viz.department_chart import render_department_bar_svg
from student_analytics.viz.grade_chart import render_grade_distribution_svg
from student_analytics.viz.scatter_chart import render_attendance_vs_marks_svg
from student_analytics.viz.subject_chart import render_subject_difficulty_svg
from tests.helpers import PATHS


class TestViz(unittest.TestCase):
    def test_all_svgs_and_dashboard_render(self) -> None:
        students = load_student_summaries(PATHS.cleaned_data_csv)
        marks = load_cleaned_marks(PATHS.cleaned_data_csv)
        for svg in (
            render_department_bar_svg(analyze_departments(students)),
            render_grade_distribution_svg(grade_distribution(s.student_grade for s in students)),
            render_attendance_vs_marks_svg(students),
            render_subject_difficulty_svg(analyze_subjects(marks), 10),
            render_attendance_brackets_svg(analyze_attendance_brackets(students)),
        ):
            self.assertTrue(svg.startswith("<svg"))
            self.assertIn("</svg>", svg)
        html = render_dashboard_html(PATHS)
        self.assertIn("Student Performance &amp; Attendance Dashboard", html)
        self.assertIn("STU1001", html)
