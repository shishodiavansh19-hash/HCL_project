"""Student-level aggregation, grade assignment, and ranking enrichment."""

from __future__ import annotations

from collections import defaultdict

from student_analytics.config.policies import DEFAULT_GRADE_POLICY, GradePolicy
from student_analytics.core.grading import calculate_grade
from student_analytics.core.ranking import compute_ranks
from student_analytics.core.rounding import round_half_up


def enrich_with_grades_and_ranks(
    merged_rows: list[dict[str, object]],
    policy: GradePolicy = DEFAULT_GRADE_POLICY,
) -> list[dict[str, object]]:
    """Impute peer metadata, compute overall student %, grade, and RANK/DENSE_RANK."""
    by_student: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in merged_rows:
        by_student[str(row["student_id"])].append(row)

    # Backfill student_name / department if a peer row has the valid value.
    for rows in by_student.values():
        best_name = next((str(r["student_name"]) for r in rows if r["student_name"] != "Unknown"), "Unknown")
        best_dept = next((str(r["department"]) for r in rows if r["department"] != "UNKNOWN"), "UNKNOWN")
        for r in rows:
            if r["student_name"] == "Unknown":
                r["student_name"] = best_name
            if r["department"] == "UNKNOWN":
                r["department"] = best_dept

    student_pcts: dict[str, float | None] = {}
    student_grades: dict[str, tuple[str, str]] = {}
    for sid, rows in by_student.items():
        valid_pcts = [
            float(r["subject_percentage"])
            for r in rows
            if r["marks_quality_flag"] == "VALID" and r["subject_percentage"] is not None
        ]
        if valid_pcts:
            pct = round_half_up(sum(valid_pcts) / len(valid_pcts), 2)
            res = calculate_grade(pct, "Present", policy)
            student_pcts[sid] = pct
            student_grades[sid] = (res.grade, res.pass_status)
        else:
            res = calculate_grade(None, "Absent", policy)
            student_pcts[sid] = None
            student_grades[sid] = (res.grade, res.pass_status)

    ranks = compute_ranks(list(student_pcts.items()))
    enriched: list[dict[str, object]] = []
    for row in merged_rows:
        sid = str(row["student_id"])
        grade, pass_status = student_grades[sid]
        rnk, dense_rnk = ranks[sid]
        enriched.append(
            {
                **row,
                "student_overall_percentage": student_pcts[sid],
                "student_grade": grade,
                "student_pass_status": pass_status,
                "student_rank": rnk,
                "student_dense_rank": dense_rnk,
            }
        )
    return enriched
