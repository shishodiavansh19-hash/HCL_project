"""CLI subcommand: validate datasets and Oracle SQL contracts."""

from __future__ import annotations

import argparse
import json

from student_analytics.config.paths import DatasetPaths
from student_analytics.quality.validator import DatasetValidator
from student_analytics.sql.audit import audit_oracle_sql


def run_validate(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    data_report = DatasetValidator(paths).validate_all()
    sql_report = audit_oracle_sql(paths)
    ok = data_report.is_valid and sql_report.is_valid
    if args.json:
        print(json.dumps({
            "valid": ok,
            "data_checks": data_report.checks_run,
            "data_errors": len(data_report.errors),
            "data_warnings": len(data_report.warnings),
            "sql_checks": sql_report.checks_run,
            "sql_errors": len(sql_report.errors),
            "sql_warnings": len(sql_report.warnings),
        }, indent=2))
    else:
        print(f"Data Quality : {'PASS' if data_report.is_valid else 'FAIL'} ({data_report.checks_run} checks, {len(data_report.errors)} errors, {len(data_report.warnings)} warnings)")
        print(f"Oracle SQL   : {'PASS' if sql_report.is_valid else 'FAIL'} ({sql_report.checks_run} checks, {len(sql_report.errors)} errors, {len(sql_report.warnings)} warnings)")
    return 0 if ok else 1


def register_validate(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("validate", help="Validate CSV datasets and Oracle SQL scripts")
    p.set_defaults(func=run_validate)
