"""Oracle-compatible RANK(), DENSE_RANK(), partition ranking, and toppers."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Iterable
from typing import TypeVar

T = TypeVar("T")


def compute_ranks(
    items: Iterable[tuple[str, float | None]],
) -> dict[str, tuple[int | None, int | None]]:
    """Compute (RANK, DENSE_RANK) descending by score, matching Oracle semantics.

    Items with None score (e.g. fully absent students) receive (None, None).
    """
    scored = [(key, val) for key, val in items if val is not None]
    none_keys = [key for key, val in items if val is None]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))

    result: dict[str, tuple[int | None, int | None]] = {k: (None, None) for k in none_keys}
    prev_score: float | None = None
    rank = 0
    dense_rank = 0
    for idx, (key, score) in enumerate(scored, start=1):
        if prev_score is None or score != prev_score:
            rank = idx
            dense_rank += 1
            prev_score = score
        result[key] = (rank, dense_rank)
    return result


def compute_partition_ranks(
    records: Iterable[T],
    partition_key: Callable[[T], object],
    item_key: Callable[[T], str],
    score_key: Callable[[T], float | None],
) -> dict[str, tuple[int | None, int | None]]:
    """Compute RANK and DENSE_RANK independently within each partition."""
    buckets: dict[object, list[tuple[str, float | None]]] = defaultdict(list)
    for rec in records:
        buckets[partition_key(rec)].append((item_key(rec), score_key(rec)))
    combined: dict[str, tuple[int | None, int | None]] = {}
    for entries in buckets.values():
        combined.update(compute_ranks(entries))
    return combined


def extract_toppers(
    records: Iterable[T],
    score_key: Callable[[T], float | None],
    tie_preserving: bool = True,
) -> list[T]:
    """Return highest-scoring record(s); preserves all ties when tie_preserving=True."""
    scored = [r for r in records if score_key(r) is not None]
    if not scored:
        return []
    max_score = max(score_key(r) for r in scored if score_key(r) is not None)
    toppers = [r for r in scored if score_key(r) == max_score]
    return toppers if tie_preserving else toppers[:1]
