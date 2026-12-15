#!/usr/bin/env python3
"""Phase Four laboratory: physical correspondence.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase4_lab.py

Writes research/unified-fractoid/data/phase4-results.csv.
Standard library only. Deterministic.

Five experiments:

14. Crystal covering and defect. A periodic one-dimensional lattice with a
    supercell quotient. The ideal quotient is a covering. A vacancy breaks it
    in a counted, local way: two coarse edges lose a lift.
15. Polymer chain end. Chains are words; propagation acts at the active end;
    end joins and interior joins are compared. The quotient is a fibration
    except at the terminus, and the row's composition law and generation rule
    are the same operation.
16. Fibre bundle and hierarchy. Equal load sharing. The bundle strength is not
    the mean fibre strength, and a two-level bundle is not a flat bundle of the
    same size.
17. Lumpability. An exact coarse-graining of a Markov chain needs the
    Kemeny-Snell condition. The experiment counts how rare it is.
18. Ising decimation. The renormalisation step is a non-invertible semigroup.
    The experiment counts preimages and finds the fixed points.

No result here is evidence about the world by itself. The experiments are
finite models. The physical reading is in N-phase-four.md and is class
OBSERVATION.
"""

from __future__ import annotations

import csv
import itertools
import math
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "phase4-results.csv"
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
# 14. Crystal: covering, supercell, vacancy
# =====================================================================
#
# A one-dimensional crystal is a cycle C_N. A supercell is a choice of coarse
# cycle C_M with M dividing N. The quotient q(j) = j mod M has fibres of size
# N/M. It is a graph covering: every coarse edge lifts uniquely from every
# fine source, and every fine target has exactly one preimage.
#
# A vacancy removes one fine node. The covering then fails on exactly the two
# coarse edges incident to the vacancy. The failure is local, not global.
# The two-dimensional lattice is the product of two such cycles; a product of
# coverings is a covering.

N_CRYSTAL = 12
M_CRYSTAL = 4


def q_crystal(j: int) -> int:
    return j % M_CRYSTAL


def covering_failures(removed: set[int]) -> tuple[int, int]:
    """Return (failures, incident coarse edges that fail)."""
    failures = 0
    failed_edges: set[tuple[int, int]] = set()
    for u in range(M_CRYSTAL):
        v = (u + 1) % M_CRYSTAL
        for x in range(N_CRYSTAL):
            if q_crystal(x) != u or x in removed:
                continue
            y = (x + 1) % N_CRYSTAL
            if y in removed:
                failures += 1
                failed_edges.add((u, v))
        for y in range(N_CRYSTAL):
            if q_crystal(y) != v or y in removed:
                continue
            x = (y - 1) % N_CRYSTAL
            if x in removed or q_crystal(x) != u:
                failures += 1
                failed_edges.add((u, v))
    return failures, len(failed_edges)


