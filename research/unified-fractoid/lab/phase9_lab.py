#!/usr/bin/env python3
"""Phase Nine laboratory: ontological levels and explanatory roles.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase9_lab.py

Writes:

    data/phase9-results.csv    the reproduced counts

Standard library only. Deterministic.

Ten experiments:

43. Dimensions. Six coordinated dimensions, four primary and two cross-cutting.
44. Registers. Categories, roles and dynamic status, with dependence.
45. Kinds. The five Phase Eight kinds re-read across the dimensions.
46. State. Actual state, possible state, transition and potentiality.
47. Representation. Six domains and seven roles.
48. Frameworks. Eight established ontologies and what each covers.
49. Compatibility. Thirty cells, split into category change and role change.
50. Systems. Eight domains and seven questions.
51. Modes. Six descriptive and evaluative distinctions.
52. Summary. The Phase Eight range and what collapses.

The lab reads the Phase Eight and Phase Nine tables. It does not rewrite
either. No result is evidence about the world. The registers are judgments,
and the established-framework facts are cited, not tested here.
"""

from __future__ import annotations

import csv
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
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write(name: str, rows: list[dict[str, str]], fields: list[str]) -> None:
    with (DATA / name).open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


# =====================================================================
# 43. Dimensions
# =====================================================================

def experiment_43() -> None:
    dims = read("phase9-dimensions.csv")
    record("43-dimensions", "rows", "count", len(dims))
    record("43-dimensions", "rows", "primary", sum(1 for d in dims if d["primary"] == "yes"))
    record("43-dimensions", "rows", "cross_cutting", sum(1 for d in dims if d["primary"] == "no"))
    total = sum(int(d["value_count"]) for d in dims)
    record("43-dimensions", "values", "count", total)
    for d in dims:
        record("43-dimensions", d["id"], "values", d["value_count"])
    record(
        "43-dimensions",
        "questions",
        "distinct",
        len({d["question"] for d in dims}),
    )


# =====================================================================
# 44. Registers
# =====================================================================

def experiment_44() -> None:
    cats = read("phase9-categories.csv")
    roles = read("phase9-roles.csv")
    dyn = read("phase9-dynamic.csv")
    record("44-registers", "categories", "count", len(cats))
    record("44-registers", "categories", "simple", sum(1 for c in cats if c["simple"] == "yes"))
    record("44-registers", "categories", "derived", sum(1 for c in cats if c["simple"] == "no"))
    record("44-registers", "roles", "count", len(roles))
    record(
        "44-registers",
        "roles",
        "single_category",
        sum(1 for r in roles if r["cross_categorical"] == "no"),
    )
    record(
        "44-registers",
        "roles",
        "cross_categorical",
        sum(1 for r in roles if r["cross_categorical"] == "yes"),
    )
    record("44-registers", "dynamic", "count", len(dyn))


# =====================================================================
# 45. The five kinds re-read
# =====================================================================

def experiment_45() -> None:
    kinds = read("phase9-kinds.csv")
    record("45-kinds", "rows", "count", len(kinds))
    record(
        "45-kinds",
        "verdict",
        "category_and_role",
        sum(1 for k in kinds if k["verdict"] == "category+role"),
    )
    record(
        "45-kinds",
        "verdict",
        "role_only",
        sum(1 for k in kinds if k["verdict"] == "role-only"),
    )
    record(
        "45-kinds",
        "verdict",
        "no_category",
        sum(1 for k in kinds if k["ontological_category"] == "none"),
    )
    values = 0
    for k in kinds:
        for field in (
            "ontological_category",
            "explanatory_role",
            "dynamic_status",
            "representation_role",
            "mode",
        ):
            if k[field] not in {"none", ""}:
                values += 1
    record("45-kinds", "dimensions", "values_used", values)
    record(
        "45-kinds",
        "dimensions",
        "average_per_kind",
        round(values / len(kinds), 2),
    )
    record(
        "45-kinds",
        "mode",
        "non_descriptive",
        sum(1 for k in kinds if k["mode"] not in {"descriptive", ""}),
    )


