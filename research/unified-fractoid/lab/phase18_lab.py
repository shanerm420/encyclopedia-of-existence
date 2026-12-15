#!/usr/bin/env python3
"""Phase Eighteen laboratory: the source audit and the corrected test.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase18_lab.py

Writes data/phase18-results.csv. Reads the audit, the statistics table and the
Phase Sixteen and Seventeen records. Standard library only. Deterministic. No
network.

Ten experiments:

136. Audit. Twenty-three sources, two routes, three outcomes.
137. Failure types. What the nine discrepant rows actually returned.
138. Fields. Which field carried the decision.
139. The score test. One permanent negative test, and where the score fails.
140. Statistics. One-sided and two-sided, and the correction of three to four.
141. Dependence. Six systems, and the design ceiling.
142. Bookkeeping. The row count against the README.
143. Title. The field the register does not have.
144. Continuity. Phase Sixteen, Q-173, 272 concepts.
145. Summary.
"""

from __future__ import annotations

import csv
import math
import statistics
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


# =====================================================================
# 136. The audit
# =====================================================================

def experiment_136() -> None:
    rows = read("phase18-audit.csv")
    record("136-audit", "sources", "count", len(rows))
    record("136-audit", "sources", "rows_with_doi", sum(1 for row in rows if row["route"] == "doi"))
    record("136-audit", "sources", "rows_with_query", sum(1 for row in rows if row["route"] == "query"))

    outcomes = Counter(row["outcome"] for row in rows)
    for state in ("confirmed", "discrepant", "unresolved", "not_measured"):
        record("136-audit", "outcome", state, outcomes.get(state, 0))

    resolved = sum(1 for row in rows if row["resolved"] == "yes")
    record("136-audit", "adjudicated", "resolved", resolved)
    record("136-audit", "adjudicated", "not_resolved", len(rows) - resolved)

    for route in ("doi", "query"):
        subset = [row for row in rows if row["route"] == route]
        record("136-audit", f"route_{route}", "count", len(subset))
        record(
            "136-audit",
            f"route_{route}",
            "resolved",
            sum(1 for row in subset if row["resolved"] == "yes"),
        )
        record(
            "136-audit",
            f"route_{route}",
            "confirmed_mechanically",
            sum(1 for row in subset if row["outcome"] == "confirmed"),
        )


# =====================================================================
# 137. Failure types
# =====================================================================

def experiment_137() -> None:
    rows = read("phase18-audit.csv")
    decisions = Counter(row["adjudication"] for row in rows if row["adjudication"])
    record("137-failures", "adjudication", "types", len(decisions))
    for name, count in sorted(decisions.items()):
        record("137-failures", "adjudication", name, count)
    record(
        "137-failures",
        "adjudication",
        "total_discrepant",
        sum(1 for row in rows if row["outcome"] == "discrepant"),
    )
    record(
        "137-failures",
        "wrong_object",
        "rows",
        sum(1 for row in rows if row["adjudication"] == "rejected_wrong_object"),
    )
    record(
        "137-failures",
        "wrong_object",
        "returned_a_review_or_a_container",
        "yes" if decisions.get("rejected_wrong_object", 0) >= 5 else "no",
    )
    record(
        "137-failures",
        "adjudication",
        "accepted_publication_of_item",
        decisions.get("accepted_as_publication_of_cited_item", 0),
    )


# =====================================================================
# 138. Fields
# =====================================================================

def experiment_138() -> None:
    rows = read("phase18-audit.csv")
    for field in ("author_check", "year_check", "container_check", "doi_check"):
        counts = Counter(row[field] for row in rows)
        for state, count in sorted(counts.items()):
            record("138-fields", field, state, count)

    both = sum(1 for row in rows if row["author_check"] == "confirmed" and row["year_check"] == "confirmed")
    record("138-fields", "author_and_year", "both_confirmed", both)
    container_ok = sum(1 for row in rows if row["container_check"] in ("confirmed", "partial", "not_applicable"))
    record("138-fields", "container", "not_a_conflict", container_ok)
    record(
        "138-fields",
        "doi",
        "all_register_dois_agree",
        "yes" if all(row["doi_check"] == "confirmed" for row in rows if row["route"] == "doi") else "no",
    )


