"""DDL table and constraint inventory extractor for 01_create_tables.sql."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.constants import ORACLE_EXPECTED_TABLES
from student_analytics.models.validation import ValidationReport
from student_analytics.sql.sql_parser import extract_matches


def inspect_ddl(ddl_path: Path | str) -> dict[str, object]:
    """Extract tables, constraints, and indexes from Oracle DDL script."""
    text = Path(ddl_path).read_text(encoding="utf-8")
    tables = [t.upper() for t in extract_matches(text, r"CREATE\s+TABLE\s+(\w+)")]
    constraints = extract_matches(text, r"CONSTRAINT\s+(\w+)")
    indexes = extract_matches(text, r"CREATE\s+INDEX\s+(\w+)")
    return {"tables": tables, "constraints": constraints, "indexes": indexes}


def validate_ddl(ddl_path: Path | str) -> ValidationReport:
    """Verify all expected core Oracle tables and foreign keys exist."""
    report = ValidationReport(checks_run=1)
    inv = inspect_ddl(ddl_path)
    tables = set(inv["tables"])
    for tbl in ORACLE_EXPECTED_TABLES:
        if tbl not in tables:
            report.add("MISSING_ORACLE_TABLE", "ERROR", str(Path(ddl_path).name), f"Expected table {tbl} not found")
    if len(inv["constraints"]) < 10:
        report.add("LOW_CONSTRAINT_COUNT", "WARNING", str(Path(ddl_path).name), f"Only {len(inv['constraints'])} named constraints found")
    return report
