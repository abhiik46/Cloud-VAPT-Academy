"""Offline configuration training checks; no network or live resource operations."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def assess(entry, fixture):
    field=entry["field"]
    if field not in fixture or type(fixture[field]) is not type(entry["expected"]):
        return "INDETERMINATE"
    if fixture[field]==entry["expected"]:
        return "EXPECTED_FIXTURE_STATE"
    if fixture[field]==entry["weak"]:
        return "REVIEW_REQUIRED"
    return "INDETERMINATE"
def main():
    rows=json.loads((ROOT/"catalog.json").read_text())["controls"]
    assert len({r["id"] for r in rows})==len(rows)
    for r in rows:
        assert assess(r,{r["field"]:r["weak"]})=="REVIEW_REQUIRED",r["id"]
        assert assess(r,{r["field"]:r["expected"]})=="EXPECTED_FIXTURE_STATE",r["id"]
        assert assess(r,{})=="INDETERMINATE",r["id"]
        assert assess(r,{r["field"]:str(r["expected"])})=="INDETERMINATE",r["id"]
    print(f"{len(rows)} controls; {len(rows)*4} deterministic fixture assertions passed")
if __name__=="__main__": main()
