# CLI Reference

Run commands via `student-analytics <cmd>` (after `pip install -e .`) or `PYTHONPATH=src python3 -m student_analytics.cli <cmd>`.

| Command | Description | Key Flags |
|---|---|---|
| `validate` | Validate CSV schema/domain rules and Oracle SQL static contracts | `--json` |
| `summary` | Print executive KPIs and department breakdown | `--json` |
| `verify` | Run 20-student manual verification and SQLite view parity | `--json` |
| `pipeline` | Run dry-run cleaning pipeline and reconcile against committed CSV | `--json` |
| `at-risk` | List students scored by the early-warning risk engine | `--level`, `--limit`, `--json` |
| `student <ID>` | Print full subject transcript, GPA, rank, and risk level | `--json` |
| `build` | Regenerate 5 SVG charts, JSON snapshot, HTML dashboard, audit MD, and risk CSV | `--root` |

## Examples

```bash
make validate
PYTHONPATH=src python3 -m student_analytics.cli --json summary
PYTHONPATH=src python3 -m student_analytics.cli at-risk --level CRITICAL --limit 10
PYTHONPATH=src python3 -m student_analytics.cli student STU1001
make build
```
