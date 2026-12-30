"""Grade distribution counter and share calculator."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable

from student_analytics.config.constants import VALID_GRADES
from student_analytics.core.rounding import round_half_up


def grade_distribution(grades: Iterable[str], include_zero: bool = True) -> dict[str, int]:
    """Count occurrences of each grade in canonical A+..F, AB order."""
    counts = Counter(grades)
    if include_zero:
        result = {g: counts.get(g, 0) for g in VALID_GRADES}
        for g, c in counts.items():
            if g not in result:
                result[g] = c
        return result
    return {g: c for g, c in ((g, counts.get(g, 0)) for g in VALID_GRADES) if c > 0}


def grade_shares(grades: Iterable[str]) -> dict[str, float]:
    """Return percentage share (0..100) for each grade band."""
    dist = grade_distribution(grades, include_zero=True)
    total = sum(dist.values())
    if total == 0:
        return {g: 0.0 for g in dist}
    return {g: round_half_up((c / total) * 100.0, 2) for g, c in dist.items()}
