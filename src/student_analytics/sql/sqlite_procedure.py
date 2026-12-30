"""SQLite Python mirror of PL/SQL CALCULATE_STUDENT_GRADE and batch job."""

from __future__ import annotations

import sqlite3

from student_analytics.core.rounding import round_half_up
from student_analytics.errors import InvalidExamStatusError, InvalidMarksError, StudentNotFoundError


def calculate_student_grade_db(
    conn: sqlite3.Connection,
    student_id: str,
    marks_percentage: float | None,
    exam_status: str = "Present",
) -> str:
    """Mirror PL/SQL CALCULATE_STUDENT_GRADE against SQLite GRADE_POLICY table."""
    exists = conn.execute("SELECT COUNT(*) FROM STUDENTS WHERE student_id = ?", (student_id,)).fetchone()[0]
    if exists == 0:
        raise StudentNotFoundError(f'Student ID "{student_id}" does not exist in STUDENTS.')
    norm = (exam_status or "Present").strip().title()
    if norm not in ("Present", "Absent"):
        raise InvalidExamStatusError(f'Invalid exam_status "{exam_status}". Expected Present or Absent.')
    if norm == "Absent":
        conn.execute(
            "UPDATE STUDENTS SET overall_percentage = NULL, final_grade = 'AB', pass_status = 'Absent' WHERE student_id = ?",
            (student_id,),
        )
        conn.commit()
        return "AB"
    if marks_percentage is None or marks_percentage < 0 or marks_percentage > 100:
        raise InvalidMarksError(f"Invalid marks percentage ({marks_percentage}). Must be between 0 and 100.")
    rounded = round_half_up(marks_percentage, 2)
    row = conn.execute(
        "SELECT grade_code, pass_flag FROM GRADE_POLICY WHERE ? >= min_percentage ORDER BY min_percentage DESC LIMIT 1",
        (rounded,),
    ).fetchone()
    grade_code, pass_flag = row[0], row[1]
    pass_status = "Pass" if pass_flag == "Y" else "Fail"
    conn.execute(
        "UPDATE STUDENTS SET overall_percentage = ?, final_grade = ?, pass_status = ? WHERE student_id = ?",
        (rounded, grade_code, pass_status, student_id),
    )
    conn.commit()
    return str(grade_code)


def recalculate_all_grades_db(conn: sqlite3.Connection) -> int:
    """Mirror PL/SQL RECALCULATE_ALL_STUDENT_GRADES across all students."""
    rows = conn.execute(
        """
        SELECT s.student_id,
               COUNT(m.marks_obtained) AS valid_count,
               AVG(CASE WHEN m.marks_obtained IS NOT NULL THEN (m.marks_obtained / m.maximum_marks) * 100.0 END) AS avg_pct
        FROM STUDENTS s
        LEFT JOIN MARKS m ON s.student_id = m.student_id
        GROUP BY s.student_id
        ORDER BY s.student_id
        """
    ).fetchall()
    for r in rows:
        if r[1] == 0:
            calculate_student_grade_db(conn, r[0], None, "Absent")
        else:
            calculate_student_grade_db(conn, r[0], float(r[2]), "Present")
    return len(rows)
