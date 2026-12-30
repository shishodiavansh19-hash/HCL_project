"""Typed CSV reader helpers with header validation and safe numeric parsing."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Sequence

from student_analytics.errors import SchemaValidationError


def parse_optional_float(value: str | None) -> float | None:
    """Parse string into float, treating blank/null tokens as None."""
    if value is None:
        return None
    cleaned = value.strip()
    if cleaned == "" or cleaned.lower() in {"nan", "null", "none", "na", "n/a", "-"}:
        return None
    return float(cleaned)


def parse_optional_int(value: str | None) -> int | None:
    """Parse integer (including integer-like floats like '58.0') or return None."""
    parsed = parse_optional_float(value)
    if parsed is None:
        return None
    return int(round(parsed))


def read_csv_dicts(
    path: Path | str,
    required_columns: Sequence[str] | None = None,
) -> list[dict[str, str]]:
    """Read UTF-8 CSV file into a list of dicts and verify required columns."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if required_columns:
            missing = [col for col in required_columns if col not in headers]
            if missing:
                raise SchemaValidationError(
                    f"{csv_path.name} missing required columns: {missing}"
                )
        return list(reader)