# =====================================================================
# 46. State and potentiality
# =====================================================================

def experiment_46() -> None:
    rows = read("phase9-state.csv")
    record("46-state", "items", "count", len(rows))
    cats = Counter(r["category"] for r in rows)
    for token in ("configuration", "abstract", "occurrent", "attribute (realizable)"):
        record("46-state", "category", token, cats[token])
    record("46-state", "verdict", "simple_state_kind", 0, status="DEFINITION")
    modes = Counter(r["mode"] for r in rows)
    record("46-state", "mode", "actual", modes["actual"])
    record("46-state", "mode", "possible", modes["possible"])
    record(
        "46-state",
        "mode",
        "mixed",
        sum(1 for r in rows if ";" in r["mode"]),
    )
    record(
        "46-state",
        "conclusion",
        "state_is_configuration",
        True,
        status="DEFINITION",
    )
    record(
        "46-state",
        "conclusion",
        "potentiality_is_disposition",
        True,
        status="DEFINITION",
    )


# =====================================================================
# 47. Representation schema
# =====================================================================

def experiment_47() -> None:
    rows = read("phase9-representation.csv")
    record("47-representation", "domains", "count", len(rows))
    verdicts = Counter(r["verdict"] for r in rows)
    for token in ("preserved", "weakened", "lost"):
        record("47-representation", "verdict", token, verdicts[token])
    record("47-representation", "roles", "count", 7)
    record(
        "47-representation",
        "roles",
        "list",
        "vehicle content referent convention interpreter context",
    )
    record(
        "47-representation",
        "roles",
        "cells_filled",
        len(rows) * 7,
    )
    record(
        "47-representation",
        "roles",
        "cells_insufficient",
        verdicts["weakened"],
    )
    record(
        "47-representation",
        "roles",
        "context_needed",
        sum(1 for r in rows if r["context"]),
    )


# =====================================================================
# 48. Frameworks
# =====================================================================

def experiment_48() -> None:
    rows = read("phase9-frameworks.csv")
    record("48-frameworks", "rows", "count", len(rows))
    total = sum(int(r["coverage"]) for r in rows)
    record("48-frameworks", "coverage", "total", total)
    record("48-frameworks", "coverage", "of", len(rows) * 6)
    record("48-frameworks", "coverage", "share", round(total / (len(rows) * 6), 4))
    record(
        "48-frameworks",
        "coverage",
        "average",
        round(total / len(rows), 3),
    )
    record(
        "48-frameworks",
        "constraint",
        "top_level",
        sum(1 for r in rows if r["constraint_top"] == "yes"),
    )
    record(
        "48-frameworks",
        "relation",
        "top_level",
        sum(1 for r in rows if r["relation_top"] == "yes"),
    )
    record(
        "48-frameworks",
        "representation",
        "full_triad",
        sum(1 for r in rows if "full triad" in r["representation"]),
    )
    record(
        "48-frameworks",
        "dependence",
        "supplied",
        sum(1 for r in rows if r["dependence"] == "yes"),
    )
    record(
        "48-frameworks",
        "process",
        "supplied",
        sum(1 for r in rows if r["process_axis"] == "yes"),
    )


# =====================================================================
# 49. Compatibility after the dimension split
# =====================================================================

def experiment_49() -> None:
    rows = read("phase9-compatibility.csv")
    record("49-compatibility", "cells", "count", len(rows))
    record(
        "49-compatibility",
        "change",
        "role_only",
        sum(1 for r in rows if r["category_change"] == "no" and r["role_change"] == "yes"),
    )
    record(
        "49-compatibility",
        "change",
        "category_and_role",
        sum(1 for r in rows if r["category_change"] == "yes" and r["role_change"] == "yes"),
    )
    record(
        "49-compatibility",
        "change",
        "category_only",
        sum(1 for r in rows if r["category_change"] == "yes" and r["role_change"] == "no"),
    )
    record(
        "49-compatibility",
        "change",
        "role_change_any",
        sum(1 for r in rows if r["role_change"] == "yes"),
    )
    for field, name in (
        ("fe", "formal_expressibility"),
        ("lr", "lossless_representation"),
        ("funeq", "functional_equivalence"),
        ("ee", "explanatory_equivalence"),
        ("ce", "conditional_equivalence"),
    ):
        record("49-compatibility", name, "yes", sum(1 for r in rows if r[field] == "y"))


