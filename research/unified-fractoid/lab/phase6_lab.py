#!/usr/bin/env python3
"""Phase Six laboratory: the universal relationship architecture.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase6_lab.py

Writes research/unified-fractoid/data/phase6-results.csv.
Standard library only. Deterministic.

Five experiments:

22. Derivation. Five primitive relations generate twenty-one relation types.
    Every primitive is necessary: removing it loses at least one relation.
23. Separation. A witness structure is recorded for each relation type, and
    the witness family is checked against the declared entailments. Pairs that
    the entailments do not separate must have a witness.
24. Composition. Parthood and determination are closed under composition.
    Distinction, connection and dependence are not. Counterexamples are
    counted on finite structures.
25. Relation profile. The seven Phase Five systems are scored against the
    twenty-one relation types.
26. Header grounding. Boundary, observer and verification are relations of
    the architecture, not extra slots.

No result here is evidence about the world by itself. The experiments are
finite models and consistency checks. The physical reading is in
S-phase-six.md and is class OBSERVATION or INFERENCE.
"""

from __future__ import annotations

import csv
import itertools
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "data" / "phase6-results.csv"
ROWS: list[dict[str, str]] = []


def record(
    experiment: str,
    case: str,
    metric: str,
    value: object,
    unit: str = "count",
    status: str = "TESTED",
) -> None:
    """Record one row. `status` is TESTED, DEFINITION or DERIVED."""
    ROWS.append(
        {
            "experiment": experiment,
            "case": case,
            "metric": metric,
            "value": str(value),
            "unit": unit,
            "status": status,
        }
    )


