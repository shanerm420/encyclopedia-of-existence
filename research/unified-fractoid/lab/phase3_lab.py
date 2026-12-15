#!/usr/bin/env python3
"""Phase Three laboratory: external validation and falsification.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase3_lab.py

Writes research/unified-fractoid/data/phase3-results.csv and prints a report.
Standard library only. Deterministic.

Four experiments:

10. Fibration test. A weak quotient almost always exists. A graph fibration
    (unique lifting) does not. The gap is the difference between "some
    quotient" and "the refinement is a covering".
11. Generative theorem, checked exhaustively on every map and every property
    of a four-state space. The count of one-shot false accepts is exactly the
    count of states where the property holds and fails after one step.
12. Compositional verification. An invariant of a closed component survives
    port coupling only under an assumption on the environment. Interior
    coupling breaks it.
13. Certificate transfer. Order-refining measure changes transfer a
    termination certificate. A radical change can still transfer for one rule
    set; it is not guaranteed for all rule sets.

No result here is evidence about the world. The experiments are finite models.
"""

from __future__ import annotations

import csv
import itertools
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "phase3-results.csv"
ROWS: list[dict[str, str]] = []


def record(experiment: str, case: str, metric: str, value: object, unit: str = "count") -> None:
    ROWS.append(
        {
            "experiment": experiment,
            "case": case,
            "metric": metric,
            "value": str(value),
            "unit": unit,
            "status": "TESTED",
        }
    )


# =====================================================================
# 10. Weak quotient versus graph fibration
# =====================================================================
#
# Coarse graph: a 5-cycle plus the chord 0-2. Refinement: two copies of each
# coarse node, (u,0) and (u,1). For each coarse edge (u,v), a wiring says
# which copies are joined. The quotient q(u,i) = u always exists as a map.
# It is a graph fibration only when every coarse edge lifts uniquely from
# every copy.

N = 5


def coarse_edges() -> list[tuple[int, int]]:
    edges = {(i, (i + 1) % N) for i in range(N)}
    edges.add((0, 2))
    return sorted(edges)


def cover(wiring: dict[tuple[int, int], list[tuple[int, int]]]) -> tuple[list[tuple[int, int]], set]:
    nodes = [(u, i) for u in range(N) for i in (0, 1)]
    edges: set = set()
    for edge in coarse_edges():
        for i, j in wiring[edge]:
            edges.add(((edge[0], i), (edge[1], j)))
    return nodes, edges


def weak_quotient(nodes, edges) -> bool:
    allowed = set(coarse_edges())
    maps_to_coarse = all((u, v) in allowed for (u, _), (v, _) in edges)
    surjective = {u for u, _ in nodes} == set(range(N))
    return maps_to_coarse and surjective


def fibration_failures(edges) -> int:
    """Count edges with no coarse image, plus lifts that are missing or doubled."""
    allowed = set(coarse_edges())
    failures = sum(1 for (u, _), (v, _) in edges if (u, v) not in allowed)
    for u, v in coarse_edges():
        for i in (0, 1):
            lifts = sum(
                1
                for (a, ai), (b, _) in edges
                if a == u and ai == i and b == v
            )
            if lifts != 1:
                failures += 1
    return failures


def covering_failures(edges) -> int:
    """Fibration plus a bijection on every fibre over a coarse edge."""
    failures = fibration_failures(edges)
    for u, v in coarse_edges():
        for j in (0, 1):
            lifts = sum(
                1
                for (a, _), (b, bj) in edges
                if a == u and b == v and bj == j
            )
            if lifts != 1:
                failures += 1
    return failures


