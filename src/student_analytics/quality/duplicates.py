"""Exact duplicate row detector emitting audit QuarantineEvent objects."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.models.quarantine import QuarantineEvent


def find_exact_duplicates(
    rows: Iterable[dict[str, str]],
    source_name: str,
    key_fields: tuple[str, ...] | None = None,
) -> tuple[list[dict[str, str]], list[QuarantineEvent]]:
    """Deduplicate rows preserving first occurrence and logging QuarantineEvents."""
    seen: set[tuple[str, ...]] = set()
    unique: list[dict[str, str]] = []
    events: list[QuarantineEvent] = []
    for row in rows:
        cols = key_fields or tuple(sorted(row.keys()))
        signature = tuple((row.get(c) or "").strip() for c in cols)
        if signature in seen:
            events.append(
                QuarantineEvent(
                    source_dataset=source_name,
                    student_id=(row.get("student_id") or "").strip(),
                    subject=(row.get("subject") or "ALL").strip(),
                    raw_value=f"duplicate_key={signature[0] if signature else ''}",
                    issue_type="EXACT_DUPLICATE_ROW",
                    action_taken="Removed exact duplicate keeping first occurrence",
                )
            )
        else:
            seen.add(signature)
            unique.append(row)
    return unique, events
