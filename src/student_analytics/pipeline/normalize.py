"""Text normalization helpers for student names, departments, and subjects."""

from __future__ import annotations

from student_analytics.config.catalog import DEPARTMENT_ALIASES


def normalize_name(name: str | None) -> str:
    """Trim extra whitespace and normalize student name to Title Case."""
    if not name:
        return "Unknown"
    collapsed = " ".join(name.strip().split())
    return collapsed.title() if collapsed else "Unknown"


def normalize_department(dept: str | None) -> str:
    """Canonicalize department names/aliases to CSE, ECE, IT, or MECH."""
    if not dept:
        return "UNKNOWN"
    cleaned = " ".join(dept.strip().split())
    return DEPARTMENT_ALIASES.get(cleaned.lower(), cleaned.upper())


def normalize_subject(subject: str | None) -> str:
    """Collapse internal whitespace in subject names."""
    if not subject:
        return "Unknown Subject"
    return " ".join(subject.strip().split())
