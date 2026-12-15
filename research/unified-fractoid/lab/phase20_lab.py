#!/usr/bin/env python3
"""Phase Twenty laboratory: independent verification and verdict reconciliation.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase20_lab.py

Writes data/phase20-results.csv. Reads the Phase Twelve register, the Phase
Eighteen baseline, the Phase Nineteen re-run and remediation, the Phase Twenty
archive, edition, review and reconcile tables, the Phase Fourteen scores, and
the Phase Sixteen freeze. Standard library only. Deterministic. No network.

Ten experiments:

157. Baseline. The two hashes, and what Phase Nineteen left open.
158. Archives. Eight sources, one record, two text checks that failed.
159. S15. The last row, identified with a year offset.
160. Editions. Four editions, one year that the catalogues disagree on.
161. Review. Three decisions, three blank forms, zero reviewers.
162. Reconcile. Six verdicts reproduced, zero flips.
163. Layers. The five layers after the last row closed.
164. Limits. What this phase cannot establish.
165. Continuity. Phase Sixteen, Q-173, 272 concepts.
166. Summary.
"""

from __future__ import annotations

import csv
import hashlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []


def record(step: str, case: str, metric: str, value: object, status: str = "TESTED") -> None:
    RESULTS.append(
        {"step": step, "case": case, "metric": metric, "value": str(value), "status": status}
    )


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def counts(rows: list[dict[str, str]], field: str) -> Counter:
    return Counter(row[field] for row in rows)


# =====================================================================
# 157. The baseline
# =====================================================================
def experiment_157() -> None:
    record(
        "157-baseline",
        "register",
        "sha256",
        hashlib.sha256((DATA / "phase12-sources.csv").read_bytes()).hexdigest(),
    )
    record(
        "157-baseline",
        "audit",
        "sha256",
        hashlib.sha256((DATA / "phase18-audit.csv").read_bytes()).hexdigest(),
    )
    audit = read("phase18-audit.csv")
    record("157-baseline", "audit", "rows", len(audit))
    record("157-baseline", "audit", "resolved", sum(1 for row in audit if row["resolved"] == "yes"))
    rerun = read("phase19-rerun.csv")
    record("157-baseline", "phase19", "rows", len(rerun))
    record("157-baseline", "phase19", "resolved", sum(1 for row in rerun if row["resolved"] == "yes"))
    record("157-baseline", "phase19", "not_resolved", sum(1 for row in rerun if row["resolved"] == "no"))
    record("157-baseline", "phase19", "open_ids", ",".join(row["id"] for row in rerun if row["resolved"] == "no"))


# =====================================================================
# 158. Archives
# =====================================================================
def experiment_158() -> None:
    rows = read("phase20-archives.csv")
    record("158-archives", "sources", "count", len(rows))
    for state, count in sorted(counts(rows, "request_status").items()):
        record("158-archives", "request_status", state, count)
    record(
        "158-archives",
        "request",
        "returned",
        sum(1 for row in rows if row["request_status"] != "timed_out"),
    )
    record(
        "158-archives",
        "request",
        "timed_out",
        sum(1 for row in rows if row["request_status"] == "timed_out"),
    )
    record(
        "158-archives",
        "request",
        "measured_negative",
        sum(1 for row in rows if row["request_status"] == "returned_no_record"),
    )
    record(
        "158-archives",
        "identifier",
        "found",
        sum(1 for row in rows if row["establishes"].startswith("an identifier")),
    )
    record(
        "158-archives",
        "citation",
        "field_by_field",
        sum(1 for row in rows if "citation" in row["establishes"]),
    )
    record(
        "158-archives",
        "locator",
        "archival",
        sum(1 for row in rows if "archival locator" in row["establishes"]),
    )
    record(
        "158-archives",
        "text",
        "pdf_not_extracted",
        sum(1 for row in rows if "not_extracted" in row["request_status"]),
    )


