"""Descriptive statistics helpers using Python stdlib statistics module."""

from __future__ import annotations

import statistics
from collections.abc import Sequence

from student_analytics.core.rounding import round_half_up


def mean_or_none(values: Sequence[float]) -> float | None:
    return round_half_up(statistics.fmean(values), 2) if values else None


def median_or_none(values: Sequence[float]) -> float | None:
    return round_half_up(statistics.median(values), 2) if values else None


def stdev_or_none(values: Sequence[float]) -> float | None:
    if len(values) < 2:
        return 0.0 if values else None
    return round_half_up(statistics.stdev(values), 2)


def iqr_or_none(values: Sequence[float]) -> float | None:
    if len(values) < 4:
        return None
    q1, _, q3 = statistics.quantiles(values, n=4, method="inclusive")
    return round_half_up(q3 - q1, 2)


def describe(values: Sequence[float]) -> dict[str, float | int | None]:
    """Return compact descriptive summary dict for a numeric sample."""
    if not values:
        return {"count": 0, "mean": None, "median": None, "min": None, "max": None, "stdev": None, "iqr": None}
    return {
        "count": len(values),
        "mean": mean_or_none(values),
        "median": median_or_none(values),
        "min": round_half_up(min(values), 2),
        "max": round_half_up(max(values), 2),
        "stdev": stdev_or_none(values),
        "iqr": iqr_or_none(values),
    }
