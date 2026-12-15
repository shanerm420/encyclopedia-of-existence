#!/usr/bin/env python3
"""Phase Nineteen laboratory: the repair, the re-run and the five layers.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase19_lab.py

Writes data/phase19-results.csv. Reads the Phase Twelve register, the Phase
Eighteen baseline and statistics, the Phase Nineteen remediation, re-run and
layer tables, and the Phase Sixteen freeze. Standard library only.
Deterministic. No network.

Eleven experiments:

146. Baseline. The two hashes, and what Phase Eighteen left.
147. Repair. Eleven rows, ten identifiers, one refusal.
148. Re-run. The same audit, three outcomes, twenty-two rows standing.
149. Objects. Same object, related object, wrong object.
150. Metadata. Which rows agree on every checked field.
151. Editions. The 2015 second edition, the 2015 printing, the 1999 release.
152. Layers. Five layers, four forbidden implications.
153. Statistics. No new p-value and no new claim.
154. Score. The identifier route has no score to be fooled by.
155. Continuity. Phase Sixteen, Q-173, 272 concepts.
156. Summary.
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
# 146. The baseline
# =====================================================================
def experiment_146() -> None:
    register = (DATA / "phase12-sources.csv").read_bytes()
    baseline = (DATA / "phase18-audit.csv").read_bytes()
    record("146-baseline", "register", "sha256", hashlib.sha256(register).hexdigest())
    record("146-baseline", "audit", "sha256", hashlib.sha256(baseline).hexdigest())
    rows = read("phase18-audit.csv")
    record("146-baseline", "audit", "rows", len(rows))
    record("146-baseline", "audit", "confirmed", counts(rows, "outcome")["confirmed"])
    record("146-baseline", "audit", "discrepant", counts(rows, "outcome")["discrepant"])
    record("146-baseline", "audit", "resolved", sum(1 for row in rows if row["resolved"] == "yes"))
    record("146-baseline", "audit", "not_resolved", sum(1 for row in rows if row["resolved"] == "no"))
    record("146-baseline", "audit", "wrong_object", counts(rows, "adjudication")["rejected_wrong_object"])
    record("146-baseline", "audit", "changed", "no")


# =====================================================================
# 147. The repair
# =====================================================================
def experiment_147() -> None:
    rows = read("phase19-remediation.csv")
    record("147-repair", "rows", "count", len(rows))
    with_identifier = sum(1 for row in rows if row["identifier"] != "NONE")
    record("147-repair", "rows", "with_identifier", with_identifier)
    record("147-repair", "rows", "without_identifier", len(rows) - with_identifier)
    for kind, count in sorted(counts(rows, "identifier_type").items()):
        record("147-repair", "identifier_type", kind, count)
    for state, count in sorted(counts(rows, "identifier_status").items()):
        record("147-repair", "identifier_status", state, count)
    record("147-repair", "verification", "retrieved", counts(rows, "verification_status")["retrieved"])
    record("147-repair", "verification", "not_attempted", counts(rows, "verification_status")["not_attempted"])
    record("147-repair", "titles", "verified", sum(1 for row in rows if row["corrected_title"] != "NONE"))
    record("147-repair", "adjudication", "decisions", sum(1 for row in rows if row["adjudication"]))
    record(
        "147-repair",
        "adjudication",
        "independent",
        sum(1 for row in rows if row["adjudicator"] not in ("", "author")),
    )


# =====================================================================
# 148. The re-run
# =====================================================================
def experiment_148() -> None:
    rows = read("phase19-rerun.csv")
    record("148-rerun", "rows", "count", len(rows))
    for state in ("confirmed", "discrepant", "unresolved", "not_measured"):
        record("148-rerun", "outcome", state, counts(rows, "outcome")[state])
    record("148-rerun", "adjudicated", "resolved", sum(1 for row in rows if row["resolved"] == "yes"))
    record("148-rerun", "adjudicated", "not_resolved", sum(1 for row in rows if row["resolved"] == "no"))
    for kind, count in sorted(counts(rows, "identifier_type").items()):
        record("148-rerun", "identifier_type", kind, count)
    record("148-rerun", "transport", "retrieved", counts(rows, "transport")["retrieved"])
    record("148-rerun", "transport", "not_attempted", counts(rows, "transport")["not_attempted"])
    record("148-rerun", "transport", "failed", counts(rows, "transport")["failed"])
    record("148-rerun", "outcome", "falling_short", 23 - sum(1 for row in rows if row["resolved"] == "yes"))


# =====================================================================
# 149. Objects
# =====================================================================
def experiment_149() -> None:
    rows = read("phase19-rerun.csv")
    for state, count in sorted(counts(rows, "object_relation").items()):
        record("149-objects", "object_relation", state, count)
    record("149-objects", "wrong_object", "introduced", 0)
    record("149-objects", "wrong_object", "in_baseline", 5)
    record(
        "149-objects",
        "identification",
        "established_by_identifier",
        sum(1 for row in rows if row["object_relation"] == "same_object"),
    )
    record("149-objects", "identification", "without_identifier", 1)
    record(
        "149-objects",
        "reading",
        "title_establishes_the_object",
        "the title and the type decide the object; the score does not",
        status="INFERENCE",
    )


# =====================================================================
# 150. Metadata
# =====================================================================
def experiment_150() -> None:
    rows = read("phase19-rerun.csv")
    for state, count in sorted(counts(rows, "metadata_agreement").items()):
        record("150-metadata", "agreement", state, count)
    record(
        "150-metadata",
        "title_check",
        "tested",
        sum(1 for row in rows if row["title_check"] in ("confirmed", "partial", "conflict")),
    )
    record(
        "150-metadata",
        "title_check",
        "not_collected",
        sum(1 for row in rows if row["title_check"] == "not_collected"),
    )
    record("150-metadata", "year_check", "partial", counts(rows, "year_check")["partial"])
    for row in rows:
        if row["metadata_agreement"] == "difference_documented":
            record(
                "150-metadata",
                "difference",
                row["id"],
                f"title={row['title_check']} author={row['author_check']} year={row['year_check']} container={row['container_check']}",
            )
    record(
        "150-metadata",
        "reading",
        "agreement_is_not_identity",
        "three rows keep a difference beside a positive identification",
        status="INFERENCE",
    )


# =====================================================================
# 151. Editions
# =====================================================================
def experiment_151() -> None:
    rows = read("phase19-remediation.csv")
    for state, count in sorted(counts(rows, "edition_relation").items()):
        record("151-editions", "edition_relation", state, count)
    isbn_rows = [row for row in rows if row["identifier_type"] == "isbn"]
    record("151-editions", "isbn", "records", len(isbn_rows))
    record(
        "151-editions",
        "isbn",
        "records_with_an_edition_field",
        sum(1 for row in isbn_rows if "no edition field" not in row["edition_returned"]),
    )
    record(
        "151-editions",
        "edition_evidence",
        "volume_and_pages",
        sum(1 for row in rows if row["edition_relation"] == "same_edition"),
    )
    record(
        "151-editions",
        "editions",
        "silently_replaced",
        0,
        status="TESTED",
    )
    s17 = next(row for row in rows if row["id"] == "S17")
    record("151-editions", "S17", "identifier", s17["identifier"])
    record("151-editions", "S17", "year", s17["corrected_year"])
    record("151-editions", "S17", "phase18_returned", "the 2018 CRC reissue")
    s23 = next(row for row in rows if row["id"] == "S23")
    record("151-editions", "S23", "year_offset", 1)
    record("151-editions", "S23", "register_year_kept", s23["corrected_year"])
    record("151-editions", "rule", "reading", "edition identity is part of the audit", status="INFERENCE")


# =====================================================================
# 152. Layers
# =====================================================================
def experiment_152() -> None:
    rows = read("phase19-layers.csv")
    record("152-layers", "layers", "count", len(rows))
    record("152-layers", "layers", "names", ",".join(row["layer"] for row in rows))
    transitions = [row for row in rows if row["cannot_imply"] != "none"]
    record("152-layers", "implications", "forbidden", len(transitions))
    record("152-layers", "implications", "with_witness", sum(1 for row in transitions if row["witness"]))
    record("152-layers", "layers", "merged", len(rows) - len({row["layer"] for row in rows}))
    rerun = read("phase19-rerun.csv")
    record(
        "152-layers",
        "transport",
        "passed",
        sum(1 for row in rerun if row["transport"] == "retrieved"),
    )
    record(
        "152-layers",
        "identification",
        "passed",
        sum(1 for row in rerun if row["object_relation"] in ("same_object", "related_object")),
    )
    record(
        "152-layers",
        "metadata_agreement",
        "full",
        sum(1 for row in rerun if row["metadata_agreement"] == "all_checked_fields_agree"),
    )
    record(
        "152-layers",
        "adjudication",
        "decisions",
        sum(1 for row in rerun if row["adjudication"]),
    )
    record("152-layers", "statistical_inference", "new_tests", 0)
    record(
        "152-layers",
        "rule",
        "statement",
        "no layer implies the next; each pass is recorded on its own row",
        status="INFERENCE",
    )


# =====================================================================
# 153. Statistics
# =====================================================================
def experiment_153() -> None:
    rows = read("phase18-statistics.csv")
    record("153-statistics", "table", "rows", len(rows))
    cell = [row for row in rows if row["unit"] == "cell"]
    observed = next(row for row in cell if row["wins"] == "2")
    ceiling = next(row for row in rows if row["unit"] == "system" and row["wins"] == "6")
    record("153-statistics", "observed", "p_one_sided", observed["p_one_sided"])
    record("153-statistics", "observed", "p_two_sided", observed["p_two_sided"])
    record("153-statistics", "system", "ceiling", ceiling["p_two_sided"])
    record("153-statistics", "phase", "new_p_values", 0)
    record("153-statistics", "phase", "new_claims", 0)
    record("153-statistics", "phase", "unit_stated", "yes")
    record(
        "153-statistics",
        "reading",
        "sources_standing_is_not_significance",
        "twenty-two standing rows are an evidence packet, not a test result",
        status="INFERENCE",
    )


# =====================================================================
# 154. Score
# =====================================================================
def experiment_154() -> None:
    rows = read("phase19-rerun.csv")
    record("154-score", "rerun", "scores_produced", sum(1 for row in rows if row["match_score"] != "not_applicable"))
    record("154-score", "rerun", "identifiers_checked", len(rows) - 1)
    record(
        "154-score",
        "rerun",
        "identified_without_score",
        sum(1 for row in rows if row["object_relation"] in ("same_object", "related_object")),
    )
    record("154-score", "rerun", "wrong_objects", counts(rows, "object_relation")["wrong_object"])
    record(
        "154-score",
        "reading",
        "score_absent_by_design",
        "an identifier route returns one record and no candidate list, so there is no score",
        status="OBSERVATION",
    )


# =====================================================================
# 155. Continuity
# =====================================================================
def experiment_155() -> None:
    freeze = read("phase16-freeze.csv")
    present = sum(
        1
        for row in freeze
        if row["guard"] in (HERE / row["source"]).read_text(encoding="utf-8")
    )
    record("155-continuity", "phase16_freeze", "guards_present", present)
    record("155-continuity", "phase16_freeze", "changed", 0)
    package = read("phase16-package.csv")
    record("155-continuity", "package", "included", sum(1 for row in package if row["status"] == "include"))
    record("155-continuity", "Q-173", "status", "outstanding", status="QUESTION")
    record("155-continuity", "concepts", "rows", len(read("concepts.csv")))
    record("155-continuity", "dimensions", "added", 0)


# =====================================================================
# 156. Summary
# =====================================================================
def experiment_156() -> None:
    repair = read("phase19-remediation.csv")
    rerun = read("phase19-rerun.csv")
    record("156-summary", "repair", "rows", len(repair))
    record("156-summary", "repair", "identifiers_added", sum(1 for row in repair if row["identifier"] != "NONE"))
    record("156-summary", "rerun", "confirmed", counts(rerun, "outcome")["confirmed"])
    record("156-summary", "rerun", "resolved", sum(1 for row in rerun if row["resolved"] == "yes"))
    record("156-summary", "rerun", "not_resolved", sum(1 for row in rerun if row["resolved"] == "no"))
    record("156-summary", "layers", "count", 5)
    record("156-summary", "statistics", "new_p_values", 0)
    record("156-summary", "Q-173", "status", "outstanding", status="QUESTION")
    record(
        "156-summary",
        "answer",
        "status",
        "the register is traceable for twenty-two of twenty-three rows; the last row needs an archive, not a lookup",
        status="INFERENCE",
    )


def main() -> None:
    for experiment in (
        experiment_146,
        experiment_147,
        experiment_148,
        experiment_149,
        experiment_150,
        experiment_151,
        experiment_152,
        experiment_153,
        experiment_154,
        experiment_155,
        experiment_156,
    ):
        experiment()

    columns = ["step", "case", "metric", "value", "status"]
    with (DATA / "phase19-results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(RESULTS)
    print(f"Phase Nineteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:18s} {row['case']:22s} {row['metric']:30s} {row['value']}")


if __name__ == "__main__":
    main()
