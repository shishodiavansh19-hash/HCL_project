# Changelog

All notable changes to the Student Performance and Attendance Dashboard repository.

## [2.0.0] - 2026-12-30
### Added
- Zero-dependency `student_analytics` Python package (`config`, `models`, `core`, `io`, `quality`, `pipeline`, `analytics`, `sql`, `viz`, `reporting`, `cli`).
- Configurable JSON grading & attendance policy preset (`config/analytics.json`).
- SQLite mirror database with full parity verification against Python/CSV analytics.
- Static integrity auditors across all five `oracle_sql/*.sql` scripts.
- Pure-SVG chart generators and 5 live generated charts under `docs/charts/`.
- Interactive self-contained HTML dashboard (`reports/dashboard.html`) and JSON snapshot (`reports/analytics_snapshot.json`).
- Early-warning multi-factor risk engine and attendance recovery planner (`reports/risk_assessment.csv`).
- Argparse CLI (`validate`, `summary`, `verify`, `pipeline`, `at-risk`, `student`, `build`).
- Automated `unittest` test suite covering unit, integration, SQL parity, visualization, and CLI.
- GitHub Actions CI workflows (`ci.yml`, `build-artifacts.yml`, `sql-integrity.yml`), `Makefile`, and repository templates.
- Full technical documentation under `docs/`, `CONTRIBUTING.md`, `SECURITY.md`, and `CHANGELOG.md`.

### Fixed
- Handled `N/A` and `-` missing-value tokens cleanly in `parse_optional_float` for absent rows in `reports/manual_verification_20_students.csv`.

## [1.0.0] - 2026-12-15
### Added
- Initial academic project upload: synthetic dataset generator, cleaning pipeline, EDA notebook, Oracle SQL DDL/DML/queries/views/PL-SQL procedures, Power BI specs, ER diagram, and PDF reports.
