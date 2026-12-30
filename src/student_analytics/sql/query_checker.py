"""Analytical query inventory checker for oracle_sql/03_analytics_queries.sql."""

from __future__ import annotations

import re
from pathlib import Path

from student_analytics.config.constants import ORACLE_EXPECTED_QUERY_COUNT
from student_analytics.models.validation import ValidationReport


def list_analytical_queries(query_sql_path: Path | str) -> list[str]:
    """Extract '-- Query N:' headers from 03_analytics_queries.sql."""
    text = Path(query_sql_path).read_text(encoding="utf-8")
    return re.findall(r"^--\s*(Query\s+\d+[^\n]*)", text, flags=re.MULTILINE)


def validate_analytical_queries(query_sql_path: Path | str) -> ValidationReport:
    """Ensure all 12 core analytical queries plus RANK/DENSE_RANK exist."""
    report = ValidationReport(checks_run=1)
    name = Path(query_sql_path).name
    queries = list_analytical_queries(query_sql_path)
    text = Path(query_sql_path).read_text(encoding="utf-8").upper()
    if len(queries) < ORACLE_EXPECTED_QUERY_COUNT:
        report.add("MISSING_QUERIES", "ERROR", name, f"Found {len(queries)} queries, expected >= {ORACLE_EXPECTED_QUERY_COUNT}")
    for keyword in ("RANK()", "DENSE_RANK()", "WITH "):
        if keyword not in text:
            report.add("MISSING_SQL_FEATURE", "WARNING", name, f"Expected keyword {keyword.strip()} in queries")
    return report
