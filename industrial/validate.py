"""Validate research datasets, local links, and the browser snapshot (offline)."""
from pathlib import Path
import json, re
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text())
controls=load("industrial/catalog.json")["controls"]
cves=load("industrial/cves.json")
incidents=load("industrial/incidents.json")
graph=load("industrial/graph.json")
for records in (controls,cves,incidents,graph["nodes"]):
    ids=[r["id"] for r in records]
    assert len(ids)==len(set(ids)), "duplicate IDs"
ids={x["id"] for x in graph["nodes"]}
assert all(e["from"] in ids and e["to"] in ids for e in graph["edges"])
assert len({(e["from"],e["to"],e["relation"]) for e in graph["edges"]})==len(graph["edges"])
assert all(re.fullmatch(r"CVE-\d{4}-\d{4,}",r["id"]) for r in cves)
assert all(r["source"].startswith("https://") for r in controls+cves+incidents)
assert all(type(r["weak"]) is type(r["expected"]) and r["weak"]!=r["expected"] for r in controls)
text=(ROOT/"docs/research-data.js").read_text()
assert text.startswith("globalThis.AcademyData = ")
snapshot=json.loads(text.split(" = ",1)[1].strip().rstrip(";"))
for key,value in [("controls",controls),("cves",cves),("incidents",incidents),("graph",graph)]:
    assert snapshot[key]==value, f"stale browser snapshot: {key}"
for p in ["docs/index.html","docs/research-studio.html","docs/query-engine.js","docs/research-data.js","industrial/LABS.md","industrial/ENCYCLOPEDIA.md","industrial/CVE-LIBRARY.md","industrial/INCIDENTS.md"]:
    assert (ROOT/p).is_file(),p
print(f"Validated {len(controls)} controls, {len(cves)} CVEs, {len(incidents)} incidents, {len(ids)} nodes, {len(graph['edges'])} edges and synchronized browser snapshot")
