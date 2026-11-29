"""Offline educational inventory checks; no network access or cloud API calls."""
import json
import sys
from pathlib import Path

def review(asset):
    observations = []
    if asset["public"] and asset["admin_ingress"]:
        observations.append("Review public administrative exposure")
    if asset["broad_identity"]:
        observations.append("Review workload identity scope")
    if asset["public"] and asset["sensitive_data"]:
        observations.append("Validate authentication and sensitive data access controls")
    if not asset["audit_logs"]:
        observations.append("Investigate audit coverage")
    return observations

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 labs/analyze_inventory.py inventory.json")
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for asset in data["assets"]:
        print(asset["id"], asset["provider"])
        for finding in review(asset):
            print("  -", finding)
        if not review(asset):
            print("  - No flags in this limited model; not proof of security.")

if __name__ == "__main__":
    main()
