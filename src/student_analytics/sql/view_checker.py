"""Oracle view definition checker for oracle_sql/04_create_views.sql."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.constants import ORACLE_EXPECTED_VIEWS
from student_analytics.models.validation import ValidationReport
from student_analytics.sql.sql_parser import extract_matches


def list_views(views_sql_path: Path | str) -> list[str]:
    """Extract CREATE OR REPLACE VIEW names from SQL file."""
    text = Path(views_sql_path).read_text(encoding="utf-8")
    return [v.upper() for v in extract_matches(text, r"CREATE\s+(?:OR\s+REPLACE\s+)?VIEW\s+(\w+)")]


def validate_views(views_sql_path: Path | str) -> ValidationReport:
    """Verify all 6 documented Oracle views are defined."""
    report = ValidationReport(checks_run=1)
    name = Path(views_sql_path).name
    found = set(list_views(views_sql_path))
    for expected in ORACLE_EXPECTED_VIEWS:
        if expected not in found:
            report.add("MISSING_ORACLE_VIEW", "ERROR", name, f"Missing expected view {expected}")
    return report
