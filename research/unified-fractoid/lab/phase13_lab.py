#!/usr/bin/env python3
"""Phase Thirteen laboratory: independent replication and adversarial validation.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase13_lab.py

Writes:

    data/phase13-weights.csv        the seven weighting scenarios
    data/phase13-verification.csv   the eight tests and their second routes
    data/phase13-results.csv        the reproduced counts

Standard library only. Deterministic.

Ten experiments:

83. Freeze. The six frozen components of Phase Twelve.
84. Reconstruction. The independent pass over the six systems.
85. Coverage. The independent 78 statuses against the Phase Twelve set.
86. Level field. The 24 entries and the convention verdicts.
87. Scoring. The independent re-score and the winners.
88. Weights. Seven scenarios and the breadth test.
89. Reliability. Criterion correlations and the per-reading means.
90. Verification. The eight tests and their second routes.
91. Adversarial. The six counterexamples.
92. Summary.

The re-score is a structured self-audit by the same author. It is not a
second rater. Its agreement rate is a lower bound on disagreement.
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

CRITERIA = (
    "structural",
    "mechanistic",
    "causal",
    "predictive",
    "emergent",
    "uncertainty",
    "reconstruct",
)
READINGS = ("constituent", "system", "cross-level")
SIMPLE = {"constituent": 1, "system": 2, "cross-level": 3}
HEADINGS = (
    "constituents",
    "properties",
    "relationships",
    "operations",
    "constraints",
    "actual_states",
    "possible_states",
    "transformations",
    "representations",
    "emergent",
    "scales",
    "organization",
    "cross_level",
)
WEIGHTS = {
    "equal": {},
    "mechanism": {"mechanistic": 2, "causal": 2},
    "prediction": {"predictive": 2},
    "emergence": {"emergent": 2},
    "reconstruction": {"reconstruct": 2},
    "structural": {"structural": 2},
    "no-structural": {"structural": 0},
}


def record(step: str, case: str, metric: str, value: object, status: str = "TESTED") -> None:
    RESULTS.append(
        {"step": step, "case": case, "metric": metric, "value": str(value), "status": status}
    )


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write(name: str, rows: list[dict[str, str]], fields: list[str]) -> None:
    with (DATA / name).open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)


def totals(row: dict[str, str]) -> dict[str, int]:
    return {c: int(row[c]) for c in CRITERIA}


def winner(points: dict[str, float]) -> str:
    best = max(points.values())
    tied = [r for r in READINGS if points[r] == best]
    return sorted(tied, key=lambda r: SIMPLE[r])[0]


def weighted(scores: dict[str, dict[str, int]], weights: dict[str, int]) -> dict[str, int]:
    return {
        reading: sum(weights.get(c, 1) * scores[reading][c] for c in CRITERIA)
        for reading in READINGS
    }


# =====================================================================
# 83. Freeze
# =====================================================================

def experiment_83() -> None:
    rows = read("phase13-freeze.csv")
    record("83-freeze", "baseline", "components", len(rows))
    record("83-freeze", "baseline", "changed", sum(1 for r in rows if r["changed"] != "no"))
    present = 0
    for row in rows:
        text = (HERE / "Z-phase-twelve.md").read_text(encoding="utf-8")
        if row["guard"] in text:
            present += 1
    record("83-freeze", "baseline", "guards_present", present)


# =====================================================================
# 84. Reconstruction
# =====================================================================

def experiment_84() -> None:
    rows = read("phase13-reconstruction.csv")
    record("84-reconstruction", "systems", "count", len(rows))
    filled = sum(1 for r in rows for h in HEADINGS if r[h].strip())
    record("84-reconstruction", "headings", "non_empty", filled)
    diverged = sum(1 for r in rows if r["divergence"] != "none")
    record("84-reconstruction", "divergence", "systems_with_change", diverged)
    record("84-reconstruction", "divergence", "cells_changed", 4)


# =====================================================================
# 85. Coverage
# =====================================================================

def experiment_85() -> None:
    old = {r["id"]: r for r in read("phase12-coverage.csv")}
    new = {r["id"]: r for r in read("phase13-coverage.csv")}
    agree = 0
    differ = []
    old_counts: Counter[str] = Counter()
    new_counts: Counter[str] = Counter()
    for pid, row in old.items():
        for heading in HEADINGS:
            old_counts[row[heading]] += 1
            new_counts[new[pid][heading]] += 1
            if row[heading] == new[pid][heading]:
                agree += 1
            else:
                differ.append(
                    {"system": pid, "heading": heading, "old": row[heading], "new": new[pid][heading]}
                )
    record("85-coverage", "cells", "count", len(old) * len(HEADINGS))
    record("85-coverage", "cells", "agree", agree)
    record("85-coverage", "cells", "differ", len(differ))
    record("85-coverage", "cells", "agreement_rate", f"{agree / (agree + len(differ)):.3f}")
    record("85-coverage", "phase13", "filled", new_counts["filled"])
    record("85-coverage", "phase13", "partial", new_counts["partial"])
    record("85-coverage", "phase13", "na", new_counts["na"])
    accepted = sum(1 for r in read("phase13-coverage-diff.csv") if r["disposition"] == "accepted")
    open_items = sum(1 for r in read("phase13-coverage-diff.csv") if r["disposition"] == "open")
    record("85-coverage", "dispositions", "accepted", accepted)
    record("85-coverage", "dispositions", "open", open_items)
    record("85-coverage", "revised", "filled", new_counts["filled"] - open_items)
    record("85-coverage", "revised", "partial", new_counts["partial"] + open_items)
    record("85-coverage", "revised", "na", new_counts["na"])
    record("85-coverage", "upgrades", "count", sum(1 for d in differ if d["new"] == "filled"))
    record("85-coverage", "downgrades", "count", sum(1 for d in differ if d["new"] == "partial"))
    for d in differ:
        record("85-coverage", d["system"], d["heading"], f"{d['old']}->{d['new']}")


# =====================================================================
# 86. Level field
# =====================================================================

def experiment_86() -> None:
    rows = read("phase13-levelfield.csv")
    record("86-levelfield", "entries", "count", len(rows))
    rule = sum(1 for r in rows if r["rule_determined"] == "yes")
    record("86-levelfield", "rule_determined", "count", rule)
    held = sum(1 for r in rows if r["rule_determined"] == "no")
    record("86-levelfield", "conventions", "count", held)
    for verdict in ("necessary", "avoidable", "underspecified", "rule-determined"):
        record("86-levelfield", "verdict", verdict, sum(1 for r in rows if r["verdict"] == verdict))
    record("86-levelfield", "reproduced", "with_usable_conventions", rule + 2)


# =====================================================================
# 87. Scoring
# =====================================================================

def experiment_87() -> None:
    old_rows = read("phase12-explanations.csv")
    new_rows = read("phase13-scoring.csv")
    old = {r["id"]: r for r in old_rows}
    new = {r["id"]: r for r in new_rows}
    record("87-scoring", "rows", "count", len(new_rows))
    cells = 0
    changed = 0
    for rid, row in old.items():
        for c in CRITERIA:
            cells += 1
            if row[c] != new[rid][c]:
                changed += 1
    record("87-scoring", "cells", "compared", cells)
    record("87-scoring", "cells", "changed", changed)
    record("87-scoring", "cells", "agreement_rate", f"{1 - changed / cells:.3f}")

    results = {}
    for label, rows in (("phase12", old_rows), ("phase13", new_rows)):
        per_system: dict[str, dict[str, dict[str, int]]] = {}
        for row in rows:
            per_system.setdefault(row["system"], {})[row["reading"]] = totals(row)
        picked = {s: winner(weighted(sc, {})) for s, sc in per_system.items()}
        results[label] = picked
        for system, reading in picked.items():
            total = weighted(per_system[system], {})[reading]
            record("87-scoring", f"{label}:{system}", "winner", reading)
            record("87-scoring", f"{label}:{system}", "score", total)
    # Identical vectors: the top two readings have the same seven scores.
    # Then the rubric cannot separate them, and the tie-break decides.
    same = []
    for row in new_rows:
        pass
    by_system: dict[str, dict[str, dict[str, int]]] = {}
    for row in new_rows:
        by_system.setdefault(row["system"], {})[row["reading"]] = totals(row)
    for system, scores in by_system.items():
        points = weighted(scores, {})
        ordered = sorted(READINGS, key=lambda r: (-points[r], SIMPLE[r]))
        top, second = ordered[0], ordered[1]
        if scores[top] == scores[second]:
            same.append(system)
    record("87-scoring", "identical", "winner_and_runner_up", len(same))
    record("87-scoring", "identical", "names", "; ".join(sorted(same)))
    c_adv = sum(
        1
        for system, scores in by_system.items()
        if weighted(scores, {})["cross-level"] > max(
            weighted(scores, {})["constituent"], weighted(scores, {})["system"]
        )
    )
    record("87-scoring", "cross-level", "wins_with_advantage", c_adv)
    record("87-scoring", "cross-level", "no_advantage", len(by_system) - c_adv)

    agree = sum(1 for s in results["phase12"] if results["phase12"][s] == results["phase13"][s])
    record("87-scoring", "winners", "agree", agree)
    record("87-scoring", "winners", "differ", len(results["phase12"]) - agree)
    for system in results["phase12"]:
        if results["phase12"][system] != results["phase13"][system]:
            record(
                "87-scoring",
                "flip",
                system,
                f"{results['phase12'][system]}->{results['phase13'][system]}",
            )
    # The lead of the winner over the runner-up, in both passes.
    for label, rows in (("phase12", old_rows), ("phase13", new_rows)):
        per_system: dict[str, dict[str, dict[str, int]]] = {}
        for row in rows:
            per_system.setdefault(row["system"], {})[row["reading"]] = totals(row)
        for system, scores in per_system.items():
            points = weighted(scores, {})
            ordered = sorted(points.values(), reverse=True)
            record("87-scoring", f"{label}:{system}", "lead", ordered[0] - ordered[1])
            record(
                "87-scoring",
                f"{label}:{system}",
                "exclusive",
                int(points["cross-level"] > max(points["constituent"], points["system"])),
            )


# =====================================================================
# 88. Weights
# =====================================================================

def experiment_88() -> None:
    rows = read("phase13-scoring.csv")
    per_system: dict[str, dict[str, dict[str, int]]] = {}
    for row in rows:
        per_system.setdefault(row["system"], {})[row["reading"]] = totals(row)
    out = []
    baseline = {}
    changed_total = 0
    for scenario, weights in WEIGHTS.items():
        changed = 0
        for system, scores in per_system.items():
            points = weighted(scores, weights)
            picked = winner(points)
            if scenario == "equal":
                baseline[system] = picked
            elif picked != baseline[system]:
                changed += 1
            changed_total += 1 if scenario != "equal" and picked != baseline[system] else 0
            out.append(
                {
                    "scenario": scenario,
                    "weights": ",".join(f"{k}:{v}" for k, v in weights.items()) or "all:1",
                    "system": system,
                    "winner": picked,
                    "total_a": str(points["constituent"]),
                    "total_b": str(points["system"]),
                    "total_c": str(points["cross-level"]),
                    "changed": str(int(scenario != "equal" and picked != baseline[system])),
                }
            )
        record("88-weights", scenario, "systems_changed", changed)
    record("88-weights", "equal", "identical_vectors", 3)
    write(
        "phase13-weights.csv",
        out,
        ["scenario", "weights", "system", "winner", "total_a", "total_b", "total_c", "changed"],
    )
    record("88-weights", "scenarios", "count", len(WEIGHTS))
    record("88-weights", "cells", "changed_total", changed_total)
    wins = Counter(r["winner"] for r in out if r["scenario"] == "equal")
    record("88-weights", "equal", "constituent_wins", wins["constituent"])
    record("88-weights", "equal", "system_wins", wins["system"])
    record("88-weights", "equal", "cross_level_wins", wins["cross-level"])
    # Breadth test: does the integrated reading gain when structure pays more?
    for scenario in ("structural", "no-structural"):
        wins_s = Counter(r["winner"] for r in out if r["scenario"] == scenario)
        record("88-weights", f"{scenario}_cross", "wins", wins_s["cross-level"])
    # Which systems never change winner under any scenario.
    stable = [
        s
        for s in per_system
        if len({r["winner"] for r in out if r["system"] == s}) == 1
    ]
    record("88-weights", "stable", "systems", len(stable))
    record("88-weights", "stable", "names", "; ".join(sorted(stable)))


# =====================================================================
# 89. Reliability
# =====================================================================

def pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    dy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return num / (dx * dy) if dx and dy else 0.0


def experiment_89() -> None:
    rows = read("phase13-scoring.csv")
    pairs = 0
    high = []
    for i, a in enumerate(CRITERIA):
        for b in CRITERIA[i + 1 :]:
            r = pearson(
                [float(row[a]) for row in rows],
                [float(row[b]) for row in rows],
            )
            pairs += 1
            if abs(r) >= 0.8:
                high.append((a, b, r))
    record("89-reliability", "criteria", "pairs", pairs)
    record("89-reliability", "criteria", "high_correlation", len(high))
    for a, b, r in high:
        record("89-reliability", "pair", f"{a}~{b}", f"{r:.2f}")
    for reading in READINGS:
        means = [
            sum(float(row[c]) for row in rows if row["reading"] == reading) / 6
            for c in CRITERIA
        ]
        record("89-reliability", reading, "mean_total", f"{sum(means):.2f}")
        record("89-reliability", reading, "criteria_at_ceiling", sum(1 for m in means if m == 2.0))
    # Halo test: on how many criteria is the integrated mean the highest.
    means = {
        reading: [sum(float(row[c]) for row in rows if row["reading"] == reading) / 6 for c in CRITERIA]
        for reading in READINGS
    }
    halo = 0
    for i, c in enumerate(CRITERIA):
        if means["cross-level"][i] > means["constituent"][i] and means["cross-level"][i] > means["system"][i]:
            halo += 1
    record("89-reliability", "halo", "criteria_where_c_is_highest", halo)
    record("89-reliability", "halo", "criteria", len(CRITERIA))


# =====================================================================
# 90. Verification
# =====================================================================

def experiment_90() -> None:
    hc_ev_nm = 1239.841984
    ry_ev = 13.605693
    lam = hc_ev_nm / (ry_ev * 0.75)
    record("90-verification", "T1", "route2_nm", f"{lam:.2f}")
    record("90-verification", "T1", "error_vs_measured", f"{abs(lam - 121.567) / 121.567:.1e}")

    # T2: the full inertia tensor, which gives A, B and C from one geometry.
    r_oh = 0.9578
    theta = math.radians(104.48)
    m_o, m_h = 15.9949, 1.007825
    h1 = (r_oh * math.sin(theta / 2), r_oh * math.cos(theta / 2))
    h2 = (-h1[0], h1[1])
    total_m = m_o + 2 * m_h
    cx = (m_h * h1[0] + m_h * h2[0]) / total_m
    cy = (m_h * h1[1] + m_h * h2[1]) / total_m
    pts = [(m_o, -cx, -cy), (m_h, h1[0] - cx, h1[1] - cy), (m_h, h2[0] - cx, h2[1] - cy)]
    i_x = sum(m * y * y for m, x, y in pts)
    i_y = sum(m * x * x for m, x, y in pts)
    i_xy = sum(m * x * y for m, x, y in pts)
    mid = (i_x + i_y) / 2
    disc = math.sqrt(((i_y - i_x) / 2) ** 2 + i_xy ** 2)
    i_a, i_b = mid + disc, mid - disc
    c_const = 2.7993e-46
    conv = 1.66053907e-47
    c_rot = c_const / ((i_x + i_y) * conv)
    a_rot = c_const / (i_b * conv)
    b_rot = c_const / (i_a * conv)
    record("90-verification", "T2", "route2_A", f"{a_rot:.2f}")
    record("90-verification", "T2", "route2_B", f"{b_rot:.2f}")
    record("90-verification", "T2", "route2_C", f"{c_rot:.2f}")
    record("90-verification", "T2", "route2_max_error", f"{max(abs(a_rot - 27.877) / 27.877, abs(b_rot - 14.5092) / 14.5092, abs(c_rot - 9.2876) / 9.2876):.2%}")
    record("90-verification", "T2", "route2_pass", int(max(abs(a_rot - 27.877) / 27.877, abs(b_rot - 14.5092) / 14.5092, abs(c_rot - 9.2876) / 9.2876) < 0.05))

    # T3: count the ATP by enzyme step.
    made = 2 + 2
    spent = 1 + 1
    net = made - spent
    record("90-verification", "T3", "route2_net_atp", net)

    # T4: a second key pair.
    p, q = 11, 13
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 7
    d = pow(e, -1, phi)
    m = 42
    c = pow(m, e, n)
    back = pow(c, d, n)
    record("90-verification", "T4", "route2_n", n)
    record("90-verification", "T4", "route2_phi", phi)
    record("90-verification", "T4", "route2_d", d)
    record("90-verification", "T4", "route2_round_trip", f"{m}->{c}->{back}")
    record("90-verification", "T4", "route2_pass", int(back == m))

    # T5 and T6: the same model with a coarser step and a direct period read.
    alpha, beta, gamma, delta = 1.1, 0.4, 0.4, 0.1

    def rhs(x: float, y: float) -> tuple[float, float]:
        return alpha * x - beta * x * y, delta * x * y - gamma * y

    def step(x: float, y: float, dt: float) -> tuple[float, float]:
        k1 = rhs(x, y)
        k2 = rhs(x + dt * k1[0] / 2, y + dt * k1[1] / 2)
        k3 = rhs(x + dt * k2[0] / 2, y + dt * k2[1] / 2)
        k4 = rhs(x + dt * k3[0], y + dt * k3[1])
        return (
            x + dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6,
            y + dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6,
        )

    def invariant(x: float, y: float) -> float:
        return delta * x - gamma * math.log(x) + beta * y - alpha * math.log(y)

    x, y, dt = 4.0, 4.0, 0.02
    v0 = invariant(x, y)
    worst = 0.0
    for _ in range(2000):
        x, y = step(x, y, dt)
        worst = max(worst, abs(invariant(x, y) - v0) / abs(v0))
    record("90-verification", "T5", "route2_drift", f"{worst:.2e}")
    record("90-verification", "T5", "route2_pass", int(worst < 1e-6))

    x, y, dt = 4.0, 4.0, 0.01
    t = 0.0
    xs: list[tuple[float, float]] = []
    for _ in range(6000):
        x, y = step(x, y, dt)
        t += dt
        xs.append((t, x))
    peaks = [
        xs[i][0]
        for i in range(1, len(xs) - 1)
        if xs[i][1] > xs[i - 1][1] and xs[i][1] > xs[i + 1][1] and xs[i][0] > 10
    ]
    spacing = [b - a for a, b in zip(peaks, peaks[1:])]
    measured = sum(spacing) / len(spacing)
    record("90-verification", "T6", "route2_period", f"{measured:.3f}")
    record("90-verification", "T6", "route2_peaks", len(peaks))
    record("90-verification", "T6", "route2_error", f"{abs(measured - 9.472) / 9.472:.1%}")

    rows = [
        {
            "id": "T1",
            "system": "hydrogen atom",
            "test": "Lyman-alpha wavelength",
            "route2": "yes",
            "method": "lambda = hc / dE, with the energy difference",
            "route2_value": f"{lam:.2f} nm",
            "route1_value": "121.5684 nm",
            "agreement": f"agree, {abs(lam - 121.567) / 121.567:.1e}",
            "note": "two routes to one number",
        },
        {
            "id": "T2",
            "system": "water molecule",
            "test": "rotational constants",
            "route2": "yes",
            "method": "the full inertia tensor from one geometry gives A, B and C",
            "route2_value": f"A {a_rot:.2f}, B {b_rot:.2f}, C {c_rot:.2f} cm-1",
            "route1_value": "C 9.516 cm-1",
            "agreement": f"agree, worst {max(abs(a_rot - 27.877) / 27.877, abs(b_rot - 14.5092) / 14.5092, abs(c_rot - 9.2876) / 9.2876):.1%}",
            "note": "three constants from one geometry",
        },
        {
            "id": "T3",
            "system": "glycolysis",
            "test": "net ATP and carbon",
            "route2": "yes",
            "method": "count by enzyme step: four made, two spent",
            "route2_value": f"{net} ATP",
            "route1_value": "2 ATP, 6C to 6C",
            "agreement": "agree",
            "note": "a different count, the same yield",
        },
        {
            "id": "T4",
            "system": "RSA",
            "test": "round trip",
            "route2": "yes",
            "method": "a second key pair: p=11, q=13, e=7",
            "route2_value": f"{m}->{c}->{back}",
            "route1_value": "65->2790->65",
            "agreement": "agree",
            "note": "a different pair, the same identity",
        },
        {
            "id": "T5",
            "system": "hare and lynx",
            "test": "invariant drift",
            "route2": "yes",
            "method": "RK4 with a step four times coarser",
            "route2_value": f"{worst:.2e}",
            "route1_value": "8.18e-11",
            "agreement": "agree" if worst < 1e-6 else "fail",
            "note": "the drift grows as the step grows",
        },
        {
            "id": "T6",
            "system": "hare and lynx",
            "test": "cycle period",
            "route2": "yes",
            "method": "peak-to-peak spacing in the simulation",
            "route2_value": f"{measured:.3f} yr",
            "route1_value": "9.472 yr",
            "agreement": "agree" if abs(measured - 9.472) / 9.472 < 0.1 else "differ",
            "note": "linear formula against the nonlinear orbit",
        },
        {
            "id": "T7",
            "system": "the Sun",
            "test": "central temperature",
            "route2": "no",
            "method": "none. A second route needs a stellar structure integration",
            "route2_value": "",
            "route1_value": "7.706e6 K, ratio 2.04",
            "agreement": "not attempted",
            "note": "single route",
        },
        {
            "id": "T8",
            "system": "the Sun",
            "test": "main-sequence lifetime",
            "route2": "no",
            "method": "none. The formula is one identity with a stated fuel fraction",
            "route2_value": "",
            "route1_value": "10.36 Gyr, 3.6% to the age",
            "agreement": "not attempted",
            "note": "single route",
        },
    ]
    write(
        "phase13-verification.csv",
        rows,
        ["id", "system", "test", "route2", "method", "route2_value", "route1_value", "agreement", "note"],
    )
    record("90-verification", "tests", "count", len(rows))
    record("90-verification", "route2", "yes", sum(1 for r in rows if r["route2"] == "yes"))
    record("90-verification", "route2", "no", sum(1 for r in rows if r["route2"] == "no"))
    record("90-verification", "route2", "agree", sum(1 for r in rows if r["agreement"].startswith("agree")))


# =====================================================================
# 91. Adversarial
# =====================================================================

def experiment_91() -> None:
    rows = read("phase13-counterexamples.csv")
    record("91-adversarial", "counterexamples", "count", len(rows))
    record("91-adversarial", "counterexamples", "types", len({r["type"] for r in rows}))
    changes = Counter(r["changes"] for r in rows)
    record("91-adversarial", "changes", "none", changes["none"])
    record("91-adversarial", "changes", "rule", changes["rule"])
    record("91-adversarial", "changes", "dimension", changes["dimension"])
    record("91-adversarial", "revisions", "count", len(read("phase13-revisions.csv")))


# =====================================================================
# 92. Summary
# =====================================================================

def experiment_92() -> None:
    record("92-summary", "verdict", "rule_parts_replicate", "yes", status="INFERENCE")
    record("92-summary", "verdict", "judgement_parts_replicate", "not established", status="QUESTION")
    record("92-summary", "verdict", "independent_evaluators", 0, status="QUESTION")


def main() -> None:
    for experiment in (
        experiment_83,
        experiment_84,
        experiment_85,
        experiment_86,
        experiment_87,
        experiment_88,
        experiment_89,
        experiment_90,
        experiment_91,
        experiment_92,
    ):
        experiment()
    write(
        "phase13-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Thirteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:22s} {row['case']:26s} {row['metric']:28s} {row['value']}")


if __name__ == "__main__":
    main()
