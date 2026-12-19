import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PipelineTest(unittest.TestCase):
    def build(self, rent, income):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            for name, records in (("rent", rent), ("income", income)):
                (path / f"{name}.json").write_text(json.dumps(records), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "build.py"), folder, folder],
                capture_output=True, text=True,
            )
            output = path / "affordability.csv"
            if not output.exists():
                return result, []
            with output.open(encoding="utf-8", newline="") as file:
                return result, list(csv.DictReader(file))

    def test_aligned_ratio(self):
        row = {"geo": "DEMO", "year": 2023, "nzd": 500}
        result, rows = self.build([row], [dict(row, nzd=100_000)])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertAlmostEqual(float(rows[0]["rent_income_ratio"]), 0.26)

    def test_unmatched_keys_fail(self):
        row = {"geo": "DEMO", "year": 2023, "nzd": 500}
        result, rows = self.build([row], [dict(row, year=2018)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unmatched keys", result.stderr)
        self.assertEqual(rows, [])

    def test_duplicate_and_nonpositive_fail(self):
        row = {"geo": "DEMO", "year": 2023, "nzd": 500}
        for rent in ([row, row], [dict(row, nzd=0)]):
            with self.subTest(rent=rent):
                result, rows = self.build(rent, [row])
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(rows, [])