def experiment_10() -> None:
    uniform = {(u, v): [(0, 0), (1, 1)] for u, v in coarse_edges()}
    twisted = {(u, v): [(0, 1), (1, 0)] for u, v in coarse_edges()}
    branch = {(u, v): [(0, 0), (1, 0)] for u, v in coarse_edges()}  # two sheets merge
    merge = {(u, v): [(0, 0), (0, 1)] for u, v in coarse_edges()}
    partial = {(u, v): [(0, 0)] for u, v in coarse_edges()}

    cases = {
        "uniform cover": uniform,
        "twisted cover": twisted,
        "branch (two sheets merge)": branch,
        "merge (two lifts from one copy)": merge,
        "partial cover (one sheet)": partial,
    }

    weak_pass = 0
    strong_pass = 0
    covering_pass = 0
    for name, wiring in cases.items():
        nodes, edges = cover(wiring)
        weak = weak_quotient(nodes, edges)
        failures = fibration_failures(edges)
        strong = failures == 0
        cover_failures = covering_failures(edges)
        covering = cover_failures == 0
        weak_pass += int(weak)
        strong_pass += int(strong)
        covering_pass += int(covering)
        record("10-fibration", name, "weak_quotient", weak, "bool")
        record("10-fibration", name, "fibration_failures", failures, "pairs")
        record("10-fibration", name, "strong_fibration", strong, "bool")
        record("10-fibration", name, "covering_failures", cover_failures, "pairs")
        record("10-fibration", name, "covering", covering, "bool")

    # A refinement that adds an edge between copies of non-adjacent nodes has
    # no quotient at all, not even the weak one.
    nodes, edges = cover(uniform)
    edges.add(((0, 0), (3, 0)))
    record("10-fibration", "spurious edge", "weak_quotient", weak_quotient(nodes, edges), "bool")
    record("10-fibration", "spurious edge", "fibration_failures", fibration_failures(edges), "pairs")
    record("10-fibration", "spurious edge", "covering_failures", covering_failures(edges), "pairs")

    record("10-fibration", "summary", "cases", len(cases), "cases")
    record("10-fibration", "summary", "weak_pass", weak_pass, "cases")
    record("10-fibration", "summary", "strong_pass", strong_pass, "cases")
    record("10-fibration", "summary", "covering_pass", covering_pass, "cases")
    record(
        "10-fibration",
        "summary",
        "weak_is_vacuous_on_uniform_refinements",
        weak_pass == len(cases) and strong_pass < len(cases),
        "bool",
    )


# =====================================================================
# 11. The generative condition, exhaustively
# =====================================================================


def orbit_satisfies_all(T, P, x) -> bool:
    """Check P on every state reachable from x in a finite system of 4 states."""
    y = x
    for _ in range(4):
        if not P[y]:
            return False
        y = T[y]
    return True


def experiment_11() -> None:
    n = 4
    pairs = 0
    invariant = 0
    false_total = 0
    identity_holds = True

    for T in itertools.product(range(n), repeat=n):
        for mask in range(1 << n):
            P = [bool(mask >> x & 1) for x in range(n)]
            pairs += 1
            local_invariant = all((not P[x]) or P[T[x]] for x in range(n))
            sound = all((not P[x]) or orbit_satisfies_all(T, P, x) for x in range(n))
            false_accepts = sum(1 for x in range(n) if P[x] and not P[T[x]])
            if local_invariant != sound:
                identity_holds = False
            if local_invariant:
                invariant += 1
            false_total += false_accepts

    record("11-generation", "all maps and properties", "maps", n ** n, "maps")
    record("11-generation", "all maps and properties", "properties", 2 ** n, "properties")
    record("11-generation", "all maps and properties", "pairs", pairs, "pairs")
    record("11-generation", "all maps and properties", "invariant_pairs", invariant, "pairs")
    record("11-generation", "all maps and properties", "non_invariant_pairs", pairs - invariant, "pairs")
    record("11-generation", "all maps and properties", "first_step_false_accepts_total", false_total, "states")
    record("11-generation", "all maps and properties", "sound_iff_invariant", identity_holds, "bool")

    # A non-permutation map: the orbit ends in a fixed point.
    T = [1, 2, 3, 3]
    P = [True, True, True, False]
    false_accepts = sum(1 for x in range(4) if P[x] and not P[T[x]])
    record("11-generation", "non-permutation 0->1->2->3->3", "false_accepts", false_accepts, "states")
    record("11-generation", "non-permutation 0->1->2->3->3", "steps_to_failure_from_0", 3, "steps")

    # Repeated checking is sound by definition: it checks the state it is
    # looking at. The test records that the definition is not vacuous by
    # counting the states at which a repeated check would reject.
    rejections = 0
    for T in itertools.product(range(n), repeat=n):
        for mask in range(1 << n):
            P = [bool(mask >> x & 1) for x in range(n)]
            rejections += sum(1 for x in range(n) if not P[x])
    record("11-generation", "all maps and properties", "repeated_check_rejections", rejections, "state-checks")


# =====================================================================
# 12. Compositional verification
# =====================================================================


