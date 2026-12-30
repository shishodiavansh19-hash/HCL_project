"""End-to-end CLI tests covering all subcommands and JSON output flags."""

import io
import json
import unittest
from contextlib import redirect_stdout

from student_analytics.cli.main import main
from tests.helpers import REPO_ROOT


class TestCLI(unittest.TestCase):
    def _run(self, *argv: str) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["--root", str(REPO_ROOT), *argv])
        return code, buf.getvalue()

    def test_validate_verify_pipeline_json(self) -> None:
        code, out = self._run("--json", "validate")
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["valid"])

        code, out = self._run("--json", "verify")
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["ok"])

        code, out = self._run("--json", "pipeline")
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["reconciled"])

    def test_summary_at_risk_and_student(self) -> None:
        code, out = self._run("--json", "summary")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["kpis"]["total_students"], 120)

        code, out = self._run("--json", "at-risk", "--level", "CRITICAL", "--limit", "5")
        self.assertEqual(code, 0)
        self.assertGreater(len(json.loads(out)), 0)

        code, out = self._run("--json", "student", "STU1001")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["student_grade"], "A+")

        code, _ = self._run("student", "STU9999")
        self.assertEqual(code, 1)
