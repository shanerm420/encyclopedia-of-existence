#!/usr/bin/env python3
"""Phase Seven laboratory: the typed ontology and relation semantics.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase7_lab.py

Writes:

    data/phase7-results.csv    the reproduced counts
    data/phase7-witnesses.csv  the 30 Phase Six models re-read by kind
    data/phase7-systems.csv    the seven systems scored by kind

Standard library only. Deterministic.

Six experiments:

27. Types. Six adopted kinds and two candidates. Which are distinct, which
    are derivable, and which need subdivision.
28. Semantics. Twenty-one relation types with arity, direction, composition
    and whether composition preserves meaning.
29. Compatibility. The 6x6 matrix: can a kind be stated as another without
    loss?
30. Vocabularies. Six candidate vocabularies, scored on the same 21 types.
31. Witnesses. The 30 structural models re-read by kind.
32. Systems. The 147 cells re-read by kind.

The lab reads the Phase Six audit tables. It does not import the Phase Six
labs. No result is evidence about the world. The experiments are consistency
checks on a typed vocabulary.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []
IDS = [f"R{n:02d}" for n in range(1, 22)]
KIND_IDS = ["K1", "K2", "K3", "K4", "K5", "K6"]
SHORT = {
    "K1": "Entity",
    "K2": "Property",
    "K3": "Relation",
    "K4": "Operation",
    "K5": "Constraint",
    "K6": "Representation",
    "K7": "State",
    "K8": "Norm",
    "": "none",
}
ADOPTED = KIND_IDS
NAME_TO_ID = {
    "Entity": "K1",
    "Property": "K2",
    "Relation": "K3",
    "Operation": "K4",
    "Constraint": "K5",
    "Representation": "K6",
    "State": "K7",
    "Norm": "K8",
}


def kind_id(value: str) -> str:
    """Accept a kind id or a kind name and return the id."""
    return NAME_TO_ID.get(value, value)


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
# 27. Types: what kinds of things can exist
# =====================================================================

def experiment_27() -> None:
    kinds = read("phase7-types.csv")
    record("27-types", "kinds", "count", len(kinds))
    adopted = [k for k in kinds if k["verdict"].startswith("ADOPTED")]
    candidates = [k for k in kinds if k["verdict"].startswith("CANDIDATE")]
    record("27-types", "kinds", "adopted", len(adopted))
    record("27-types", "kinds", "candidates", len(candidates))
    record("27-types", "kinds", "ids", " ".join(k["id"] for k in kinds))
    record("27-types", "kinds", "candidate_ids", " ".join(k["id"] for k in candidates))

    record(
        "27-types",
        "distinctness",
        "definition_stated",
        all(k["definition"] and k["instances"] and k["non_instances"] for k in kinds),
    )
    record(
        "27-types",
        "distinctness",
        "derivation_stated",
        all(k["derived_from"] for k in kinds),
    )
    primitive = [k["id"] for k in kinds if k["verdict"] == "ADOPTED-PRIMITIVE"]
    conditional = [k["id"] for k in kinds if k["verdict"] == "ADOPTED-CONDITIONAL"]
    record("27-types", "derivation", "primitive", len(primitive))
    record("27-types", "derivation", "primitive_list", " ".join(primitive))
    record("27-types", "derivation", "conditional", len(conditional))
    record("27-types", "derivation", "conditional_list", " ".join(conditional))
    record("27-types", "derivation", "lossless_derivations", 0, status="DEFINITION")

    subdivisions = [k["id"] for k in kinds if k["subdivision"] not in {"None", "None proposed"}]
    record("27-types", "subdivision", "proposed", len(subdivisions))
    record("27-types", "subdivision", "ids", " ".join(subdivisions))
    record("27-types", "subdivision", "decided", 0, status="DEFINITION")
    record(
        "27-types",
        "participation",
        "every_kind_participates",
        all(k["participates_in"] for k in kinds),
    )


# =====================================================================
# 28. Relation semantics
# =====================================================================

def experiment_28() -> None:
    rows = read("phase7-semantics.csv")
    kinds = {k["id"]: k for k in read("phase7-types.csv")}
    record("28-semantics", "types", "count", len(rows))
    check_ids = [r["id"] for r in rows]
    record("28-semantics", "types", "ids_match_phase_six", check_ids == IDS)

    bad_primary = [r["id"] for r in rows if kind_id(r["primary_kind"]) not in kinds]
    record("28-semantics", "kinds", "bad_primary", len(bad_primary))
    bad_secondary = [
        r["id"]
        for r in rows
        if r["secondary_kind"] and kind_id(r["secondary_kind"]) not in kinds
    ]
    record("28-semantics", "kinds", "bad_secondary", len(bad_secondary))

    primary = Counter(kind_id(r["primary_kind"]) for r in rows)
    for kid in sorted(primary):
        record("28-semantics", "primary", SHORT[kid], primary[kid])
    record("28-semantics", "primary", "distinct_kinds_used", len(primary))
    record("28-semantics", "primary", "entity_primary", primary["K1"])

    def has_secondary(row: dict[str, str]) -> bool:
        return row["secondary_kind"] not in {"", "None", "none"}

    secondary = Counter(
        kind_id(r["secondary_kind"]) for r in rows if has_secondary(r)
    )
    for kid in sorted(secondary):
        record("28-semantics", "secondary", SHORT[kid], secondary[kid])
    multi = [r["id"] for r in rows if has_secondary(r)]
    record("28-semantics", "kinds", "multi_kind", len(multi))
    record("28-semantics", "kinds", "single_kind", len(rows) - len(multi))
    record("28-semantics", "kinds", "multi_kind_list", " ".join(multi))

    for field, name in (("composition", "composition"), ("meaning_preserved", "meaning"), ("explanatory_reduction", "reduction")):
        counts = Counter(r[field] for r in rows)
        for token in sorted(counts):
            record("28-semantics", name, token, counts[token])

    # Closure is not explanation: cross-tabulate.
    composable = [r for r in rows if r["composition"] != "no"]
    record("28-semantics", "closure", "composable", len(composable))
    lost = [r["id"] for r in composable if r["meaning_preserved"] != "yes"]
    record("28-semantics", "closure", "composable_but_weakened", len(lost))
    record("28-semantics", "closure", "composable_but_weakened_list", " ".join(lost))
    record(
        "28-semantics",
        "closure",
        "composable_and_preserved",
        len(composable) - len(lost),
    )
    not_reduced = [
        r["id"]
        for r in composable
        if r["explanatory_reduction"] in {"no", "not_applicable"}
    ]
    record("28-semantics", "closure", "compose_without_reduction", len(not_reduced))
    record("28-semantics", "closure", "compose_without_reduction_list", " ".join(not_reduced))

    # Arity and direction are the signature that separates kinds.
    arity = Counter(r["arity"] for r in rows)
    record("28-semantics", "signature", "distinct_arity_strings", len(arity))
    record("28-semantics", "signature", "binary", arity.get("2", 0))
    record(
        "28-semantics",
        "signature",
        "all_tokens",
        all(r["direction"] and r["reflexivity"] and r["symmetry"] and r["transitivity"] for r in rows),
    )


# =====================================================================
# 29. Compatibility: can a kind be stated as another kind
# =====================================================================

def experiment_29() -> None:
    cells = read("phase7-compatibility.csv")
    record("29-compatibility", "cells", "count", len(cells))
    ids = KIND_IDS
    seen = {(c["source"], c["target"]) for c in cells}
    expected = {(a, b) for a in ids for b in ids}
    record("29-compatibility", "cells", "all_pairs", seen == expected)
    counts = Counter(c["token"] for c in cells)
    for token in ("self", "y", "p", "n"):
        record("29-compatibility", "tokens", token, counts[token])
    off = [c for c in cells if c["token"] != "self"]
    record("29-compatibility", "off_diagonal", "count", len(off))
    lossless = [c for c in off if c["token"] == "y"]
    partial = [c for c in off if c["token"] == "p"]
    impossible = [c for c in off if c["token"] == "n"]
    record("29-compatibility", "reduction", "lossless", len(lossless))
    record("29-compatibility", "reduction", "partial", len(partial))
    record("29-compatibility", "reduction", "impossible", len(impossible))
    record("29-compatibility", "reduction", "density", round(len(lossless) + len(partial)) / len(off))
    record(
        "29-compatibility",
        "reduction",
        "no_kind_collapses",
        len(lossless) == 0,
        status="DEFINITION",
    )
    # Each kind must be impossible to state as at least one other kind, or it
    # would be absorbed by the rest.
    for kid in ids:
        row_n = [c for c in off if c["source"] == kid and c["token"] == "n"]
        record("29-compatibility", f"source {SHORT[kid]}", "impossible_targets", len(row_n))
        record("29-compatibility", f"source {SHORT[kid]}", "partial_targets", len([c for c in off if c["source"] == kid and c["token"] == "p"]))
    for kid in ids:
        record("29-compatibility", f"target {SHORT[kid]}", "sources_that_fail", len([c for c in off if c["target"] == kid and c["token"] == "n"]))


# =====================================================================
# 30. Alternative vocabularies
# =====================================================================

def experiment_30() -> None:
    vocabs = read("phase7-vocabularies.csv")
    rows = read("phase7-semantics.csv")
    record("30-vocabularies", "candidates", "count", len(vocabs))
    for v in vocabs:
        kinds = set(v["kinds"].split())
        covered, partial, missing = [], [], []
        for r in rows:
            if kind_id(r["primary_kind"]) in kinds:
                covered.append(r["id"])
            elif r["secondary_kind"] and kind_id(r["secondary_kind"]) in kinds:
                partial.append(r["id"])
            else:
                missing.append(r["id"])
        record("30-vocabularies", v["id"], "kinds", len(kinds))
        record("30-vocabularies", v["id"], "covered", len(covered))
        record("30-vocabularies", v["id"], "partial", len(partial))
        record("30-vocabularies", v["id"], "missing", len(missing))
        if missing:
            record("30-vocabularies", v["id"], "missing_list", " ".join(missing))
        record("30-vocabularies", v["id"], "complete", len(missing) == 0)
        record(
            "30-vocabularies",
            v["id"],
            "complete_without_loss",
            len(missing) == 0 and len(partial) == 0,
        )


# =====================================================================
# 31. Witnesses: the 30 models re-read by kind
# =====================================================================

def experiment_31() -> None:
    models = read("phase6-audit-witnesses.csv")
    kinds = {
        r["id"]: kind_id(r["primary_kind"]) for r in read("phase7-semantics.csv")
    }
    rows: list[dict[str, str]] = []
    total_held = 0
    total_non_relation = 0
    mixed = 0
    for model in models:
        held = model["audit_strict"].split()
        profile = Counter(SHORT[kinds[r]] for r in held)
        total_held += len(held)
        non_relation = len(held) - profile.get("Relation", 0)
        total_non_relation += non_relation
        if len(profile) >= 2:
            mixed += 1
        rows.append(
            {
                "id": model["id"],
                "probe": model["probe"],
                "held": " ".join(held),
                "held_count": str(len(held)),
                "entity": str(profile.get("Entity", 0)),
                "property": str(profile.get("Property", 0)),
                "relation": str(profile.get("Relation", 0)),
                "operation": str(profile.get("Operation", 0)),
                "constraint": str(profile.get("Constraint", 0)),
                "representation": str(profile.get("Representation", 0)),
                "state": str(profile.get("State", 0)),
                "kinds": str(len(profile)),
                "mixed": str(len(profile) >= 2).lower(),
                "class": "TESTED",
            }
        )
    write(
        "phase7-witnesses.csv",
        rows,
        [
            "id",
            "probe",
            "held",
            "held_count",
            "entity",
            "property",
            "relation",
            "operation",
            "constraint",
            "representation",
            "state",
            "kinds",
            "mixed",
            "class",
        ],
    )
    record("31-witnesses", "models", "count", len(models))
    record("31-witnesses", "models", "held_type_instances", total_held)
    record("31-witnesses", "models", "non_relation_instances", total_non_relation)
    record(
        "31-witnesses",
        "models",
        "non_relation_share",
        round(total_non_relation / total_held, 4) if total_held else 0,
    )
    record("31-witnesses", "models", "mixed_models", mixed)
    record("31-witnesses", "models", "single_kind_models", len(models) - mixed)
    for name in ("Entity", "Property", "Relation", "Operation", "Constraint", "Representation"):
        column = name.lower()
        record("31-witnesses", "kinds", name, sum(int(r[column]) for r in rows))


# =====================================================================
# 32. Systems: the 147 cells re-read by kind
# =====================================================================

def experiment_32() -> None:
    profile = read("phase6-audit-profile.csv")
    kinds = {
        r["id"]: kind_id(r["primary_kind"]) for r in read("phase7-semantics.csv")
    }
    systems = sorted({r["system"] for r in profile})
    rows: list[dict[str, str]] = []
    totals: Counter[str] = Counter()
    for system in systems:
        cells = {r["relation"]: r["audit"] for r in profile if r["system"] == system}
        row = {"system": system}
        row.update(cells)
        for short in ("Entity", "Property", "Relation", "Operation", "Constraint", "Representation"):
            row[f"y_{short.lower()}"] = str(
                sum(
                    1
                    for rid in IDS
                    if kinds[rid] == f"K{['Entity','Property','Relation','Operation','Constraint','Representation'].index(short)+1}"
                    and cells[rid] == "y"
                )
            )
        row["y_total"] = str(sum(1 for rid in IDS if cells[rid] == "y"))
        row["p_total"] = str(sum(1 for rid in IDS if cells[rid] == "p"))
        row["non_relation_y"] = str(int(row["y_total"]) - int(row["y_relation"]))
        for token in ("y", "p"):
            for rid in IDS:
                if cells[rid] == token:
                    totals[f"{token}_{SHORT[kinds[rid]]}"] += 1
        rows.append(row)
    columns = (
        ["system"]
        + IDS
        + ["y_entity", "y_property", "y_relation", "y_operation", "y_constraint", "y_representation", "y_total", "p_total", "non_relation_y"]
    )
    write("phase7-systems.csv", rows, columns)

    record("32-systems", "systems", "count", len(rows))
    record("32-systems", "cells", "count", len(profile))
    record("32-systems", "fields", "count", len(columns))
    for token in ("y", "p"):
        for short in ("Entity", "Property", "Relation", "Operation", "Constraint", "Representation"):
            record("32-systems", f"{token} by kind", short, totals.get(f"{token}_{short}", 0))
    y_total = sum(int(r["y_total"]) for r in rows)
    y_relation = sum(int(r["y_relation"]) for r in rows)
    record("32-systems", "totals", "y", y_total)
    record("32-systems", "totals", "y_relation", y_relation)
    record("32-systems", "totals", "y_non_relation", y_total - y_relation)
    record(
        "32-systems",
        "totals",
        "relation_share",
        round(y_relation / y_total, 4) if y_total else 0,
    )
    record("32-systems", "totals", "p", sum(int(r["p_total"]) for r in rows))
    for row in rows:
        record("32-systems", row["system"], "y", row["y_total"])
        record("32-systems", row["system"], "non_relation_y", row["non_relation_y"])


def main() -> None:
    experiment_27()
    experiment_28()
    experiment_29()
    experiment_30()
    experiment_31()
    experiment_32()
    write("phase7-results.csv", RESULTS, ["step", "case", "metric", "value", "status"])
    print(f"wrote {len(RESULTS)} rows to data/phase7-results.csv")


if __name__ == "__main__":
    main()
