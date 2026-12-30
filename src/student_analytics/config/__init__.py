"""Configuration package for grading policies, schemas, and dataset paths."""

from student_analytics.config.paths import DatasetPaths
from student_analytics.config.policies import (
    DEFAULT_ATTENDANCE_POLICY,
    DEFAULT_GRADE_POLICY,
    AttendancePolicy,
    GradeBand,
    GradePolicy,
    RankingConfig,
)

__all__ = [
    "AttendancePolicy",
    "DEFAULT_ATTENDANCE_POLICY",
    "DEFAULT_GRADE_POLICY",
    "DatasetPaths",
    "GradeBand",
    "GradePolicy",
    "RankingConfig",
]