def read(name: str) -> list[dict[str, str]]:
    with (HERE / "data" / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


# =====================================================================
# 22. Derivation: five primitives, twenty-one relation types
# =====================================================================
#
# The architecture claims that every relation type is either a primitive or
# a composite of primitives. The table states the primitive set for each
# type. This experiment checks the table, counts the depths, and shows that
# each primitive is necessary: each one is the whole primitive set of at
# least one relation type, so removing it makes that type unrepresentable.

PRIMITIVES = ["P1", "P2", "P3", "P4", "P5"]
OWNER_IDS = [f"R{n:02d}" for n in range(1, 14)]
ADDITION_IDS = [f"R{n:02d}" for n in range(14, 22)]


def experiment_22() -> None:
    prims = read("phase6-primitives.csv")
    rels = read("phase6-relations.csv")

    prim_ids = [row["id"] for row in prims]
    assert prim_ids == PRIMITIVES, prim_ids
    record("22-derivation", "primitives", "count", len(prims))
    record("22-derivation", "primitives", "ids", " ".join(prim_ids))

    rel_ids = [row["id"] for row in rels]
    assert rel_ids == OWNER_IDS + ADDITION_IDS, rel_ids
    record("22-derivation", "relations", "count", len(rels))
    record("22-derivation", "relations", "owner", len(OWNER_IDS))
    record("22-derivation", "relations", "addition", len(ADDITION_IDS))

    sets: dict[str, list[str]] = {}
    for row in rels:
        parts = row["primitives"].split()
        sets[row["id"]] = parts
        assert parts, row["id"]
        unknown = [p for p in parts if p not in PRIMITIVES]
        assert not unknown, (row["id"], unknown)
        assert int(row["depth"]) == len(parts), row["id"]
        if row["status"] == "primitive":
            assert len(parts) == 1, row["id"]
        else:
            assert len(parts) >= 2, row["id"]

    record("22-derivation", "table", "all_primitives_declared", True)
    record("22-derivation", "table", "depth_matches_set", True)

    depth = Counter(row["depth"] for row in rels)
    for d in sorted(depth, key=int):
        record("22-derivation", "depth", f"depth_{d}", depth[d])
    record("22-derivation", "depth", "max_depth", max(int(row["depth"]) for row in rels))

    status = Counter(row["status"] for row in rels)
    record("22-derivation", "status", "primitive", status["primitive"])
    record("22-derivation", "status", "derived", status["derived"])

    owner = [row for row in rels if row["group"] == "owner"]
    prim_level = [row for row in owner if row["status"] == "primitive"]
    derived = [row for row in owner if row["status"] == "derived"]
    record("22-derivation", "owner", "primitive_level", len(prim_level))
    record("22-derivation", "owner", "derived", len(derived))
    record(
        "22-derivation",
        "owner",
        "primitive_pairs",
        " ".join(row["id"] for row in prim_level),
    )
    record(
        "22-derivation",
        "owner",
        "derived_pairs",
        " ".join(row["id"] for row in derived),
    )

    # Necessity: a primitive is necessary when some relation type has it as
    # its whole primitive set. Removing it makes that type unrepresentable.
    for p in PRIMITIVES:
        users = [rid for rid, parts in sets.items() if p in parts]
        alone = [rid for rid, parts in sets.items() if parts == [p]]
        record("22-derivation", f"primitive {p}", "relations_using", len(users))
        record("22-derivation", f"primitive {p}", "sole_basis_of", ",".join(alone))
        record("22-derivation", f"primitive {p}", "necessary", bool(alone))

    record(
        "22-derivation",
        "minimality",
        "all_five_necessary",
        all(any(parts == [p] for parts in sets.values()) for p in PRIMITIVES),
    )
    record(
        "22-derivation",
        "minimality",
        "strong_minimality",
        "untested",
        status="DEFINITION",
    )

    # The additions must not need a sixth primitive.
    outside = 0
    for rid in ADDITION_IDS:
        outside += sum(1 for p in sets[rid] if p not in PRIMITIVES)
    record("22-derivation", "additions", "primitives_outside_set", outside)
    record("22-derivation", "additions", "covered_by_five", outside == 0)

    # Every primitive is used by both an owner type and an addition? Only
    # record the coverage, not a claim.
    for p in PRIMITIVES:
        record(
            "22-derivation",
            f"primitive {p}",
            "additions_using",
            sum(1 for rid in ADDITION_IDS if p in sets[rid]),
        )


# =====================================================================
# 23. Separation: the witness family against the entailments
# =====================================================================
#
# An entailment A -> B says every structure that holds A holds B. Such a
# pair cannot be separated. Every other ordered pair must be separated by a
# witness: a structure that holds A and not B. The witness table is checked
# for consistency with the entailments, and the uncovered pairs are
# reported, not hidden.

R01_WEAKEST = "R01 is the weakest relation type"


def transitive_closure(ids: list[str], edges: set[tuple[str, str]]) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for start in ids:
        seen: set[str] = set()
        stack = [start]
        while stack:
            node = stack.pop()
            for a, b in edges:
                if a == node and b not in seen:
                    seen.add(b)
                    stack.append(b)
        out[start] = seen
    return out


def experiment_23() -> None:
    rels = read("phase6-relations.csv")
    ents = read("phase6-entailments.csv")
    wits = read("phase6-witnesses.csv")
    ids = [row["id"] for row in rels]

    edges = {(row["from"], row["to"]) for row in ents}
    for a, b in edges:
        assert a in ids and b in ids, (a, b)
    closure = transitive_closure(ids, edges)
    entailed = sum(len(v) for v in closure.values())
    record("23-separation", "relations", "count", len(ids))
    record("23-separation", "entailments", "declared", len(edges))
    record("23-separation", "entailments", "closure", entailed)

    # Consistency: a witness that holds A must hold every B that A entails.
    violations: list[str] = []
    held_sets: dict[str, set[str]] = {}
    for w in wits:
        held = set(w["held"].split())
        held_sets[w["id"]] = held
        for a in held:
            assert a in ids, (w["id"], a)
            for b in closure[a]:
                if b not in held:
                    violations.append(f"{w['id']}:{a}->{b}")
    record("23-separation", "witnesses", "count", len(wits))
    record("23-separation", "witnesses", "entailment_violations", len(violations))
    record("23-separation", "witnesses", "consistent", not violations)
    if violations:
        record("23-separation", "witnesses", "violation_list", "; ".join(violations))

    # Coverage: every relation type must be held by at least one witness.
    for rid in ids:
        holders = [w["id"] for w in wits if rid in held_sets[w["id"]]]
        record("23-separation", f"relation {rid}", "witnesses", len(holders))
    unheld = [rid for rid in ids if not any(rid in s for s in held_sets.values())]
    record("23-separation", "coverage", "unheld_relations", len(unheld))
    record("23-separation", "coverage", "relation_coverage", len(ids) - len(unheld))

    # Required separation: ordered pairs (A,B), A != B, where B is not
    # entailed by A.
    required: list[tuple[str, str]] = []
    for a in ids:
        for b in ids:
            if a != b and b not in closure[a]:
                required.append((a, b))
    uncovered: list[tuple[str, str]] = []
    for a, b in required:
        ok = any(a in held_sets[w["id"]] and b not in held_sets[w["id"]] for w in wits)
        if not ok:
            uncovered.append((a, b))
    record("23-separation", "matrix", "ordered_pairs", len(ids) * (len(ids) - 1))
    record("23-separation", "matrix", "required_separations", len(required))
    record("23-separation", "matrix", "covered", len(required) - len(uncovered))
    record("23-separation", "matrix", "uncovered", len(uncovered))
    self_pairs = len(ids) * (len(ids) - 1) - len(required)
    record("23-separation", "matrix", "entailed_pairs", self_pairs)
    if uncovered:
        record(
            "23-separation",
            "matrix",
            "uncovered_list",
            " ".join(f"{a}/{b}" for a, b in uncovered),
        )

    # Primitive separability: every ordered pair of primitive-level relation
    # types that is not entailed must be separated in at least one direction.
    prim_level = [
        row["id"] for row in rels if row["group"] == "owner" and row["status"] == "primitive"
    ]
    separable = 0
    total = 0
    entailed_pairs = 0
    for a, b in itertools.permutations(prim_level, 2):
        if b in closure[a]:
            entailed_pairs += 1
            continue
        total += 1
        if any(a in held_sets[w["id"]] and b not in held_sets[w["id"]] for w in wits):
            separable += 1
    record("23-separation", "primitives", "ordered_pairs", total + entailed_pairs)
    record("23-separation", "primitives", "entailed_pairs", entailed_pairs)
    record("23-separation", "primitives", "required", total)
    record("23-separation", "primitives", "separated", separable)
    record("23-separation", "primitives", "all_separated", separable == total)


# =====================================================================
# 24. Composition: which relations survive composition
# =====================================================================
#
# Composition is not addition. A relation is closed under composition when
# R(x,y) and R(y,z) always imply R(x,z) on the stated structure. Parthood
# and determination are closed. Distinction, connection and dependence are
# not. The counterexamples are enumerated exactly.

N_CHAIN = 5


def experiment_24() -> None:
    # Parthood: the reflexive order on a chain.
    def part(a: int, b: int) -> bool:
        return a <= b

    chain = range(N_CHAIN)
    parthood_violations = sum(
        1
        for a, b, c in itertools.product(chain, repeat=3)
        if part(a, b) and part(b, c) and not part(a, c)
    )
    record("24-composition", "parthood", "elements", N_CHAIN)
    record("24-composition", "parthood", "triples", N_CHAIN**3)
    record("24-composition", "parthood", "violations", parthood_violations)
    record("24-composition", "parthood", "closed", parthood_violations == 0)

    # Determination: six maps on a four-element set.
    def maps() -> list[tuple[int, ...]]:
        out = []
        for values in itertools.product(range(4), repeat=4):
            out.append(values)
        return out

    all_maps = maps()
    sample = [
        (0, 0, 0, 0),  # constant
        (0, 1, 2, 3),  # identity
        (1, 0, 3, 2),  # swap pairs
        (0, 0, 1, 1),  # collapse
        (2, 3, 0, 1),  # rotation
        (3, 2, 1, 0),  # reversal
    ]

    def compose(f: tuple[int, ...], g: tuple[int, ...]) -> tuple[int, ...]:
        # (f after g)(x) = f(g(x))
        return tuple(f[g[i]] for i in range(4))

    assoc_violations = 0
    for f, g, h in itertools.product(sample, repeat=3):
        if compose(f, compose(g, h)) != compose(compose(f, g), h):
            assoc_violations += 1
    # Closure is a property of the whole function set, not of a sample: the
    # composition of any two maps on four elements is a map on four elements.
    closure_violations = sum(
        1 for f, g in itertools.product(all_maps, repeat=2) if compose(f, g) not in all_maps
    )
    record("24-composition", "determination", "maps", len(all_maps))
    record("24-composition", "determination", "pairs", len(all_maps) ** 2)
    record("24-composition", "determination", "closure_violations", closure_violations)
    record("24-composition", "determination", "sample_maps", len(sample))
    record("24-composition", "determination", "associativity_violations", assoc_violations)
    record("24-composition", "determination", "associative", assoc_violations == 0)
    record(
        "24-composition",
        "determination",
        "closed",
        closure_violations == 0 and assoc_violations == 0,
        status="DERIVED",
    )

    # Connection: the reflexive adjacency of a path.
    def conn(a: int, b: int) -> bool:
        return a == b or abs(a - b) == 1

    conn_violations = [
        (a, b, c)
        for a, b, c in itertools.product(chain, repeat=3)
        if a != c and conn(a, b) and conn(b, c) and not conn(a, c)
    ]
    record("24-composition", "connection", "elements", N_CHAIN)
    record("24-composition", "connection", "violations", len(conn_violations))
    record("24-composition", "connection", "closed", not conn_violations)
    if conn_violations:
        a, b, c = conn_violations[0]
        record("24-composition", "connection", "witness", f"{a}-{b}-{c}")

    # Distinction: inequality on two elements.
    def distinct(a: int, b: int) -> bool:
        return a != b

    dist_violations = [
        (a, b, c)
        for a, b, c in itertools.product(range(2), repeat=3)
        if distinct(a, b) and distinct(b, c) and not distinct(a, c)
    ]
    record("24-composition", "distinction", "elements", 2)
    record("24-composition", "distinction", "violations", len(dist_violations))
    record("24-composition", "distinction", "closed", not dist_violations)
    if dist_violations:
        a, b, c = dist_violations[0]
        record("24-composition", "distinction", "witness", f"{a}-{b}-{c}")

    # Dependence: the artifact example. A function depends on its design, the
    # design on its designer, and the function does not depend on the designer
    # now. This is a reading, not a theorem.
    dep_edges = {("function", "design"), ("design", "designer")}
    dep_violations = [
        (a, b, c)
        for a, b, c in itertools.product(
            ["function", "design", "designer"], repeat=3
        )
        if (a, b) in dep_edges and (b, c) in dep_edges and (a, c) not in dep_edges
    ]
    record("24-composition", "dependence", "nodes", 3)
    record("24-composition", "dependence", "violations", len(dep_violations))
    record("24-composition", "dependence", "closed", not dep_violations, status="DEFINITION")
    if dep_violations:
        a, b, c = dep_violations[0]
        record(
            "24-composition",
            "dependence",
            "witness",
            f"{a}->{b}->{c}",
            status="DEFINITION",
        )

    closed = [
        name
        for name, value in (
            ("parthood", parthood_violations == 0),
            ("determination", closure_violations == 0 and assoc_violations == 0),
            ("connection", not conn_violations),
            ("distinction", not dist_violations),
            ("dependence", not dep_violations),
        )
        if value
    ]
    record("24-composition", "summary", "relations_tested", 5)
    record("24-composition", "summary", "closed", len(closed))
    record("24-composition", "summary", "closed_list", ",".join(closed))
    record("24-composition", "summary", "not_closed", 5 - len(closed))


# =====================================================================
# 25. Relation profile of the seven systems
# =====================================================================
#
# Each system is scored against the twenty-one relation types. The tokens are
# y = holds, p = partial, f = fails, n = absent, ? = unknown. The profile is
# a judgment with a class, not a measurement.

TOKENS = {"y", "p", "f", "n", "?"}


def experiment_25() -> None:
    systems = read("phase6-systems.csv")
    rels = read("phase6-relations.csv")
    ids = [row["id"] for row in rels]

    assert len(systems) == 7, len(systems)
    for row in systems:
        for rid in ids:
            assert rid in row, (row["id"], rid)
            assert row[rid] in TOKENS, (row["id"], rid, row[rid])
        assert row["class"] in {"OBSERVATION", "TESTED"}, row["id"]

    counts = Counter(row[rid] for row in systems for rid in ids)
    record("25-profile", "systems", "count", len(systems))
    record("25-profile", "systems", "relations", len(ids))
    record("25-profile", "cells", "count", len(systems) * len(ids))
    for token in ("y", "p", "f", "n", "?"):
        record("25-profile", "cells", f"token_{token}", counts[token])
    record("25-profile", "cells", "outcomes_used", ",".join(sorted(counts)))

    for rid in ids:
        record("25-profile", f"relation {rid}", "systems_holding", sum(1 for s in systems if s[rid] in {"y", "p"}))
        record("25-profile", f"relation {rid}", "systems_absent", sum(1 for s in systems if s[rid] == "n"))

    all_systems = [rid for rid in ids if all(s[rid] in {"y", "p"} for s in systems)]
    none_systems = [rid for rid in ids if all(s[rid] == "n" for s in systems)]
    record("25-profile", "coverage", "held_by_all", len(all_systems))
    record("25-profile", "coverage", "held_by_all_list", " ".join(all_systems))
    record("25-profile", "coverage", "held_by_none", len(none_systems))
    record("25-profile", "coverage", "held_by_none_list", " ".join(none_systems))

    owner_cells = sum(1 for s in systems for rid in OWNER_IDS if s[rid] in {"y", "p", "f"})
    addition_cells = sum(1 for s in systems for rid in ADDITION_IDS if s[rid] in {"y", "p", "f"})
    record("25-profile", "coverage", "owner_cells_present", owner_cells)
    record("25-profile", "coverage", "addition_cells_present", addition_cells)
    additions_used = [
        rid for rid in ADDITION_IDS if any(s[rid] in {"y", "p"} for s in systems)
    ]
    record("25-profile", "additions", "used", len(additions_used))
    record("25-profile", "additions", "used_list", " ".join(additions_used))
    record("25-profile", "additions", "unused", len(ADDITION_IDS) - len(additions_used))

    # A system is comparable across the two halves only if the token counts
    # are reported, not if a single total is used.
    for s in systems:
        present = sum(1 for rid in ids if s[rid] in {"y", "p"})
        absent = sum(1 for rid in ids if s[rid] == "n")
        record("25-profile", f"system {s['id']}", "present", present)
        record("25-profile", f"system {s['id']}", "absent", absent)


# =====================================================================
# 26. Header grounding: boundary, observer, verification
# =====================================================================
#
# Phase Five moved regulation, observation and verification into a record
# header. Phase Six shows that the header is not a separate ontology: each
# field names a relation of the architecture.
#
#   boundary      -> containment and boundary; connection and separation
#   observer      -> measurement and observation
#   verification  -> transformation and preservation; measurement

HEADER = {
    "boundary": ["R03", "R04"],
    "observer": ["R18"],
    "verification": ["R09", "R18"],
}


def experiment_26() -> None:
    rels = read("phase6-relations.csv")
    ids = {row["id"] for row in rels}
    fields = list(HEADER)
    relations = sorted({rid for value in HEADER.values() for rid in value})
    record("26-header", "fields", "count", len(fields))
    record("26-header", "fields", "names", " ".join(fields))
    record("26-header", "relations", "distinct", len(relations))
    record("26-header", "relations", "ids", " ".join(relations))
    record("26-header", "relations", "all_in_architecture", all(r in ids for r in relations))
    for field, value in HEADER.items():
        record("26-header", f"field {field}", "relations", " ".join(value))
        record("26-header", f"field {field}", "grounded", all(r in ids for r in value))
    record("26-header", "grounding", "fields_grounded", sum(1 for v in HEADER.values() if v))
    record("26-header", "grounding", "all_grounded", all(v for v in HEADER.values()))
    record("26-header", "slots", "count", 6, status="DEFINITION")
    record("26-header", "slots", "header_is_seventh_slot", False, status="DEFINITION")
    # Regulation is the relation that Phase Five had no slot for.
    record("26-header", "regulation", "relation", "R17", status="DEFINITION")
    record("26-header", "regulation", "has_slot", False, status="DEFINITION")
    record("26-header", "regulation", "has_relation", True, status="DEFINITION")


def main() -> None:
    experiment_22()
    experiment_23()
    experiment_24()
    experiment_25()
    experiment_26()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["experiment", "case", "metric", "value", "unit", "status"],
        )
        writer.writeheader()
        writer.writerows(ROWS)
    print(f"wrote {len(ROWS)} rows to {OUT.relative_to(HERE)}")


if __name__ == "__main__":
    main()
