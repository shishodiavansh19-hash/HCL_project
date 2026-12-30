"""Pipeline execution metrics tracking row counts and elapsed duration."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PipelineMetrics:
    """Summary counts captured during a cleaning pipeline run."""

    raw_marks_rows: int
    raw_attendance_rows: int
    cleaned_rows: int
    unique_students: int
    quarantine_events: int
    duplicates_removed: int
    absent_rows: int
    elapsed_ms: float
