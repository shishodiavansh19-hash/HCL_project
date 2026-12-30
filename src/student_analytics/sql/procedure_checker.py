"""PL/SQL stored procedure contract checker for 05_grade_procedure.sql."""

from __future__ import annotations

from pathlib import Path

from student_analytics.models.validation import ValidationReport
from student_analytics.sql.sql_parser import extract_matches


def inspect_procedures(proc_sql_path: Path | str) -> dict[str, object]:
    """Extract procedure names and custom error codes from PL/SQL script."""
    text = Path(proc_sql_path).read_text(encoding="utf-8")
    procs = [p.upper() for p in extract_matches(text, r"CREATE\s+(?:OR\s+REPLACE\s+)?PROCEDURE\s+(\w+)")]
    error_codes = sorted(set(extract_matches(text, r"RAISE_APPLICATION_ERROR\s*\(\s*(-20\d{3})")))
    return {"procedures": procs, "error_codes": error_codes}


def validate_procedures(proc_sql_path: Path | str) -> ValidationReport:
    """Verify required PL/SQL procedures and error-handling codes exist."""
    report = ValidationReport(checks_run=1)
    name = Path(proc_sql_path).name
    info = inspect_procedures(proc_sql_path)
    procs = set(info["procedures"])
    for req in ("CALCULATE_STUDENT_GRADE", "RECALCULATE_ALL_STUDENT_GRADES"):
        if req not in procs:
            report.add("MISSING_PROCEDURE", "ERROR", name, f"Missing procedure {req}")
    for code in ("-20001", "-20002", "-20003", "-20004"):
        if code not in info["error_codes"]:
            report.add("MISSING_ERROR_CODE", "WARNING", name, f"Missing ORA error code {code}")
    return report
