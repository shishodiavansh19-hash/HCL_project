"""JSON serializer supporting dataclasses, tuples, and Path objects."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path
from typing import Any


def to_jsonable(obj: Any) -> Any:
    """Recursively convert dataclasses, Paths, and sets into JSON-serializable values."""
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return {k: to_jsonable(v) for k, v in dataclasses.asdict(obj).items()}
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [to_jsonable(v) for v in obj]
    return obj


def write_json(path: Path | str, payload: Any, indent: int = 2) -> Path:
    """Write JSON payload with stable formatting and trailing newline."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(to_jsonable(payload), indent=indent, sort_keys=False)
    out_path.write_text(text + "\n", encoding="utf-8")
    return out_path


def read_json(path: Path | str) -> Any:
    """Read UTF-8 JSON file and return decoded object."""
    return json.loads(Path(path).read_text(encoding="utf-8"))
