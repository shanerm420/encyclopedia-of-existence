#!/usr/bin/env python3
"""Write the 13x13 relationship matrix from registry/principalities.json.

Every off-diagonal cell is UNKNOWN unless a record states a relationship. Only
principality 13 has a written claim, and it is PROPOSED, so its row is PROPOSED
and every other off-diagonal cell is UNKNOWN. Nothing is inferred from order.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]


def main() -> int:
    reg = json.loads((ROOT / "registry/principalities.json").read_text(encoding="utf-8"))
    items = reg["principalities"]
    out = ROOT / "registry/principality-matrix.csv"
    counts = {"SELF": 0, "UNKNOWN": 0, "PROPOSED": 0}
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["from_id", "from_name", "to_id", "to_name", "status", "note"])
        for a in items:
            for b in items:
                if a["id"] == b["id"]:
                    status, note = "SELF", "identity; not a relationship"
                elif a["id"] == 13:
                    status, note = "PROPOSED", "13 claims integration and correction across the system; not reviewed"
                else:
                    status, note = "UNKNOWN", "no stated relationship"
                counts[status] += 1
                w.writerow([a["id"], a["name"], b["id"], b["name"], status, note])
    print(f"rows: {len(items) ** 2}  self: {counts['SELF']}  unknown: {counts['UNKNOWN']}  proposed: {counts['PROPOSED']}")
    print(f"csv: {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
