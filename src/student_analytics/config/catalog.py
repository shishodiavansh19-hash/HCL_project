"""Department and semester metadata catalog matching the academic schema."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DepartmentMeta:
    """Display metadata for an engineering department."""

    code: str
    full_name: str
    color_hex: str


DEPARTMENT_CATALOG: dict[str, DepartmentMeta] = {
    "CSE": DepartmentMeta("CSE", "Computer Science & Engineering", "#2563EB"),
    "ECE": DepartmentMeta("ECE", "Electronics & Communication Engineering", "#7C3AED"),
    "IT": DepartmentMeta("IT", "Information Technology", "#0D9488"),
    "MECH": DepartmentMeta("MECH", "Mechanical Engineering", "#D97706"),
}

VALID_DEPARTMENTS: tuple[str, ...] = tuple(DEPARTMENT_CATALOG.keys())
VALID_SEMESTERS: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8)
ACTIVE_SEMESTERS: tuple[int, ...] = (3, 4)

DEPARTMENT_ALIASES: dict[str, str] = {
    "cse": "CSE",
    "cs": "CSE",
    "computer science": "CSE",
    "ece": "ECE",
    "ec": "ECE",
    "electronics": "ECE",
    "it": "IT",
    "information technology": "IT",
    "mech": "MECH",
    "me": "MECH",
    "mechanical": "MECH",
}


def department_label(code: str) -> str:
    """Return full department name, falling back to the raw code."""
    meta = DEPARTMENT_CATALOG.get(code.strip().upper())
    return meta.full_name if meta else code


def department_color(code: str) -> str:
    """Return accessible hex color for a department code."""
    meta = DEPARTMENT_CATALOG.get(code.strip().upper())
    return meta.color_hex if meta else "#64748B"
