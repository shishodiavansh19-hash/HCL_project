"""Data-quality quarantine audit event model."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QuarantineEvent:
    """Single logged anomaly or repair event from data cleaning."""

    source_dataset: str
    student_id: str
    subject: str
    raw_value: str
    issue_type: str
    action_taken: str

    def to_row(self) -> dict[str, str]:
        return {
            "source_dataset": self.source_dataset,
            "student_id": self.student_id,
            "subject": self.subject,
            "raw_value": self.raw_value,
            "issue_type": self.issue_type,
            "action_taken": self.action_taken,
        }
