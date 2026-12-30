"""End-to-end PipelineRunner executing raw cleaning through enrichment."""

from __future__ import annotations

import time
from dataclasses import dataclass

from student_analytics.config.paths import DatasetPaths
from student_analytics.config.policies import (
    DEFAULT_ATTENDANCE_POLICY,
    DEFAULT_GRADE_POLICY,
    AttendancePolicy,
    GradePolicy,
)
from student_analytics.io.raw_loaders import load_raw_attendance, load_raw_marks
from student_analytics.models.metrics import PipelineMetrics
from student_analytics.models.quarantine import QuarantineEvent
from student_analytics.pipeline.clean_attendance import clean_attendance_rows
from student_analytics.pipeline.clean_marks import clean_marks_rows
from student_analytics.pipeline.enrich import enrich_with_grades_and_ranks
from student_analytics.pipeline.merge import merge_marks_and_attendance


@dataclass(frozen=True)
class PipelineOutput:
    """Output bundle produced by PipelineRunner.run()."""

    cleaned_rows: list[dict[str, object]]
    quarantine_events: list[QuarantineEvent]
    metrics: PipelineMetrics


class PipelineRunner:
    """Orchestrates deterministic cleaning without mutating repository CSVs."""

    def __init__(
        self,
        paths: DatasetPaths,
        grade_policy: GradePolicy = DEFAULT_GRADE_POLICY,
        attendance_policy: AttendancePolicy = DEFAULT_ATTENDANCE_POLICY,
    ) -> None:
        self.paths = paths
        self.grade_policy = grade_policy
        self.attendance_policy = attendance_policy

    def run(self) -> PipelineOutput:
        start = time.perf_counter()
        raw_marks = load_raw_marks(self.paths.raw_marks_csv)
        raw_att = load_raw_attendance(self.paths.raw_attendance_csv)

        cleaned_marks, marks_events = clean_marks_rows(raw_marks)
        att_map, att_events = clean_attendance_rows(raw_att, self.attendance_policy)
        merged, merge_events = merge_marks_and_attendance(cleaned_marks, att_map)
        enriched = enrich_with_grades_and_ranks(merged, self.grade_policy)

        all_events = marks_events + att_events + merge_events
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        metrics = PipelineMetrics(
            raw_marks_rows=len(raw_marks),
            raw_attendance_rows=len(raw_att),
            cleaned_rows=len(enriched),
            unique_students=len({str(r["student_id"]) for r in enriched}),
            quarantine_events=len(all_events),
            duplicates_removed=sum(1 for e in all_events if e.issue_type == "EXACT_DUPLICATE_ROW"),
            absent_rows=sum(1 for r in enriched if r["exam_status"] == "Absent"),
            elapsed_ms=round(elapsed_ms, 2),
        )
        return PipelineOutput(enriched, all_events, metrics)
