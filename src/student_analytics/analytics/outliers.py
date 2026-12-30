"""Linear-interpolated percentile calculation and Tukey IQR outlier detection."""

from __future__ import annotations

from collections.abc import Sequence

from student_analytics.core.rounding import round_half_up


def percentile(values: Sequence[float], pct: float) -> float | None:
    """Compute percentile (0..100) using linear interpolation."""
    if not values:
        return None
    if not (0 <= pct <= 100):
        raise ValueError(f"Percentile must be in [0, 100], got {pct}")
    ordered = sorted(values)
    if len(ordered) == 1:
        return round_half_up(ordered[0], 2)
    rank = (pct / 100.0) * (len(ordered) - 1)
    lo = int(rank)
    hi = min(lo + 1, len(ordered) - 1)
    frac = rank - lo
    return round_half_up(ordered[lo] + frac * (ordered[hi] - ordered[lo]), 2)


def tukey_fences(values: Sequence[float], multiplier: float = 1.5) -> tuple[float, float] | None:
    """Compute (lower_fence, upper_fence) using Tukey's IQR rule."""
    if len(values) < 4:
        return None
    q1 = percentile(values, 25.0)
    q3 = percentile(values, 75.0)
    if q1 is None or q3 is None:
        return None
    iqr = q3 - q1
    return (round_half_up(q1 - multiplier * iqr, 2), round_half_up(q3 + multiplier * iqr, 2))


def detect_outliers(values: Sequence[float], multiplier: float = 1.5) -> list[float]:
    """Return values falling outside Tukey fences."""
    fences = tukey_fences(values, multiplier)
    if fences is None:
        return []
    lo, hi = fences
    return [v for v in values if v < lo or v > hi]
