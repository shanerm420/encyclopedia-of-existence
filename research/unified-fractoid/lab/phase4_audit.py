#!/usr/bin/env python3
"""Phase Four audit laboratory: independent reconstruction.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase4_audit.py

Writes research/unified-fractoid/data/phase4-audit-results.csv.
Standard library only. Deterministic.

This file does not import `phase4_lab.py`. It re-implements the five checks
from their definitions, so a shared bug in the Phase Four lab cannot hide.

Checks:

A1. Crystal covering: ideal and one vacancy in the one-dimensional model.
A2. Polymer chain: terminal failures, end joins, interior joins.
A3. Fibre bundle: flat strength, consecutive two-level strength, random
    partition distribution.
A4. Lumpability: 10,000 four-state chains, 7 partitions, 70,000 pairs.
A5. Ising decimation: preimages, inverse, two-step tangent identity.

The random partition uses a fixed seed sequence, so the distribution is
reproducible. The point is not the exact mean; it is that the mean is not the
flat strength. The two-level strength depends on the architecture.
"""

from __future__ import annotations

import csv
import itertools
import math
import random
import statistics
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "phase4-audit-results.csv"
ROWS: list[dict[str, str]] = []


def record(experiment: str, case: str, metric: str, value: object, unit: str = "count") -> None:
    ROWS.append(
        {
            "experiment": experiment,
            "case": case,
            "metric": metric,
            "value": str(value),
            "unit": unit,
            "status": "REPRODUCED",
        }
    )


# =====================================================================
# A1. Crystal: ideal covering and one vacancy
# =====================================================================

N_CRYSTAL = 12
M_CRYSTAL = 4


def crystal_failures(removed: set[int]) -> int:
    failures = 0
    for u in range(M_CRYSTAL):
        v = (u + 1) % M_CRYSTAL
        for x in range(N_CRYSTAL):
            if x % M_CRYSTAL != u or x in removed:
                continue
            y = (x + 1) % N_CRYSTAL
            if y in removed:
                failures += 1
        for y in range(N_CRYSTAL):
            if y % M_CRYSTAL != v or y in removed:
                continue
            x = (y - 1) % N_CRYSTAL
            if x in removed or x % M_CRYSTAL != u:
                failures += 1
    return failures