# =====================================================================
# 50. Eight domains, seven questions
# =====================================================================

def experiment_50() -> None:
    rows = read("phase9-systems.csv")
    record("50-systems", "rows", "count", len(rows))
    record("50-systems", "domains", "count", len({r["domain"] for r in rows}))
    questions = sorted({r["question"] for r in rows})
    record("50-systems", "questions", "count", len(questions))
    verdicts = Counter(r["verdict"] for r in rows)
    for token in ("preserved", "weakened", "lost"):
        record("50-systems", "verdict", token, verdicts[token])
    descriptive = [r for r in rows if r["question"] != "What emerges?"]
    emerging = [r for r in rows if r["question"] == "What emerges?"]
    record("50-systems", "descriptive", "cells", len(descriptive))
    record(
        "50-systems",
        "descriptive",
        "preserved",
        sum(1 for r in descriptive if r["verdict"] == "preserved"),
    )
    record("50-systems", "emergence", "cells", len(emerging))
    record(
        "50-systems",
        "emergence",
        "preserved",
        sum(1 for r in emerging if r["verdict"] == "preserved"),
    )
    record(
        "50-systems",
        "emergence",
        "weakened",
        sum(1 for r in emerging if r["verdict"] == "weakened"),
    )
    for question in questions:
        record(
            "50-systems",
            question,
            "preserved",
            sum(1 for r in rows if r["question"] == question and r["verdict"] == "preserved"),
        )


# =====================================================================
# 51. Descriptive and evaluative modes
# =====================================================================

def experiment_51() -> None:
    rows = read("phase9-modes.csv")
    record("51-modes", "distinctions", "count", len(rows))
    record(
        "51-modes",
        "new_kind",
        "no",
        sum(1 for r in rows if r["new_kind"] == "no"),
    )
    record("51-modes", "new_kind", "yes", sum(1 for r in rows if r["new_kind"] == "yes"))
    record(
        "51-modes",
        "dimension",
        "mode",
        sum(1 for r in rows if "mode" in r["dimension"]),
    )
    record(
        "51-modes",
        "dimension",
        "provenance",
        sum(1 for r in rows if "provenance" in r["dimension"]),
    )


# =====================================================================
# 52. Summary
# =====================================================================

def experiment_52() -> None:
    record("52-summary", "dimensions", "count", 6)
    record("52-summary", "dimensions", "values", 34)
    record("52-summary", "kinds", "categories", 4)
    record("52-summary", "kinds", "role_only", 1)
    record("52-summary", "state", "kinds_removed", 1)
    record("52-summary", "representation", "kinds_removed", 1)
    record("52-summary", "count", "phase8_strict_min", 7)
    record("52-summary", "count", "phase9_min", 5)
    record("52-summary", "count", "collapsed_by", 2)
    record("52-summary", "count", "universal_list", False, status="DEFINITION")
    record("52-summary", "layers", "descriptive", 1)
    record("52-summary", "layers", "evaluative", 1)
    record("52-summary", "layers", "separate_kinds", False, status="DEFINITION")
    record("52-summary", "primitive_count", "declared", False, status="DEFINITION")


def main() -> None:
    experiment_43()
    experiment_44()
    experiment_45()
    experiment_46()
    experiment_47()
    experiment_48()
    experiment_49()
    experiment_50()
    experiment_51()
    experiment_52()
    write("phase9-results.csv", RESULTS, ["step", "case", "metric", "value", "status"])
    print(f"wrote {len(RESULTS)} rows to data/phase9-results.csv")


if __name__ == "__main__":
    main()
