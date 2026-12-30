"""Unit tests for CSV/JSON I/O helpers and round-trips."""

import tempfile
import unittest
from pathlib import Path

from student_analytics.errors import SchemaValidationError
from student_analytics.io.csv_reader import parse_optional_float, read_csv_dicts
from student_analytics.io.csv_writer import write_csv_dicts
from student_analytics.io.json_io import read_json, write_json
from student_analytics.models.quarantine import QuarantineEvent


class TestIO(unittest.TestCase):
    def test_parse_optional_float_tokens(self) -> None:
        self.assertIsNone(parse_optional_float(""))
        self.assertIsNone(parse_optional_float("N/A"))
        self.assertIsNone(parse_optional_float("null"))
        self.assertEqual(parse_optional_float("87.5"), 87.5)

    def test_csv_round_trip_and_missing_column(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.csv"
            write_csv_dicts(path, [{"a": "1", "b": "x"}], ["a", "b"])
            rows = read_csv_dicts(path, required_columns=["a", "b"])
            self.assertEqual(len(rows), 1)
            with self.assertRaises(SchemaValidationError):
                read_csv_dicts(path, required_columns=["a", "missing"])

    def test_json_dataclass_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "event.json"
            evt = QuarantineEvent("a.csv", "S1", "Math", "999", "RANGE", "Cleared")
            write_json(path, evt)
            data = read_json(path)
            self.assertEqual(data["student_id"], "S1")
