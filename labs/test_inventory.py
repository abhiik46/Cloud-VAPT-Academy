"""Regression checks for the fictional inventory exercise, using only local fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

if __package__:
    from .analyze_inventory import compare, evaluate, load_snapshot, review
else:
    from analyze_inventory import compare, evaluate, load_snapshot, review

ROOT = Path(__file__).resolve().parent
BASELINE = ROOT / "fixtures/inventory.json"
RETEST = ROOT / "fixtures/retest.json"


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.before = load_snapshot(BASELINE)
        self.after = load_snapshot(RETEST)

    def test_original_flags(self):
        self.assertEqual([len(review(asset)) for asset in self.before.values()], [2, 3, 1, 0])
        self.assertEqual(review(self.before["AWS", "aws-web-01"]), [
            "Review public administrative exposure", "Review workload identity scope",
        ])

    def test_evidence_is_typed_and_gaps_are_local(self):
        aws = self.before["AWS", "aws-web-01"]
        for value in (None, "false", "true", 0, 1, [], {}):
            with self.subTest(value=value):
                actual = evaluate(dict(aws, public=value))
                self.assertEqual(actual, {"admin": None, "identity": True, "data": None, "audit": False})
        self.assertEqual(evaluate({}), dict.fromkeys(("admin", "identity", "data", "audit")))
        self.assertIn("Indeterminate audit", review(dict(aws, audit_logs="false"))[-1])

    def test_denominator_and_decisions(self):
        report = compare(self.before, self.after)
        self.assertEqual((report["matched_assets"], report["baseline_assets"]), (3, 4))
        self.assertEqual((report["evaluated_checks"], report["baseline_checks"]), (11, 16))
        self.assertEqual(report["baseline_flags"], 6)
        self.assertEqual(report["counts"], {"retest_candidate": 2, "unverified": 2,
                         "still_flagged": 2, "new_flag": 1, "coverage_gap": 3})
        gaps = {(r["id"], r["rule"], r["asset_missing"]) for r in report["rows"]
                if r["status"] == "unverified"}
        self.assertEqual(gaps, {("azure-app-01", "audit", False), ("gcp-bucket-01", "data", True)})
        self.assertEqual(report, compare(self.before, dict(reversed(self.after.items()))))

    def test_missing_snapshot_never_closes_flags(self):
        self.assertEqual(compare(self.before, {})["counts"], {"unverified": 6, "coverage_gap": 10})
        with self.assertRaisesRegex(ValueError, "non-empty baseline"):
            compare({}, self.after)

    def test_new_provider_cannot_replace_missing_asset(self):
        key = ("AWS", "aws-web-01")
        after = self.before.copy()
        after["GCP", key[1]] = dict(after.pop(key), provider="GCP")
        report = compare(self.before, after)
        self.assertEqual(report["matched_assets"], 3)
        self.assertEqual(report["evaluated_checks"], 12)
        self.assertEqual(report["counts"]["first_observation"], 2)
        self.assertEqual(report["counts"]["unverified"], 2)
        self.assertNotIn("retest_candidate", report["counts"])

    def test_invalid_snapshots_and_duplicate_keys(self):
        row = {"id": "x", "provider": "GCP"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.json"
            for data in ([], {}, {"assets": {}}, {"assets": [None]}, {"assets": [{"id": "x"}]},
                         {"assets": [dict(row, id=" ")]}, {"assets": [row, row]}):
                with self.subTest(data=data), self.assertRaises(ValueError):
                    path.write_text(json.dumps(data), encoding="utf-8")
                    load_snapshot(path)

    def test_json_export(self):
        command = [sys.executable, str(ROOT / "analyze_inventory.py"), str(BASELINE), "--json"]
        self.assertEqual(len(json.loads(subprocess.check_output(command))), 4)
        output = subprocess.check_output(command + ["--compare", str(RETEST)])
        self.assertEqual(json.loads(output), compare(self.before, self.after))


if __name__ == "__main__":
    unittest.main()
