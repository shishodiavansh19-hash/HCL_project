"""Loader for quarantined_records.csv audit trail."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.schemas import QUARANTINE_COLUMNS
from student_analytics.io.csv_reader import read_csv_dicts
from student_analytics.models.quarantine import QuarantineEvent


def load_quarantine_events(path: Path | str) -> list[QuarantineEvent]:
    """Load quarantined_records.csv into typed QuarantineEvent records."""
    rows = read_csv_dicts(path, required_columns=QUARANTINE_COLUMNS)
    return [
        QuarantineEvent(
            source_dataset=r["source_dataset"].strip(),
            student_id=r["student_id"].strip(),
            subject=r["subject"].strip(),
            raw_value=r["raw_value"].strip(),
            issue_type=r["issue_type"].strip(),
            action_taken=r["action_taken"].strip(),
        )
        for r in rows
    ]
