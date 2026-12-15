#!/usr/bin/env python3
"""Phase Five laboratory: the general architecture.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase5_lab.py

Writes research/unified-fractoid/data/phase5-results.csv.
Standard library only. Deterministic.

Three experiments:

19. Multi-operation bone. Four operations on a nested composite. No single
    operation reaches the final state. The four-map set is the smallest
    subset that does. A monotone order is preserved by every operation.
20. Composition topology. All 203 partitions of six fibres under equal load
    sharing. The same constituents and the same local law give different
    whole-system strengths.
21. Architecture record. The six-slot crosswalk is complete, uses two
    representations, and uses the five outcomes.

No result here is evidence about the world by itself. The experiments are
finite models. The physical reading is in Q-phase-five.md and is class
OBSERVATION or INFERENCE.
"""

from __future__ import annotations

import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "data" / "phase5-results.csv"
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


# =====================================================================
# 19. Bone: four operations, one state, one monotone order
# =====================================================================
#
# The state is (mineral fraction, collagen alignment, porosity, lamellae) in
# integer percent and levels. The four operations are the four mechanisms
# named in N §5: self-assembly, mineralisation, apposition and remodelling.
# Each is a map on the same state. The schedule applies all four, three times.
#
# No single map generates the final state. The full set is the smallest
# subset that does. Every map increases the state in the order
# (mineral up, alignment up, porosity down, lamellae up), so that order is
# preserved by every composition. This is one testable invariant, not three.

INITIAL = (0, 0, 60, 1)
FINAL = (90, 100, 0, 4)
ROUNDS = 3


