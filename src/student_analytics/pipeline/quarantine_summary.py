"""Aggregator summarizing quarantine audit events by source and issue type."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass

from student_analytics.models.quarantine import QuarantineEvent


@dataclass(frozen=True)
class QuarantineSummary:
    """Breakdown of logged data-quality anomaly and repair events."""

    total_events: int
    by_source: dict[str, int]
    by_issue_type: dict[str, int]


def summarize_quarantine_events(events: Iterable[QuarantineEvent]) -> QuarantineSummary:
    """Aggregate quarantine events into source and issue-type frequency maps."""
    items = list(events)
    return QuarantineSummary(
        total_events=len(items),
        by_source=dict(Counter(e.source_dataset for e in items).most_common()),
        by_issue_type=dict(Counter(e.issue_type for e in items).most_common()),
    )
