"""Pearson correlation and simple OLS linear regression helpers."""

from __future__ import annotations

import math
from collections.abc import Sequence

from student_analytics.core.rounding import round_half_up


def pearson_r(xs: Sequence[float], ys: Sequence[float]) -> float | None:
    """Compute Pearson correlation coefficient r in [-1, 1]."""
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs)
    dy = sum((y - my) ** 2 for y in ys)
    denom = math.sqrt(dx * dy)
    if denom == 0:
        return None
    return round(num / denom, 4)


def linear_regression(xs: Sequence[float], ys: Sequence[float]) -> dict[str, float] | None:
    """Fit y = slope * x + intercept via ordinary least squares."""
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    denom = sum((x - mx) ** 2 for x in xs)
    if denom == 0:
        return None
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / denom
    intercept = my - slope * mx
    r = pearson_r(xs, ys)
    return {
        "slope": round_half_up(slope, 4),
        "intercept": round_half_up(intercept, 4),
        "r": r if r is not None else 0.0,
        "r_squared": round((r or 0.0) ** 2, 4),
    }
