# Oracle SQL to SQLite Parity Matrix

To allow automated CI testing without requiring a running Oracle Database instance, `student_analytics.sql` mirrors every Oracle table, constraint, view, and PL/SQL grading rule inside SQLite.

| Oracle Artifact | SQLite Mirror | Verification |
|---|---|---|
| `01_create_tables.sql` (`STUDENTS`, `MARKS`, `ATTENDANCE`, `GRADE_POLICY`) | `sqlite_schema.py` | DDL table & constraint inventory |
| `02_insert_data.sql` (120 / 600 / 120 / 6 rows) | `sqlite_loader.py` | Exact INSERT row-count match |
| `03_analytics_queries.sql` (12 queries) | `query_checker.py` | Header count + `RANK()`/`DENSE_RANK()`/`WITH` check |
| `04_create_views.sql` (6 views) | `sqlite_views.py` | Full output parity vs Python analytics |
| `05_grade_procedure.sql` (`CALCULATE_STUDENT_GRADE`) | `sqlite_procedure.py` | Error codes `-20001`..`-20004` + batch recalculation |
