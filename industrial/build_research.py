"""Publish the canonical research records as static, offline academy materials."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "docs"


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def encyclopedia(controls):
    sections = [
        "# Cloud vulnerability and control encyclopedia",
        "Use each record to decide what the configuration establishes, what additional "
        "evidence matters and what the owner should verify after a change. The identifiers "
        "also appear in the [service workbook](LABS.md) and research studio.",
    ]
    for r in controls:
        sections.extend([
            f"## {r['id']} · {r['provider']} / {r['service']} — {r['title']}",
            f"**Evidence to collect** ({r['domain']}) — {r['evidence']}.",
            r["impact"],
            f"**Change** — {r['remediation']}.",
            f"**Acceptance** — {r['retest']}",
            f"[Control reference]({r['source']}) · reviewed {r['reviewed']}.",
        ])
    return "\n\n".join(sections) + "\n"


def workbook(controls):
    sections = [
        "# Service-by-service practical workbook",
        "Each row of [catalog.json](catalog.json) describes a fictional control. "
        "Compare the two values with an empty record in the studio. A missing field "
        "leaves the result indeterminate. Run `python3 industrial/check.py` from the "
        "repository root to verify the fixtures. Use the [finding template](../templates/finding.md) "
        "to record the evidence a real owner would need to close the issue.",
    ]
    for r in controls:
        weak, fixed = json.dumps(r["weak"]), json.dumps(r["expected"])
        sections.extend([
            f"## LAB-{r['id'][3:]} — {r['provider']} / {r['service']}",
            f"**{r['title']}** ({r['id']})",
            f"Fixture `{r['field']}` · review `{weak}` · expected `{fixed}` · missing `{{}}`",
            f"- **Evidence** — {r['evidence']}.\n- **Impact to consider** — {r['impact']}\n"
            f"- **Proposed change** — {r['remediation']}.\n- **Retest** — {r['retest']}",
            f"[Control reference]({r['source']})",
        ])
    return "\n\n".join(sections) + "\n"


def incident_index(incidents):
    sections = [
        "# Cloud incident encyclopedia",
        "The disclosure describes the real case. Each exercise introduces invented "
        "records for an analyst to interpret independently.",
    ]
    for r in incidents:
        sections.extend([
            f"## {r['id']} — {r['title']} ({r['incidentPeriod']})",
            f"**Attribution** — {r['attribution']}.",
            r["documented"], f"**Controls** — {r['controls']}",
            f"**Evidence limits** — {r['unknown']}",
            f"**Synthetic exercise** — {r['exercise']}",
            f"[Disclosure or investigation]({r['source']}) · reviewed {r['reviewed']}.",
        ])
    return "\n\n".join(sections) + "\n"


def cve_index(records):
    sections = [
        "# Cloud CVE research library",
        "Identify the component owner and the deployed build before assigning a ticket. "
        "A distribution can backport a fix while retaining the upstream version string. "
        "For a worked example, see [AWS's runc bulletin](https://aws.amazon.com/security/security-bulletins/AWS-2024-001/). "
        "For retired ingress-nginx deployments, track migration separately from historical patch closure. "
        "[Retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)",
    ]
    for r in records:
        if r["id"] == "CVE-2025-11462":
            sections.append("## Provider-specific applicability research")
        sections.extend([
            f"### {r['id']} — {r['component']}", r["summary"].rstrip(".") + ".",
            f"**Scope and versions** — {r['affected']}",
            f"**Assessment** — {r['assessment']}",
            f"[Primary reference]({r['source']}) · [Issuer record]({r['issuer']}) · [NVD]({r['nvd']})",
        ])
    return "\n\n".join(sections) + "\n"


def outputs():
    controls = read("catalog.json")["controls"]
    cves = read("cves.json")
    incidents = read("incidents.json")
    data = dict(controls=controls, cves=cves, incidents=incidents,
                graph=read("graph.json"), queryData=read("query-fixtures.json"))
    snapshot = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return {
        DOCS / "research-data.js": f"globalThis.AcademyData = {snapshot};\n",
        HERE / "ENCYCLOPEDIA.md": encyclopedia(controls),
        HERE / "LABS.md": workbook(controls),
        HERE / "INCIDENTS.md": incident_index(incidents),
        HERE / "CVE-LIBRARY.md": cve_index(cves),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if committed outputs differ")
    args = parser.parse_args()
    stale = []
    for path, content in outputs().items():
        if args.check:
            if not path.is_file() or path.read_bytes() != content.encode("utf-8"):
                stale.append(path.name)
        else:
            path.write_bytes(content.encode("utf-8"))
    if stale:
        raise SystemExit("Regenerate with python3 industrial/build_research.py: " + ", ".join(stale))
