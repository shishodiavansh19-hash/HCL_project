"""SQLite DDL schema mirroring oracle_sql/01_create_tables.sql constraints."""

from __future__ import annotations

import sqlite3

SQLITE_SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS GRADE_POLICY (
    grade_code      TEXT PRIMARY KEY,
    min_percentage  REAL NOT NULL CHECK (min_percentage >= 0 AND min_percentage <= 100),
    max_percentage  REAL NOT NULL CHECK (max_percentage >= 0 AND max_percentage <= 100),
    pass_flag       TEXT NOT NULL CHECK (pass_flag IN ('Y', 'N')),
    description     TEXT NOT NULL,
    CHECK (min_percentage <= max_percentage)
);

CREATE TABLE IF NOT EXISTS STUDENTS (
    student_id          TEXT PRIMARY KEY,
    student_name        TEXT NOT NULL,
    department          TEXT NOT NULL CHECK (department IN ('CSE', 'ECE', 'IT', 'MECH')),
    semester            INTEGER NOT NULL CHECK (semester BETWEEN 1 AND 8),
    overall_percentage  REAL CHECK (overall_percentage IS NULL OR (overall_percentage >= 0 AND overall_percentage <= 100)),
    final_grade         TEXT CHECK (final_grade IS NULL OR final_grade IN ('A+', 'A', 'B', 'C', 'D', 'F', 'AB')),
    pass_status         TEXT CHECK (pass_status IS NULL OR pass_status IN ('Pass', 'Fail', 'Absent'))
);

CREATE TABLE IF NOT EXISTS MARKS (
    mark_id             INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id          TEXT NOT NULL REFERENCES STUDENTS(student_id) ON DELETE CASCADE,
    subject             TEXT NOT NULL,
    marks_obtained      REAL,
    maximum_marks       REAL NOT NULL DEFAULT 100 CHECK (maximum_marks > 0),
    exam_status         TEXT NOT NULL CHECK (exam_status IN ('Present', 'Absent')),
    marks_quality_flag  TEXT NOT NULL DEFAULT 'VALID'
                        CHECK (marks_quality_flag IN ('VALID', 'ABSENT', 'INVALID_MARKS_QUARANTINED', 'MISSING_MARKS_QUARANTINED')),
    UNIQUE (student_id, subject),
    CHECK (marks_obtained IS NULL OR (marks_obtained >= 0 AND marks_obtained <= maximum_marks)),
    CHECK ((exam_status = 'Absent' AND marks_obtained IS NULL) OR exam_status = 'Present')
);

CREATE TABLE IF NOT EXISTS ATTENDANCE (
    attendance_id           INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id              TEXT NOT NULL UNIQUE REFERENCES STUDENTS(student_id) ON DELETE CASCADE,
    total_classes           INTEGER NOT NULL CHECK (total_classes > 0),
    attended_classes        INTEGER CHECK (attended_classes IS NULL OR (attended_classes >= 0 AND attended_classes <= total_classes)),
    attendance_percentage   REAL CHECK (attendance_percentage IS NULL OR (attendance_percentage >= 0 AND attendance_percentage <= 100)),
    attendance_status       TEXT NOT NULL CHECK (attendance_status IN ('Eligible (>=75%)', 'Low Attendance (<75%)', 'Invalid / Missing')),
    attendance_quality_flag TEXT NOT NULL DEFAULT 'VALID'
                            CHECK (attendance_quality_flag IN ('VALID', 'RECALCULATED', 'IMPUTED', 'INVALID_ATTENDANCE_QUARANTINED', 'MISSING_ATTENDANCE_QUARANTINED'))
);

CREATE INDEX IF NOT EXISTS idx_students_dept_sem ON STUDENTS (department, semester);
CREATE INDEX IF NOT EXISTS idx_marks_subject ON MARKS (subject);
CREATE INDEX IF NOT EXISTS idx_att_pct ON ATTENDANCE (attendance_percentage);
"""


def create_sqlite_schema(conn: sqlite3.Connection) -> None:
    """Apply mirrored Oracle DDL schema to the given SQLite connection."""
    conn.executescript(SQLITE_SCHEMA_SQL)
