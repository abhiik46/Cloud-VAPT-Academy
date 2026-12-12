"""Offline configuration and inventory checks. No cloud credentials required."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def assess(entry, fixture):
    field = entry["field"]
    if field not in fixture or type(fixture[field]) is not type(entry["expected"]):
        return "INDETERMINATE"
    if fixture[field] == entry["expected"]:
        return "EXPECTED_FIXTURE_STATE"
    if fixture[field] == entry["weak"]:
        return "REVIEW_REQUIRED"
    return "INDETERMINATE"


def main():
    rows = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["controls"]
    assert len({r["id"] for r in rows}) == len(rows)
    for row in rows:
        field = row["field"]
        assert assess(row, {field: row["weak"]}) == "REVIEW_REQUIRED", row["id"]
        assert assess(row, {field: row["expected"]}) == "EXPECTED_FIXTURE_STATE", row["id"]
        assert assess(row, {}) == "INDETERMINATE", row["id"]
        assert assess(row, {field: str(row["expected"])}) == "INDETERMINATE", row["id"]
    print(f"{len(rows)} controls; {len(rows) * 4} deterministic fixture assertions passed", flush=True)
    subprocess.run([sys.executable, str(ROOT.parent / "labs/test_inventory.py")], check=True)


if __name__ == "__main__":
    main()
