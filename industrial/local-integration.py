"""Live localhost-only authorization and audit acceptance test with fictional records."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import json
import urllib.request
import urllib.error

AUDIT = []
PRINCIPALS = {"fixture-alice": "team-a", "fixture-bob": "team-b"}
OBJECTS = {"report-a": ("team-a", "synthetic A"), "report-b": ("team-b", "synthetic B")}

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_): pass
    def do_GET(self):
        if self.path == "/health":
            self.send(200, {"status": "ready"}); return
        actor = self.headers.get("X-Fixture-Principal", "")
        resource = self.path.removeprefix("/objects/") if self.path.startswith("/objects/") else ""
        if actor not in PRINCIPALS:
            status, body = 401, {"error": "authentication required"}
        elif resource not in OBJECTS or OBJECTS[resource][0] != PRINCIPALS[actor]:
            status, body = 404, {"error": "not found"}
        else:
            status, body = 200, {"record": OBJECTS[resource][1]}
        AUDIT.append({"principal": actor if actor in PRINCIPALS else "unknown", "resource": resource, "status": status})
        self.send(status, body)
    def send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

def run():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    AUDIT.clear()
    def get(path, actor=None):
        req = urllib.request.Request(base + path, headers={"X-Fixture-Principal": actor} if actor else {})
        try:
            with urllib.request.urlopen(req, timeout=5) as response:
                return response.status, json.load(response)
        except urllib.error.HTTPError as response:
            return response.code, json.load(response)
    try:
        assert get("/health") == (200, {"status": "ready"})
        assert get("/objects/report-a", "fixture-alice") == (200, {"record": "synthetic A"})
        assert get("/objects/report-b", "fixture-bob") == (200, {"record": "synthetic B"})
        assert get("/objects/report-b", "fixture-alice") == (404, {"error": "not found"})
        assert get("/objects/missing", "fixture-alice") == (404, {"error": "not found"})
        assert get("/objects/report-a") == (401, {"error": "authentication required"})
        assert [x["status"] for x in AUDIT] == [200, 200, 404, 404, 401]
        assert AUDIT[-1]["principal"] == "unknown"
        assert all("record" not in row for row in AUDIT)
        print("PASS: 9 localhost HTTP and audit assertions; no public endpoint or cloud access")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

if __name__ == "__main__": run()
