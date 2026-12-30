"""Shared test fixture factories and repository path helpers."""

from __future__ import annotations

from pathlib import Path

from student_analytics.config.paths import DatasetPaths
from student_analytics.models.mark import MarkRecord
from student_analytics.models.student import StudentSummary

REPO_ROOT = Path(__file__).resolve().parents[1]
PATHS = DatasetPaths.from_root(REPO_ROOT)


def make_student(
    student_id: str = "STU9001",
    name: str = "Test Student",
    department: str = "CSE",
    semester: int = 3,
    overall_percentage: float | None = 82.0,
    grade: str = "A",
    pass_status: str = "Pass",
    rank: int | None = 1,
    dense_rank: int | None = 1,
    total_classes: int = 60,
    attended_classes: float | None = 50.0,
    attendance_percentage: float | None = 83.33,
    attendance_status: str = "Eligible (>=75%)",
    absent_subjects: int = 0,
    total_subjects: int = 5,
) -> StudentSummary:
    return StudentSummary(
        student_id=student_id,
        student_name=name,
        department=department,
        semester=semester,
        valid_subjects=total_subjects - absent_subjects,
        absent_subjects=absent_subjects,
        total_subjects=total_subjects,
        overall_percentage=overall_percentage,
        student_grade=grade,
        student_pass_status=pass_status,
        student_rank=rank,
        student_dense_rank=dense_rank,
        total_classes=total_classes,
        attended_classes=attended_classes,
        attendance_percentage=attendance_percentage,
        attendance_status=attendance_status,
    )


def make_mark(
    student_id: str = "STU9001",
    subject: str = "Data Structures",
    marks_obtained: float | None = 85.0,
    maximum_marks: float = 100.0,
    exam_status: str = "Present",
    quality_flag: str = "VALID",
    department: str = "CSE",
    semester: int = 3,
) -> MarkRecord:
    return MarkRecord(
        student_id=student_id,
        student_name="Test Student",
        department=department,
        semester=semester,
        subject=subject,
        marks_obtained=marks_obtained,
        maximum_marks=maximum_marks,
        exam_status=exam_status,
        marks_quality_flag=quality_flag,
        subject_percentage=None if marks_obtained is None else round((marks_obtained / maximum_marks) * 100.0, 2),
    )
