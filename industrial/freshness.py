"""Scheduled upstream freshness audit. Read-only public sources; reports failures honestly."""
from pathlib import Path
from datetime import date, datetime, timezone
import concurrent.futures, json, urllib.request, urllib.error, hashlib, sys
ROOT=Path(__file__).resolve().parents[1]
def read(p): return json.loads((ROOT/p).read_text())
controls=read("industrial/catalog.json")["controls"]
cves=read("industrial/cves.json")
incidents=read("industrial/incidents.json")
records=controls+cves+incidents
sources=sorted({r["source"] for r in records})
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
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
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
    checks=list(ex.map(probe,sources))
kev=feed(KEV); k8s=feed(K8S)
kev_data=kev.pop("data",None); k8s_data=k8s.pop("data",None)
kev_ids={v["cveID"] for v in kev_data.get("vulnerabilities",[]) if "cveID" in v} if isinstance(kev_data,dict) else None
k8s_ids={item.get("id") for item in k8s_data.get("items",[])} if isinstance(k8s_data,dict) else set()
# JSON Feed item ids are not necessarily bare CVEs. Compare textual serialized feed conservatively.
k8s_text=json.dumps(k8s_data) if k8s_data is not None else None
now=date.today()
stale=[r["id"] for r in records if (now-date.fromisoformat(r["reviewed"])).days>90]
report={"checked_at":datetime.now(timezone.utc).isoformat(),"sources":checks,"feeds":{"kev":kev,"kubernetes":k8s},"review_overdue":stale,
 "cves":[{"id":r["id"],"in_kev":None if kev_ids is None else r["id"] in kev_ids,"mentioned_in_k8s_feed":None if k8s_text is None else r["id"] in k8s_text} for r in cves],
 "limitations":"Reachable URL is not proof of claim accuracy. Feed hash and membership indicate changes for editorial review, not automatically verified applicability. Null means unavailable."}
out=ROOT/"reports";out.mkdir(exist_ok=True)
(out/"freshness.json").write_text(json.dumps(report,indent=2))
failures=sum("error" in r for r in checks)
print(f"Sources checked: {len(checks)}; errors: {failures}; review overdue: {len(stale)}; KEV: {'available' if kev_ids is not None else 'unavailable'}; Kubernetes feed: {'available' if k8s_text is not None else 'unavailable'}")
# Degraded results stay visible in artifact; CI status is nonzero for review.
sys.exit(1 if failures or kev_ids is None or k8s_text is None or stale else 0)
