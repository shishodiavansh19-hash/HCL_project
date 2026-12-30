"""Lightweight Oracle SQL comment stripper and identifier extractor."""

from __future__ import annotations

import re

_BLOCK_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)
_LINE_COMMENT = re.compile(r"--[^\n]*")


def strip_sql_comments(sql_text: str) -> str:
    """Remove -- line comments and /* ... */ block comments from SQL source."""
    no_block = _BLOCK_COMMENT.sub("", sql_text)
    return _LINE_COMMENT.sub("", no_block)


def extract_matches(sql_text: str, pattern: str, flags: int = re.IGNORECASE) -> list[str]:
    """Return all regex capture matches from comment-stripped SQL."""
    cleaned = strip_sql_comments(sql_text)
    return re.findall(pattern, cleaned, flags)