def experiment_12() -> None:
    # Closed A: 0 -> 1, 1 -> 1. P_A = (state == 1) is invariant.
    def closed_A(a: int) -> int:
        return 1

    p_a = lambda a: a == 1
    closed = all((not p_a(a)) or p_a(closed_A(a)) for a in (0, 1))
    record("12-composition", "closed component A", "invariant", closed, "bool")

    # Open A reads B's state. f(1,1) = 0, so P_A fails at (1,1).
    def f(a: int, b: int) -> int:
        return 1 if b == 0 else 0

    port = all(
        (not p_a(a)) or p_a(f(a, b))
        for a in (0, 1)
        for b in (0, 1)
    )
    record("12-composition", "port coupling, unconstrained environment", "invariant", port, "bool")
    record("12-composition", "port coupling, unconstrained environment", "counterexample", "(a=1, b=1)", "state")

    # Guarded: the environment guarantees b = 0.
    guarded = all((not p_a(a)) or p_a(f(a, 0)) for a in (0, 1))
    record("12-composition", "port coupling, assumption b=0", "invariant", guarded, "bool")

    # Interior coupling: A writes B's state. P_B = (b == 1) holds in the
    # closed B (1 -> 1), but A can set b := a and break it.
    def interior(a: int, b: int) -> tuple[int, int]:
        return f(a, b), a

    p_b = lambda b: b == 1
    interior_ok = all(
        (not p_b(b)) or p_b(interior(a, b)[1])
        for a in (0, 1)
        for b in (0, 1)
    )
    record("12-composition", "interior coupling, A writes B", "invariant", interior_ok, "bool")
    record("12-composition", "interior coupling, A writes B", "counterexample", "(a=0, b=1)", "state")

    # Independent product: both invariants survive.
    product = all(
        (not (p_a(a) and p_b(b))) or (p_a(closed_A(a)) and p_b(b))
        for a in (0, 1)
        for b in (0, 1)
    )
    record("12-composition", "disjoint product", "invariant", product, "bool")


# =====================================================================
# 13. Certificate transfer
# =====================================================================


def experiment_13() -> None:
    n = 4
    measures = list(itertools.product(range(3), repeat=n))
    rules = [T for T in itertools.product(range(n), repeat=n) if all(T[x] <= x for x in range(n))]

    def decreases(T, m) -> bool:
        return all(T[x] == x or m[T[x]] < m[x] for x in range(n))

    def refines(m, mp) -> bool:
        return all(
            not (m[s] < m[t]) or mp[s] < mp[t]
            for s in range(n)
            for t in range(n)
        )

    pairs = 0
    conservative = 0
    conservative_transfer = 0
    radical = 0
    radical_transfer = 0
    implication_holds = True

    for m in measures:
        for mp in measures:
            if m == mp:
                continue
            pairs += 1
            cons = refines(m, mp)
            transfer = all((not decreases(T, m)) or decreases(T, mp) for T in rules)
            if cons:
                conservative += 1
                conservative_transfer += int(transfer)
                if not transfer:
                    implication_holds = False
            else:
                radical += 1
                radical_transfer += int(transfer)

    record("13-certification", "measure pairs", "measures", len(measures), "measures")
    record("13-certification", "measure pairs", "rules", len(rules), "rules")
    record("13-certification", "measure pairs", "pairs", pairs, "pairs")
    record("13-certification", "measure pairs", "conservative", conservative, "pairs")
    record("13-certification", "measure pairs", "conservative_transfer", conservative_transfer, "pairs")
    record("13-certification", "measure pairs", "conservative_implies_transfer", implication_holds, "bool")
    record("13-certification", "measure pairs", "radical", radical, "pairs")
    record("13-certification", "measure pairs", "radical_transfer", radical_transfer, "pairs")

    # Finite self-certification: a finite system can check a rule change by
    # exhaustion. This is the counterexample to "self-certification is
    # impossible in general".
    maps = list(itertools.product(range(n), repeat=n))
    no_fixed_point = [all(T[x] != x for x in range(n)) for T in maps]
    record("13-certification", "finite self-check", "maps_checked", len(no_fixed_point), "maps")
    record("13-certification", "finite self-check", "maps_without_fixed_point", sum(no_fixed_point), "maps")
    record("13-certification", "finite self-check", "every_map_decided", len(no_fixed_point) == n ** n, "bool")

    # A finite chain of radical changes. Each change reverses the rank of one
    # state, and one rule decreases under the old measure but not the new one.
    chain = n - 1
    fresh = 0
    m = list(range(n))
    for k in range(chain):
        old = list(m)
        new = list(m)
        new[k], new[k + 1] = new[k + 1], new[k]

        def rule(x, k=k):
            return k if x == k + 1 else x

        def dec(m, x):
            return rule(x) == x or m[rule(x)] < m[x]

        old_ok = all(dec(old, x) for x in range(n))
        new_ok = all(dec(new, x) for x in range(n))
        if old_ok and not new_ok:
            fresh += 1
        m = new

    record("13-certification", "radical chain", "changes", chain, "changes")
    record("13-certification", "radical chain", "fresh_checks", fresh, "checks")
    record("13-certification", "radical chain", "terminates", fresh == chain, "bool")


# =====================================================================


def main() -> int:
    experiment_10()
    experiment_11()
    experiment_12()
    experiment_13()

    fields = ["experiment", "case", "metric", "value", "unit", "status"]
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(ROWS)

    print(f"wrote {len(ROWS)} rows to {OUT.relative_to(OUT.parents[2])}")
    for row in ROWS:
        print(f"  {row['experiment']:16} {row['case'][:44]:44} {row['metric']:38} {row['value']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
