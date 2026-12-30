"""Repository-anchored path resolver for datasets, SQL scripts, and reports."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


def detect_repo_root(start: Path | None = None) -> Path:
    """Walk upward from start (or this module) to find repository root."""
    candidate = (start or Path(__file__)).resolve()
    for parent in (candidate, *candidate.parents):
        if (parent / "datasets").is_dir() and (parent / "oracle_sql").is_dir():
            return parent
    return Path.cwd().resolve()


@dataclass(frozen=True)
class DatasetPaths:
    """Canonical file paths across the Student Performance repository."""

    root: Path

    @classmethod
    def from_root(cls, root: Path | str | None = None) -> "DatasetPaths":
        resolved = Path(root).resolve() if root is not None else detect_repo_root()
        return cls(root=resolved)

    @property
    def datasets_dir(self) -> Path:
        return self.root / "datasets"

    @property
    def reports_dir(self) -> Path:
        return self.root / "reports"

    @property
    def oracle_sql_dir(self) -> Path:
        return self.root / "oracle_sql"

    @property
    def docs_dir(self) -> Path:
        return self.root / "docs"

    @property
    def charts_dir(self) -> Path:
        return self.docs_dir / "charts"

    @property
    def raw_marks_csv(self) -> Path:
        return self.datasets_dir / "students_marks.csv"

    @property
    def raw_attendance_csv(self) -> Path:
        return self.datasets_dir / "attendance.csv"

    @property
    def cleaned_data_csv(self) -> Path:
        return self.datasets_dir / "cleaned_student_data.csv"

    @property
    def quarantined_csv(self) -> Path:
        return self.datasets_dir / "quarantined_records.csv"

    @property
    def low_attendance_csv(self) -> Path:
        return self.reports_dir / "low_attendance_students.csv"

    @property
    def manual_verification_csv(self) -> Path:
        return self.reports_dir / "manual_verification_20_students.csv"

    @property
    def analytics_snapshot_json(self) -> Path:
        return self.reports_dir / "analytics_snapshot.json"

    @property
    def dashboard_html(self) -> Path:
        return self.reports_dir / "dashboard.html"

    @property
    def risk_assessment_csv(self) -> Path:
        return self.reports_dir / "risk_assessment.csv"

    @property
    def audit_report_md(self) -> Path:
        return self.reports_dir / "automated_audit_report.md"

    @property
    def sql_create_tables(self) -> Path:
        return self.oracle_sql_dir / "01_create_tables.sql"

    @property
    def sql_insert_data(self) -> Path:
        return self.oracle_sql_dir / "02_insert_data.sql"

    @property
    def sql_analytics_queries(self) -> Path:
        return self.oracle_sql_dir / "03_analytics_queries.sql"

    @property
    def sql_create_views(self) -> Path:
        return self.oracle_sql_dir / "04_create_views.sql"

    @property
    def sql_grade_procedure(self) -> Path:
        return self.oracle_sql_dir / "05_grade_procedure.sql"

    @property
    def default_config_json(self) -> Path:
        return self.root / "config" / "analytics.json"
