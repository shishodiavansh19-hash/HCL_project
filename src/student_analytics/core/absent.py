"""Absent-student separation helpers ensuring AB is never conflated with F/0."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.models.mark import MarkRecord


def partition_present_absent(records: Iterable[MarkRecord]) -> tuple[list[MarkRecord], list[MarkRecord]]:
    """Split MarkRecords into (present_valid_records, absent_records)."""
    present: list[MarkRecord] = []
    absent: list[MarkRecord] = []
    for rec in records:
        if rec.is_absent:
            absent.append(rec)
        elif rec.marks_obtained is not None and rec.marks_quality_flag == "VALID":
            present.append(rec)
    return present, absent


def student_is_fully_absent(records: Iterable[MarkRecord]) -> bool:
    """Return True when a student has no valid numeric marks and at least one Absent record."""
    present, absent = partition_present_absent(records)
    return len(present) == 0 and len(absent) > 0
