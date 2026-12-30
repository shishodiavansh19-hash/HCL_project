"""CLI subcommand: verify 20-student manual checks and SQLite parity."""

from __future__ import annotations

import argparse
import json

from student_analytics.config.paths import DatasetPaths
from student_analytics.pipeline.manual_verify import verify_manual_20_students
from student_analytics.sql.parity import check_sqlite_csv_parity


def run_verify(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    manual = verify_manual_20_students(paths.manual_verification_csv, paths.cleaned_data_csv)
    parity = check_sqlite_csv_parity(paths.cleaned_data_csv)
    ok = manual.all_passed and parity.ok
    if args.json:
        print(json.dumps({
            "ok": ok,
            "manual_20": {"passed": manual.passed, "failed": manual.failed},
            "sqlite_parity": {"passed": parity.checks_passed, "failed": parity.checks_failed},
        }, indent=2))
    else:
        print(f"Manual 20-Student Check : {manual.passed}/{manual.total_checked} PASS")
        print(f"SQLite View Parity      : {parity.checks_passed} PASS, {parity.checks_failed} FAIL")
    return 0 if ok else 1


def register_verify(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("verify", help="Run 20-student verification and SQLite parity checks")
    p.set_defaults(func=run_verify)
