"""Domain exception hierarchy mirroring PL/SQL validation error semantics."""

from __future__ import annotations


class AnalyticsError(Exception):
    """Base exception for all student_analytics errors."""


class ConfigError(AnalyticsError):
    """Raised when configuration loading or validation fails."""


class SchemaValidationError(AnalyticsError):
    """Raised when a CSV file is missing required columns or malformed."""


class InvalidMarksError(AnalyticsError):
    """Raised for marks outside [0, maximum_marks] (mirrors ORA-20003)."""


class InvalidExamStatusError(AnalyticsError):
    """Raised for unrecognized exam_status values (mirrors ORA-20002)."""


class StudentNotFoundError(AnalyticsError):
    """Raised when a student_id does not exist (mirrors ORA-20001)."""


class GradePolicyError(AnalyticsError):
    """Raised when no grade rule matches a percentage (mirrors ORA-20004)."""


class SqlIntegrityError(AnalyticsError):
    """Raised when Oracle SQL static verification detects a contract issue."""
