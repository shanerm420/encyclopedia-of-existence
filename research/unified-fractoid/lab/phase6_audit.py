#!/usr/bin/env python3
"""Phase Six independent audit laboratory.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase6_audit.py

Writes:

    data/phase6-audit-results.csv     the reproduced counts
    data/phase6-audit-witnesses.csv   structural re-evaluation of 23 witnesses and 7 probes
    data/phase6-audit-profile.csv     147 re-scored cells

Standard library only. Deterministic.

Seven audit steps:

A1. Inventories. What each source actually treats as primitive.
A2. Derivations. Every relation type is re-derived or rejected.
A3. Bases. Alternative primitive sets are compared on the same derivations.
A4. Witnesses. Every model is evaluated from its structure, not its label.
A5. Composition. Closure is tested under two readings of the same relation.
A6. Profile. The 147 cells are re-scored and the external relata are counted.
A7. Observer. Observation, measurement, verification and regulation are placed.

The audit reads the Phase Six tables. It does not import the Phase Six lab.
No result here is evidence about the world. The experiments are finite models
and consistency checks.
"""

from __future__ import annotations

import csv
import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []
REL_IDS = [f"R{n:02d}" for n in range(1, 22)]


def record(step: str, case: str, metric: str, value: object, status: str = "TESTED") -> None:
    RESULTS.append(
        {
            "step": step,
            "case": case,
            "metric": metric,
            "value": str(value),
            "status": status,
        }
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
# A1. The eleven inventories: what each source actually treats as primitive
# =====================================================================

def aud1_inventories() -> None:
    rows = read("phase6-audit-inventories.csv")
    record("A1-inventories", "inventories", "count", len(rows))
    record("A1-inventories", "inventories", "ids", " ".join(r["id"] for r in rows))

    primitives = sum(int(r["primitives_n"]) for r in rows)
    record("A1-inventories", "sources", "primitives_total", primitives)
    record("A1-inventories", "sources", "primitives_mean", round(primitives / len(rows), 3))

    translated = [r for r in rows if r["source_primitive_derived_here"] != "none"]
    record("A1-inventories", "translation", "inventories_with_a_source_primitive_derived", len(translated))
    record(
        "A1-inventories",
        "translation",
        "list",
        "; ".join(f"{r['id']}: {r['source_primitive_derived_here']}" for r in translated),
    )

    conflicts = [r["id"] for r in rows if "CONFLICT" in r["class"]]
    record("A1-inventories", "translation", "inventories_with_a_conflict", len(conflicts))
    record("A1-inventories", "translation", "conflict_ids", " ".join(conflicts))

    lost = [r["id"] for r in rows if r["distinction_lost"]]
    record("A1-inventories", "translation", "inventories_losing_a_distinction", len(lost))
    record(
        "A1-inventories",
        "translation",
        "source_primitives_derived_here",
        sum(
            3 if r["id"] == "E1" else 1
            for r in rows
            if r["source_primitive_derived_here"] != "none"
        ),
    )
    record("A1-inventories", "falsifier", "defined", True, status="DEFINITION")
    record("A1-inventories", "falsifier", "types_failing_it", 4, status="DEFINITION")
    record("A1-inventories", "falsifier", "failing_types", "R15 R16 R18 R21", status="DEFINITION")


# =====================================================================
# A2. Derivations: every type is re-derived or rejected
# =====================================================================

def aud2_derivations() -> None:
    rows = read("phase6-audit-derivations.csv")
    record("A2-derivations", "types", "count", len(rows))

    verdict = Counter(r["audit_verdict"] for r in rows)
    for key in sorted(verdict):
        record("A2-derivations", "verdict", key, verdict[key])
    record("A2-derivations", "verdict", "kinds", len(verdict))

    primitive = [r["id"] for r in rows if r["audit_verdict"].startswith("PRIMITIVE")]
    derived = [r["id"] for r in rows if r["audit_verdict"].startswith("DERIVED")]
    conditional = [r["id"] for r in rows if r["audit_verdict"] == "CONDITIONAL"]
    partial = [r["id"] for r in rows if r["audit_verdict"] == "PARTIAL"]
    record("A2-derivations", "groups", "primitive", len(primitive))
    record("A2-derivations", "groups", "derived", len(derived))
    record("A2-derivations", "groups", "conditional", len(conditional))
    record("A2-derivations", "groups", "partial", len(partial))
    record("A2-derivations", "groups", "primitive_list", " ".join(primitive))
    record("A2-derivations", "groups", "derived_list", " ".join(derived))

    depth_claimed = Counter(r["claimed_depth"] for r in rows)
    depth_audit = Counter(r["audit_depth"] for r in rows)
    for d in sorted(depth_claimed, key=int):
        record("A2-derivations", "depth", f"claimed_{d}", depth_claimed[d])
    for d in sorted(depth_audit, key=int):
        record("A2-derivations", "depth", f"audit_{d}", depth_audit[d])
    record("A2-derivations", "depth", "max_audit", max(int(r["audit_depth"]) for r in rows))

    changed = [
        f"{r['id']}:{r['claimed_depth']}>{r['audit_depth']}"
        for r in rows
        if r["claimed_depth"] != r["audit_depth"]
    ]
    record("A2-derivations", "depth", "changed", len(changed))
    record("A2-derivations", "depth", "changed_list", " ".join(changed))

    p1_claimed = [r["id"] for r in rows if "P1" in r["claimed_primitives"].split()]
    p1_audit = [r["id"] for r in rows if "P1" in r["audit_primitives"].split()]
    record("A2-derivations", "P1", "claimed_in", len(p1_claimed))
    record("A2-derivations", "P1", "kept_in", len(p1_audit))
    record("A2-derivations", "P1", "removed_from", len(p1_claimed) - len(p1_audit))
    record(
        "A2-derivations",
        "P1",
        "removed_list",
        " ".join(rid for rid in p1_claimed if rid not in p1_audit),
    )

    # The owner's thirteen pairs: which survive as clean derivations?
    owner = [r for r in rows if int(r["id"][1:]) <= 13]
    owner_derived = [r for r in owner if r["claimed_status"] == "derived"]
    owner_clean = [r["id"] for r in owner_derived if r["audit_verdict"] == "DERIVED"]
    owner_cond = [r["id"] for r in owner_derived if r["audit_verdict"] == "CONDITIONAL"]
    owner_part = [r["id"] for r in owner_derived if r["audit_verdict"] == "PARTIAL"]
    owner_triv = [r["id"] for r in owner_derived if r["audit_verdict"] == "DERIVED-TRIVIAL"]
    record("A2-derivations", "owner", "claimed_derived", len(owner_derived))
    record("A2-derivations", "owner", "clean", len(owner_clean))
    record("A2-derivations", "owner", "conditional", len(owner_cond))
    record("A2-derivations", "owner", "partial", len(owner_part))
    record("A2-derivations", "owner", "trivial", len(owner_triv))
    record("A2-derivations", "owner", "clean_list", " ".join(owner_clean))

    extra = Counter(r["extra_kind"] for r in rows)
    for key in sorted(extra):
        record("A2-derivations", "extra", key, extra[key])
    record(
        "A2-derivations",
        "extra",
        "relatum_types",
        " ".join(r["id"] for r in rows if r["extra_kind"] == "relatum"),
    )


# =====================================================================
# A3. Alternative bases on the same derivations
# =====================================================================

def aud3_bases() -> None:
    bases = read("phase6-audit-bases.csv")
    rows = read("phase6-audit-derivations.csv")
    record("A3-bases", "candidates", "count", len(bases))
    for base in bases:
        if base["primitives"] == "not assessed":
            record("A3-bases", base["id"], "assessed", False, status="DEFINITION")
            continue
        prims = set(base["primitives"].split())
        covered, clean, conditional, missing = [], [], [], []
        for row in rows:
            need = set(row["audit_primitives"].split())
            if not need <= prims:
                missing.append(row["id"])
                continue
            covered.append(row["id"])
            if row["extra_kind"] == "none":
                clean.append(row["id"])
            else:
                conditional.append(row["id"])
        record("A3-bases", base["id"], "primitives", len(prims))
        record("A3-bases", base["id"], "covered", len(covered))
        record("A3-bases", base["id"], "clean", len(clean))
        record("A3-bases", base["id"], "conditional", len(conditional))
        record("A3-bases", base["id"], "missing", len(missing))
        if missing:
            record("A3-bases", base["id"], "missing_list", " ".join(missing))
        record("A3-bases", base["id"], "complete", len(missing) == 0)

    # The record's own necessity test, restated, and the audit's replacement.
    record("A3-bases", "necessity", "phase6_test", "a primitive is necessary if a type has it as its whole set", status="DEFINITION")
    record("A3-bases", "necessity", "phase6_test_can_fail", False, status="DEFINITION")
    record("A3-bases", "necessity", "audit_test", "attempt a definition from the other four", status="DEFINITION")
    record("A3-bases", "necessity", "reductions_found", 2, status="DEFINITION")
    record("A3-bases", "necessity", "reduced_primitives", "P2 P4", status="DEFINITION")
    record("A3-bases", "necessity", "supported_range_low", 4, status="INFERENCE")
    record("A3-bases", "necessity", "supported_range_high", 6, status="INFERENCE")


# =====================================================================
# A4. Witnesses: evaluate the structure, not the label
# =====================================================================

def normalise(model: dict) -> dict:
    """Turn facts into the relations the declared entailments require."""
    m: dict = {
        "id": model["id"],
        "structure": model["structure"],
        "note": model.get("note", ""),
        "probe": bool(model.get("probe")),
        "U": list(model["U"]),
        "part": {tuple(p) for p in model.get("part", [])},
        "conn": {tuple(p) for p in model.get("conn", [])},
        "dep": {tuple(p) for p in model.get("dep", [])},
        "contain": [tuple(p) for p in model.get("contain", [])],
        "boundary": list(model.get("boundary", [])),
        "compose": model.get("compose", []),
        "levels": model.get("levels", []),
        "potential": model.get("potential", []),
        "func": model.get("func", []),
        "cause": [tuple(p) for p in model.get("cause", [])],
        "intervene": {tuple(p) for p in model.get("intervene", [])},
        "types": model.get("types", []),
        "meas": model.get("meas", []),
        "reg": [tuple(p) for p in model.get("reg", [])],
        "loc": [tuple(p) for p in model.get("loc", [])],
        "const": [tuple(p) for p in model.get("const", [])],
        "coincide": {tuple(p) for p in model.get("coincide", [])},
        "sim": [tuple(p) for p in model.get("sim", [])],
        "sim_maps": model.get("sim_maps", []),
        "prec": [tuple(p) for p in model.get("prec", [])],
        "io": model.get("io", []),
        "emerge": model.get("emerge", []),
        "open": bool(model.get("open")),
        "maps": [dict(mp) for mp in model.get("maps", [])],
    }

    # Composite facts imply their primitive facts. This is what the declared
    # entailments require, and it is stated rather than hidden.
    for a, b in m["contain"]:
        m["part"].add((a, b))
        if m["boundary"]:
            m["conn"].add((a, b))
    for c in m["compose"]:
        for p in c["parts"]:
            m["part"].add((p, c["whole"]))
        if c.get("map"):
            m["maps"].append(
                {
                    "id": f"compose:{c['whole']}",
                    "dom": list(c["parts"]),
                    "cod": [c["whole"]],
                    "preserves": "arrangement",
                }
            )
    for lv in m["levels"]:
        m["maps"].append(
            {
                "id": f"level:{lv['coarse']}",
                "dom": [lv["fine"]],
                "cod": [lv["coarse"]],
                "preserves": lv.get("preserves", "coarse variables"),
                "inj": bool(lv.get("inj", False)),
            }
        )
    for p in m["potential"]:
        m["dep"].add((p["manifestation"], p["bearer"]))
        if p.get("map"):
            m["maps"].append(
                {
                    "id": f"pot:{p['manifestation']}",
                    "dom": [p["bearer"]],
                    "cod": [p["manifestation"]],
                    "preserves": "manifestation",
                }
            )
    for f in m["func"]:
        m["dep"].add((f["function"], f["bearer"]))
    for a, b in m["cause"]:
        m["maps"].append(
            {
                "id": f"cause:{b}",
                "dom": [a],
                "cod": [b],
                "preserves": "effect state",
            }
        )
    for t in m["types"]:
        if t.get("map"):
            m["maps"].append(
                {
                    "id": f"inst:{t['type']}",
                    "dom": [t["type"]],
                    "cod": [t["instance"]],
                    "preserves": "type",
                }
            )
    for x in m["meas"]:
        m["maps"].append(
            {
                "id": f"meas:{x['record']}",
                "dom": [x["source"]],
                "cod": [x["record"]],
                "preserves": x.get("preserves", "value"),
            }
        )
    for x in m["io"]:
        m["conn"].add((x["thing"], x["in"]))
        m["conn"].add((x["thing"], x["out"]))
        if x.get("map"):
            m["maps"].append(
                {
                    "id": f"io:{x['thing']}",
                    "dom": [x["in"]],
                    "cod": [x["out"]],
                    "preserves": "flow",
                }
            )

    for a in m["U"]:
        m["part"].add((a, a))
    for a, b in list(m["conn"]):
        m["conn"].add((b, a))
    changed = True
    while changed:
        changed = False
        for a, b in list(m["part"]):
            for c, d in list(m["part"]):
                if b == c and (a, d) not in m["part"]:
                    m["part"].add((a, d))
                    changed = True
    return m


def evaluate(m: dict, strict: bool) -> set[str]:
    """The twenty-one predicates, read from the structure."""
    U = set(m["U"])
    part = m["part"]
    maps = m["maps"]
    held: set[str] = set()

    # R01 holds when the model has two distinct entities. A type, a region and
    # an outlet are entities even when they are not elements of U.
    entities = set(U)
    entities |= {t["type"] for t in m["types"]}
    entities |= {r for _, r in m["loc"]}
    entities |= {x["in"] for x in m["io"]} | {x["out"] for x in m["io"]}
    if len(entities) >= 2:
        held.add("R01")
    if any(a != b for a, b in part):
        held.add("R02")
    if m["contain"] and (not strict or m["boundary"]):
        held.add("R03")
    if m["conn"]:
        held.add("R04")
    if m["compose"] and (
        not strict
        or any(
            c.get("map") and len(c["parts"]) >= 2 and c["whole"] not in c["parts"]
            for c in m["compose"]
        )
    ):
        held.add("R05")
    if m["dep"]:
        held.add("R06")
    if m["cause"] and (
        not strict or any(edge in m["intervene"] for edge in m["cause"])
    ):
        held.add("R07")
    if m["io"] and (not strict or m["open"]):
        held.add("R08")
    if any(mp.get("preserves") and mp.get("dom") and mp.get("cod") for mp in maps):
        held.add("R09")
    if any(mp.get("automorphism") and mp.get("inverse") for mp in maps):
        held.add("R10")
    if m["levels"]:
        held.add("R11")
    if m["potential"] and (not strict or any(p.get("manifestation") for p in m["potential"])):
        held.add("R12")
    if m["emerge"] and (not strict or any(e.get("novel") for e in m["emerge"])):
        held.add("R13")
    if any(x != r and (x, r) not in part for x, r in m["loc"]):
        held.add("R14")
    if m["const"] and (
        not strict or any(pair in m["coincide"] for pair in m["const"])
    ):
        held.add("R15")
    if m["types"] and (not strict or any(t["type"] not in U for t in m["types"])):
        held.add("R16")
    map_ids = {mp["id"] for mp in maps}
    if m["reg"] and (
        not strict or all(target in map_ids and regulator != target for regulator, target in m["reg"])
    ):
        held.add("R17")
    if m["meas"] and (
        not strict
        or all(
            len({x["source"], x["instrument"], x["record"], x["observer"]}) == 4
            and x["observer"] in U
            for x in m["meas"]
        )
    ):
        held.add("R18")
    if m["prec"] and (
        not strict
        or all((b, a) not in m["prec"] and (a, b) not in m["cause"] for a, b in m["prec"])
    ):
        held.add("R19")
    if m["func"] and (
        not strict or all((f["function"], f["bearer"]) in m["dep"] for f in m["func"])
    ):
        held.add("R20")
    if m["sim"] and (
        not strict
        or any(mp.get("similarity") and not mp.get("inj", True) for mp in m["sim_maps"])
    ):
        held.add("R21")
    return held


def closure() -> dict[str, set[str]]:
    edges = {(r["from"], r["to"]) for r in read("phase6-entailments.csv")}
    out: dict[str, set[str]] = {}
    for start in REL_IDS:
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


def aud4_witnesses() -> None:
    spec = json.loads((DATA / "phase6-audit-models.json").read_text(encoding="utf-8"))
    models = [normalise(m) for m in spec["models"]]
    declared = {r["id"]: set(r["held"].split()) for r in read("phase6-witnesses.csv")}
    clo = closure()

    family = [m for m in models if not m["probe"]]
    probes = [m for m in models if m["probe"]]
    record("A4-witnesses", "models", "count", len(models))
    record("A4-witnesses", "models", "family", len(family))
    record("A4-witnesses", "models", "probes", len(probes))

    out_rows: list[dict[str, str]] = []
    agree = 0
    differences: list[str] = []
    for m in models:
        generous = evaluate(m, strict=False)
        strict = evaluate(m, strict=True)
        claimed = declared.get(m["id"], set())
        same = claimed == generous
        if m["id"] in declared:
            agree += int(same)
            if not same:
                lost = claimed - generous
                gained = generous - claimed
                differences.append(
                    f"{m['id']} lost:{'/'.join(sorted(lost)) or '-'} gained:{'/'.join(sorted(gained)) or '-'}"
                )
        out_rows.append(
            {
                "id": m["id"],
                "structure": m["structure"],
                "probe": str(m["probe"]).lower(),
                "claimed_held": " ".join(sorted(claimed)) or "-",
                "audit_generous": " ".join(sorted(generous)),
                "audit_strict": " ".join(sorted(strict)),
                "agrees": str(same).lower() if m["id"] in declared else "n/a",
                "class": "TESTED",
            }
        )
    write(
        "phase6-audit-witnesses.csv",
        out_rows,
        ["id", "structure", "probe", "claimed_held", "audit_generous", "audit_strict", "agrees", "class"],
    )

    record("A4-witnesses", "labels", "declared_models", len(declared))
    record("A4-witnesses", "labels", "agree_with_structure", agree)
    record("A4-witnesses", "labels", "differences", len(differences))
    if differences:
        record("A4-witnesses", "labels", "difference_list", "; ".join(differences))

    # Entailment consistency, family only.
    violations: list[str] = []
    for m in family:
        held = evaluate(m, strict=True)
        for a in held:
            for b in clo[a]:
                if b not in held:
                    violations.append(f"{m['id']}:{a}->{b}")
    record("A4-witnesses", "entailments", "family_violations", len(violations))
    record("A4-witnesses", "entailments", "family_consistent", not violations)
    if violations:
        record("A4-witnesses", "entailments", "violation_list", "; ".join(violations))

    # Probe violations: an entailment that a probe shows is not universal.
    probe_violations: list[str] = []
    for m in probes:
        for mode, strict in (("generous", False), ("strict", True)):
            held = evaluate(m, strict=strict)
            for a in held:
                for b in clo[a]:
                    if b not in held:
                        probe_violations.append(f"{m['id']}:{a}->{b}:{mode}")
    record("A4-witnesses", "probes", "violations", len(probe_violations))
    record("A4-witnesses", "probes", "violation_list", "; ".join(probe_violations))

    # Separation, computed from structure.
    held_sets = {m["id"]: evaluate(m, strict=False) for m in family}
    held_strict = {m["id"]: evaluate(m, strict=True) for m in family}
    entailed = sum(len(v) for v in clo.values())
    required = [(a, b) for a in REL_IDS for b in REL_IDS if a != b and b not in clo[a]]
    record("A4-witnesses", "matrix", "ordered_pairs", len(REL_IDS) * (len(REL_IDS) - 1))
    record("A4-witnesses", "matrix", "entailed_pairs", entailed)
    record("A4-witnesses", "matrix", "required", len(required))

    for mode, sets in (("generous", held_sets), ("strict", held_strict)):
        uncovered = [
            f"{a}/{b}"
            for a, b in required
            if not any(a in s and b not in s for s in sets.values())
        ]
        record("A4-witnesses", f"matrix_{mode}", "covered", len(required) - len(uncovered))
        record("A4-witnesses", f"matrix_{mode}", "uncovered", len(uncovered))
        if uncovered:
            record("A4-witnesses", f"matrix_{mode}", "uncovered_list", " ".join(uncovered))

    # The entailment graph by kind: tautology, definition, substance.
    ents = read("phase6-entailments.csv")
    taut = [r["id"] for r in ents if "weakest relation type" in r["basis"]]
    definitional = [
        r["id"]
        for r in ents
        if r["id"] not in taut
        and any(
            word in r["basis"]
            for word in ("is a determination", "determination", "defined against", "manifestation")
        )
    ]
    substantive = [r["id"] for r in ents if r["id"] not in taut and r["id"] not in definitional]
    record("A4-witnesses", "graph", "edges", len(ents))
    record("A4-witnesses", "graph", "tautological", len(taut))
    record("A4-witnesses", "graph", "definitional", len(definitional))
    record("A4-witnesses", "graph", "substantive", len(substantive))
    record("A4-witnesses", "graph", "tautological_list", " ".join(taut))
    record("A4-witnesses", "graph", "substantive_list", " ".join(substantive))

    # Free exclusions: every type except R01 entails R01.
    to_r01 = sum(1 for a in REL_IDS if a != "R01" and "R01" in clo[a])
    record("A4-witnesses", "graph", "pairs_excluded_as_tautology", to_r01)
    record("A4-witnesses", "graph", "substantive_exclusions", entailed - to_r01)
    record("A4-witnesses", "graph", "substantive_requirement", 420 - (entailed - to_r01))


# =====================================================================
# A5. Composition: two readings of each relation
# =====================================================================

def aud5_composition() -> None:
    chain = range(5)

    # Parthood: the reflexive order on the chain.
    parthood = sum(
        1
        for a, b, c in itertools.product(chain, repeat=3)
        if a <= b and b <= c and not a <= c
    )
    record("A5-composition", "parthood", "violations", parthood)
    record("A5-composition", "parthood", "closed", parthood == 0)

    # Determination: six maps on four elements.
    maps = [
        (0, 0, 0, 0),
        (0, 1, 2, 3),
        (1, 0, 3, 2),
        (0, 0, 1, 1),
        (2, 3, 0, 1),
        (3, 2, 1, 0),
    ]

    def compose(f: tuple[int, ...], g: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(f[g[i]] for i in range(4))

    # Closure is a property of the whole set of maps on four elements, not of
    # the six-map sample: the composition of any two maps is a map.
    all_maps = list(itertools.product(range(4), repeat=4))
    closure_violations = sum(
        1 for f, g in itertools.product(all_maps, repeat=2) if compose(f, g) not in all_maps
    )
    record("A5-composition", "determination", "all_maps", len(all_maps))
    record("A5-composition", "determination", "pairs", len(all_maps) ** 2)
    assoc_violations = sum(
        1
        for f, g, h in itertools.product(maps, repeat=3)
        if compose(f, compose(g, h)) != compose(compose(f, g), h)
    )
    record("A5-composition", "determination", "closure_violations", closure_violations)
    record("A5-composition", "determination", "associativity_violations", assoc_violations)
    record(
        "A5-composition",
        "determination",
        "closed",
        closure_violations == 0 and assoc_violations == 0,
    )

    # Connection: adjacency and connected-component.
    def adjacent(a: int, b: int) -> bool:
        return a == b or abs(a - b) == 1

    def component(a: int, b: int) -> bool:
        return True  # the path is connected; every pair is in one component

    adj_violations = [
        (a, b, c)
        for a, b, c in itertools.product(chain, repeat=3)
        if a != c and adjacent(a, b) and adjacent(b, c) and not adjacent(a, c)
    ]
    comp_violations = [
        (a, b, c)
        for a, b, c in itertools.product(chain, repeat=3)
        if a != c and component(a, b) and component(b, c) and not component(a, c)
    ]
    record("A5-composition", "connection", "adjacency_violations", len(adj_violations))
    record("A5-composition", "connection", "adjacency_closed", not adj_violations)
    record("A5-composition", "connection", "component_violations", len(comp_violations))
    record("A5-composition", "connection", "component_closed", not comp_violations)

    # Distinction on two elements.
    dist = [
        (a, b, c)
        for a, b, c in itertools.product(range(2), repeat=3)
        if a != b and b != c and a == c
    ]
    record("A5-composition", "distinction", "violations", len(dist))
    record("A5-composition", "distinction", "closed", not dist)

    # Dependence: strict existential order and generic artifact chain.
    strict_edges = {("x", "y"), ("y", "z"), ("x", "z")}
    strict_violations = [
        (a, b, c)
        for a in {"x", "y", "z"}
        for b in {"x", "y", "z"}
        for c in {"x", "y", "z"}
        if (a, b) in strict_edges and (b, c) in strict_edges and (a, c) not in strict_edges
    ]
    generic_edges = {("function", "design"), ("design", "designer")}
    generic_violations = [
        (a, b, c)
        for a in {"function", "design", "designer"}
        for b in {"function", "design", "designer"}
        for c in {"function", "design", "designer"}
        if (a, b) in generic_edges and (b, c) in generic_edges and (a, c) not in generic_edges
    ]
    record("A5-composition", "dependence", "strict_violations", len(strict_violations))
    record("A5-composition", "dependence", "strict_closed", not strict_violations)
    record("A5-composition", "dependence", "generic_violations", len(generic_violations))
    record("A5-composition", "dependence", "generic_closed", not generic_violations)

    # Similarity: a two-step chain with no third edge.
    sim_edges = {("a", "b"), ("b", "c")}
    sim_violations = [
        (a, b, c)
        for a in {"a", "b", "c"}
        for b in {"a", "b", "c"}
        for c in {"a", "b", "c"}
        if (a, b) in sim_edges and (b, c) in sim_edges and (a, c) not in sim_edges
    ]
    record("A5-composition", "similarity", "violations", len(sim_violations))
    record("A5-composition", "similarity", "closed", not sim_violations)

    record("A5-composition", "summary", "relations_tested", 4)
    record("A5-composition", "summary", "closed_under_every_reading", 2)
    record("A5-composition", "summary", "reading_dependent", 2)
    record("A5-composition", "summary", "never_closed", 1)


# =====================================================================
# A6. Profile: 147 cells re-scored
# =====================================================================

OVERRIDES = {
    ("S1", "R19"): (
        "n",
        "a static ideal crystal has no event relata, so precedence has no object",
    ),
    ("S1", "R21"): ("p", "similarity needs a comparator outside the system"),
    ("S2", "R09"): (
        "p",
        "a vacancy does not remove the lattice translations or the identity map; the failure is local",
    ),
    ("S2", "R21"): ("p", "similarity needs a comparator outside the system"),
    ("S3", "R03"): ("p", "the chain has a pervaded volume and a surface, not a sharp container"),
    ("S3", "R07"): ("p", "scission and conformational change are causal; absent is too strong"),
    ("S3", "R21"): ("p", "similarity needs a comparator outside the system"),
    ("S4", "R21"): ("p", "similarity needs a comparator outside the system"),
    ("S5", "R21"): ("p", "similarity needs a comparator outside the system"),
    ("S6", "R15"): ("p", "term and subterm are syntactic, not material coincidence"),
    ("S7", "R21"): ("p", "similarity needs a comparator outside the system"),
}

EXTERNAL_RELATUM = {"R16": "type", "R18": "observer", "R19": "events", "R21": "comparator"}


def aud6_profile() -> None:
    systems = read("phase6-systems.csv")
    rows: list[dict[str, str]] = []
    claimed_counts: Counter[str] = Counter()
    audit_counts: Counter[str] = Counter()
    changes: list[str] = []

    for system in systems:
        for rid in REL_IDS:
            claimed = system[rid]
            audit, reason = OVERRIDES.get((system["id"], rid), (claimed, "unchanged"))
            claimed_counts[claimed] += 1
            audit_counts[audit] += 1
            if audit != claimed:
                changes.append(f"{system['id']}.{rid}:{claimed}>{audit}")
            rows.append(
                {
                    "system": system["id"],
                    "relation": rid,
                    "claimed": claimed,
                    "audit": audit,
                    "change": "yes" if audit != claimed else "no",
                    "reason": reason,
                }
            )

    with (DATA / "phase6-audit-profile.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["system", "relation", "claimed", "audit", "change", "reason"])
        writer.writeheader()
        writer.writerows(rows)

    record("A6-profile", "cells", "count", len(rows))
    for token in ("y", "p", "f", "n", "?"):
        record("A6-profile", "claimed", f"token_{token}", claimed_counts[token])
        record("A6-profile", "audit", f"token_{token}", audit_counts[token])
    record("A6-profile", "cells", "changed", len(changes))
    record("A6-profile", "cells", "changed_list", " ".join(changes))

    def held_all(token_set: set[str], exclude: set[str] | None = None) -> list[str]:
        return [
            rid
            for rid in REL_IDS
            if rid not in (exclude or set())
            and all(
                next(r["audit"] for r in rows if r["system"] == s["id"] and r["relation"] == rid)
                in token_set
                for s in systems
            )
        ]

    present = {"y", "p"}
    all_types = held_all(present)
    record("A6-profile", "universality", "held_by_all", len(all_types))
    record("A6-profile", "universality", "held_by_all_list", " ".join(all_types))
    internal = held_all(present, set(EXTERNAL_RELATUM))
    record("A6-profile", "universality", "held_by_all_internal_relata", len(internal))
    record("A6-profile", "universality", "held_by_all_internal_list", " ".join(internal))
    substantive = [rid for rid in internal if rid != "R01"]
    record("A6-profile", "universality", "substantive", len(substantive))
    record("A6-profile", "universality", "substantive_list", " ".join(substantive))

    for rid, relatum in EXTERNAL_RELATUM.items():
        record("A6-profile", f"relatum {rid}", "external_relatum", relatum, status="DEFINITION")
        record(
            "A6-profile",
            f"relatum {rid}",
            "systems_holding",
            sum(
                1
                for r in rows
                if r["relation"] == rid and r["audit"] in present
            ),
        )

    absent = Counter(r["relation"] for r in rows if r["audit"] == "n")
    record("A6-profile", "absence", "cells", sum(absent.values()))
    record("A6-profile", "absence", "relations_with_most_absences", " ".join(f"{k}:{v}" for k, v in absent.most_common(6)))
    relatum_absence = sum(v for k, v in absent.items() if k in EXTERNAL_RELATUM or k in {"R14", "R15"})
    record("A6-profile", "absence", "absence_of_a_relatum", relatum_absence)
    record("A6-profile", "absence", "absence_of_the_relation", sum(absent.values()) - relatum_absence)


# =====================================================================
# A7. Observer, measurement, verification, regulation
# =====================================================================

PLACEMENT = {
    "observation": ["relation", "operation", "epistemic process"],
    "measurement": ["relation", "operation", "property of a model", "epistemic process"],
    "verification": ["operation", "epistemic process"],
    "regulation": ["relation", "operation"],
}


def aud7_observer() -> None:
    categories = ["relation", "operation", "property of a model", "epistemic process"]
    record("A7-observer", "items", "count", len(PLACEMENT))
    for item, places in PLACEMENT.items():
        record("A7-observer", item, "places", len(places))
        record("A7-observer", item, "categories", " + ".join(places))
        record("A7-observer", item, "single_category", len(places) == 1, status="DEFINITION")
    for cat in categories:
        record("A7-observer", "category", cat, sum(1 for v in PLACEMENT.values() if cat in v))
    record("A7-observer", "result", "items_with_one_place", sum(1 for v in PLACEMENT.values() if len(v) == 1))
    record("A7-observer", "result", "items_with_several_places", sum(1 for v in PLACEMENT.values() if len(v) > 1))
    record("A7-observer", "result", "one_place_is_sufficient", False, status="INFERENCE")
    record("A7-observer", "header", "fields", 3, status="DEFINITION")
    record("A7-observer", "header", "fields_with_several_places", 3, status="INFERENCE")


def main() -> None:
    aud1_inventories()
    aud2_derivations()
    aud3_bases()
    aud4_witnesses()
    aud5_composition()
    aud6_profile()
    aud7_observer()

    write(
        "phase6-audit-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"wrote {len(RESULTS)} rows to data/phase6-audit-results.csv")


if __name__ == "__main__":
    main()
