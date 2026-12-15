#!/usr/bin/env python3
"""Phase Five audit laboratory: independent reconstruction.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase5_audit.py

Writes:

- data/phase5-audit-results.csv
- data/phase5-cell-evidence.csv

Standard library only. Deterministic.

The audit does not assume the Phase Five conclusions. It rebuilds the bone
permutations, the 203 partitions, the block-size groups and the six-token
representation profiles. It also writes one evidence row for each of the 42
crosswalk cells.

No result here is evidence about the world. The audit is internal.
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "data" / "phase5-audit-results.csv"
CELLS_OUT = HERE / "data" / "phase5-cell-evidence.csv"
ROWS: list[dict[str, str]] = []


def record(
    experiment: str,
    case: str,
    metric: str,
    value: object,
    unit: str = "count",
    status: str = "TESTED",
) -> None:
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


SLOT_COLUMNS = {
    "A1": "A1_exists",
    "A2": "A2_relates",
    "A3": "A3_forms",
    "A4": "A4_operates",
    "A5": "A5_transforms",
    "A6": "A6_emerges",
}

# One evidence row per cell. The source is a section of the record or a lab
# experiment. The class is one of the six. Confidence is a reviewer judgment.
EVIDENCE: dict[tuple[str, str], tuple[str, str, str]] = {
    ("S1", "A1"): ("N §3.1; E §2", "ESTABLISHED", "high"),
    ("S1", "A2"): ("N §3.1", "ESTABLISHED", "high"),
    ("S1", "A3"): ("N §3.1", "ESTABLISHED", "high"),
    ("S1", "A4"): ("N §3.3; standard solid-state physics", "INFERENCE", "low"),
    ("S1", "A5"): ("N §3.2; lab experiment 14", "TESTED", "high"),
    ("S1", "A6"): ("N §3.3; Q §6", "OBSERVATION", "low"),
    ("S2", "A1"): ("N §3.3; X-1", "ESTABLISHED", "high"),
    ("S2", "A2"): ("N §3.3; X-1", "ESTABLISHED", "high"),
    ("S2", "A3"): ("N §3.3", "INFERENCE", "medium"),
    ("S2", "A4"): ("N §3.3", "INFERENCE", "low"),
    ("S2", "A5"): ("N §3.3; lab experiment 14", "TESTED", "high"),
    ("S2", "A6"): ("N §3.3; X-1", "OBSERVATION", "medium"),
    ("S3", "A1"): ("N §4.1", "ESTABLISHED", "high"),
    ("S3", "A2"): ("N §4.1", "ESTABLISHED", "high"),
    ("S3", "A3"): ("N §4.1", "ESTABLISHED", "high"),
    ("S3", "A4"): ("N §4.2; lab experiment 15", "TESTED", "high"),
    ("S3", "A5"): ("N §4.1; lab experiment 15", "TESTED", "high"),
    ("S3", "A6"): ("N §4.1; X-4", "OBSERVATION", "medium"),
    ("S4", "A1"): ("N §5.1; C-90", "ESTABLISHED", "high"),
    ("S4", "A2"): ("N §5.2; C-89", "ESTABLISHED", "high"),
    ("S4", "A3"): ("Q §5; lab experiment 19", "HYPOTHESIS", "low"),
    ("S4", "A4"): ("Q §5; lab experiment 19", "HYPOTHESIS", "low"),
    ("S4", "A5"): ("P §4.3; Q §5", "OBSERVATION", "medium"),
    ("S4", "A6"): ("N §5.4; C-90", "ESTABLISHED", "medium"),
    ("S5", "A1"): ("I §1", "TESTED", "high"),
    ("S5", "A2"): ("I §1", "TESTED", "high"),
    ("S5", "A3"): ("I §1", "TESTED", "high"),
    ("S5", "A4"): ("I §2", "TESTED", "high"),
    ("S5", "A5"): ("I §2", "TESTED", "high"),
    ("S5", "A6"): ("I §2", "TESTED", "high"),
    ("S6", "A1"): ("I §5", "TESTED", "high"),
    ("S6", "A2"): ("I §5", "TESTED", "high"),
    ("S6", "A3"): ("I §5", "TESTED", "high"),
    ("S6", "A4"): ("I §5", "TESTED", "high"),
    ("S6", "A5"): ("I §5", "TESTED", "high"),
    ("S6", "A6"): ("I §5; Q §6", "TESTED", "high"),
    ("S7", "A1"): ("N §5.4", "ESTABLISHED", "high"),
    ("S7", "A2"): ("Q §4; C-103", "TESTED", "high"),
    ("S7", "A3"): ("Q §4", "TESTED", "high"),
    ("S7", "A4"): ("N §5.4", "TESTED", "high"),
    ("S7", "A5"): ("Q §4", "TESTED", "high"),
    ("S7", "A6"): ("N §5.4; C-106", "TESTED", "high"),
}

FINDING_CLASSES = {
    "ESTABLISHED",
    "TESTED",
    "OBSERVATION",
    "INFERENCE",
    "HYPOTHESIS",
    "OPEN QUESTION",
}


# =====================================================================
# A6. Cell evidence: every cell has a source, a class and a confidence
# =====================================================================


def experiment_a6() -> None:
    with (HERE / "data" / "phase5-systems.csv").open(encoding="utf-8", newline="") as fh:
        systems = list(csv.DictReader(fh))
    cells: list[dict[str, str]] = []
    for row in systems:
        for slot, column in SLOT_COLUMNS.items():
            source, finding_class, confidence = EVIDENCE[(row["id"], slot)]
            cells.append(
                {
                    "system": row["id"],
                    "slot": slot,
                    "entry": row[column],
                    "source": source,
                    "class": finding_class,
                    "confidence": confidence,
                }
            )
    assert len(cells) == 42, len(cells)
    assert all(cell["source"].strip() for cell in cells)
    assert all(cell["class"] in FINDING_CLASSES for cell in cells)
    assert all(cell["confidence"] in {"high", "medium", "low"} for cell in cells)
    with CELLS_OUT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["system", "slot", "entry", "source", "class", "confidence"],
        )
        writer.writeheader()
        writer.writerows(cells)
    counts = Counter(cell["class"] for cell in cells)
    confidence = Counter(cell["confidence"] for cell in cells)
    record("A6-cells", "cells", "rows", len(cells))
    record("A6-cells", "cells", "sourced", sum(1 for cell in cells if cell["source"].strip()))
    record("A6-cells", "cells", "classes_used", ",".join(sorted(counts)))
    record("A6-cells", "classes", "established", counts["ESTABLISHED"])
    record("A6-cells", "classes", "tested", counts["TESTED"])
    record("A6-cells", "classes", "observation", counts["OBSERVATION"])
    record("A6-cells", "classes", "inference", counts["INFERENCE"])
    record("A6-cells", "classes", "hypothesis", counts["HYPOTHESIS"])
    record("A6-cells", "confidence", "high", confidence["high"])
    record("A6-cells", "confidence", "medium", confidence["medium"])
    record("A6-cells", "confidence", "low", confidence["low"])
    record("A6-cells", "confidence", "low_cells", "S1 A4; S1 A6; S2 A4; S4 A3; S4 A4")


# =====================================================================
# A7. Topology: the 203 partitions, grouped by block-size multiset
# =====================================================================


def bundle_strength(strengths: list[float]) -> float:
    s = sorted(strengths)
    n = len(s)
    return max((1.0 - k / n) * s[k] for k in range(n))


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


def experiment_a7() -> None:
    strengths = [(i + 0.5) / 6 for i in range(6)]
    flat = bundle_strength(strengths)
    partitions = set_partitions(list(range(6)))
    values: list[float] = []
    groups: dict[tuple[int, ...], list[float]] = defaultdict(list)
    for part in partitions:
        inner = [bundle_strength([strengths[i] for i in block]) for block in part]
        value = bundle_strength(inner)
        values.append(value)
        groups[tuple(sorted(len(block) for block in part))].append(value)
    assert len(values) == 203, len(values)
    equal = sum(1 for value in values if abs(value - flat) <= 1e-12)
    below = sum(1 for value in values if value < flat - 1e-12)
    above = sum(1 for value in values if value > flat + 1e-12)
    varying = [key for key, vals in groups.items() if max(vals) - min(vals) > 1e-12]
    ranges = {key: max(vals) - min(vals) for key, vals in groups.items()}
    widest = max(ranges, key=ranges.get)
    record("A7-topology", "partitions", "count", len(values))
    record("A7-topology", "flat", "strength", round(flat, 6))
    record("A7-topology", "partitions", "equal_to_flat", equal)
    record("A7-topology", "partitions", "below_flat", below)
    record("A7-topology", "partitions", "above_flat", above)
    record("A7-topology", "groups", "block_size_groups", len(groups))
    record("A7-topology", "groups", "varying_groups", len(varying))
    record("A7-topology", "groups", "widest_group", ",".join(str(n) for n in widest))
    record("A7-topology", "groups", "widest_range", round(ranges[widest], 6))
    record(
        "A7-topology",
        "group 1,1,4",
        "min_strength",
        round(min(groups[(1, 1, 4)]), 6),
    )
    record(
        "A7-topology",
        "group 1,1,4",
        "max_strength",
        round(max(groups[(1, 1, 4)]), 6),
    )
    record(
        "A7-topology",
        "group 3,3",
        "min_strength",
        round(min(groups[(3, 3)]), 6),
    )
    record(
        "A7-topology",
        "group 3,3",
        "max_strength",
        round(max(groups[(3, 3)]), 6),
    )
    record("A7-topology", "control", "same_constituents", True)
    record("A7-topology", "control", "same_micro_law", True)
    record("A7-topology", "control", "topology_matters_beyond_size", len(varying) > 0)


# =====================================================================
# A8. Bone: every order of every subset, one to six rounds
# =====================================================================


INITIAL = (0, 0, 60, 1)
FINAL = (90, 100, 0, 4)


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


def run_sequence(
    sequence: tuple[tuple[str, object], ...], rounds: int
) -> tuple[int, int, int, int]:
    state = INITIAL
    for _ in range(rounds):
        for _, op in sequence:
            state = op(state)  # type: ignore[operator]
    return state


def experiment_a8() -> None:
    sequences = 0
    runs = 0
    hits: list[tuple[tuple[str, ...], int]] = []
    for size in range(1, len(OPS) + 1):
        for subset in combinations(OPS, size):
            for order in permutations(subset):
                sequences += 1
                for rounds in range(1, 7):
                    runs += 1
                    if run_sequence(order, rounds) == FINAL:
                        hits.append((tuple(name for name, _ in order), rounds))
    sizes = sorted({len(order) for order, _ in hits})
    rounds_hit = sorted({rounds for _, rounds in hits})
    record("A8-bone", "sequences", "tested", sequences)
    record("A8-bone", "rounds", "tested", 6)
    record("A8-bone", "runs", "total", runs)
    record("A8-bone", "hits", "count", len(hits))
    record("A8-bone", "hits", "sizes", ",".join(str(n) for n in sizes))
    record("A8-bone", "hits", "rounds", ",".join(str(n) for n in rounds_hit))
    record("A8-bone", "hits", "smaller_subset_hits", sum(1 for order, _ in hits if len(order) < 4))
    record("A8-bone", "hits", "single_map_hits", sum(1 for order, _ in hits if len(order) == 1))
    record("A8-bone", "claim", "all_four_required", all(len(order) == 4 for order, _ in hits))
    record(
        "A8-bone",
        "claim",
        "scope",
        "all orders of all non-empty subsets, one to six rounds",
    )
    # The order check is a consequence of the maps being chosen monotone.
    # It is recorded as DERIVED, not as a measurement.
    record("A8-bone", "order", "status", "DERIVED", status="DERIVED")


# =====================================================================
# A9. Representation profile: six tokens, not one label per system
# =====================================================================


def experiment_a9() -> None:
    with (HERE / "data" / "phase5-systems.csv").open(encoding="utf-8", newline="") as fh:
        systems = list(csv.DictReader(fh))
    tokens = {"s", "f", "i", "u", "-"}
    counts: Counter[str] = Counter()
    single = 0
    multi = 0
    for row in systems:
        profile = row["rep_profile"].split()
        assert len(profile) == 6, (row["id"], row["rep_profile"])
        assert set(profile) <= tokens, (row["id"], row["rep_profile"])
        counts.update(profile)
        if set(profile) <= {"s", "-"}:
            single += 1
        else:
            multi += 1
    record("A9-representation", "systems", "count", len(systems))
    record("A9-representation", "profile", "tokens", 6 * len(systems))
    record("A9-representation", "profile", "single_tokens", counts["s"])
    record("A9-representation", "profile", "family_tokens", counts["f"])
    record("A9-representation", "profile", "interaction_tokens", counts["i"])
    record("A9-representation", "profile", "unknown_tokens", counts["u"])
    record("A9-representation", "profile", "not_applicable_tokens", counts["-"])
    record("A9-representation", "systems", "single", single)
    record("A9-representation", "systems", "multi", multi)
    record("A9-representation", "claim", "per_slot_is_richer", counts["f"] + counts["i"] > 0)


def main() -> None:
    experiment_a6()
    experiment_a7()
    experiment_a8()
    experiment_a9()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["experiment", "case", "metric", "value", "unit", "status"],
        )
        writer.writeheader()
        writer.writerows(ROWS)
    print(f"wrote {len(ROWS)} audit rows to {OUT.relative_to(HERE)}")
    print(f"wrote 42 cell rows to {CELLS_OUT.relative_to(HERE)}")


if __name__ == "__main__":
    main()
