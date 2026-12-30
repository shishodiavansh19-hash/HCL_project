"""INSERT statement row-count verifier for oracle_sql/02_insert_data.sql."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from student_analytics.models.validation import ValidationReport


def count_inserts_by_table(insert_sql_path: Path | str) -> dict[str, int]:
    """Count INSERT INTO <table> statements across 02_insert_data.sql."""
    text = Path(insert_sql_path).read_text(encoding="utf-8")
    matches = re.findall(r"^\s*INSERT\s+INTO\s+(\w+)\b", text, flags=re.IGNORECASE | re.MULTILINE)
    return dict(Counter(m.upper() for m in matches))


def validate_insert_counts(
    insert_sql_path: Path | str,
    expected_students: int,
    expected_marks: int,
    expected_policy_bands: int,
) -> ValidationReport:
    """Verify SQL INSERT counts match CSV row counts and grade policy."""
    report = ValidationReport(checks_run=1)
    counts = count_inserts_by_table(insert_sql_path)
    name = Path(insert_sql_path).name
    checks = [
        ("STUDENTS", expected_students),
        ("MARKS", expected_marks),
        ("ATTENDANCE", expected_students),
        ("GRADE_POLICY", expected_policy_bands),
    ]
    for tbl, exp in checks:
        got = counts.get(tbl, 0)
        if got != exp:
            report.add("SQL_INSERT_COUNT_MISMATCH", "ERROR", name, f"{tbl}: got {got}, expected {exp}")
    return report
