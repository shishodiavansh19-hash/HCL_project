"""Deterministic CSV writer preserving column order and LF line endings."""

from __future__ import annotations

import csv
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path


def write_csv_dicts(
    path: Path | str,
    rows: Iterable[Mapping[str, object]],
    fieldnames: Sequence[str],
) -> int:
    """Write rows to UTF-8 CSV using explicit fieldnames. Returns number of rows written."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with out_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(fieldnames),
            lineterminator="\n",
            extrasaction="ignore",
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
            count += 1
    return count
