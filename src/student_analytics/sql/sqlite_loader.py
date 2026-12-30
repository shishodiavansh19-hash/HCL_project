"""Populate SQLite mirror database directly from cleaned CSV and GradePolicy."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.sql.sqlite_schema import create_sqlite_schema


def load_mirror_database(
    cleaned_csv: Path | str,
    db_path: str = ":memory:",
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> sqlite3.Connection:
    """Create and populate SQLite mirror database returning open connection."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    create_sqlite_schema(conn)

    conn.executemany(
        "INSERT INTO GRADE_POLICY (grade_code, min_percentage, max_percentage, pass_flag, description) VALUES (?, ?, ?, ?, ?)",
        [(b.grade_code, b.min_percentage, b.max_percentage, "Y" if b.pass_flag else "N", b.description) for b in policy.bands],
    )

    students = load_student_summaries(cleaned_csv)
    conn.executemany(
        "INSERT INTO STUDENTS (student_id, student_name, department, semester, overall_percentage, final_grade, pass_status) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [(s.student_id, s.student_name, s.department, s.semester, s.overall_percentage, s.student_grade, s.student_pass_status) for s in students],
    )
    conn.executemany(
        "INSERT INTO ATTENDANCE (student_id, total_classes, attended_classes, attendance_percentage, attendance_status, attendance_quality_flag) VALUES (?, ?, ?, ?, ?, ?)",
        [(s.student_id, s.total_classes or 60, int(s.attended_classes) if s.attended_classes is not None else None, s.attendance_percentage, s.attendance_status, s.attendance_quality_flag) for s in students],
    )

    marks = load_cleaned_marks(cleaned_csv)
    conn.executemany(
        "INSERT INTO MARKS (student_id, subject, marks_obtained, maximum_marks, exam_status, marks_quality_flag) VALUES (?, ?, ?, ?, ?, ?)",
        [(m.student_id, m.subject, m.marks_obtained, m.maximum_marks, m.exam_status, m.marks_quality_flag) for m in marks],
    )
    conn.commit()
    return conn