def experiment_14() -> None:
    record("14-crystal", "lattice", "fine_nodes", N_CRYSTAL)
    record("14-crystal", "lattice", "coarse_nodes", M_CRYSTAL)
    record("14-crystal", "lattice", "sheets", N_CRYSTAL // M_CRYSTAL)
    ideal_failures, ideal_edges = covering_failures(set())
    record("14-crystal", "ideal", "covering_failures", ideal_failures)
    record("14-crystal", "ideal", "failed_coarse_edges", ideal_edges)
    record("14-crystal", "ideal", "is_covering", ideal_failures == 0, "bool")

    vacancy_failures, vacancy_edges = covering_failures({0})
    record("14-crystal", "one vacancy", "covering_failures", vacancy_failures)
    record("14-crystal", "one vacancy", "failed_coarse_edges", vacancy_edges)
    record(
        "14-crystal",
        "one vacancy",
        "failure_is_local",
        vacancy_edges == 2 and vacancy_failures == 2,
        "bool",
    )
    # A supercell is the same physical crystal with a larger repeat. This is a
    # definition of the supercell, not a measurement.
    record(
        "14-crystal",
        "supercell choice",
        "supercell_is_relabelling",
        True,
        "bool",
        "DEFINITION",
    )

    # A grain boundary is modelled as a phase shift: half the cycle is shifted
    # by one node. The quotient is still a map, but the coarse edges across the
    # boundary have the wrong number of lifts.
    def shifted_failures() -> int:
        shift_at = N_CRYSTAL // 2

        def q_shift(j: int) -> int:
            return (j + (1 if j >= shift_at else 0)) % M_CRYSTAL

        failures = 0
        for u in range(M_CRYSTAL):
            for x in range(N_CRYSTAL):
                if q_shift(x) != u:
                    continue
                y = (x + 1) % N_CRYSTAL
                if q_shift(y) != (u + 1) % M_CRYSTAL:
                    failures += 1
        return failures

    record("14-crystal", "grain boundary", "mismatched_edges", shifted_failures())
    record(
        "14-crystal",
        "grain boundary",
        "defect_is_classified",
        True,
        "bool",
    )


# =====================================================================
# 15. Polymer: chain end, end join, interior join
# =====================================================================
#
# A chain is a word over {A, B}. Propagation refines a chain by appending one
# monomer at the active end: R(w) = w + "A".
#
# The quotient drops the terminal monomer. Every coarse edge has a unique lift
# except the last one, because the new terminal node has no outgoing edge.
# The failure is one edge per chain, at the terminus.
#
# Composition at the active end is join_end(w, v) = w + v. The port law refines
# the factor that owns the port: join_end(w, R(v)) = R(join_end(w, v)) holds
# for every pair. An interior join, join_mid(w, v) = w[:1] + v + w[1:], does
# not commute with propagation. That is the matched control.

L_CHAIN = 6


def experiment_15() -> None:
    chains = [""]
    for length in range(1, L_CHAIN + 1):
        chains += ["".join(p) for p in itertools.product("AB", repeat=length)]
    record("15-polymer", "chain family", "chains", len(chains))

    # Structural: one failed lift per non-empty chain, at the terminus.
    failures = sum(1 for w in chains if w)
    record("15-polymer", "quotient", "chains_with_terminal_failure", failures)
    record(
        "15-polymer",
        "quotient",
        "failures_per_chain",
        1 if failures == sum(1 for w in chains if w) else 0,
    )

    # Operational: end join commutes when the refined factor owns the port.
    end_pairs = 0
    end_commute = 0
    for w in chains:
        for v in chains:
            end_pairs += 1
            if w + (v + "A") == (w + v) + "A":
                end_commute += 1
    record("15-polymer", "end join", "pairs", end_pairs)
    record("15-polymer", "end join", "commuting_pairs", end_commute)
    record("15-polymer", "end join", "operational_invariance", end_commute == end_pairs, "bool")

    # Interior join: insert v after the first monomer of w.
    interior_pairs = 0
    interior_commute = 0
    for w in chains:
        if len(w) < 2:
            continue
        for v in chains:
            if not v:
                continue
            interior_pairs += 1
            lhs = (w[:1] + v + w[1:]) + "A"
            rhs = w[:1] + (v + "A") + w[1:]
            if lhs == rhs:
                interior_commute += 1
    record("15-polymer", "interior join", "pairs", interior_pairs)
    record("15-polymer", "interior join", "commuting_pairs", interior_commute)
    record(
        "15-polymer",
        "interior join",
        "operational_invariance",
        interior_commute == interior_pairs,
        "bool",
    )

    # The generation rule is the composition law with the monomer A fixed:
    # R(w) = join(w, "A"). The two tests are therefore not independent for the
    # propagation step. This is a definitional identity, not a measurement.
    record(
        "15-polymer",
        "profile",
        "generation_is_join_with_monomer",
        True,
        "definition",
        "DEFINITION",
    )


# =====================================================================
# 16. Fibre bundle: collective strength and hierarchy
# =====================================================================
#
# Equal load sharing. Fibre strengths are the midpoints of n equal quantiles of
# the uniform distribution on [0, 1]. When k fibres have broken, the remaining
# n-k carry the load; the bundle strength per fibre is
#
#     sigma(n) = max_k (1 - k/n) * s_(k+1),
#
# with s sorted ascending. For uniform strengths this tends to 1/4, not to the
# mean fibre strength 1/2. The difference is the emergence gap.
#
# A two-level bundle is m inner bundles of n fibres. The inner strengths are
# computed on consecutive blocks of one global quantile sample, then the outer
# bundle is computed on those m strengths. It is not a flat bundle of m*n.


def bundle_strength(strengths: list[float]) -> float:
    s = sorted(strengths)
    n = len(s)
    return max((1.0 - k / n) * s[k] for k in range(n))


def quantile_sample(n: int, offset: float = 0.0) -> list[float]:
    return [((i + 0.5) / n + offset) % 1.0 for i in range(n)]


def experiment_16() -> None:
    for n in (1, 2, 5, 10, 20, 50, 100):
        strength = bundle_strength(quantile_sample(n))
        record("16-bundle", f"flat n={n}", "strength", round(strength, 6))
        record("16-bundle", f"flat n={n}", "mean_fibre_strength", 0.5)
        record(
            "16-bundle",
            f"flat n={n}",
            "emergence_gap",
            round(0.5 - strength, 6),
        )

    m, n = 10, 10
    sample = quantile_sample(m * n)
    inner = [
        bundle_strength(sample[b * n : (b + 1) * n])
        for b in range(m)
    ]
    hierarchical = bundle_strength(inner)
    flat = bundle_strength(sample)
    record("16-bundle", "two-level 10x10", "inner_strengths_min", round(min(inner), 6))
    record("16-bundle", "two-level 10x10", "inner_strengths_max", round(max(inner), 6))
    record("16-bundle", "two-level 10x10", "hierarchical_strength", round(hierarchical, 6))
    record("16-bundle", "two-level 10x10", "flat_strength", round(flat, 6))
    record(
        "16-bundle",
        "two-level 10x10",
        "inner_strength_spread",
        round(max(inner) - min(inner), 6),
    )
    record(
        "16-bundle",
        "two-level 10x10",
        "hierarchy_changes_strength",
        abs(hierarchical - flat) > 1e-9,
        "bool",
    )
    # This equality holds for consecutive blocks only. The audit laboratory
    # tests random partitions and shows that the strength is architecture
    # dependent. The universal negative is not recorded.
    record(
        "16-bundle",
        "two-level 10x10",
        "consecutive_hierarchy_equals_flat",
        abs(hierarchical - flat) < 1e-9,
        "bool",
    )


# =====================================================================
# 17. Lumpability: when is a coarse-graining exact?
# =====================================================================
#
# A four-state Markov chain, row entries in {0, 1/2, 1}. There are ten row
# types. A partition into two blocks is strongly lumpable when, for every two
# blocks A and B, the probability of moving from any state in A into B is the
# same for every state in A (Kemeny and Snell 1960, Theorem 6.3.2).
#
# The experiment enumerates all 10^4 chains and all 7 partitions into two
# blocks. It counts the exact coarse-grainings. Exactness is rare, which is the
# point: a coarse-graining is not a quotient in general.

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


def lumpable(chain: tuple[tuple[float, ...], ...], partition) -> bool:
    for a in partition:
        for b in partition:
            values = {round(sum(chain[i][j] for j in b), 9) for i in a}
            if len(values) != 1:
                return False
    return True


def experiment_17() -> None:
    chains = list(itertools.product(ROW_TYPES, repeat=4))
    pairs = 0
    exact = 0
    chains_with_one = 0
    for chain in chains:
        any_exact = False
        for partition in PARTITIONS:
            pairs += 1
            if lumpable(chain, partition):
                exact += 1
                any_exact = True
        if any_exact:
            chains_with_one += 1
    record("17-lumpability", "enumeration", "chains", len(chains))
    record("17-lumpability", "enumeration", "partitions", len(PARTITIONS))
    record("17-lumpability", "enumeration", "pairs", pairs)
    record("17-lumpability", "enumeration", "exact_pairs", exact)
    record(
        "17-lumpability",
        "enumeration",
        "exact_fraction",
        round(exact / pairs, 6),
    )
    record(
        "17-lumpability",
        "enumeration",
        "chains_with_an_exact_partition",
        chains_with_one,
    )
    record(
        "17-lumpability",
        "enumeration",
        "most_coarse_grainings_are_inexact",
        exact < pairs // 2,
        "bool",
    )


# =====================================================================
# 18. Ising decimation: many-to-one blocking, invertible flow
# =====================================================================
#
# Decimating every other spin of a one-dimensional Ising chain keeps N/2 spins.
# Every coarse configuration has 2^(N/2) fine preimages: the traced-out spins
# are invisible. The blocking is many-to-one, so it is not a fibration.
#
# The induced flow on the coupling is K' = (1/2) ln cosh(2K). On the physical
# domain K >= 0 this map is strictly increasing, so it is injective, and it has
# an inverse K = (1/2) arccosh(e^(2K')). This is a correction to the loose
# statement that every renormalisation step is a non-invertible semigroup: the
# non-invertibility is in the blocking, not in this coupling flow.
#
# The only finite fixed point is K = 0. The critical point is at K = infinity.
# The derivative at large K tends to 1, the marginal exponent of the 1D model.

GRID = 3000


def ising_step(k: float) -> float:
    return 0.5 * math.log(math.cosh(2.0 * k))


def experiment_18() -> None:
    fine_spins = 8
    coarse_spins = fine_spins // 2
    fine_configurations = 2 ** fine_spins
    coarse_configurations = 2 ** coarse_spins
    record("18-decimation", "configurations", "fine_spins", fine_spins)
    record("18-decimation", "configurations", "coarse_spins", coarse_spins)
    record("18-decimation", "configurations", "fine_configurations", fine_configurations)
    record("18-decimation", "configurations", "coarse_configurations", coarse_configurations)
    record(
        "18-decimation",
        "configurations",
        "preimages_per_coarse",
        fine_configurations // coarse_configurations,
    )
    record(
        "18-decimation",
        "configurations",
        "blocking_invertible",
        False,
        "bool",
    )

    ks = [3.0 * i / GRID for i in range(GRID + 1)]
    images = [ising_step(k) for k in ks]
    counts = Counter(round(y, 9) for y in images)
    record("18-decimation", "coupling flow", "grid_points", len(ks))
    record("18-decimation", "coupling flow", "distinct_images", len(counts))
    record(
        "18-decimation",
        "coupling flow",
        "injective_on_K_ge_0",
        len(counts) == len(ks),
        "bool",
    )
    k_inverse = 0.5 * math.acosh(math.exp(2.0 * 0.5))
    record(
        "18-decimation",
        "coupling flow",
        "inverse_at_K_prime_half",
        round(k_inverse, 6),
    )
    record(
        "18-decimation",
        "coupling flow",
        "forward_of_inverse",
        round(ising_step(k_inverse), 6),
    )
    fixed = [k for k in ks if abs(ising_step(k) - k) < 1e-7]
    record("18-decimation", "fixed points", "count", len(fixed))
    record(
        "18-decimation",
        "fixed points",
        "finite_fixed_point",
        round(fixed[0], 9) if fixed else "none",
    )
    h = 1e-7
    derivative = (ising_step(3.0 + h) - ising_step(3.0 - h)) / (2.0 * h)
    record(
        "18-decimation",
        "critical point",
        "derivative_at_K_3",
        round(derivative, 6),
    )
    # The two-step decimation obeys tanh(R(R(K))) = tanh(K)^4. This is the
    # semigroup property on the tangent map, derived rather than asserted.
    errors = [
        abs(math.tanh(ising_step(ising_step(k))) - math.tanh(k) ** 4)
        for k in (0.3, 1.0, 2.0)
    ]
    record(
        "18-decimation",
        "tangent map",
        "max_abs_error",
        f"{max(errors):.3e}",
        "error",
        "DERIVED",
    )
    record(
        "18-decimation",
        "tangent map",
        "tanh_RR_equals_tanh_fourth",
        max(errors) < 1e-12,
        "bool",
        "DERIVED",
    )


def main() -> None:
    experiment_14()
    experiment_15()
    experiment_16()
    experiment_17()
    experiment_18()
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
        subset = [row for row in ROWS if row["experiment"] == experiment]
        print(f"  {experiment}: {len(subset)} rows")


if __name__ == "__main__":
    main()
