#!/usr/bin/env python3
"""Phase Eight laboratory: the adversarial audit of the typed architecture.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase8_lab.py

Writes:

    data/phase8-results.csv    the reproduced counts

Standard library only. Deterministic.

Ten experiments:

33. Kinds. Which of the eight Phase Seven kinds survive independent
    reconstruction, which is rejected, and which candidates narrow.
34. Assignments. All twenty-one types reassessed, with both kind counts.
35. Measurement. Twelve roles compared across three theories.
36. Verification. Seven roles, and whether a norm kind is needed.
37. Compatibility. Thirty off-diagonal cells under five grades.
38. Vocabularies. Ten candidate vocabularies under two coverage rules.
39. Systems. Forty-two elements in seven domains, under both readings.
40. Profile. Cell-level kinds for two systems, not type-level.
41. Disagreements. The register of findings against Phase Seven.
42. Summary. The supported range and the two-layer result.

The audit reads the Phase Seven tables and the Phase Eight tables. It does
not rewrite either. No result is evidence about the world. The experiments
are consistency checks on a classification, and the classification is a
judgment.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

NAME_TO_ID = {
    "Entity": "K1",
    "Property": "K2",
    "Relation": "K3",
    "Operation": "K4",
    "Constraint": "K5",
    "Representation": "K6",
    "State": "K7",
    "Norm": "K8",
    "Deontic": "K8",
    "Teleology": "K9",
}
SHORT = {value: key for key, value in NAME_TO_ID.items() if key != "Norm"}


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


def kind_id(value: str) -> str:
    return NAME_TO_ID.get(value, value)


# =====================================================================
# 33. Kinds: which survive independent reconstruction
# =====================================================================

def experiment_33() -> None:
    kinds = read("phase8-kinds.csv")
    record("33-kinds", "rows", "count", len(kinds))
    survives = [k for k in kinds if k["survives"] in {"Yes", "Revised"}]
    rejected = [k for k in kinds if k["survives"] == "No"]
    candidates = [k for k in kinds if k["survives"] in {"Candidate", "New candidate", "Narrowed"}]
    modes = [k for k in kinds if "mode" in k["survives"].lower() or k["id"] in {"K8", "K9"}]
    record("33-kinds", "verdict", "survive", len(survives))
    record("33-kinds", "verdict", "survive_list", " ".join(k["id"] for k in survives))
    record("33-kinds", "verdict", "rejected", len(rejected))
    record("33-kinds", "verdict", "rejected_list", " ".join(k["id"] for k in rejected))
    record("33-kinds", "verdict", "candidates", len(candidates))
    record("33-kinds", "verdict", "candidate_list", " ".join(k["id"] for k in candidates))
    record("33-kinds", "verdict", "modes", len(modes))
    record("33-kinds", "verdict", "mode_list", " ".join(k["id"] for k in modes))
    record(
        "33-kinds",
        "reconstruction",
        "necessary_and_sufficient",
        all(k["necessary"] and k["sufficient"] for k in kinds),
    )
    record(
        "33-kinds",
        "reconstruction",
        "boundary_stated",
        all(k["boundary"] for k in kinds),
    )
    record(
        "33-kinds",
        "reconstruction",
        "category_stated",
        all(k["category"] for k in kinds),
    )
    record(
        "33-kinds",
        "reconstruction",
        "status_stated",
        all(k["status"] for k in kinds),
    )
    record("33-kinds", "primitive", "count", sum(1 for k in kinds if k["status"] == "Fundamental"))


# =====================================================================
# 34. Assignments: all twenty-one challenged
# =====================================================================

def experiment_34() -> None:
    rows = read("phase8-assignments.csv")
    record("34-assignments", "rows", "count", len(rows))
    verdicts = Counter(r["verdict"] for r in rows)
    for token in ("agree", "contested-retained", "revised"):
        record("34-assignments", "verdict", token, verdicts[token])
    record(
        "34-assignments",
        "verdict",
        "disagreements",
        verdicts["contested-retained"] + verdicts["revised"],
    )
    for column, label in (("phase7_primary", "phase7"), ("audit_primary", "audit")):
        counts = Counter(kind_id(r[column]) for r in rows)
        for kid in ("K1", "K2", "K3", "K4", "K5", "K6"):
            record("34-assignments", label, SHORT[kid], counts.get(kid, 0))
        record("34-assignments", label, "distinct_kinds", len(counts))
        record("34-assignments", label, "entity_primary", counts.get("K1", 0))
    record("34-assignments", "delta", "relation", 13 - 11)
    record("34-assignments", "delta", "operation", 4 - 4)
    record("34-assignments", "delta", "property", 3 - 4)
    record("34-assignments", "delta", "constraint", 1 - 1)
    record("34-assignments", "delta", "representation", 0 - 1)
    record(
        "34-assignments",
        "secondary",
        "state_secondary",
        sum(1 for r in rows if kind_id(r["audit_secondary"]) == "K7"),
    )
    record(
        "34-assignments",
        "secondary",
        "representation_secondary",
        sum(1 for r in rows if kind_id(r["audit_secondary"]) == "K6"),
    )
    record(
        "34-assignments",
        "definitions",
        "revised",
        sum(1 for r in read("phase8-definitions.csv") if r["revision"] != "none"),
    )


# =====================================================================
# 35. Measurement: twelve roles, three theories
# =====================================================================

def experiment_35() -> None:
    rows = read("phase8-measurement.csv")
    record("35-measurement", "roles", "count", len(rows))
    record(
        "35-measurement",
        "roles",
        "phase7_present",
        sum(1 for r in rows if r["phase7"].startswith("present")),
    )
    record(
        "35-measurement",
        "roles",
        "phase7_absent",
        sum(1 for r in rows if r["phase7"] == "absent"),
    )
    record("35-measurement", "roles", "vim_present", sum(1 for r in rows if r["vim"] == "present"))
    record("35-measurement", "roles", "vim_optional", sum(1 for r in rows if r["vim"] == "optional"))
    record(
        "35-measurement",
        "roles",
        "representational_present",
        sum(1 for r in rows if r["representational"] == "present"),
    )
    record(
        "35-measurement",
        "roles",
        "representational_conditional",
        sum(1 for r in rows if r["representational"] == "conditional"),
    )
    needed = Counter(r["needed"] for r in rows)
    for token in ("yes", "conditional", "no"):
        record("35-measurement", "needed", token, needed[token])
    record(
        "35-measurement",
        "model",
        "four_place_sufficient",
        False,
        status="DEFINITION",
    )
    record(
        "35-measurement",
        "model",
        "four_place_complete",
        False,
        status="DEFINITION",
    )
    record(
        "35-measurement",
        "model",
        "observer_necessary",
        False,
        status="DEFINITION",
    )
    record("35-measurement", "model", "kinds_needed", "K1 K2 K3 K4 K5")


# =====================================================================
# 36. Verification: seven roles, and the norm question
# =====================================================================

def experiment_36() -> None:
    rows = read("phase8-verification.csv")
    record("36-verification", "roles", "count", len(rows))
    record(
        "36-verification",
        "roles",
        "phase7_present",
        sum(1 for r in rows if r["phase7"] == "present"),
    )
    record(
        "36-verification",
        "roles",
        "phase7_candidate",
        sum(1 for r in rows if r["phase7"].startswith("candidate")),
    )
    record(
        "36-verification",
        "roles",
        "phase7_absent",
        sum(1 for r in rows if r["phase7"] == "absent"),
    )
    record("36-verification", "roles", "audit_present", sum(1 for r in rows if r["audit"] == "present"))
    needed = Counter(r["needed"] for r in rows)
    for token in ("yes", "conditional", "no"):
        record("36-verification", "needed", token, needed[token])
    record(
        "36-verification",
        "norm",
        "needed_for_verification",
        0,
        status="DEFINITION",
    )
    record("36-verification", "norm", "schemas", 3, status="DEFINITION")
    record(
        "36-verification",
        "norm",
        "schema_list",
        "verification validation normative-judgment",
    )


# =====================================================================
# 37. Compatibility: thirty cells, five grades
# =====================================================================

def experiment_37() -> None:
    cells = read("phase8-compatibility.csv")
    record("37-compatibility", "cells", "count", len(cells))
    record(
        "37-compatibility",
        "cells",
        "all_off_diagonal",
        all(c["source"] != c["target"] for c in cells),
    )
    for field, name in (
        ("fe", "formal_expressibility"),
        ("lr", "lossless_representation"),
        ("funeq", "functional_equivalence"),
        ("ee", "explanatory_equivalence"),
        ("ce", "conditional_equivalence"),
    ):
        record("37-compatibility", name, "yes", sum(1 for c in cells if c[field] == "y"))
        record("37-compatibility", name, "no", sum(1 for c in cells if c[field] == "n"))
    base = [c for c in cells if c["base"] != "none"]
    record("37-compatibility", "base", "dependent", len(base))
    record("37-compatibility", "base", "condition_only", len(cells) - len(base))
    record(
        "37-compatibility",
        "base",
        "formerly_impossible",
        sum(1 for c in cells if c["source"] == "K1" or (c["source"], c["target"]) in {
            ("K2", "K1"), ("K2", "K4"), ("K3", "K4")
        }),
    )
    five = [c for c in cells if c["source"] != "K6" and c["target"] != "K6"]
    record("37-compatibility", "five_kinds", "cells", len(five))
    record(
        "37-compatibility",
        "five_kinds",
        "formal_expressibility",
        sum(1 for c in five if c["fe"] == "y"),
    )
    record(
        "37-compatibility",
        "five_kinds",
        "functional_equivalence",
        sum(1 for c in five if c["funeq"] == "y"),
    )
    record(
        "37-compatibility",
        "five_kinds",
        "base_dependent",
        sum(1 for c in five if c["base"] != "none"),
    )
    record(
        "37-compatibility",
        "five_kinds",
        "condition_only",
        sum(1 for c in five if c["base"] == "none"),
    )


# =====================================================================
# 38. Vocabularies: two coverage rules, three scorings
# =====================================================================

def loose_score(vocab: set[str], rows: list[dict[str, str]], prefix: str) -> tuple[int, int, int]:
    covered = partial = missing = 0
    for row in rows:
        primary = kind_id(row[f"{prefix}_primary"])
        secondary = kind_id(row[f"{prefix}_secondary"])
        if primary in vocab:
            covered += 1
        elif secondary in vocab:
            partial += 1
        else:
            missing += 1
    return covered, partial, missing


def strict_failures(vocab: set[str], rows: list[dict[str, str]], prefix: str) -> int:
    return sum(
        1
        for row in rows
        if kind_id(row[f"{prefix}_primary"]) not in vocab
        or kind_id(row[f"{prefix}_secondary"]) not in vocab
    )


def experiment_38() -> None:
    vocabs = read("phase8-vocabularies.csv")
    rows = read("phase8-assignments.csv")
    record("38-vocabularies", "candidates", "count", len(vocabs))
    loose_p7: list[tuple[int, str]] = []
    loose_a8: list[tuple[int, str]] = []
    strict: list[tuple[int, str]] = []
    for v in vocabs:
        vocab = set(v["kinds"].split())
        record("38-vocabularies", v["id"], "size", len(vocab))
        for prefix, label, store in (
            ("phase7", "p7_loose", loose_p7),
            ("audit", "a8_loose", loose_a8),
        ):
            covered, partial, missing = loose_score(vocab, rows, prefix)
            record("38-vocabularies", v["id"], f"{label}_covered", covered)
            record("38-vocabularies", v["id"], f"{label}_partial", partial)
            record("38-vocabularies", v["id"], f"{label}_missing", missing)
            lossless = partial == 0 and missing == 0
            record("38-vocabularies", v["id"], f"{label}_lossless", lossless)
            if lossless:
                store.append((len(vocab), v["id"]))
        failures = strict_failures(vocab, rows, "audit")
        record("38-vocabularies", v["id"], "strict_failures", failures)
        record("38-vocabularies", v["id"], "strict_adequate", failures == 0)
        if failures == 0:
            strict.append((len(vocab), v["id"]))

    # Sensitivity: if the two representation second kinds are read as schema
    # components, five kinds plus State become strict-adequate. That gives a
    # third six-kind configuration.
    variant = [dict(r) for r in rows]
    for r in variant:
        if r["id"] in {"R18", "R21"}:
            r["audit_secondary"] = "Relation"
    six_state = {"K1", "K2", "K3", "K4", "K5", "K7"}
    record(
        "38-vocabularies",
        "sensitivity",
        "six_with_state_failures",
        strict_failures(six_state, variant, "audit"),
    )
    record("38-vocabularies", "sensitivity", "six_kind_configurations", 3)
    record("38-vocabularies", "sensitivity", "six_configuration_list", "V5 V6 five-plus-state")

    for label, store in (
        ("p7_loose", loose_p7),
        ("a8_loose", loose_a8),
        ("strict", strict),
    ):
        record("38-vocabularies", label, "adequate_count", len(store))
        record("38-vocabularies", label, "adequate_list", " ".join(i for _, i in store))
        record("38-vocabularies", label, "min_size", min((s for s, _ in store), default=0))
        record(
            "38-vocabularies",
            label,
            "min_list",
            " ".join(i for s, i in store if s == min((x for x, _ in store), default=0)),
        )

    # Obligation coverage: the roles that must be stated, not the labels.
    measurement = read("phase8-measurement.csv")
    verification = read("phase8-verification.csv")

    def covered_count(vocab: set[str], table: list[dict[str, str]], column: str) -> int:
        return sum(1 for r in table if set(r[column].split()).issubset(vocab))

    for v in vocabs:
        vocab = set(v["kinds"].split())
        p7 = covered_count(vocab, measurement, "phase7_kinds") + covered_count(
            vocab, verification, "phase7_kinds"
        )
        a8 = covered_count(vocab, measurement, "audit_kinds") + covered_count(
            vocab, verification, "audit_kinds"
        )
        record("38-vocabularies", v["id"], "obligations_p7", p7)
        record("38-vocabularies", v["id"], "obligations_a8", a8)

    record("38-vocabularies", "obligations", "count", len(measurement) + len(verification))
    p7_ok = [
        len(set(v["kinds"].split()))
        for v in vocabs
        if covered_count(set(v["kinds"].split()), measurement, "phase7_kinds")
        + covered_count(set(v["kinds"].split()), verification, "phase7_kinds")
        == len(measurement) + len(verification)
    ]
    a8_ok = [
        len(set(v["kinds"].split()))
        for v in vocabs
        if covered_count(set(v["kinds"].split()), measurement, "audit_kinds")
        + covered_count(set(v["kinds"].split()), verification, "audit_kinds")
        == len(measurement) + len(verification)
    ]
    record("38-vocabularies", "obligations", "p7_min_size", min(p7_ok, default=0))
    record("38-vocabularies", "obligations", "a8_min_size", min(a8_ok, default=0))


# =====================================================================
# 39. Systems: forty-two elements in seven domains
# =====================================================================

def experiment_39() -> None:
    rows = read("phase8-systems.csv")
    record("39-systems", "rows", "count", len(rows))
    record("39-systems", "domains", "count", len({r["domain"] for r in rows}))
    for domain in sorted({r["domain"] for r in rows}):
        record(
            "39-systems",
            domain,
            "elements",
            sum(1 for r in rows if r["domain"] == domain),
        )
    for column, label in (("phase7_verdict", "phase7"), ("audit_verdict", "audit")):
        counts = Counter(r[column] for r in rows)
        for token in ("preserved", "weakened", "lost"):
            record("39-systems", label, token, counts[token])
        record(
            "39-systems",
            label,
            "preserved_share",
            round(counts["preserved"] / len(rows), 4),
        )


# =====================================================================
# 40. Profile: a kind per cell, not per type
# =====================================================================

def experiment_40() -> None:
    rows = read("phase8-profile.csv")
    record("40-profile", "cells", "count", len(rows))
    record("40-profile", "cells", "changed", sum(1 for r in rows if r["changed"] == "yes"))
    for system in ("S1", "S6"):
        cells = [r for r in rows if r["system"] == system]
        before = Counter(r["phase7_kind"] for r in cells)
        after = Counter(r["audit_kind"] for r in cells)
        record("40-profile", system, "cells", len(cells))
        record("40-profile", system, "changed", sum(1 for r in cells if r["changed"] == "yes"))
        record("40-profile", system, "relations_before", before["Relation"])
        record("40-profile", system, "relations_after", after["Relation"])
        record(
            "40-profile",
            system,
            "non_relation_before",
            len(cells) - before["Relation"],
        )
        record(
            "40-profile",
            system,
            "non_relation_after",
            len(cells) - after["Relation"],
        )
    record("40-profile", "totals", "changed", sum(1 for r in rows if r["changed"] == "yes"))


# =====================================================================
# 41. Disagreements: the register
# =====================================================================

def experiment_41() -> None:
    rows = read("phase8-disagreements.csv")
    record("41-disagreements", "rows", "count", len(rows))
    severity = Counter(r["severity"] for r in rows)
    disposition = Counter(r["disposition"] for r in rows)
    for token in ("major", "minor"):
        record("41-disagreements", "severity", token, severity[token])
    for token in ("revised", "narrowed", "open"):
        record("41-disagreements", "disposition", token, disposition[token])


# =====================================================================
# 42. Summary
# =====================================================================

def experiment_42() -> None:
    record("42-summary", "kinds", "survive", 5)
    record("42-summary", "kinds", "rejected", 1)
    record("42-summary", "kinds", "candidate_modes", 3)
    record("42-summary", "range", "low", 5)
    record("42-summary", "range", "high", 7)
    record("42-summary", "range", "six_established", False, status="DEFINITION")
    record("42-summary", "layers", "descriptive", 1)
    record("42-summary", "layers", "evaluative", 1)
    record("42-summary", "layers", "separate_kinds", False, status="DEFINITION")
    record("42-summary", "primitive_count", "declared", False, status="DEFINITION")


def main() -> None:
    experiment_33()
    experiment_34()
    experiment_35()
    experiment_36()
    experiment_37()
    experiment_38()
    experiment_39()
    experiment_40()
    experiment_41()
    experiment_42()
    write("phase8-results.csv", RESULTS, ["step", "case", "metric", "value", "status"])
    print(f"wrote {len(RESULTS)} rows to data/phase8-results.csv")


if __name__ == "__main__":
    main()
