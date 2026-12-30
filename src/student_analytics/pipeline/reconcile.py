"""Reconciliation comparing freshly computed pipeline output vs committed CSV."""

from __future__ import annotations

from dataclasses import dataclass

from student_analytics.io.cleaned_loader import load_cleaned_rows


@dataclass(frozen=True)
class ReconciliationResult:
    """Comparison summary between two cleaned dataset representations."""

    expected_rows: int
    actual_rows: int
    student_count_match: bool
    grade_mismatches: list[str]
    absent_count_match: bool

    @property
    def is_reconciled(self) -> bool:
        return (
            self.expected_rows == self.actual_rows
            and self.student_count_match
            and self.absent_count_match
            and not self.grade_mismatches
        )


def reconcile_against_cleaned_csv(
    computed_rows: list[dict[str, object]],
    cleaned_csv_path: str,
) -> ReconciliationResult:
    """Compare pipeline output rows against committed cleaned_student_data.csv."""
    committed = load_cleaned_rows(cleaned_csv_path)
    committed_grades = {r["student_id"]: r["student_grade"] for r in committed}
    computed_grades = {str(r["student_id"]): str(r["student_grade"]) for r in computed_rows}

    mismatches = [
        f"{sid}: computed={computed_grades.get(sid)} vs committed={committed_grades[sid]}"
        for sid in sorted(committed_grades)
        if computed_grades.get(sid) != committed_grades[sid]
    ]
    return ReconciliationResult(
        expected_rows=len(committed),
        actual_rows=len(computed_rows),
        student_count_match=len(committed_grades) == len(computed_grades),
        grade_mismatches=mismatches,
        absent_count_match=(
            sum(1 for r in committed if r["exam_status"] == "Absent")
            == sum(1 for r in computed_rows if r["exam_status"] == "Absent")
        ),
    )