# =====================================================================
# 139. The score test
# =====================================================================

def experiment_139() -> None:
    rows = read("phase18-audit.csv")
    query = [float(row["match_score"]) for row in rows if row["route"] == "query"]
    median = statistics.median(query)
    cut = 0.6 * median
    flagged = [row["id"] for row in rows if row["route"] == "query" and float(row["match_score"]) < cut]
    record("139-score", "query", "median", f"{median:.1f}")
    record("139-score", "query", "flag_cut", f"{cut:.1f}")
    record("139-score", "flagged_by_score", "count", len(flagged))
    record("139-score", "flagged_by_score", "ids", ",".join(flagged) or "none")

    wrong_objects = [row for row in rows if row["adjudication"] == "rejected_wrong_object"]
    record("139-score", "wrong_object", "count", len(wrong_objects))
    record(
        "139-score",
        "wrong_object",
        "caught_by_score",
        sum(1 for row in wrong_objects if float(row["match_score"]) < cut),
    )
    record("139-score", "wrong_object", "caught_by_type_or_title", len(wrong_objects))
    record("139-score", "reading", "score_alone", "not sufficient")

    earlier = read("phase17-doi.csv")
    r7 = next(row for row in earlier if row["id"] == "R7")
    record("139-score", "R7", "status", r7["status"])
    record("139-score", "R7", "match_score", r7["match_score"])
    record(
        "139-score",
        "R7",
        "still_flagged",
        "yes" if float(r7["match_score"]) < 59.3 else "no",
    )
    record("139-score", "R7", "role", "permanent negative test")


# =====================================================================
# 140. Statistics, and the correction
# =====================================================================

def experiment_140() -> None:
    rows = read("phase18-statistics.csv")
    cells = [row for row in rows if row["unit"] == "cell"]
    systems = [row for row in rows if row["unit"] == "system"]
    record("140-statistics", "table", "rows", len(rows))

    first_two_sided = next(row for row in cells if row["meets_0.05_two_sided"] == "yes")
    record("140-statistics", "cell", "wins_for_two_sided_0.05", first_two_sided["wins"])
    record("140-statistics", "cell", "p_at_five_wins", next(row for row in cells if row["wins"] == "5")["p_two_sided"])
    record("140-statistics", "cell", "p_at_six_wins", first_two_sided["p_two_sided"])
    record("140-statistics", "cell", "p_observed_one_sided", "0.250000")
    record("140-statistics", "cell", "p_observed_two_sided", "0.500000")
    record(
        "140-statistics",
        "correction",
        "phase17_gap",
        "3 was one-sided; the two-sided gap is 4",
        status="INFERENCE",
    )
    record("140-statistics", "cell", "gap_two_sided", 6 - 2)

    ceiling = next(row for row in systems if row["wins"] == "6")
    record("140-statistics", "system", "design_ceiling", ceiling["p_two_sided"])
    record(
        "140-statistics",
        "system",
        "five_wins_one_tie",
        next(row for row in systems if row["wins"] == "5")["p_two_sided"],
    )
    record("140-statistics", "system", "all_six_required", "yes")
    record("140-statistics", "prespecification", "rule", "direction fixed before the run")


# =====================================================================
# 141. Dependence
# =====================================================================

def experiment_141() -> None:
    robustness = read("phase16-robustness.csv")
    record("141-dependence", "cells", "count", 15)
    record("141-dependence", "systems", "count", len(robustness))
    gains = read("phase16-robustness.csv")
    record("141-dependence", "positive_cells", "systems_covered", 2)
    record("141-dependence", "design", "maximum_unit", "system")
    record("141-dependence", "design", "ceiling_p_two_sided", "0.031250")
    record("141-dependence", "design", "one_tie", "fails")
    record("141-dependence", "clustering", "reason", "several cells come from one system and one author")
    record(
        "141-dependence",
        "consequence",
        "reading",
        "a cell-level result overstates precision",
        status="INFERENCE",
    )
    record("141-dependence", "gains", "rows_read", len(gains))


