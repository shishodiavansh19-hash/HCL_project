# Contributing

## Workflow
1. Create a feature branch from `main`.
2. Keep commits focused, atomic, and formatted using Conventional Commits (`feat(...)`, `fix(...)`, `test(...)`, `docs(...)`, `chore(...)`, `ci(...)`).
3. Ensure all checks pass before opening a pull request:
   - `make test`
   - `make validate`
   - `make verify`
4. Keep core modules under `src/student_analytics/` zero-dependency (Python 3.10+ stdlib only).

## Code Style
- Follow `.editorconfig` and `ruff` rules configured in `pyproject.toml`.
- Preserve synthetic data provenance notices; never commit real student PII.
