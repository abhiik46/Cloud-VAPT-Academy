"""Scheduled upstream freshness audit. Read-only public sources; reports failures honestly."""
from pathlib import Path
from datetime import date, datetime, timezone
import concurrent.futures, json, urllib.request, urllib.error, hashlib, re, sys
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text())
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
KEV_MIRROR="https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json"
K8S="https://kubernetes.io/docs/reference/issues-security/official-cve-feed/index.json"
def request(url, method="GET", cap=12_000_000):
    req=urllib.request.Request(url,method=method,headers={"User-Agent":"Cloud-VAPT-Academy-Research/1.0","Accept":"application/json,text/html,*/*"})
    with urllib.request.urlopen(req,timeout=15) as resp:
        data=resp.read(cap+1)
        if len(data)>cap: raise ValueError("response exceeds limit")
        return resp.status, resp.geturl(), data, dict(resp.headers)
def probe(url):
    try:
        try: status,final,_,headers=request(url,"HEAD")
        except urllib.error.HTTPError as e:
            if e.code not in (403,405,501): raise
            status,final,_,headers=request(url,cap=3_000_000)
        return {"url":url,"status":status,"final":final,"last_modified":headers.get("Last-Modified"),"etag":headers.get("ETag")}
    except Exception as e: return {"url":url,"error":str(e)}
def feed(url):
    try:
        status,final,data,_=request(url)
        return {"url":url,"status":status,"final":final,"sha256":hashlib.sha256(data).hexdigest(),"data":json.loads(data)}
    except Exception as e: return {"url":url,"error":str(e)}
CVE_ID = re.compile(r"\bCVE-[0-9]{4}-[0-9]{4,}\b", re.IGNORECASE)

def cve_membership(payload, kind):
    if kind == "kev":
        rows = payload.get("vulnerabilities") if isinstance(payload, dict) else None
        if not isinstance(rows, list) or not rows:
            raise ValueError("CISA KEV vulnerabilities must be a non-empty array")
        if any(not isinstance(row, dict) or not isinstance(row.get("cveID"), str)
               or CVE_ID.fullmatch(row["cveID"]) is None for row in rows):
            raise ValueError("CISA KEV entry has an invalid CVE identifier")
        if type(payload.get("count")) is not int or payload["count"] != len(rows):
            raise ValueError("CISA KEV count does not match the entries")
        return {row["cveID"].upper() for row in rows}
    if kind == "kubernetes":
        items = payload.get("items") if isinstance(payload, dict) else None
        if not isinstance(items, list) or not items:
            raise ValueError("Kubernetes feed items must be a non-empty array")
        # JSON Feed item titles are optional; use the required item ID.
        if any(not isinstance(item, dict) or not isinstance(item.get("id"), str)
               or not item["id"].strip() for item in items):
            raise ValueError("Kubernetes feed entry has no ID")
        # Mentions are not proof that an advisory applies to the learner's product.
        ids = {ident.upper() for ident in CVE_ID.findall(json.dumps(items))}
        if not ids:
            raise ValueError("Kubernetes feed contains no recognizable CVE identifiers")
        return ids
    raise ValueError(f"unknown feed kind: {kind}")

def checked_feed(url, kind):
    result = feed(url)
    payload = result.pop("data", None)
    if "error" in result:
        return result, None
    try:
        return result, cve_membership(payload, kind)
    except ValueError as exc:
        result["error"] = str(exc)
        return result, None

def main():
    controls = read("industrial/catalog.json")["controls"]
    cves = read("industrial/cves.json")
    incidents = read("industrial/incidents.json")
    records = controls + cves + incidents
    sources = sorted({record["source"] for record in records})
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        checks = list(ex.map(probe, sources))
    kev, kev_ids = checked_feed(KEV, "kev")
    if kev_ids is None:
        primary = kev
        kev, kev_ids = checked_feed(KEV_MIRROR, "kev")
        kev["primary_attempt"] = primary
    k8s, k8s_ids = checked_feed(K8S, "kubernetes")
    now = date.today()
    stale = [r["id"] for r in records if (now-date.fromisoformat(r["reviewed"])).days > 90]
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "sources": checks, "feeds": {"kev": kev, "kubernetes": k8s},
        "review_overdue": stale,
        "cves": [{"id": r["id"],
                  "in_kev": None if kev_ids is None else r["id"].upper() in kev_ids,
                  "mentioned_in_k8s_feed": None if k8s_ids is None else r["id"].upper() in k8s_ids}
                 for r in cves],
        "limitations": "Reachable URL is not proof of claim accuracy. Feed hash and exact CVE ID mentions indicate changes for editorial review, not automatically verified applicability. Null means unavailable or invalid.",
    }
    out = ROOT / "reports"
    out.mkdir(exist_ok=True)
    (out / "freshness.json").write_text(json.dumps(report, indent=2))
    failures = sum("error" in result for result in checks)
    print(f"Sources checked: {len(checks)}; errors: {failures}; review overdue: {len(stale)}; "
          f"KEV: {'available' if kev_ids is not None else 'unavailable'}; "
          f"Kubernetes feed: {'available' if k8s_ids is not None else 'unavailable'}")
    return 1 if failures or kev_ids is None or k8s_ids is None or stale else 0

if __name__ == "__main__":
    sys.exit(main())
