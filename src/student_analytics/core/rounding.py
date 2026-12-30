"""Decimal rounding helpers matching Oracle SQL ROUND(x, n) semantics."""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP


def round_half_up(value: float, places: int = 2) -> float:
    """Round value using HALF_UP (matches Oracle ROUND rather than banker's rounding)."""
    quant = Decimal("1").scaleb(-places)
    return float(Decimal(str(value)).quantize(quant, rounding=ROUND_HALF_UP))


def safe_percentage(numerator: float | None, denominator: float | None, places: int = 2) -> float | None:
    """Compute percentage safely, returning None when inputs are missing or denominator <= 0."""
    if numerator is None or denominator is None or denominator <= 0:
        return None
    return round_half_up((numerator / denominator) * 100.0, places)
