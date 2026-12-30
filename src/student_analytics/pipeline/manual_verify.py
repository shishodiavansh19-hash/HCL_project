"""Cross-verifier checking reports/manual_verification_20_students.csv."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.grading import calculate_grade
from student_analytics.io.cleaned_loader import load_student_summaries
from student_analytics.io.verification_loader import load_manual_verification


@dataclass(frozen=True)
class VerificationSummary:
    """Result of checking all 20 manually verified students against live dataset."""

    total_checked: int
    passed: int
    failed: int
    failures: tuple[str, ...]

    @property
    def all_passed(self) -> bool:
        return self.failed == 0 and self.total_checked > 0


def verify_manual_20_students(
    manual_csv: Path | str,
    cleaned_csv: Path | str,
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> VerificationSummary:
    """Cross-verify every student in manual_verification_20_students.csv."""
    manual_rows = load_manual_verification(manual_csv)
    summaries = {s.student_id: s for s in load_student_summaries(cleaned_csv)}
    failures: list[str] = []

    for row in manual_rows:
        student = summaries.get(row.student_id)
        if student is None:
            failures.append(f"{row.student_id}: missing from cleaned dataset")
            continue
        status = "Absent" if row.manual_grade == policy.absent_grade else "Present"
        calc = calculate_grade(row.manual_percentage, status, policy)
        if not (
            calc.grade == row.manual_grade == row.plsql_grade == row.dataset_grade == student.student_grade
        ):
            failures.append(
                f"{row.student_id}: calc={calc.grade}, manual={row.manual_grade}, "
                f"plsql={row.plsql_grade}, dataset={student.student_grade}"
            )
    passed = len(manual_rows) - len(failures)
    return VerificationSummary(len(manual_rows), passed, len(failures), tuple(failures))
