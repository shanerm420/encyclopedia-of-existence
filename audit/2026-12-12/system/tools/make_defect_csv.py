#!/usr/bin/env python3
"""Build a machine-readable defect register from the markdown register.

Reads audit/2026-12-12/defect-register.md, keeps the audit-time fields, and joins the
current disposition from repair-log-2.md plus the findings of this audit.
Writes audit/2026-12-12/system/10-defect-register.csv.
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
REGISTER = ROOT / "audit/2026-12-12/defect-register.md"
OUT = ROOT / "audit/2026-12-12/system/10-defect-register.csv"

CLOSED = {
    "D-01", "D-02", "D-05", "D-08", "D-09", "D-10", "D-11",
    "D-12", "D-13", "D-18", "D-20", "D-21", "D-27", "D-28", "D-29",
}
PARTLY = {"D-04", "D-06", "D-19"}
FIXED_TODAY = {"N1", "N2", "N8"}

NEW = [
    ("N1", "MEDIUM", "learner-test-protocol.md:166", "Gate table omitted CAUTIOUS after the v3 change",
     "Gate list read", "Fixed today by a drafting workstream", "CLOSED (documentation)"),
    ("N2", "MEDIUM", "marker-packet.md:114,197,203", "Packet said two flags, and its tables had no Route or OVER-KEEP column",
     "Packet read", "Fixed today by a drafting workstream", "CLOSED (documentation)"),
    ("N3", "LOW", "learner-recruitment-pack.md:55; protocol:426", "Duration differs: 15-30 vs 20-30 minutes",
     "Both lines read", "Proposed, not applied (participant-facing)", "OPEN"),
    ("N4", "MEDIUM", "reconstruction.html; diamond", "SCREEN_VERSION is a literal string, not a file hash or commit",
     "Code read", "None", "OPEN"),
    ("N5", "HIGH", "learner-test-protocol.md section 6", "Route C can pass on a blanket 'I do not know' plus a generic refutation",
     "Text review", "None", "OPEN"),
    ("N6", "MEDIUM", "learner-test-protocol.md section 6", "Screen arm has three result branches but one rate",
     "Text review", "None", "OPEN"),
    ("N7", "LOW", "marker-packet.md section 5", "Worked example predates OVER-KEEP and Route C",
     "Text review", "None", "OPEN"),
    ("N8", "MEDIUM", "prototype/reconstruction.html CSS", "Revised-explanation field is 82 px and clips a 117 px answer",
     "Browser measurement 19:45Z", "min-height 84 to 140 px in both screens; re-measured 138/138 at 1440 and 390",
     "CLOSED (verified in browser 20:02Z)"),
    ("N9", "MEDIUM", "both screens", "A refresh destroys the whole session: no draft, no warning, no resume",
     "Browser reload at 20:02Z: pred, why0 and result empty", "sessionStorage draft saved per step and on unload; restore and copy-clear measured in browser; 53/53 tests", "CLOSED (verified in browser 20:33Z)"),
    ("N10", "LOW", "both screens", "No input cap; finish took 847 ms at 10,000 characters in each field and grows faster than linear",
     "Browser timing 20:02Z", "indexed longestRun with a 25-word early stop; 40,000 characters per field in 50 ms", "CLOSED (measured 20:35Z)"),
]


def disposition(defect_id: str) -> str:
    if defect_id in CLOSED:
        return "CLOSED"
    if defect_id in PARTLY:
        return "PARTLY"
    if defect_id == "D-38":
        return "CLOSED (audit tooling)"
    if defect_id == "D-37":
        return "INFO"
    return "OPEN"


def main() -> int:
    text = REGISTER.read_text(encoding="utf-8")
    rows = []
    for line in text.splitlines():
        if not line.startswith("| D-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 9:
            continue
        did, sev, loc, finding, evidence = cells[0], cells[1], cells[2], cells[3], cells[4]
        rows.append({
            "ID": did,
            "SEVERITY": sev,
            "LOCATION": loc,
            "FINDING": finding,
            "AUDIT_EVIDENCE": evidence,
            "DISPOSITION": disposition(did),
            "CHECK": "see repair-log-2.md",
            "SOURCE": "audit 2026-12-12",
        })
    for did, sev, loc, finding, evidence, check, disp in NEW:
        rows.append({
            "ID": did, "SEVERITY": sev, "LOCATION": loc, "FINDING": finding,
            "AUDIT_EVIDENCE": evidence, "DISPOSITION": disp, "CHECK": check,
            "SOURCE": "system audit 2026-12-12",
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fields = ["ID", "SEVERITY", "LOCATION", "FINDING", "AUDIT_EVIDENCE", "DISPOSITION", "CHECK", "SOURCE"]
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
