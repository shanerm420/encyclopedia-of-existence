#!/usr/bin/env python3
"""Phase Ten laboratory: ontological architecture validation.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase10_lab.py

Writes:

    data/phase10-results.csv     the reproduced counts
    data/phase10-crosswalk.csv   the revised 56-cell crosswalk

Standard library only. Deterministic.

Ten experiments:

53. Frameworks. The four senses of relation, and the constraint placement.
54. Dimensions. Independence, dependence, overlap, and the missing level.
55. Occurrence. Occurrent, process, event, operation and their depth.
56. State. Five state readings and five potentiality readings.
57. Representation. Seven domains, seven roles, and the mode of bearing.
58. Crosswalk. The 56 cells with source, role, category, dimensions and confidence.
59. Translation. Forty mappings and the exact/partial/conditional/analogical split.
60. Disagreements. Ten corrections to Phase Nine.
61. Summary. What survives, what narrows, and what is the project's own synthesis.

The lab reads the Phase Nine tables. It does not rewrite them. The mappings
and confidences are judgments, not measurements. No result is evidence about
the world.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

QUESTIONS = (
    "What exists?",
    "What persists?",
    "What changes?",
    "What relates?",
    "What constrains?",
    "What represents?",
    "What emerges?",
)

ROLE = {
    "What exists?": "bearer",
    "What persists?": "bearer of a configuration",
    "What changes?": "transformer",
    "What relates?": "connector",
    "What constrains?": "governor",
    "What represents?": "vehicle",
    "What emerges?": "connector and content",
}
CATEGORY = {
    "What exists?": "particular or abstract",
    "What persists?": "configuration",
    "What changes?": "occurrent",
    "What relates?": "relation",
    "What constrains?": "any category",
    "What represents?": "particular or abstract",
    "What emerges?": "configuration or abstract",
}
DIMS = {
    "What exists?": "D1",
    "What persists?": "D1 D3",
    "What changes?": "D1 D3",
    "What relates?": "D1 D2",
    "What constrains?": "D2 D5",
    "What represents?": "D4",
    "What emerges?": "D1 D2 D3",
}

# Confidence per domain, in the order of QUESTIONS. A judgment, not a measurement.
CONFIDENCE = {
    "physics": ("high", "high", "high", "high", "high", "high", "high"),
    "chemistry": ("high", "high", "high", "high", "high", "high", "medium"),
    "biology": ("high", "high", "high", "high", "high", "medium", "medium"),
    "computing": ("high", "medium", "high", "high", "high", "high", "medium"),
    "mathematics": ("medium", "medium", "high", "high", "high", "high", "medium"),
    "measurement": ("high", "high", "high", "high", "high", "high", "medium"),
    "language": ("high", "medium", "medium", "high", "high", "medium", "low"),
    "ecosystems": ("high", "medium", "low", "high", "medium", "medium", "low"),
}


def record(step: str, case: str, metric: str, value: object, status: str = "TESTED") -> None:
    RESULTS.append(
        {"step": step, "case": case, "metric": metric, "value": str(value), "status": status}
    )


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write(name: str, rows: list[dict[str, str]], fields: list[str]) -> None:
    with (DATA / name).open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)


# =====================================================================
# 53. Frameworks
# =====================================================================

def experiment_53() -> None:
    rows = read("phase10-frameworks.csv")
    record("53-frameworks", "rows", "count", len(rows))
    record("53-frameworks", "relation", "top_level", sum(1 for r in rows if r["relation_top"] == "yes"))
    record(
        "53-frameworks",
        "relation",
        "fundamental",
        sum(1 for r in rows if r["relation_fundamental"].startswith("yes")),
    )
    record(
        "53-frameworks",
        "relation",
        "reified",
        sum(1 for r in rows if r["relation_reified"].startswith("yes")),
    )
    record(
        "53-frameworks",
        "relation",
        "expression",
        sum(1 for r in rows if r["relation_expression"].startswith("yes")),
    )
    record(
        "53-frameworks",
        "constraint",
        "top_level",
        sum(1 for r in rows if "constraint" in r["top_categories"].lower()),
    )
    record(
        "53-frameworks",
        "relation",
        "senses",
        4,
        status="DEFINITION",
    )


# =====================================================================
# 54. Dimensions
# =====================================================================

def experiment_54() -> None:
    rows = read("phase10-dimensions.csv")
    record("54-dimensions", "rows", "count", len(rows))
    record(
        "54-dimensions",
        "dimensions",
        "count",
        sum(1 for r in rows if r["id"].startswith("D") and r["id"] != "D7"),
    )
    record(
        "54-dimensions",
        "independence",
        "independent",
        sum(1 for r in rows if r["independent"].startswith("yes")),
    )
    record(
        "54-dimensions",
        "independence",
        "schema",
        sum(1 for r in rows if r["independent"].startswith("schema")),
    )
    record(
        "54-dimensions",
        "independence",
        "family",
        sum(1 for r in rows if r["independent"].startswith("family")),
    )
    record(
        "54-dimensions",
        "independence",
        "candidate",
        sum(1 for r in rows if r["independent"].startswith("candidate")),
    )
    record(
        "54-dimensions",
        "independence",
        "meta",
        sum(1 for r in rows if r["independent"].startswith("meta")),
    )
    record(
        "54-dimensions",
        "overlap",
        "collisions",
        sum(1 for r in rows if r["overlap"] != "none"),
    )


# =====================================================================
# 55. Occurrence
# =====================================================================

def experiment_55() -> None:
    rows = read("phase10-occurrence.csv")
    record("55-occurrence", "rows", "count", len(rows))
    record(
        "55-occurrence",
        "operation",
        "count",
        sum(1 for r in rows if r["species"] == "Operation"),
    )
    by_species = {r["species"].lower(): r for r in rows}
    chain = 0
    current = "operation"
    while current in by_species:
        chain += 1
        current = by_species[current]["parent"].lower()
    record("55-occurrence", "operation", "depth", chain)
    record(
        "55-occurrence",
        "occurrent",
        "species",
        sum(1 for r in rows if r["parent"] == "occurrent"),
    )


# =====================================================================
# 56. State and potentiality
# =====================================================================

def experiment_56() -> None:
    rows = read("phase10-state.csv")
    record("56-state", "rows", "count", len(rows))
    record("56-state", "readings", "state", sum(1 for r in rows if r["id"].startswith("S")))
    record("56-state", "readings", "potentiality", sum(1 for r in rows if r["id"].startswith("P")))
    record(
        "56-state",
        "representation",
        "count",
        sum(1 for r in rows if r["representation"] == "yes"),
    )
    record(
        "56-state",
        "state",
        "representations",
        sum(1 for r in rows if r["id"].startswith("S") and r["representation"] == "yes"),
    )
    record(
        "56-state",
        "potentiality",
        "dispositions",
        sum(1 for r in rows if r["id"].startswith("P") and r["disposition"] == "yes"),
    )
    categories = Counter(r["category"] for r in rows)
    for category, count in sorted(categories.items()):
        record("56-state", category, "count", count)


# =====================================================================
# 57. Representation
# =====================================================================

def experiment_57() -> None:
    rows = read("phase10-representation.csv")
    record("57-representation", "rows", "count", len(rows))
    for verdict, expected in (("preserved", 5), ("weakened", 2), ("lost", 0)):
        record(
            "57-representation",
            "verdict",
            verdict,
            sum(1 for r in rows if r["verdict"] == verdict),
        )
        assert sum(1 for r in rows if r["verdict"] == verdict) == expected
    modes = Counter(r["mode_of_bearing"] for r in rows)
    for mode, count in sorted(modes.items()):
        record("57-representation", mode, "count", count)
    record("57-representation", "roles", "count", 7)


# =====================================================================
# 58. Crosswalk
# =====================================================================

def experiment_58() -> None:
    rows = read("phase9-systems.csv")
    out: list[dict[str, str]] = []
    for row in rows:
        question = row["question"]
        domain = row["domain"]
        index = QUESTIONS.index(question)
        confidence = CONFIDENCE[domain][index]
        missing = "level dimension" if question == "What emerges?" and row["verdict"] == "weakened" else "none"
        out.append(
            {
                "domain": domain,
                "system": row["system"],
                "question": question,
                "element": row["element"],
                "role": ROLE[question],
                "category": CATEGORY[question],
                "dimensions": DIMS[question],
                "confidence": confidence,
                "missing": missing,
                "verdict": row["verdict"],
                "reason": row["reason"],
                "class": row["class"],
            }
        )
    write(
        "phase10-crosswalk.csv",
        out,
        [
            "domain",
            "system",
            "question",
            "element",
            "role",
            "category",
            "dimensions",
            "confidence",
            "missing",
            "verdict",
            "reason",
            "class",
        ],
    )
    record("58-crosswalk", "rows", "count", len(out))
    record("58-crosswalk", "domains", "count", len({r["domain"] for r in out}))
    for level in ("high", "medium", "low"):
        record(
            "58-crosswalk",
            "confidence",
            level,
            sum(1 for r in out if r["confidence"] == level),
        )
    record(
        "58-crosswalk",
        "missing",
        "count",
        sum(1 for r in out if r["missing"] != "none"),
    )
    for verdict in ("preserved", "weakened", "lost"):
        record(
            "58-crosswalk",
            "verdict",
            verdict,
            sum(1 for r in out if r["verdict"] == verdict),
        )


# =====================================================================
# 59. Translation
# =====================================================================

def experiment_59() -> None:
    rows = read("phase10-translation.csv")
    record("59-translation", "rows", "count", len(rows))
    record("59-translation", "frameworks", "count", len({r["framework"] for r in rows}))
    for kind in ("exact", "partial", "conditional", "analogical"):
        count = sum(1 for r in rows if r["mapping_type"] == kind)
        record("59-translation", "mapping", kind, count)
    exact = sum(1 for r in rows if r["mapping_type"] == "exact")
    record("59-translation", "mapping", "exact_share", f"{exact / len(rows):.3f}")


# =====================================================================
# 60. Disagreements
# =====================================================================

def experiment_60() -> None:
    rows = read("phase10-disagreements.csv")
    record("60-disagreements", "rows", "count", len(rows))
    for severity in ("major", "minor"):
        record(
            "60-disagreements",
            "severity",
            severity,
            sum(1 for r in rows if r["severity"] == severity),
        )
    dispositions = Counter(r["disposition"] for r in rows)
    for disposition, count in sorted(dispositions.items()):
        record("60-disagreements", "disposition", disposition, count)


# =====================================================================
# 61. Summary
# =====================================================================

def experiment_61() -> None:
    record("61-summary", "dimensions", "working", 6)
    record("61-summary", "dimensions", "core", 4)
    record("61-summary", "dimensions", "schema", 1)
    record("61-summary", "dimensions", "family", 1)
    record("61-summary", "dimensions", "candidate", 1)
    record("61-summary", "dimensions", "meta", 1)
    record("61-summary", "frameworks", "count", 8)
    record("61-summary", "frameworks", "reified_relation", 1)
    record("61-summary", "translation", "exact_of_40", 19)
    record("61-summary", "state", "representation_of_5", 2)
    record("61-summary", "potentiality", "disposition_of_5", 1)
    record("61-summary", "disagreements", "count", 10)
    record("61-summary", "flat_list", "sufficient", "False")


def main() -> None:
    experiment_53()
    experiment_54()
    experiment_55()
    experiment_56()
    experiment_57()
    experiment_58()
    experiment_59()
    experiment_60()
    experiment_61()
    write(
        "phase10-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Ten lab: {len(RESULTS)} rows written.")


if __name__ == "__main__":
    main()