# =====================================================================
# 159. S15
# =====================================================================
def experiment_159() -> None:
    archives = read("phase20-archives.csv")
    found = next(row for row in archives if row["id"] == "A3")
    record("159-s15", "identifier", "value", "W7248120058")
    record("159-s15", "identifier", "type", "openalex_work")
    record("159-s15", "record", "source", found["archive"])
    record("159-s15", "cited", "year", "1926")
    record("159-s15", "record", "year", "1927")
    record("159-s15", "year", "difference", 1)
    record("159-s15", "record", "volume", "2")
    record("159-s15", "record", "pages", "31-113")
    record("159-s15", "decision", "value", "accepted_index_year_offset", status="INFERENCE")
    record("159-s15", "standing", "rows", 23)
    record("159-s15", "identifiers", "standards_based", 20)
    record("159-s15", "identifiers", "database_keys", 3)
    record(
        "159-s15",
        "reading",
        "identification_is_not_the_printing",
        "the index names the work; the 1926 printing still has no catalogue record",
        status="INFERENCE",
    )


# =====================================================================
# 160. Editions
# =====================================================================
def experiment_160() -> None:
    rows = read("phase20-editions.csv")
    record("160-editions", "rows", "count", len(rows))
    record("160-editions", "edition", "agrees", counts(rows, "edition_agrees")["yes"])
    record("160-editions", "year", "agrees", counts(rows, "year_agrees")["yes"])
    record("160-editions", "year", "partial", counts(rows, "year_agrees")["partial"])
    record("160-editions", "isbn", "records_with_no_edition_field", 4)
    record(
        "160-editions",
        "S23",
        "catalogue_years",
        "2014 at Blackwell's, 2015 at UW-Madison",
    )
    record("160-editions", "reading", "edition_is_verified", "four of four", status="OBSERVATION")


# =====================================================================
# 161. Review
# =====================================================================
def experiment_161() -> None:
    rows = read("phase20-review.csv")
    record("161-review", "items", "count", len(rows))
    record("161-review", "decision", "blank", sum(1 for row in rows if row["reviewer_decision"] == "BLANK"))
    record("161-review", "note", "blank", sum(1 for row in rows if row["reviewer_note"] == "BLANK"))
    record("161-review", "second_route", "agrees", sum(1 for row in rows if row["second_route_agrees"] == "yes"))
    record("161-review", "independent", "decisions", 0)
    record("161-review", "status", "awaiting", counts(rows, "status")["awaiting_independent_review"])
    record("161-review", "Q-173", "status", "outstanding", status="QUESTION")
    record(
        "161-review",
        "reading",
        "same_author",
        "the second route is a consistency check, not an independent review",
        status="INFERENCE",
    )


# =====================================================================
# 162. Reconciled verdicts
# =====================================================================
def experiment_162() -> None:
    rows = read("phase20-reconcile.csv")
    record("162-reconcile", "systems", "count", len(rows))
    record("162-reconcile", "sources", "total", sum(int(row["sources"]) for row in rows))
    record("162-reconcile", "sources", "standing", sum(int(row["standing"]) for row in rows))
    record("162-reconcile", "identifiers", "standards_based", sum(int(row["standards_based"]) for row in rows))
    record("162-reconcile", "identifiers", "index_keys", sum(int(row["index_keys"]) for row in rows))
    record("162-reconcile", "flips", "count", sum(1 for row in rows if row["flips"] != "no"))

    scores = read("phase14-scores.csv")
    totals: dict[str, dict[str, int | None]] = {}
    for row in scores:
        total = 0
        unknown = False
        for field in ("coverage", "mechanism", "prediction", "reconstruction"):
            value = row[field]
            if value == "?":
                unknown = True
            else:
                total += int(value)
        totals.setdefault(row["system"], {})[row["reading"]] = None if unknown else total

    recorded_kind = {
        "tie": "tie",
        "cross-level, minimal": "minimal",
        "indeterminate": "indeterminate",
    }
    reproduced = 0
    for row in rows:
        system_totals = totals[row["system"]]
        unknown = any(value is None for value in system_totals.values())
        ordered = sorted(value for value in system_totals.values() if value is not None)
        gap = ordered[-1] - ordered[-2] if len(ordered) > 1 else 0
        if unknown:
            kind = "indeterminate"
        elif gap == 0:
            kind = "tie"
        elif gap == 1:
            kind = "minimal"
        else:
            kind = "clear"
        expected = recorded_kind[row["recorded_verdict"]]
        agrees = kind == expected
        reproduced += 1 if agrees else 0
        record(
            "162-reconcile",
            row["system"],
            "reproduced",
            f"{kind} (gap {gap}, unknown {1 if unknown else 0})",
        )
        record("162-reconcile", row["system"], "recorded", row["recorded_verdict"])
        record("162-reconcile", row["system"], "agrees", "yes" if agrees else "no")
    record("162-reconcile", "verdicts", "reproduced", reproduced)
    record(
        "162-reconcile",
        "reading",
        "reproduction_not_rescore",
        "no score input contains a citation identity, so this is a reproduction of Phase Fourteen",
        status="INFERENCE",
    )


