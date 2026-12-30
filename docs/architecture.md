# System Architecture (v2.0)

`student_analytics` is a zero-dependency Python 3.10+ package layered cleanly above the original CSV datasets, Oracle SQL scripts, and Power BI specifications.

## Package Layout

```text
src/student_analytics/
├── config/      # GradePolicy, AttendancePolicy, DatasetPaths, schemas, JSON loader
├── models/      # Immutable dataclasses (MarkRecord, StudentSummary, RiskAssessment, ...)
├── core/        # Rounding, grading, absent separation, GPA, RANK/DENSE_RANK, attendance
├── io/          # Typed CSV/JSON readers & writers for all repository files
├── quality/     # Duplicates, marks, attendance, integrity auditors, DatasetValidator
├── pipeline/    # Normalizers, cleaners, merge, enrich, PipelineRunner, reconciliation
├── analytics/   # Descriptive stats, OLS regression, dept/sem/subject, risk, transcript
├── sql/         # SQLite mirror (schema, loader, views, procedure, parity) + Oracle auditor
├── viz/         # Pure-SVG responsive chart renderers
├── reporting/   # Markdown audit report & interactive single-file HTML dashboard
└── cli/         # argparse CLI exposing 7 subcommands
```

## Data Flow

```mermaid
flowchart LR
  A[raw CSVs] --> B[pipeline/Runner]
  B --> C[cleaned_student_data.csv]
  C --> D[quality/Validator]
  C --> E[analytics/Bundle]
  C --> F[sql/SQLite Mirror]
  G[oracle_sql/*.sql] --> H[sql/Static Audit]
  F --> I[Parity Checker]
  E --> J[SVG Charts & HTML Dashboard]
```
