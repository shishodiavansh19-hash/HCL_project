"""Parity checker comparing SQLite mirror view outputs vs Python/CSV metrics."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from student_analytics.analytics.department import analyze_departments
from student_analytics.core.toppers import class_toppers
from student_analytics.io.cleaned_loader import load_student_summaries
from student_analytics.sql.sqlite_loader import load_mirror_database
from student_analytics.sql.sqlite_views import create_sqlite_views


@dataclass(frozen=True)
class ParityCheckResult:
    """Summary of SQLite-vs-Python parity checks."""

    checks_passed: int
    checks_failed: int
    failures: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return self.checks_failed == 0


def check_sqlite_csv_parity(cleaned_csv: Path | str) -> ParityCheckResult:
    """Compare all SQLite analytical views against Python CSV calculations."""
    students = load_student_summaries(cleaned_csv)
    conn = load_mirror_database(cleaned_csv)
    create_sqlite_views(conn)
    passed = 0
    failures: list[str] = []

    try:
        # 1. Row count check
        s_cnt = conn.execute("SELECT COUNT(*) FROM STUDENTS").fetchone()[0]
        if s_cnt == len(students):
            passed += 1
        else:
            failures.append(f"STUDENTS count mismatch: db={s_cnt} csv={len(students)}")

        # 2. Low attendance view check
        low_db = {r[0] for r in conn.execute("SELECT student_id FROM VW_LOW_ATTENDANCE_STUDENTS").fetchall()}
        low_py = {s.student_id for s in students if s.is_low_attendance}
        if low_db == low_py:
            passed += 1
        else:
            failures.append(f"Low attendance mismatch: diff={low_db ^ low_py}")

        # 3. Pass rate summary per department
        py_depts = {d.department: d.pass_rate for d in analyze_departments(students)}
        for row in conn.execute("SELECT department, pass_rate_pct FROM VW_PASS_RATE_SUMMARY").fetchall():
            if row[1] == py_depts.get(row[0]):
                passed += 1
            else:
                failures.append(f"Pass rate {row[0]}: db={row[1]} py={py_depts.get(row[0])}")

        # 4. Class topper tie-preserving check
        top_db = {r[0] for r in conn.execute("SELECT student_id FROM VW_CLASS_TOPPER").fetchall()}
        top_py = {s.student_id for s in class_toppers(students)}
        if top_db == top_py:
            passed += 1
        else:
            failures.append(f"Topper mismatch: db={top_db} py={top_py}")

        # 5. Rank and dense_rank check
        py_ranks = {s.student_id: (s.student_rank, s.student_dense_rank) for s in students}
        rank_diffs = []
        for row in conn.execute("SELECT student_id, student_rank, student_dense_rank FROM VW_STUDENT_PERFORMANCE").fetchall():
            if (row[1], row[2]) != py_ranks.get(row[0]):
                rank_diffs.append(row[0])
        if not rank_diffs:
            passed += 1
        else:
            failures.append(f"Rank mismatch for students: {rank_diffs[:5]}")
    finally:
        conn.close()

    return ParityCheckResult(passed, len(failures), tuple(failures))
