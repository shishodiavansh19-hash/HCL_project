"""SQLite view execution benchmark utility."""

from __future__ import annotations

import time
from pathlib import Path

from student_analytics.config.constants import ORACLE_EXPECTED_VIEWS
from student_analytics.sql.sqlite_loader import load_mirror_database
from student_analytics.sql.sqlite_views import create_sqlite_views


def benchmark_views(cleaned_csv: Path | str, iterations: int = 5) -> dict[str, float]:
    """Measure mean query time (milliseconds) for each mirrored SQLite view."""
    conn = load_mirror_database(cleaned_csv)
    create_sqlite_views(conn)
    timings: dict[str, float] = {}
    try:
        for view in ORACLE_EXPECTED_VIEWS:
            start = time.perf_counter()
            for _ in range(iterations):
                conn.execute(f"SELECT * FROM {view}").fetchall()
            elapsed = (time.perf_counter() - start) * 1000.0 / iterations
            timings[view] = round(elapsed, 3)
    finally:
        conn.close()
    return timings
