"""SQLite analytical views mirroring oracle_sql/04_create_views.sql."""

from __future__ import annotations

import sqlite3

SQLITE_VIEWS_SQL = """
CREATE VIEW IF NOT EXISTS VW_STUDENT_PERFORMANCE AS
SELECT
    s.student_id,
    s.student_name,
    s.department,
    s.semester,
    s.overall_percentage,
    s.final_grade,
    s.pass_status,
    a.attendance_percentage,
    a.attendance_status,
    CASE WHEN s.overall_percentage IS NOT NULL
         THEN RANK() OVER (ORDER BY s.overall_percentage DESC)
    END AS student_rank,
    CASE WHEN s.overall_percentage IS NOT NULL
         THEN DENSE_RANK() OVER (ORDER BY s.overall_percentage DESC)
    END AS student_dense_rank
FROM STUDENTS s
LEFT JOIN ATTENDANCE a ON s.student_id = a.student_id;

CREATE VIEW IF NOT EXISTS VW_LOW_ATTENDANCE_STUDENTS AS
SELECT
    s.student_id,
    s.student_name,
    s.department,
    s.semester,
    a.total_classes,
    a.attended_classes,
    a.attendance_percentage,
    a.attendance_status,
    s.overall_percentage,
    s.final_grade,
    s.pass_status
FROM STUDENTS s
JOIN ATTENDANCE a ON s.student_id = a.student_id
WHERE a.attendance_status = 'Low Attendance (<75%)'
ORDER BY a.attendance_percentage ASC, s.student_id ASC;

CREATE VIEW IF NOT EXISTS VW_SUBJECT_PERFORMANCE AS
SELECT
    m.subject,
    s.department,
    s.semester,
    COUNT(*) AS enrolled_count,
    COUNT(m.marks_obtained) AS valid_count,
    SUM(CASE WHEN m.exam_status = 'Absent' THEN 1 ELSE 0 END) AS absent_count,
    ROUND(AVG(m.marks_obtained), 2) AS avg_marks,
    MIN(m.marks_obtained) AS min_marks,
    MAX(m.marks_obtained) AS max_marks
FROM MARKS m
JOIN STUDENTS s ON m.student_id = s.student_id
GROUP BY m.subject, s.department, s.semester;

CREATE VIEW IF NOT EXISTS VW_ABSENT_STUDENT_ANALYSIS AS
SELECT
    s.student_id,
    s.student_name,
    s.department,
    s.semester,
    COUNT(*) AS absent_subject_count,
    s.final_grade,
    s.pass_status
FROM STUDENTS s
JOIN MARKS m ON s.student_id = m.student_id
WHERE m.exam_status = 'Absent'
GROUP BY s.student_id, s.student_name, s.department, s.semester, s.final_grade, s.pass_status
ORDER BY absent_subject_count DESC, s.student_id ASC;

CREATE VIEW IF NOT EXISTS VW_PASS_RATE_SUMMARY AS
SELECT
    department,
    COUNT(*) AS total_students,
    SUM(CASE WHEN pass_status != 'Absent' THEN 1 ELSE 0 END) AS appeared_students,
    SUM(CASE WHEN pass_status = 'Pass' THEN 1 ELSE 0 END) AS passed_students,
    SUM(CASE WHEN pass_status = 'Fail' THEN 1 ELSE 0 END) AS failed_students,
    SUM(CASE WHEN pass_status = 'Absent' THEN 1 ELSE 0 END) AS absent_students,
    ROUND(
        100.0 * SUM(CASE WHEN pass_status = 'Pass' THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN pass_status != 'Absent' THEN 1 ELSE 0 END), 0),
        2
    ) AS pass_rate_pct
FROM STUDENTS
GROUP BY department
ORDER BY department;

CREATE VIEW IF NOT EXISTS VW_CLASS_TOPPER AS
SELECT student_id, student_name, department, semester, overall_percentage, final_grade
FROM VW_STUDENT_PERFORMANCE
WHERE student_rank = 1;
"""


def create_sqlite_views(conn: sqlite3.Connection) -> None:
    """Create all 6 analytical views mirroring Oracle views."""
    conn.executescript(SQLITE_VIEWS_SQL)
