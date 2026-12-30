"""JSON configuration loader with schema validation and defaults."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from student_analytics.config.policies import (
    DEFAULT_ATTENDANCE_POLICY,
    DEFAULT_GRADE_POLICY,
    AttendancePolicy,
    GradeBand,
    GradePolicy,
    RankingConfig,
)


@dataclass(frozen=True)
class AnalyticsConfig:
    """Runtime configuration bundle loaded from JSON or defaults."""

    grade_policy: GradePolicy = DEFAULT_GRADE_POLICY
    attendance_policy: AttendancePolicy = DEFAULT_ATTENDANCE_POLICY
    ranking: RankingConfig = RankingConfig()
    project_title: str = "Student Performance and Attendance Dashboard"


def _parse_grade_policy(raw: dict[str, Any]) -> GradePolicy:
    bands_raw = raw.get("bands")
    if not isinstance(bands_raw, list) or not bands_raw:
        raise ValueError("grade_policy.bands must be a non-empty list")
    bands = tuple(
        GradeBand(
            grade_code=str(item["grade_code"]),
            min_percentage=float(item["min_percentage"]),
            max_percentage=float(item["max_percentage"]),
            pass_flag=bool(item["pass_flag"]),
            grade_points=float(item.get("grade_points", 0.0)),
            description=str(item.get("description", "")),
        )
        for item in bands_raw
    )
    return GradePolicy(
        bands=bands,
        absent_grade=str(raw.get("absent_grade", "AB")),
        absent_status=str(raw.get("absent_status", "Absent")),
    )


def _parse_attendance_policy(raw: dict[str, Any]) -> AttendancePolicy:
    return AttendancePolicy(
        eligibility_threshold=float(raw.get("eligibility_threshold", 75.0)),
        critical_threshold=float(raw.get("critical_threshold", 60.0)),
        eligible_label=str(raw.get("eligible_label", "Eligible (>=75%)")),
        low_label=str(raw.get("low_label", "Low Attendance (<75%)")),
        invalid_label=str(raw.get("invalid_label", "Invalid / Missing")),
        mismatch_tolerance=float(raw.get("mismatch_tolerance", 0.05)),
    )


def _parse_ranking_config(raw: dict[str, Any]) -> RankingConfig:
    return RankingConfig(
        top_n=int(raw.get("top_n", 10)),
        bottom_n=int(raw.get("bottom_n", 10)),
        exclude_absent_from_rank=bool(raw.get("exclude_absent_from_rank", True)),
        decimal_places=int(raw.get("decimal_places", 2)),
    )


def load_config(path: Path | str | None = None) -> AnalyticsConfig:
    """Load AnalyticsConfig from a JSON file, or return defaults if omitted."""
    if path is None:
        return AnalyticsConfig()
    cfg_path = Path(path)
    if not cfg_path.exists():
        raise FileNotFoundError(f"Config file not found: {cfg_path}")
    raw = json.loads(cfg_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("Top-level config JSON must be an object")
    grade_policy = (
        _parse_grade_policy(raw["grade_policy"])
        if "grade_policy" in raw
        else DEFAULT_GRADE_POLICY
    )
    attendance_policy = (
        _parse_attendance_policy(raw["attendance_policy"])
        if "attendance_policy" in raw
        else DEFAULT_ATTENDANCE_POLICY
    )
    ranking = _parse_ranking_config(raw["ranking"]) if "ranking" in raw else RankingConfig()
    title = str(raw.get("project_title", AnalyticsConfig.project_title))
    return AnalyticsConfig(
        grade_policy=grade_policy,
        attendance_policy=attendance_policy,
        ranking=ranking,
        project_title=title,
    )
