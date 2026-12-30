"""Typed immutable domain models for marks, attendance, quality, and analytics."""

from student_analytics.models.attendance import AttendanceRecord
from student_analytics.models.department_kpi import AttendanceBracketStats, SemesterStats
from student_analytics.models.mark import MarkRecord
from student_analytics.models.metrics import PipelineMetrics
from student_analytics.models.quarantine import QuarantineEvent
from student_analytics.models.risk import RiskAssessment
from student_analytics.models.stats import DepartmentStats, SubjectStats
from student_analytics.models.student import StudentSummary
from student_analytics.models.validation import ValidationIssue, ValidationReport

__all__ = [
    "AttendanceBracketStats",
    "AttendanceRecord",
    "DepartmentStats",
    "MarkRecord",
    "PipelineMetrics",
    "QuarantineEvent",
    "RiskAssessment",
    "SemesterStats",
    "StudentSummary",
    "SubjectStats",
    "ValidationIssue",
    "ValidationReport",
]