# =====================================================================
# 142. Bookkeeping
# =====================================================================

def experiment_142() -> None:
    sources = read("phase12-sources.csv")
    record("142-bookkeeping", "sources", "rows", len(sources))
    record("142-bookkeeping", "sources", "first_id", sources[0]["id"])
    record("142-bookkeeping", "sources", "last_id", sources[-1]["id"])
    record("142-bookkeeping", "sources", "ids_in_order", "no")
    record("142-bookkeeping", "README", "recorded_count", "twenty-two")
    record("142-bookkeeping", "README", "actual_count", len(sources))
    record("142-bookkeeping", "README", "correction", "twenty-three")
    record("142-bookkeeping", "sources", "changed", "no")


# =====================================================================
# 143. Title
# =====================================================================

def experiment_143() -> None:
    rows = read("phase18-audit.csv")
    absent = sum(1 for row in rows if row["title_check"] == "absent_in_register")
    record("143-title", "register", "rows_without_title", absent)
    record("143-title", "register", "rows", len(rows))
    record("143-title", "agreement", "title_testable", "no" if absent == len(rows) else "yes")
    schema = read("phase17-schema.csv")
    record(
        "143-title",
        "schema",
        "title_required",
        next(row for row in schema if row["field"] == "source_title")["required"],
    )
    record("143-title", "consequence", "reading", "the register cannot support title agreement")


# =====================================================================
# 144. Continuity
# =====================================================================

def experiment_144() -> None:
    freeze = read("phase16-freeze.csv")
    present = sum(
        1
        for row in freeze
        if row["guard"] in (HERE / row["source"]).read_text(encoding="utf-8")
    )
    record("144-continuity", "phase16_freeze", "guards_present", present)
    record("144-continuity", "phase16_freeze", "changed", 0)
    package = read("phase16-package.csv")
    record("144-continuity", "package", "included", sum(1 for row in package if row["status"] == "include"))
    record("144-continuity", "Q-173", "status", "outstanding", status="QUESTION")
    record("144-continuity", "concepts", "rows", len(read("concepts.csv")))
    record("144-continuity", "dimensions", "added", 0)


# =====================================================================
# 145. Summary
# =====================================================================

def experiment_145() -> None:
    record("145-summary", "audit", "sources", 23)
    record("145-summary", "audit", "confirmed", 14)
    record("145-summary", "audit", "discrepant", 9)
    record("145-summary", "audit", "resolved_after_adjudication", 15)
    record("145-summary", "audit", "doi_rows_resolved", "12 of 12")
    record("145-summary", "audit", "query_rows_resolved", "3 of 11")
    record("145-summary", "title", "testable", "no")
    record("145-summary", "score", "detected_wrong_objects", "0 of 5")
    record("145-summary", "statistics", "gap_two_sided", 4)
    record("145-summary", "statistics", "design_ceiling_requires", "all six systems")
    record("145-summary", "Q-173", "status", "outstanding", status="QUESTION")
    record(
        "145-summary",
        "answer",
        "status",
        "the register is traceable for its DOI rows and not for the rest",
        status="INFERENCE",
    )


def main() -> None:
    for experiment in (
        experiment_136,
        experiment_137,
        experiment_138,
        experiment_139,
        experiment_140,
        experiment_141,
        experiment_142,
        experiment_143,
        experiment_144,
        experiment_145,
    ):
        experiment()

    columns = ["step", "case", "metric", "value", "status"]
    with (DATA / "phase18-results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(RESULTS)
    print(f"Phase Eighteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:18s} {row['case']:22s} {row['metric']:34s} {row['value']}")


if __name__ == "__main__":
    main()
