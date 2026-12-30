"""CLI subcommand: dry-run cleaning pipeline and reconciliation check."""

from __future__ import annotations

import argparse
import json

from student_analytics.config.paths import DatasetPaths
from student_analytics.pipeline.reconcile import reconcile_against_cleaned_csv
from student_analytics.pipeline.runner import PipelineRunner


def run_pipeline(args: argparse.Namespace) -> int:
    paths = DatasetPaths.from_root(args.root)
    output = PipelineRunner(paths).run()
    recon = reconcile_against_cleaned_csv(output.cleaned_rows, str(paths.cleaned_data_csv))
    if args.json:
        print(json.dumps({
            "metrics": output.metrics.__dict__,
            "reconciled": recon.is_reconciled,
            "grade_mismatches": recon.grade_mismatches,
        }, indent=2))
    else:
        m = output.metrics
        print(f"Raw rows: marks={m.raw_marks_rows}, attendance={m.raw_attendance_rows}")
        print(f"Cleaned : {m.cleaned_rows} rows across {m.unique_students} students ({m.absent_rows} absent rows)")
        print(f"Audit   : {m.quarantine_events} quarantine events ({m.duplicates_removed} duplicates removed) in {m.elapsed_ms:.1f} ms")
        print(f"Reconcile vs committed CSV: {'PASS' if recon.is_reconciled else 'DIFF'} ({len(recon.grade_mismatches)} grade mismatches)")
    return 0 if recon.is_reconciled else 1


def register_pipeline(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("pipeline", help="Run dry-run cleaning pipeline and reconcile vs cleaned CSV")
    p.set_defaults(func=run_pipeline)
