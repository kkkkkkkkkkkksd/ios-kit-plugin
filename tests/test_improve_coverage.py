import importlib.util
import unittest
from pathlib import Path


script = Path(__file__).resolve().parents[1] / "skills/improve/scripts/coverage.py"
spec = importlib.util.spec_from_file_location("improve_coverage", script)
coverage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(coverage)


class CoverageTests(unittest.TestCase):
    def test_partial_and_unexamined_stay_in_the_denominator(self):
        rows = [{"id": str(i), "status": status}
                for i, status in enumerate(["full", "partial", "unexamined"])]
        result = coverage.summarize(rows)
        self.assertIn("Inspected: 2/3 (66.7%)", result)
        self.assertIn("Fully evidenced: 1/3 (33.3%)", result)

    def test_empty_ledger_has_no_percentage(self):
        self.assertNotIn("%", coverage.summarize([]))

    def test_invalid_or_duplicate_rows_are_rejected(self):
        valid = {"id": "r1", "status": "partial"}
        for rows in ([valid, valid], [{"id": "", "status": "full"}],
                     [{"id": "r2", "status": "unknown"}]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                coverage.summarize(rows)
