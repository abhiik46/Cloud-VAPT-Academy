"""Fail on drift between source records, teaching cases, references and browser data."""
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from build_research import outputs, read
from freshness import cve_membership

ROOT = Path(__file__).resolve().parents[1]


def by_id(records):
    indexed = {row["id"]: row for row in records}
    assert len(indexed) == len(records), "duplicate record IDs"
    return indexed


def check_references():
    links = 0
    for path in [*ROOT.glob("*.md"), *ROOT.glob("*/*.md"), *ROOT.glob("docs/*.html")]:
        text = path.read_text(encoding="utf-8")
        pattern = r'(?:href|src)="([^"]+)"' if path.suffix == ".html" else r"\]\(([^)]+)\)"
        if path.suffix == ".html":
            text = re.sub(r"<script>.*?</script>", "", text, flags=re.S)
        for target in re.findall(pattern, text):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = (path.parent / unquote(url.path)).resolve()
            assert resolved.is_relative_to(ROOT) and resolved.exists(), f"{path.name}: broken link {target}"
            links += 1
    return links


def check_graph(graph, controls):
    nodes = by_id(graph["nodes"])
    edges = {(e["from"], e["to"], e["relation"]) for e in graph["edges"]}
    assert len(edges) == len(graph["edges"]), "duplicate relationship"
    assert all(start in nodes and end in nodes for start, end, _ in edges)
    for row in controls:
        key = row["id"]
        service = f"s:{row['provider']} / {row['service']}"
        expected = {
            ("p:" + row["provider"], service, "contains"),
            (service, key, "review condition"),
            (key, "d:" + row["domain"], "classified as"),
            (key, "e:" + key, "requires evidence"),
            (key, "m:" + key, "mitigated by"),
        }
        assert expected <= edges, f"{key}: missing relationships {expected - edges}"
        assert nodes[key]["label"] == row["title"], key


def check_decisions():
    script = (ROOT / "docs/decision-cases.js").read_text(encoding="utf-8")
    cases = json.loads(script.removeprefix("globalThis.academyCases = ").strip().removesuffix(";"))
    by_id(cases)
    for case in cases:
        assert 0 <= case["answer"] < len(case["choices"]), case["id"]
        records = {row[0] for row in case["records"]}
        assert len(records) == len(case["records"]), case["id"]
        if "required" in case:
            assert len(set(case["required"])) == len(case["required"]) == 2, case["id"]
            assert set(case["required"]) <= records, case["id"]
        assert (ROOT / "research" / case["source"]).is_file(), case["source"]
    return len(cases)


def check_feed_contracts():
    # Titleless items are present in the official feed. A prefix cannot establish membership.
    feed = {"items": [{"id": "CVE-2025-12345"}]}
    assert cve_membership(feed, "kubernetes") == {"CVE-2025-12345"}
    kev = {"count": 1, "vulnerabilities": [{"cveID": "CVE-2025-1234"}]}
    assert cve_membership(kev, "kev") == {"CVE-2025-1234"}
    for kind, payload in [("kev", dict(kev, count=2)), ("kubernetes", {"items": [{}]})]:
        try:
            cve_membership(payload, kind)
        except ValueError:
            continue
        raise AssertionError(f"invalid {kind} feed accepted")


def main():
    controls = read("catalog.json")["controls"]
    cves, incidents, graph = read("cves.json"), read("incidents.json"), read("graph.json")
    for rows in (controls, cves, incidents):
        by_id(rows)
        for row in rows:
            assert row["source"].startswith("https://"), row["id"]
            date.fromisoformat(row["reviewed"])
    for row in controls:
        assert {row["weak"], row["expected"]} == {True, False}, row["id"]
        assert all(type(row[field]) is bool for field in ("weak", "expected")), row["id"]
    for records, field in [(controls, "impact"), (controls, "retest"), (incidents, "exercise")]:
        assert len({r[field] for r in records}) == len(records), f"repeated {field} text"
    for record in cves:
        key = record["id"]
        assert re.fullmatch(r"CVE-\d{4}-\d{4,}", key)
        assert record["issuer"] == "https://www.cve.org/CVERecord?id=" + key
        assert record["nvd"] == "https://nvd.nist.gov/vuln/detail/" + key
    check_graph(graph, controls)
    check_feed_contracts()
    decisions = check_decisions()
    links = check_references()
    for path, content in outputs().items():
        assert path.read_text(encoding="utf-8") == content, (
            f"Stale {path.name}. Run python3 industrial/build_research.py"
        )
    print(f"Validated {len(controls)} controls, {len(cves)} CVEs, {len(incidents)} incidents, "
          f"{len(graph['nodes'])} nodes, {len(graph['edges'])} edges, {decisions} cases, "
          f"{links} local links and all generated outputs")


if __name__ == "__main__":
    main()
