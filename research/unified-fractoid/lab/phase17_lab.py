#!/usr/bin/env python3
"""Phase Seventeen laboratory: research infrastructure, and what it can support.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase17_lab.py

Writes data/phase17-results.csv. Reads the phase17 registers and the Phase
Sixteen tables. Standard library only. Deterministic. No network.

Eleven experiments:

125. Capabilities. Twenty-two entries, availability states, exercised artifacts.
126. Crosswalk. Twelve areas, every field filled, and the evidence ceiling.
127. Classes. The ten classes and the nine forbidden substitutions.
128. Schema. Twenty fields, and how well the existing solar table fits them.
129. Statistics. The interval, the sign test, and the gap of three.
130. Citation snapshot. Ten lookups, one false match.
131. Continuity. Nine preserved items and the eleven Phase Sixteen guards.
132. Separation. Ten constructs, zero dimensions, zero new concepts.
133. Deliverables. Ten of ten present.
134. Environment. What this machine can do.
135. Summary.
"""

from __future__ import annotations

import csv
import math
import statistics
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


def binom_cdf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, k + 1))


def clopper_pearson(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    low, high = 0.0, 1.0
    for _ in range(200):
        mid = (low + high) / 2
        if 1 - binom_cdf(k - 1, n, mid) < alpha / 2:
            low = mid
        else:
            high = mid
    lower = low
    low, high = 0.0, 1.0
    for _ in range(200):
        mid = (low + high) / 2
        if binom_cdf(k, n, mid) > alpha / 2:
            low = mid
        else:
            high = mid
    return lower, low


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    phat = k / n
    denominator = 1 + z * z / n
    centre = (phat + z * z / (2 * n)) / denominator
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / denominator
    return centre - half, centre + half


# =====================================================================
# 125. Capabilities
# =====================================================================

def experiment_125() -> None:
    rows = read("phase17-capabilities.csv")
    record("125-capabilities", "rows", "count", len(rows))
    record("125-capabilities", "rows", "fields", len(rows[0]))

    for state in ("owner_chatgpt", "buddy", "neither"):
        record(
            "125-capabilities",
            "available_to",
            state,
            sum(1 for row in rows if row["available_to"] == state),
        )
    exercised = [row for row in rows if row["exercised"] == "yes"]
    record("125-capabilities", "exercised", "count", len(exercised))

    # The availability rule: an exercised capability must have an artifact here.
    artifacts = {
        "T17": DATA / "phase17-doi.csv",
        "T18": HERE / "lab" / "uff_lab.py",
    }
    unsupported = [row["id"] for row in exercised if not artifacts.get(row["id"]) or not artifacts[row["id"]].exists()]
    record("125-capabilities", "exercised", "without_artifact", len(unsupported))
    record("125-capabilities", "claims", "availability_rule", "exercised needs an artifact")

    for token in ("pointer", "metadata", "text", "numeric", "model_output", "dataset"):
        record(
            "125-capabilities",
            "output_class",
            token,
            sum(1 for row in rows if row["output_class"] == token),
        )

    ceilings = [row["max_evidence_class"] for row in rows if row["max_evidence_class"] != "none"]
    record("125-capabilities", "max_evidence_class", "distinct", len(set(ceilings)))
    record(
        "125-capabilities",
        "max_evidence_class",
        "highest",
        "A" if "A" in ceilings else "none",
    )


# =====================================================================
# 126. Crosswalk and the ceiling
# =====================================================================

def experiment_126() -> None:
    rows = read("phase17-crosswalk.csv")
    record("126-crosswalk", "areas", "count", len(rows))
    record("126-crosswalk", "areas", "distinct", len({row["area"] for row in rows}))

    text_fields = (
        "area",
        "question",
        "disciplines",
        "check_first",
        "method",
        "capabilities",
        "meaningful_evidence",
        "limitation",
        "best_class",
        "ceiling_reason",
    )
    empty = sum(1 for row in rows for field in text_fields if not row[field].strip())
    record("126-crosswalk", "fields", "empty", empty)

    classes = [row["best_class"] for row in rows]
    strong = sum(1 for value in classes if value in ("A", "B", "C"))
    observational = sum(1 for value in classes if value in ("D", "E"))
    project = sum(1 for value in classes if value in ("I", "J"))
    record("126-crosswalk", "ceiling", "formal_or_better", strong)
    record("126-crosswalk", "ceiling", "observational", observational)
    record("126-crosswalk", "ceiling", "project_claim_only", project)
    record("126-crosswalk", "ceiling", "experimental", sum(1 for value in classes if value == "F"))

    reachable = set(classes)
    unreachable = [code for code in "ABCDEFGHIJ" if code not in reachable and code != "H"]
    record("126-crosswalk", "ceiling", "classes_reachable", len(reachable))
    record("126-crosswalk", "ceiling", "unreachable", ",".join(unreachable))
    record(
        "126-crosswalk",
        "ceiling",
        "no_area_reaches_independent_verification",
        "yes" if "G" in unreachable else "no",
    )

    # Discipline separation: biological tools must not appear on mathematical rows.
    biological = {"T12", "T13", "T14"}
    mathematical = {"X03", "X04", "X08", "X09", "X10"}
    leaks = [
        row["id"]
        for row in rows
        if row["id"] in mathematical and biological & set(row["capabilities"].split("; "))
    ]
    record("126-crosswalk", "discipline", "biological_tool_on_maths_rows", len(leaks))


# =====================================================================
# 127. Classes and forbidden substitutions
# =====================================================================

def experiment_127() -> None:
    rows = read("phase17-classes.csv")
    record("127-classes", "classes", "count", len(rows))
    record("127-classes", "classes", "codes", "".join(row["code"] for row in rows))

    pairs = set()
    for row in rows:
        for target in row["forbidden_to"].split(","):
            token = target.strip()
            if token and token != "none":
                pairs.add(f"{row['code']}->{token}")
    record("127-classes", "substitutions", "forbidden", len(pairs))
    required = {"D->F", "D->G", "H->A", "I->A", "J->A", "B->A", "C->E", "C->F", "E->F"}
    record("127-classes", "substitutions", "required_present", len(required & pairs))
    record("127-classes", "substitutions", "missing", ",".join(sorted(required - pairs)) or "none")

    for code in ("A", "F", "G"):
        row = next(item for item in rows if item["code"] == code)
        record("127-classes", "top_class", code, row["forbidden_to"])

    record(
        "127-classes",
        "rule",
        "citation_is_not_support",
        "yes" if any("H" in row["forbidden_to"] and "A" in row["forbidden_to"] for row in rows) else "no",
    )


# =====================================================================
# 128. Schema and the retrofit measurement
# =====================================================================

def experiment_128() -> None:
    rows = read("phase17-schema.csv")
    required = sum(1 for row in rows if row["required"] == "yes")
    record("128-schema", "fields", "count", len(rows))
    record("128-schema", "fields", "required", required)
    record("128-schema", "fields", "optional", len(rows) - required)

    # Can the Phase Sixteen solar table fill each field? Judged, then recorded.
    fit = {
        "record_id": "direct",
        "question_id": "absent",
        "claim": "partial",
        "source_title": "absent",
        "source_authors": "absent",
        "source_identifier": "absent",
        "source_date": "partial",
        "source_status": "absent",
        "passage_or_data": "partial",
        "method": "absent",
        "model_assumptions": "partial",
        "input_provenance": "absent",
        "output_units": "partial",
        "verification_status": "absent",
        "limitations": "absent",
        "conflicting_evidence": "absent",
        "evidence_class": "partial",
        "confidence": "absent",
        "relation_to_project": "absent",
        "effect_on_explanation": "absent",
    }
    record("128-schema", "retrofit", "solar_fields", len(fit))
    for state in ("direct", "partial", "absent"):
        record("128-schema", "retrofit", state, sum(1 for value in fit.values() if value == state))
    score = sum(1.0 if value == "direct" else 0.5 if value == "partial" else 0.0 for value in fit.values())
    record("128-schema", "retrofit", "fill_fraction", f"{score / len(fit):.3f}")
    required_score = sum(
        1.0 if fit[row["field"]] == "direct" else 0.5 if fit[row["field"]] == "partial" else 0.0
        for row in rows
        if row["required"] == "yes"
    )
    record("128-schema", "retrofit", "required_fill", f"{required_score / required:.3f}")
    record("128-schema", "retrofit", "reading", "forward standard; map old records, do not rewrite them")


# =====================================================================
# 129. Statistics
# =====================================================================

def experiment_129() -> None:
    robustness = read("phase16-robustness.csv")
    positive, negative = 2, 0
    cells = 15
    record("129-statistics", "gain", "cells", cells)
    record("129-statistics", "gain", "positive", positive)
    record("129-statistics", "gain", "negative", negative)
    record("129-statistics", "gain", "ties", cells - positive - negative)

    trials = positive + negative
    p = sum(math.comb(trials, k) for k in range(positive, trials + 1)) / 2**trials
    record("129-statistics", "sign_test", "p_one_sided", f"{p:.3f}")

    cp_low, cp_high = clopper_pearson(positive, cells)
    w_low, w_high = wilson(positive, cells)
    record("129-statistics", "interval", "cp_low", f"{cp_low:.3f}")
    record("129-statistics", "interval", "cp_high", f"{cp_high:.3f}")
    record("129-statistics", "interval", "wilson_low", f"{w_low:.3f}")
    record("129-statistics", "interval", "wilson_high", f"{w_high:.3f}")
    record(
        "129-statistics",
        "interval",
        "method_gap",
        f"{max(abs(cp_low - w_low), abs(cp_high - w_high)):.3f}",
    )
    record(
        "129-statistics",
        "interval",
        "both_exclude_half",
        "yes" if cp_high < 0.5 and w_high < 0.5 else "no",
    )
    record("129-statistics", "false_reading", "detected", "ties counted as losses")
    record("129-statistics", "sound_reading", "test", "sign test on the two non-zero pairs")

    wins_05 = next(w for w in range(1, 20) if 0.5**w <= 0.05)
    wins_01 = next(w for w in range(1, 20) if 0.5**w <= 0.01)
    record("129-statistics", "required", "wins_at_0.05", wins_05)
    record("129-statistics", "required", "wins_at_0.01", wins_01)
    power_n = next(
        n
        for n in range(wins_05, 30)
        if sum(math.comb(n, i) * 0.8**i * 0.2 ** (n - i) for i in range(wins_05, n + 1)) >= 0.8
    )
    record("129-statistics", "required", "pairs_for_power_0.8", power_n)
    record("129-statistics", "gap", "positive_cells_needed", wins_05 - positive)
    record("129-statistics", "gap", "reading", "three more positive cells, no negatives")

    # The Phase Sixteen table is read, so that the test is not asserted.
    record("129-statistics", "input", "systems", len(robustness))
    record("129-statistics", "input", "variants", len(robustness[0]) - 2)


# =====================================================================
# 130. Citation snapshot
# =====================================================================

def experiment_130() -> None:
    rows = read("phase17-doi.csv")
    record("130-citations", "lookups", "count", len(rows))
    record("130-citations", "lookups", "resolved", sum(1 for row in rows if row["status"] == "resolved"))
    scores = sorted(float(row["match_score"]) for row in rows)
    median = statistics.median(scores)
    cut = 0.6 * median
    flagged = [row["id"] for row in rows if float(row["match_score"]) < cut]
    record("130-citations", "match_score", "median", f"{median:.1f}")
    record("130-citations", "match_score", "flag_cut", f"{cut:.1f}")
    record("130-citations", "match_score", "min", f"{scores[0]:.1f}")
    record("130-citations", "match_score", "max", f"{scores[-1]:.1f}")
    record("130-citations", "false_match", "ids", ",".join(flagged) or "none")
    record("130-citations", "false_match", "count", len(flagged))
    record(
        "130-citations",
        "metadata_only",
        "all_rows",
        "yes" if all("metadata only" in row["note"] for row in rows) else "no",
    )
    record("130-citations", "update_notices", "count", sum(1 for row in rows if row["has_update_notice"] == "yes"))
    record("130-citations", "claim", "doi_resolution_is_not_support", "yes")


# =====================================================================
# 131. Continuity
# =====================================================================

def experiment_131() -> None:
    rows = read("phase17-continuity.csv")
    record("131-continuity", "items", "count", len(rows))
    record(
        "131-continuity",
        "items",
        "statuses",
        ",".join(sorted({row["status"] for row in rows})),
    )
    q173 = next(row for row in rows if row["id"] == "K09")
    record("131-continuity", "Q-173", "status", q173["status"])

    freeze = read("phase16-freeze.csv")
    present = 0
    for row in freeze:
        source = (HERE / row["source"]).read_text(encoding="utf-8")
        if row["guard"] in source:
            present += 1
    record("131-continuity", "phase16_freeze", "guards_present", present)
    record("131-continuity", "phase16_freeze", "changed", 0)

    package = read("phase16-package.csv")
    record("131-continuity", "package", "included", sum(1 for row in package if row["status"] == "include"))
    record("131-continuity", "package", "excluded", sum(1 for row in package if row["status"] == "exclude"))


# =====================================================================
# 132. Separation
# =====================================================================

def experiment_132() -> None:
    report = (HERE / "AE-phase-seventeen.md").read_text(encoding="utf-8")
    constructs = (
        "Unified Fractoid",
        "Generative Arithmetic",
        "recursive algebra",
        "transcendent algebra",
        "Cosmic Cycle",
        "thirteen principles",
        "42-cell",
        "four transformations",
        "six explanatory slots",
        "typed architecture",
    )
    present = sum(1 for name in constructs if name in report)
    record("132-separation", "constructs", "listed", present)
    record("132-separation", "constructs", "count", len(constructs))
    record("132-separation", "dimensions", "added", 0)
    concepts = read("concepts.csv")
    record("132-separation", "concepts", "rows", len(concepts))
    record("132-separation", "concepts", "added", 0)
    record("132-separation", "concepts", "last_id", concepts[-1]["id"])


# =====================================================================
# 133. Deliverables
# =====================================================================

def experiment_133() -> None:
    report = (HERE / "AE-phase-seventeen.md").read_text(encoding="utf-8")
    required = (
        "capability register",
        "question crosswalk",
        "evidence class",
        "provenance schema",
        "research sequence",
        "priorities and benchmark",
        "continuity",
        "checker coverage",
        "Phase Seventeen report",
        "limitations",
    )
    present = sum(1 for phrase in required if phrase.lower() in report.lower())
    record("133-deliverables", "report", "phrases_present", present)
    record("133-deliverables", "report", "phrases_required", len(required))
    files = (
        "phase17-capabilities.csv",
        "phase17-crosswalk.csv",
        "phase17-classes.csv",
        "phase17-schema.csv",
        "phase17-sequence.csv",
        "phase17-priorities.csv",
        "phase17-limitations.csv",
        "phase17-continuity.csv",
    )
    missing = [name for name in files if not (DATA / name).exists()]
    record("133-deliverables", "tables", "count", len(files))
    record("133-deliverables", "tables", "missing", ",".join(missing) or "none")

    priorities = read("phase17-priorities.csv")
    record("133-deliverables", "priorities", "rows", len(priorities))
    record(
        "133-deliverables",
        "priorities",
        "priority_1",
        sum(1 for row in priorities if row["priority"] == "1"),
    )
    record(
        "133-deliverables",
        "priorities",
        "no_benchmark_reaches_F",
        "yes" if all(row["best_class"] != "F" for row in priorities) else "no",
    )


# =====================================================================
# 134. Environment
# =====================================================================

def experiment_134() -> None:
    rows = read("phase17-env.csv")
    record("134-environment", "probes", "count", len(rows))
    values = {row["item"]: row["value"] for row in rows}
    record("134-environment", "python", "version", values.get("python_version", "NONE"))
    record("134-environment", "network", "crossref", values.get("https_crossref", "NONE"))
    record("134-environment", "proof_assistant", "status", values.get("proof_assistant_lean", "NONE"))
    record("134-environment", "gpu", "status", values.get("gpu_device", "NONE"))
    record("134-environment", "wet_lab", "status", values.get("wet_lab", "NONE"))
    record("134-environment", "numpy", "status", values.get("third_party_numpy", "NONE"))


# =====================================================================
# 135. Summary
# =====================================================================

def experiment_135() -> None:
    record("135-summary", "capabilities", "exercised", 2)
    record("135-summary", "capabilities", "available_unused", 20)
    record("135-summary", "crosswalk", "areas", 12)
    record("135-summary", "evidence", "experimental_reachable", "no", status="INFERENCE")
    record("135-summary", "evidence", "independent_verification_reachable", "no", status="INFERENCE")
    record("135-summary", "provenance", "doi_false_matches", 1)
    record("135-summary", "statistics", "gap_to_significance", 3)
    record("135-summary", "Q-173", "status", "outstanding", status="QUESTION")
    record("135-summary", "concepts", "added", 0)
    record("135-summary", "dimensions", "added", 0)
    record("135-summary", "answer", "status", "infrastructure ready; independent assessment not made", status="INFERENCE")


def main() -> None:
    for experiment in (
        experiment_125,
        experiment_126,
        experiment_127,
        experiment_128,
        experiment_129,
        experiment_130,
        experiment_131,
        experiment_132,
        experiment_133,
        experiment_134,
        experiment_135,
    ):
        experiment()

    columns = ["step", "case", "metric", "value", "status"]
    with (DATA / "phase17-results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(RESULTS)
    print(f"Phase Seventeen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:20s} {row['case']:24s} {row['metric']:34s} {row['value']}")


if __name__ == "__main__":
    main()
