"""Integration and input tests for both independently installable scripts."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
AUDIT = SKILLS / "raid-log-audit/scripts/audit.py"
REVIEW = SKILLS / "raid-decision-review/scripts/review.py"
EXAMPLES = ROOT / "examples"
REGISTER = EXAMPLES / "depot-register.json"
SELECTION = EXAMPLES / "depot-selection.json"


def run(script, *args, cwd=ROOT):
    return subprocess.run(
        [sys.executable, "-B", str(script), *(str(arg) for arg in args)],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


class RAIDTest(unittest.TestCase):
    def save_json(self, path, data):
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def assert_failed(self, result, detail):
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn(detail, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_examples_are_exact_outputs(self):
        for script, args, expected in (
            (AUDIT, (REGISTER,), "depot-audit.md"),
            (REVIEW, (REGISTER, SELECTION), "depot-brief.md"),
        ):
            with self.subTest(script=script.name):
                result = run(script, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, (EXAMPLES / expected).read_text(encoding="utf-8"))

    def test_all_eval_cases(self):
        cases = sorted((ROOT / "tests").glob("*/evals/cases/*/case.json"))
        self.assertEqual(len(cases), 4)
        for manifest in cases:
            with self.subTest(case=manifest.parent.name, skill=manifest.parents[3].name):
                spec = json.loads(manifest.read_text())
                result = run(ROOT / spec["script"], *spec["args"], cwd=manifest.parent)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, (manifest.parent / spec["expected"]).read_text())

    def test_due_today_and_closed_rows_are_not_overdue(self):
        report = run(AUDIT, REGISTER).stdout
        lines = {line.split("|")[1].strip(): line for line in report.splitlines() if line.startswith("| ")}
        self.assertIn("| overdue review |", lines["R-01"])
        self.assertIn("| missing owner |", lines["A-02"])
        self.assertTrue(lines["I-03"].endswith("| — |"))
        self.assertTrue(lines["I-05"].endswith("| — |"))

    def test_brief_preserves_explicit_order_and_separate_locators(self):
        report = run(REVIEW, REGISTER, SELECTION).stdout
        self.assertLess(report.index("## D-04"), report.index("## R-01"))
        self.assertNotIn("A-02", report)
        self.assertIn("Register source: Pilot ledger D-04", report)
        self.assertIn("source: Decision notes D1", report)
        self.assertIn("source: Decision notes D2", report)
        self.assertIn("Decision requested: Not supplied.", report)

    def test_invalid_leap_day_and_noncanonical_date(self):
        data = json.loads(REGISTER.read_text())
        with tempfile.TemporaryDirectory() as folder:
            for day in ("2025-02-29", "2026-1-15", "2026-01-15T00:00:00"):
                with self.subTest(day=day):
                    data["as_of"] = day
                    path = self.save_json(Path(folder) / "register.json", data)
                    self.assert_failed(run(AUDIT, path), "as_of must be a valid YYYY-MM-DD date")

    def test_missing_fields_flag_open_rows_and_escape_markdown(self):
        data = {
            "project": "Printer <pilot> #",
            "as_of": "2024-02-29",
            "items": [
                {
                    "id": "I_1", "category": "issue", "status": "open",
                    "title": "Signs | ~~missing~~ &amp; markers",
                },
            ],
        }
        with tempfile.TemporaryDirectory() as folder:
            path = self.save_json(Path(folder) / "register.json", data)
            output = run(AUDIT, path).stdout
        self.assertIn(r"Printer \<pilot\> \#", output)
        self.assertIn(r"I\_1 | Issue | Signs \| \~\~missing\~\~ \&amp; markers", output)
        self.assertIn("missing owner, missing source, missing review date", output)

    def test_empty_register(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.save_json(Path(folder) / "register.json", {
                "project": "Example", "as_of": "2024-02-29", "items": [],
            })
            result = run(AUDIT, path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Records: 0 total, 0 open, 0 flagged.", result.stdout)

    def test_duplicate_register_ids(self):
        data = json.loads(REGISTER.read_text())
        data["items"].append(data["items"][0])
        with tempfile.TemporaryDirectory() as folder:
            path = self.save_json(Path(folder) / "register.json", data)
            self.assert_failed(run(AUDIT, path), "duplicate item id R-01")

    def test_bad_json_and_invalid_utf8_fail_cleanly(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "register.json"
            path.write_bytes(b'{"project":"a","project":"b"}')
            self.assert_failed(run(AUDIT, path), "duplicate JSON key")
            path.write_bytes(b"\xff")
            self.assert_failed(run(AUDIT, path), "utf-8")

    def test_rejects_unknown_closed_and_unflagged_selected_ids(self):
        with tempfile.TemporaryDirectory() as folder:
            for item_id, message in (
                ("D-99", "unknown selected item"),
                ("I-03", "has no open audit flags"),
                ("I-05", "has no open audit flags"),
            ):
                with self.subTest(item_id=item_id):
                    path = self.save_json(Path(folder) / "selection.json", {"selected": [{"id": item_id}]})
                    self.assert_failed(run(REVIEW, REGISTER, path), message)

    def test_selection_rejects_duplicate_and_empty_array(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "selection.json"
            self.save_json(path, {"selected": [{"id": "R-01"}, {"id": "R-01"}]})
            self.assert_failed(run(REVIEW, REGISTER, path), "duplicate selected item R-01")
            self.save_json(path, {"selected": []})
            self.assert_failed(run(REVIEW, REGISTER, path), "selected must be a non-empty array")

    def test_each_recorded_statement_requires_its_own_source(self):
        selection = {"selected": [{"id": "R-01", "decision": {"text": "Ask for approval"}}]}
        with tempfile.TemporaryDirectory() as folder:
            path = self.save_json(Path(folder) / "selection.json", selection)
            self.assert_failed(run(REVIEW, REGISTER, path), "R-01 decision is missing: source")

    def test_portable_parser_copies_are_identical(self):
        self.assertEqual(
            AUDIT.with_name("raid_model.py").read_bytes(),
            REVIEW.with_name("raid_model.py").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main()
