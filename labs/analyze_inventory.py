"""Review synthetic JSON snapshots locally. No network or cloud API access."""
import argparse
from collections import Counter
import json
from pathlib import Path

# A check requires every named Boolean. A partial export cannot clear a ticket.
RULES = {
    "admin": ({"public": True, "admin_ingress": True}, "Review public administrative exposure"),
    "identity": ({"broad_identity": True}, "Review workload identity scope"),
    "data": ({"public": True, "sensitive_data": True},
             "Validate authentication and sensitive data access controls"),
    "audit": ({"audit_logs": False}, "Investigate audit coverage"),
}


def evaluate(asset):
    """Return True for a review flag, False for a non-match and None for missing evidence."""
    results = {}
    for rule, (inputs, _) in RULES.items():
        if any(type(asset.get(key)) is not bool for key in inputs):
            results[rule] = None
        else:
            results[rule] = all(asset[key] == expected for key, expected in inputs.items())
    return results


def review(asset):
    """Preserve the original text observations for complete records."""
    observations = []
    for rule, result in evaluate(asset).items():
        if result is True:
            observations.append(RULES[rule][1])
        elif result is None:
            fields = [key for key in RULES[rule][0] if type(asset.get(key)) is not bool]
            observations.append(f"Indeterminate {rule} check. Missing or invalid: {', '.join(fields)}")
    return observations


def load_snapshot(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("assets"), list):
        raise ValueError(f"{path} requires an assets array")
    indexed = {}
    for index, asset in enumerate(data["assets"]):
        if not isinstance(asset, dict) or any(
            not isinstance(asset.get(field), str) or not asset[field].strip()
            for field in ("id", "provider")
        ):
            raise ValueError(f"{path} assets[{index}] requires a non-empty id and provider")
        key = (asset["provider"], asset["id"])
        if key in indexed:
            raise ValueError(f"{path} repeats the same provider and id at assets[{index}]")
        indexed[key] = asset
    return indexed


def compare(before, after):
    """Reconcile original tickets against the original population, regardless of row order."""
    if not before:
        raise ValueError("Comparison needs a non-empty baseline")
    rows = []
    counts = Counter()
    evaluated = 0
    for provider, asset_id in sorted(before.keys() | after.keys()):
        key = (provider, asset_id)
        previous = evaluate(before.get(key, {}))
        current = evaluate(after.get(key, {}))
        if key in before:
            evaluated += sum(value is not None for value in current.values())
        for rule, old in previous.items():
            new = current[rule]
            if old is True:
                status = {True: "still_flagged", False: "retest_candidate", None: "unverified"}[new]
            elif new is True:
                status = "new_flag" if old is False else "first_observation"
            elif new is None:
                status = "coverage_gap"
            elif old is None:
                status = "first_nonmatch"
            else:
                continue
            counts[status] += 1
            rows.append({"provider": provider, "id": asset_id, "rule": rule, "status": status,
                         "before": old, "after": new, "asset_missing": key not in after})
    return {
        "baseline_assets": len(before),
        "matched_assets": len(before.keys() & after.keys()),
        "baseline_checks": len(before) * len(RULES),
        "evaluated_checks": evaluated,
        "baseline_flags": sum(row["before"] is True for row in rows),
        "counts": dict(counts),
        "rows": rows,
    }


def print_comparison(report):
    print(f"Matched assets {report['matched_assets']}/{report['baseline_assets']}  "
          f"Evaluated checks {report['evaluated_checks']}/{report['baseline_checks']}")
    print(f"Baseline flags {report['baseline_flags']}")
    for label, count in sorted(report["counts"].items()):
        print(f"  {label}: {count}")
    for row in report["rows"]:
        reason = " (asset missing)" if row["asset_missing"] else ""
        print(f"{row['provider']} {row['id']} {row['rule']} {row['status']}{reason}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--compare", type=Path, metavar="RETEST", help="second inventory snapshot")
    parser.add_argument("--json", action="store_true", help="emit structured results")
    args = parser.parse_args()
    try:
        baseline = load_snapshot(args.inventory)
        if args.compare is not None:
            report = compare(baseline, load_snapshot(args.compare))
            if args.json:
                print(json.dumps(report, indent=2))
            else:
                print_comparison(report)
            return
        if args.json:
            print(json.dumps([{"provider": provider, "id": name, "flags": evaluate(asset)}
                              for (provider, name), asset in baseline.items()], indent=2))
            return
        if not baseline:
            print("Inventory is empty. No checks were evaluated.")
        for asset in baseline.values():
            print(asset["id"], asset["provider"])
            observations = review(asset)
            for finding in observations:
                print("  -", finding)
            if not observations:
                print("  - No flags in this limited model; not proof of security.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