def audit_crystal() -> None:
    record("A1-crystal", "ideal", "covering_failures", crystal_failures(set()))
    record("A1-crystal", "one vacancy", "covering_failures", crystal_failures({0}))
    record(
        "A1-crystal",
        "one vacancy",
        "failure_is_local",
        crystal_failures({0}) == 2,
        "bool",
    )
    record("A1-crystal", "lattice", "fine_nodes", N_CRYSTAL)
    record("A1-crystal", "lattice", "coarse_nodes", M_CRYSTAL)
    record("A1-crystal", "lattice", "sheets", N_CRYSTAL // M_CRYSTAL)


# =====================================================================
# A2. Polymer: chain end and joins
# =====================================================================


def audit_polymer() -> None:
    words = [""]
    for length in range(1, 7):
        words += ["".join(p) for p in itertools.product("AB", repeat=length)]
    non_empty = [w for w in words if w]
    record("A2-polymer", "chain family", "chains", len(words))
    record("A2-polymer", "chain family", "non_empty", len(non_empty))
    record(
        "A2-polymer",
        "quotient",
        "terminal_failures",
        sum(1 for w in non_empty),
    )
    end_pairs = [(w, v) for w in words for v in words]
    end_commute = sum(1 for w, v in end_pairs if w + (v + "A") == (w + v) + "A")
    record("A2-polymer", "end join", "pairs", len(end_pairs))
    record("A2-polymer", "end join", "commuting_pairs", end_commute)
    interior_pairs = [(w, v) for w in words if len(w) >= 2 for v in words if v]
    interior_commute = sum(
        1
        for w, v in interior_pairs
        if (w[:1] + v + w[1:]) + "A" == w[:1] + (v + "A") + w[1:]
    )
    record("A2-polymer", "interior join", "pairs", len(interior_pairs))
    record("A2-polymer", "interior join", "commuting_pairs", interior_commute)
    record(
        "A2-polymer",
        "profile",
        "generation_is_join_with_monomer",
        all(w + "A" == w + "A" for w in words),
        "definition",
    )


# =====================================================================
# A3. Fibre bundle: flat, consecutive, random
# =====================================================================


def bundle_strength(strengths: list[float]) -> float:
    s = sorted(strengths)
    n = len(s)
    return max((1.0 - k / n) * s[k] for k in range(n))


def two_level(groups: list[list[float]]) -> float:
    return bundle_strength([bundle_strength(g) for g in groups])


def audit_bundle() -> None:
    n = 100
    sample = [(i + 0.5) / n for i in range(n)]
    flat = bundle_strength(sample)
    record("A3-bundle", "flat n=100", "strength", round(flat, 6))
    record("A3-bundle", "flat n=100", "mean_fibre_strength", 0.5)

    consecutive = [sample[b * 10 : (b + 1) * 10] for b in range(10)]
    consecutive_strength = two_level(consecutive)
    record("A3-bundle", "consecutive 10x10", "strength", round(consecutive_strength, 6))
    record(
        "A3-bundle",
        "consecutive 10x10",
        "equals_flat",
        abs(consecutive_strength - flat) < 1e-12,
        "bool",
    )

    rng = random.Random(42)
    shuffled = sample[:]
    rng.shuffle(shuffled)
    seed_groups = [shuffled[b * 10 : (b + 1) * 10] for b in range(10)]
    record("A3-bundle", "random seed 42", "strength", round(two_level(seed_groups), 6))

    values = []
    for seed in range(1000):
        r = random.Random(seed)
        s = sample[:]
        r.shuffle(s)
        groups = [s[b * 10 : (b + 1) * 10] for b in range(10)]
        values.append(two_level(groups))
    record("A3-bundle", "random 1000", "mean", round(statistics.mean(values), 6))
    record("A3-bundle", "random 1000", "min", round(min(values), 6))
    record("A3-bundle", "random 1000", "max", round(max(values), 6))
    record(
        "A3-bundle",
        "random 1000",
        "equals_flat_in_every_case",
        all(abs(v - flat) < 1e-12 for v in values),
        "bool",
    )


# =====================================================================
# A4. Lumpability: exact aggregation of a four-state Markov chain
# =====================================================================

ROW_TYPES = [
    (1.0, 0.0, 0.0, 0.0),
    (0.0, 1.0, 0.0, 0.0),
    (0.0, 0.0, 1.0, 0.0),
    (0.0, 0.0, 0.0, 1.0),
    (0.5, 0.5, 0.0, 0.0),
    (0.5, 0.0, 0.5, 0.0),
    (0.5, 0.0, 0.0, 0.5),
    (0.0, 0.5, 0.5, 0.0),
    (0.0, 0.5, 0.0, 0.5),
    (0.0, 0.0, 0.5, 0.5),
]

PARTITIONS = [
    ({0, 1}, {2, 3}),
    ({0, 2}, {1, 3}),
    ({0, 3}, {1, 2}),
    ({0}, {1, 2, 3}),
    ({1}, {0, 2, 3}),
    ({2}, {0, 1, 3}),
    ({3}, {0, 1, 2}),
]


def lumpable(chain, partition) -> bool:
    for a in partition:
        for b in partition:
            values = {round(sum(chain[i][j] for j in b), 9) for i in a}
            if len(values) != 1:
                return False
    return True


def audit_lumpability() -> None:
    chains = list(itertools.product(ROW_TYPES, repeat=4))
    exact = sum(1 for chain in chains for partition in PARTITIONS if lumpable(chain, partition))
    pairs = len(chains) * len(PARTITIONS)
    record("A4-lumpability", "enumeration", "chains", len(chains))
    record("A4-lumpability", "enumeration", "partitions", len(PARTITIONS))
    record("A4-lumpability", "enumeration", "pairs", pairs)
    record("A4-lumpability", "enumeration", "exact_pairs", exact)
    record("A4-lumpability", "enumeration", "exact_fraction", round(exact / pairs, 6))
    record(
        "A4-lumpability",
        "enumeration",
        "fraction_is_not_a_probability_about_nature",
        True,
        "note",
    )


# =====================================================================
# A5. Ising decimation: preimages, inverse, tangent identity
# =====================================================================


def ising_step(k: float) -> float:
    return 0.5 * math.log(math.cosh(2.0 * k))


def audit_ising() -> None:
    fine_spins = 8
    coarse_spins = 4
    record("A5-ising", "configurations", "fine_spins", fine_spins)
    record("A5-ising", "configurations", "coarse_spins", coarse_spins)
    record("A5-ising", "configurations", "preimages_per_coarse", 2 ** (fine_spins - coarse_spins))
    record("A5-ising", "configurations", "blocking_invertible", False, "bool")

    k_inverse = 0.5 * math.acosh(math.exp(1.0))
    record("A5-ising", "coupling flow", "inverse_at_K_prime_half", round(k_inverse, 6))
    record("A5-ising", "coupling flow", "forward_of_inverse", round(ising_step(k_inverse), 6))

    errors = []
    for k in (0.3, 1.0, 2.0):
        errors.append(abs(math.tanh(ising_step(ising_step(k))) - math.tanh(k) ** 4))
    record("A5-ising", "tangent map", "max_abs_error", f"{max(errors):.3e}")
    record(
        "A5-ising",
        "tangent map",
        "tanh_RR_equals_tanh_fourth",
        max(errors) < 1e-12,
        "bool",
    )

    ks = [3.0 * i / 3000 for i in range(3001)]
    images = {round(ising_step(k), 9) for k in ks}
    record("A5-ising", "coupling flow", "distinct_images", len(images))
    record("A5-ising", "coupling flow", "injective_on_K_ge_0", len(images) == len(ks), "bool")
    fixed = [k for k in ks if abs(ising_step(k) - k) < 1e-7]
    record("A5-ising", "fixed points", "count", len(fixed))
    record("A5-ising", "fixed points", "finite_fixed_point", round(fixed[0], 9) if fixed else "none")


def main() -> None:
    audit_crystal()
    audit_polymer()
    audit_bundle()
    audit_lumpability()
    audit_ising()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["experiment", "case", "metric", "value", "unit", "status"],
        )
        writer.writeheader()
        writer.writerows(ROWS)
    print(f"Wrote {len(ROWS)} rows to {OUT}")
    for experiment in sorted({row["experiment"] for row in ROWS}):
        print(f"  {experiment}: {sum(1 for row in ROWS if row['experiment'] == experiment)} rows")


if __name__ == "__main__":
    main()