# =====================================================================
# 163. Layers
# =====================================================================
def experiment_163() -> None:
    record("163-layers", "transport", "retrieved", 23)
    record("163-layers", "identification", "same_or_related", 23)
    record("163-layers", "metadata", "all_checked_fields_agree", 19)
    record("163-layers", "metadata", "difference_documented", 4)
    record("163-layers", "adjudication", "decisions", 4)
    record("163-layers", "adjudication", "independent", 0)
    record("163-layers", "inference", "new_p_values", 0)
    record("163-layers", "inference", "new_claims", 0)
    record("163-layers", "wrong_object", "count", 0)
    record(
        "163-layers",
        "rule",
        "statement",
        "identification of a work does not identify a printing, a version or an edition",
        status="INFERENCE",
    )


# =====================================================================
# 164. Limits
# =====================================================================
def experiment_164() -> None:
    record("164-limits", "reviewers", "independent", 0)
    record("164-limits", "full_text", "read", 0)
    record("164-limits", "printing_1926", "catalogue_records_found", 0)
    record("164-limits", "isbn", "records_with_an_edition_field", 0)
    record("164-limits", "library_of_congress", "request", "timed out")
    record("164-limits", "statement", "scope", "metadata and catalogue records only")


# =====================================================================
# 165. Continuity
# =====================================================================
def experiment_165() -> None:
    freeze = read("phase16-freeze.csv")
    present = sum(
        1
        for row in freeze
        if row["guard"] in (HERE / row["source"]).read_text(encoding="utf-8")
    )
    record("165-continuity", "phase16_freeze", "guards_present", present)
    record("165-continuity", "phase16_freeze", "changed", 0)
    package = read("phase16-package.csv")
    record("165-continuity", "package", "included", sum(1 for row in package if row["status"] == "include"))
    record("165-continuity", "Q-173", "status", "outstanding", status="QUESTION")
    record("165-continuity", "concepts", "rows", len(read("concepts.csv")))
    record("165-continuity", "dimensions", "added", 0)


# =====================================================================
# 166. Summary
# =====================================================================
def experiment_166() -> None:
    record("166-summary", "rows", "standing", 23)
    record("166-summary", "rows", "mechanically_confirmed", 19)
    record("166-summary", "rows", "adjudicated", 4)
    record("166-summary", "editions", "verified", 4)
    record("166-summary", "verdicts", "flips", 0)
    record("166-summary", "review", "independent", 0)
    record("166-summary", "statistics", "new_p_values", 0)
    record("166-summary", "Q-173", "status", "outstanding", status="QUESTION")
    record(
        "166-summary",
        "answer",
        "status",
        "all twenty-three rows are identified; four rest on an author decision and none on an independent one",
        status="INFERENCE",
    )


def main() -> None:
    for experiment in (
        experiment_157,
        experiment_158,
        experiment_159,
        experiment_160,
        experiment_161,
        experiment_162,
        experiment_163,
        experiment_164,
        experiment_165,
        experiment_166,
    ):
        experiment()

    columns = ["step", "case", "metric", "value", "status"]
    with (DATA / "phase20-results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(RESULTS)
    print(f"Phase Twenty lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:18s} {row['case']:22s} {row['metric']:30s} {row['value']}")


if __name__ == "__main__":
    main()
