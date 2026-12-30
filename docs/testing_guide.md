# Testing Guide

The test suite uses Python's built-in `unittest` module and runs with zero external dependencies across Python 3.10, 3.11, and 3.12.

## Running Locally

```bash
make test
make validate
make verify
make pipeline
```

## Coverage Areas
- **Config & Models**: Policy boundaries, JSON config loader, immutable model validation.
- **Core Domain**: `ROUND_HALF_UP`, grade bands, absent separation, 10-point GPA, `RANK`/`DENSE_RANK` ties, recovery math.
- **I/O & Quality**: CSV/JSON round-trips, `N/A` token handling, duplicate/marks/attendance/integrity checks on live CSVs.
- **Pipeline**: End-to-end dry-run cleaning reconciled against `cleaned_student_data.csv` and 20-student manual verification.
- **Analytics**: Descriptive stats, Tukey outliers, OLS regression, department/semester/subject/absent/risk analyzers.
- **SQL & CLI**: Oracle static contract audit, SQLite view parity, PL/SQL mirror exceptions, SVG/HTML smoke checks, all CLI subcommands.
