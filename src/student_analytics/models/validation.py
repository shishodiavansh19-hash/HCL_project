"""Validation issue and report models for dataset and SQL auditing."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ValidationIssue:
    """Single validation finding discovered during audit."""

    code: str
    severity: str  # "ERROR", "WARNING", "INFO"
    source: str
    message: str
    row_ref: str = ""


@dataclass
class ValidationReport:
    """Aggregated validation outcome across one or more checks."""

    issues: list[ValidationIssue] = field(default_factory=list)
    checks_run: int = 0

    def add(
        self,
        code: str,
        severity: str,
        source: str,
        message: str,
        row_ref: str = "",
    ) -> None:
        self.issues.append(
            ValidationIssue(
                code=code,
                severity=severity.upper(),
                source=source,
                message=message,
                row_ref=row_ref,
            )
        )

    @property
    def errors(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.severity == "ERROR"]

    @property
    def warnings(self) -> list[ValidationIssue]:
        return [i for i in self.issues if i.severity == "WARNING"]

    @property
    def is_valid(self) -> bool:
        return len(self.errors) == 0

    def merge(self, other: "ValidationReport") -> None:
        self.issues.extend(other.issues)
        self.checks_run += other.checks_run