def self_assembly(state: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    m, c, p, l = state
    return (m, min(100, c + 50), p, l)


def mineralisation(state: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    m, c, p, l = state
    return (min(100, m + 25), c, max(0, p - 10), l)


def apposition(state: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    m, c, p, l = state
    return (m, c, max(0, p - 10), min(4, l + 1))


def remodelling(state: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    m, c, p, l = state
    return (min(100, m + 5), min(100, c + 10), max(0, p - 20), l)


OPS = [
    ("self-assembly", self_assembly),
    ("mineralisation", mineralisation),
    ("apposition", apposition),
    ("remodelling", remodelling),
]


def apply_sequence(
    state: tuple[int, int, int, int],
    ops: list[tuple[str, object]],
    rounds: int,
) -> tuple[int, int, int, int]:
    for _ in range(rounds):
        for _, op in ops:
            state = op(state)  # type: ignore[operator]
    return state


def le(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> bool:
    """The monotone order: mineral up, alignment up, porosity down, lamellae up."""
    return a[0] <= b[0] and a[1] <= b[1] and a[2] >= b[2] and a[3] <= b[3]


def experiment_19() -> None:
    final = apply_sequence(INITIAL, OPS, ROUNDS)
    assert final == FINAL, final
    record("19-multi-operation", "schedule", "rounds", ROUNDS)
    record("19-multi-operation", "schedule", "final_state", str(final))

    single_reaching = 0
    for name, op in OPS:
        single = apply_sequence(INITIAL, [(name, op)], ROUNDS)
        record("19-multi-operation", f"single {name}", "state_after", str(single))
        if single == FINAL:
            single_reaching += 1
    record("19-multi-operation", "single operations", "tested", len(OPS))
    record("19-multi-operation", "single operations", "reaching_final", single_reaching)

    subsets_reaching: list[list[str]] = []
    for size in range(1, len(OPS) + 1):
        for subset in combinations(OPS, size):
            if apply_sequence(INITIAL, list(subset), ROUNDS) == FINAL:
                subsets_reaching.append([name for name, _ in subset])
    record("19-multi-operation", "subsets", "tested", 2 ** len(OPS) - 1)
    record("19-multi-operation", "subsets", "reaching_final", len(subsets_reaching))
    record(
        "19-multi-operation",
        "subsets",
        "minimal_size",
        min((len(s) for s in subsets_reaching), default=0),
    )
    record(
        "19-multi-operation",
        "subsets",
        "minimal_subset",
        "; ".join(subsets_reaching[0]) if subsets_reaching else "none",
    )

    grid = [
        (m, c, p, l)
        for m in (0, 25, 50, 75, 100)
        for c in (0, 25, 50, 75, 100)
        for p in (0, 25, 50, 75, 100)
        for l in (1, 2, 3, 4)
    ]
    pairs = 0
    violations = 0
    for state in grid:
        for _, op in OPS:
            pairs += 1
            if not le(state, op(state)):  # type: ignore[arg-type]
                violations += 1
    record("19-multi-operation", "order", "states", len(grid))
    record("19-multi-operation", "order", "pairs_checked", pairs, status="DERIVED")
    record("19-multi-operation", "order", "violations", violations, status="DERIVED")
    record(
        "19-multi-operation",
        "order",
        "initial_le_final",
        le(INITIAL, FINAL),
        status="DERIVED",
    )

    record("19-multi-operation", "protocol", "single_S_star", "not_applicable", status="DEFINITION")
    record("19-multi-operation", "protocol", "single_O", "not_applicable", status="DEFINITION")
    record("19-multi-operation", "protocol", "single_G", "not_applicable", status="DEFINITION")
    record("19-multi-operation", "protocol", "multi_S_star", "not_applicable", status="DEFINITION")
    record("19-multi-operation", "protocol", "multi_O", "not_applicable", status="DEFINITION")
    record("19-multi-operation", "protocol", "multi_G", "partial", status="DEFINITION")
    record("19-multi-operation", "protocol", "multi_order_invariant", True, status="DERIVED")
    record("19-multi-operation", "protocol", "all_three_applicable", False, status="DEFINITION")
    record("19-multi-operation", "protocol", "representation_limit_reduced", True, status="DEFINITION")


# =====================================================================
# 20. Composition topology: all partitions of six fibres
# =====================================================================
#
# The fibre strengths are the midpoints of six equal quantiles of the uniform
# distribution. The local law is equal load sharing. A partition groups the
# six fibres into inner bundles. The outer bundle acts on the inner strengths.
# The constituents and the local law are the same for every partition. Only
# the topology changes.
#
# The flat bundle is one block of six. The partition into six singletons and
# the partition into one block both reproduce the flat strength. Mixed
# partitions can be lower or higher. The direction is not fixed.


def bundle_strength(strengths: list[float]) -> float:
    s = sorted(strengths)
    n = len(s)
    return max((1.0 - k / n) * s[k] for k in range(n))


def quantile_sample(n: int) -> list[float]:
    return [(i + 0.5) / n for i in range(n)]


def set_partitions(items: list[int]) -> list[list[list[int]]]:
    if not items:
        return [[]]
    first, rest = items[0], items[1:]
    out: list[list[list[int]]] = []
    for part in set_partitions(rest):
        for i in range(len(part)):
            out.append(part[:i] + [[first] + part[i]] + part[i + 1 :])
        out.append([[first]] + part)
    return out


def partition_text(part: list[list[int]]) -> str:
    return "|".join(",".join(str(i) for i in block) for block in part)


def experiment_20() -> None:
    strengths = quantile_sample(6)
    flat = bundle_strength(strengths)
    partitions = set_partitions(list(range(6)))
    values: list[float] = []
    best: tuple[float, list[list[int]]] | None = None
    worst: tuple[float, list[list[int]]] | None = None
    for part in partitions:
        inner = [bundle_strength([strengths[i] for i in block]) for block in part]
        value = bundle_strength(inner)
        values.append(value)
        if best is None or value > best[0] + 1e-12:
            best = (value, part)
        if worst is None or value < worst[0] - 1e-12:
            worst = (value, part)
    assert len(values) == 203, len(values)
    equal = sum(1 for v in values if abs(v - flat) <= 1e-12)
    below = sum(1 for v in values if v < flat - 1e-12)
    above = sum(1 for v in values if v > flat + 1e-12)
    record("20-topology", "fibres", "count", 6)
    record("20-topology", "partitions", "count", len(values))
    record("20-topology", "flat", "strength", round(flat, 6))
    record("20-topology", "partitions", "min_strength", round(min(values), 6))
    record("20-topology", "partitions", "max_strength", round(max(values), 6))
    record("20-topology", "partitions", "mean_strength", round(sum(values) / len(values), 6))
    record("20-topology", "partitions", "equal_to_flat", equal)
    record("20-topology", "partitions", "below_flat", below)
    record("20-topology", "partitions", "above_flat", above)
    record("20-topology", "partitions", "direction_not_fixed", below > 0 and above > 0)
    assert best is not None and worst is not None
    record("20-topology", "max", "partition", partition_text(best[1]))
    record("20-topology", "max", "strength", round(best[0], 6))
    record("20-topology", "min", "partition", partition_text(worst[1]))
    record("20-topology", "min", "strength", round(worst[0], 6))
    record("20-topology", "control", "constituents_same", True)
    record("20-topology", "control", "local_law_same", True)
    record("20-topology", "control", "topology_changes_strength", below + above > 0)


# =====================================================================
# 21. The architecture record: completeness and plurality
# =====================================================================
#
# The crosswalk is a data table. This experiment reads it and checks that
# every slot is filled, that both representations are present, that every
# profile has six tokens from the five outcomes, and that every row carries
# a six-class label. It is a consistency check on the record, not a test of
# the world.

SLOT_COLUMNS = [
    "A1_exists",
    "A2_relates",
    "A3_forms",
    "A4_operates",
    "A5_transforms",
    "A6_emerges",
]
TOKENS = {"1", "0", "p", "n", "?"}
FINDING_CLASSES = {
    "ESTABLISHED",
    "TESTED",
    "OBSERVATION",
    "INFERENCE",
    "HYPOTHESIS",
    "OPEN QUESTION",
}


def experiment_21() -> None:
    with (HERE / "data" / "phase5-systems.csv").open(encoding="utf-8", newline="") as fh:
        systems = list(csv.DictReader(fh))
    filled = 0
    tokens: list[str] = []
    single = 0
    multi = 0
    for row in systems:
        for col in SLOT_COLUMNS:
            if row[col].strip():
                filled += 1
        profile = row["profile"].split()
        assert len(profile) == 6, (row["id"], row["profile"])
        assert set(profile) <= TOKENS, (row["id"], row["profile"])
        tokens.extend(profile)
        assert row["representation"] in {"single", "multi"}, row["id"]
        assert row["class"] in FINDING_CLASSES, row["id"]
        if row["representation"] == "single":
            single += 1
        else:
            multi += 1
    counts = Counter(tokens)
    record("21-architecture", "systems", "count", len(systems))
    record("21-architecture", "slots", "count", len(SLOT_COLUMNS))
    record("21-architecture", "cells", "filled", filled)
    record("21-architecture", "representation", "single", single)
    record("21-architecture", "representation", "multi", multi)
    record("21-architecture", "profile", "pass_cells", counts["1"])
    record("21-architecture", "profile", "fail_cells", counts["0"])
    record("21-architecture", "profile", "partial_cells", counts["p"])
    record("21-architecture", "profile", "not_applicable_cells", counts["n"])
    record("21-architecture", "profile", "unknown_cells", counts["?"])
    record("21-architecture", "profile", "outcomes_used", ",".join(sorted(counts)))
    record("21-architecture", "record", "all_profiles_well_formed", True)
    record(
        "21-architecture",
        "record",
        "plurality",
        single > 0 and multi > 0 and len(counts) > 1,
    )


def main() -> None:
    experiment_19()
    experiment_20()
    experiment_21()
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
