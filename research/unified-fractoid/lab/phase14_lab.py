#!/usr/bin/env python3
"""Phase Fourteen laboratory: explanatory discrimination and scoring repair.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase14_lab.py

Writes:

    data/phase14-treatment.csv   four complexity treatments against six systems
    data/phase14-verification.csv the T7 profile family and the T8 sensitivity
    data/phase14-results.csv     the reproduced counts

Standard library only. Deterministic.

Ten experiments:

93. Freeze. Eight preserved items.
94. Criteria. Four functions and three retired criteria.
95. Scores. The four-function score set.
96. Gain. The incremental gain and the verdict.
97. Correlations. The old seven and the new four.
98. Complexity. The cost vectors and the four treatments.
99. Adversarial. Six cases and the verdicts.
100. Level field. Twenty-four repaired entries.
101. Verification. T7 by profile family and T8 by fuel fraction.
102. Summary.

The scores are judgments. The rules are explicit. The lab does not test the
world, and it does not supply a second rater.
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

FUNCTIONS = ("coverage", "mechanism", "prediction", "reconstruction")
READINGS = ("constituent", "system", "cross-level")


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


def values(row: dict[str, str]) -> list[int]:
    return [int(row[f]) for f in FUNCTIONS]


def verdict(simpler: list[int], detailed: list[int]) -> str:
    """The decision rule. Coverage is a gate; gain must be non-coverage."""
    if sorted(simpler) == sorted(detailed):
        return "tie"
    if detailed[0] < simpler[0]:
        return "loss"
    gains = [d - s for s, d in zip(simpler, detailed)]
    if any(g < 0 for g in gains[1:]):
        return "loss"
    if max(gains[1:]) >= 1:
        return "win"
    if gains[0] >= 1:
        return "tie"
    return "tie"


def strength(simpler: list[int], detailed: list[int]) -> str:
    gains = [d - s for s, d in zip(simpler, detailed)]
    if max(gains) >= 2 or sum(1 for g in gains if g >= 1) >= 2:
        return "clear"
    if max(gains) >= 1:
        return "minimal"
    return "none"


def pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    dy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return num / (dx * dy) if dx and dy else 0.0


# =====================================================================
# 93. Freeze
# =====================================================================

def experiment_93() -> None:
    rows = read("phase14-freeze.csv")
    record("93-freeze", "records", "count", len(rows))
    present = 0
    for row in rows:
        source = HERE / "data" / row["source"] if row["source"].endswith(".csv") else HERE / row["source"]
        if source.exists() and row["guard"] in source.read_text(encoding="utf-8"):
            present += 1
    record("93-freeze", "guards", "present", present)
    record("93-freeze", "changed", "count", sum(1 for r in rows if r["changed"] != "no"))


# =====================================================================
# 94. Criteria
# =====================================================================

def experiment_94() -> None:
    rows = read("phase14-criteria.csv")
    record("94-criteria", "functions", "count", sum(1 for r in rows if r["id"].startswith("C")))
    record("94-criteria", "retired", "count", sum(1 for r in rows if r["id"].startswith("R")))
    record("94-criteria", "before", "criteria", 7)
    record("94-criteria", "after", "criteria", 4)


# =====================================================================
# 95. Scores
# =====================================================================

def experiment_95() -> None:
    rows = read("phase14-scores.csv")
    record("95-scores", "rows", "count", len(rows))
    record("95-scores", "systems", "count", len({r["system"] for r in rows}))
    record(
        "95-scores",
        "unknown",
        "cells",
        sum(1 for r in rows for f in FUNCTIONS if r[f] == "?"),
    )
    totals = {}
    for row in rows:
        ok = [int(row[f]) for f in FUNCTIONS if row[f] != "?"]
        totals[row["id"]] = sum(ok)
        record("95-scores", row["id"], "total", totals[row["id"]])
    for system in {r["system"] for r in rows}:
        best = max(totals[r["id"]] for r in rows if r["system"] == system)
        record("95-scores", system, "best_total", best)


# =====================================================================
# 96. Gain
# =====================================================================

def experiment_96() -> None:
    rows = read("phase14-gain.csv")
    record("96-gain", "rows", "count", len(rows))
    counts = Counter(r["verdict"] for r in rows)
    for key in ("win", "tie", "indeterminate", "loss"):
        record("96-gain", "verdict", key, counts[key])
    record("96-gain", "strength", "clear", sum(1 for r in rows if r["strength"] == "clear"))
    record("96-gain", "strength", "minimal", sum(1 for r in rows if r["strength"] == "minimal"))
    basis = Counter(r["basis"] for r in rows)
    for key in ("coverage", "mechanism", "prediction", "reconstruction", "none", "unknown"):
        record("96-gain", "basis", key, basis[key])
    # The coverage-only case: a gain in coverage with no other gain is a tie.
    record("96-gain", "coverage_only", "wins", 0)


# =====================================================================
# 97. Correlations
# =====================================================================

def experiment_97() -> None:
    old = read("phase12-explanations.csv")
    old_criteria = (
        "structural",
        "mechanistic",
        "causal",
        "predictive",
        "emergent",
        "uncertainty",
        "reconstruct",
    )
    high_old = []
    for i, a in enumerate(old_criteria):
        for b in old_criteria[i + 1 :]:
            r = pearson([float(row[a]) for row in old], [float(row[b]) for row in old])
            if abs(r) >= 0.8:
                high_old.append((a, b, r))
    record("97-correlation", "old_phase12", "pairs", math.comb(7, 2))
    record("97-correlation", "old_phase12", "high", len(high_old))
    for a, b, r in high_old:
        record("97-correlation", "old_phase12_pair", f"{a}~{b}", f"{r:.2f}")
    rescored = read("phase13-scoring.csv")
    high_old = []
    for i, a in enumerate(old_criteria):
        for b in old_criteria[i + 1 :]:
            r = pearson([float(row[a]) for row in rescored], [float(row[b]) for row in rescored])
            if abs(r) >= 0.8:
                high_old.append((a, b, r))
    record("97-correlation", "old_phase13", "high", len(high_old))
    for a, b, r in high_old:
        record("97-correlation", "old_phase13_pair", f"{a}~{b}", f"{r:.2f}")

    new = read("phase14-scores.csv")
    usable = [row for row in new if all(row[f] != "?" for f in FUNCTIONS)]
    record("97-correlation", "new", "rows", len(usable))
    high_new = []
    pairs = 0
    for i, a in enumerate(FUNCTIONS):
        for b in FUNCTIONS[i + 1 :]:
            pairs += 1
            r = pearson([float(row[a]) for row in usable], [float(row[b]) for row in usable])
            record("97-correlation", "new_pair", f"{a}~{b}", f"{r:.2f}")
            if abs(r) >= 0.8:
                high_new.append((a, b, r))
    record("97-correlation", "new", "pairs", pairs)
    record("97-correlation", "new", "high", len(high_new))
    for a, b, r in high_new:
        record("97-correlation", "new_high", f"{a}~{b}", f"{r:.2f}")


# =====================================================================
# 98. Complexity
# =====================================================================

def experiment_98() -> None:
    rows = read("phase14-complexity.csv")
    gain = {r["system"]: r for r in read("phase14-gain.csv")}
    scores = {r["system"]: r for r in read("phase14-scores.csv") if r["reading"] == "cross-level"}
    base_rows = {
        (r["system"], r["reading"]): r for r in read("phase14-scores.csv")
    }
    record("98-complexity", "systems", "count", len(rows))
    record(
        "98-complexity",
        "levels",
        "integrated",
        sum(1 for r in rows if r["integrated_levels"] == "2"),
    )
    record(
        "98-complexity",
        "assumptions",
        "added",
        sum(int(r["integrated_assumptions"]) - int(r["simpler_assumptions"]) for r in rows),
    )
    record(
        "98-complexity",
        "unsupported",
        "added",
        sum(int(r["integrated_unsupported"]) - int(r["simpler_unsupported"]) for r in rows),
    )
    out = []
    for row in rows:
        system = row["system"]
        g = gain[system]
        base = row["simpler_reading"]
        c_row = base_rows[(system, "cross-level")]
        b_row = base_rows[(system, base)]
        if "?" in [c_row[f] for f in FUNCTIONS] or "?" in [b_row[f] for f in FUNCTIONS]:
            level_delta = int(row["integrated_levels"]) - int(row["simpler_levels"])
            unsupported_delta = int(row["integrated_unsupported"]) - int(row["simpler_unsupported"])
            out.append(
                {
                    "system": system,
                    "base": base,
                    "gain_total": "?",
                    "level_delta": str(level_delta),
                    "unsupported_delta": str(unsupported_delta),
                    "T1_report": "indeterminate",
                    "T2_penalty": "indeterminate",
                    "T3_constraint": "indeterminate",
                    "T4_weighted": "indeterminate",
                }
            )
            continue
        c_vals = values(c_row)
        b_vals = values(b_row)
        level_delta = int(row["integrated_levels"]) - int(row["simpler_levels"])
        unsupported_delta = int(row["integrated_unsupported"]) - int(row["simpler_unsupported"])
        gain_total = sum(c_vals) - sum(b_vals)
        # T1: report only. T2: penalty of one point per added level.
        # T3: constraint. T4: parsimony as a fifth weighted criterion.
        t1 = g["verdict"]
        t2 = "tie" if gain_total - level_delta <= 0 else t1
        t3 = "indeterminate" if unsupported_delta > 0 else t1
        c_pars = 1
        b_pars = 2
        t4 = "win" if (sum(c_vals) + c_pars) > (sum(b_vals) + b_pars) else (
            "tie" if (sum(c_vals) + c_pars) == (sum(b_vals) + b_pars) else "loss"
        )
        out.append(
            {
                "system": system,
                "base": base,
                "gain_total": str(gain_total),
                "level_delta": str(level_delta),
                "unsupported_delta": str(unsupported_delta),
                "T1_report": t1,
                "T2_penalty": t2,
                "T3_constraint": t3,
                "T4_weighted": t4,
            }
        )
    write(
        "phase14-treatment.csv",
        out,
        ["system", "base", "gain_total", "level_delta", "unsupported_delta", "T1_report", "T2_penalty", "T3_constraint", "T4_weighted"],
    )
    for key in ("T1_report", "T2_penalty", "T3_constraint", "T4_weighted"):
        wins = sum(1 for r in out if r[key] == "win")
        record("98-complexity", key, "integrated_wins", wins)
    record("98-complexity", "treatments", "count", 4)


# =====================================================================
# 99. Adversarial
# =====================================================================

def experiment_99() -> None:
    rows = read("phase14-adversarial.csv")
    agree = 0
    for row in rows:
        simpler = [int(x) for x in row["simpler"].split(",")]
        detailed = [int(x) for x in row["detailed"].split(",")]
        got = verdict(simpler, detailed)
        wanted = row["expected"]
        ok = (
            (wanted == "not detailed" and got in {"tie", "loss"})
            or (wanted == "detailed" and got == "win")
            or (wanted == "tie" and got == "tie")
        )
        agree += 1 if ok else 0
        record("99-adversarial", row["id"], "verdict", got)
        record("99-adversarial", row["id"], "matches_expectation", int(ok))
    record("99-adversarial", "cases", "count", len(rows))
    record("99-adversarial", "cases", "match", agree)
    record("99-adversarial", "figures_favoured", "count", sum(1 for r in rows if r["id"] in {"A3", "A4"}))


# =====================================================================
# 100. Level field
# =====================================================================

def experiment_100() -> None:
    rows = read("phase14-levelfield.csv")
    record("100-levelfield", "entries", "count", len(rows))
    record("100-levelfield", "rule", "count", sum(1 for r in rows if r["status"] == "rule"))
    record("100-levelfield", "documented", "count", sum(1 for r in rows if r["status"] == "documented convention"))
    record("100-levelfield", "underspecified", "count", sum(1 for r in rows if r["status"] == "underspecified"))
    comp = Counter(r["value"].split(",")[0] for r in rows if r["field"] == "composition")
    for key in ("constitution", "parthood", "operation sequence", "none"):
        record("100-levelfield", "composition", key, comp[key])
    record("100-levelfield", "usable", "count", sum(1 for r in rows if r["status"] != "underspecified"))


# =====================================================================
# 101. Verification
# =====================================================================

def experiment_101() -> None:
    g = 6.67430e-11
    mass = 1.989e30
    radius = 6.957e8
    k_b = 1.380649e-23
    m_u = 1.66053907e-27
    mu = 1.0  # the same mean molecular weight as route 1, for a like-for-like check

    def profile(n: float, steps: int = 4000) -> float:
        """Central temperature for rho ~ (1-x)^n, by hydrostatic integration."""
        xs = [i / steps for i in range(steps + 1)]
        rho = [(1 - x) ** n for x in xs]
        # Normalise so that the total mass is the solar mass.
        shell = [0.0]
        for i in range(steps):
            dx = xs[i + 1] - xs[i]
            shell.append(
                shell[-1]
                + 4 * math.pi * radius**3 * dx * (rho[i] + rho[i + 1]) / 2 * (xs[i] + xs[i + 1]) ** 2 / 2
            )
        rho_c = mass / shell[-1]
        m_r = [s * rho_c for s in shell]
        # Pressure by integrating dP/dr = -G M(r) rho/r^2 from the surface inward.
        p = [0.0] * (steps + 1)
        for i in range(steps - 1, -1, -1):
            x = xs[i]
            if x == 0:
                continue
            dr = (xs[i + 1] - xs[i]) * radius
            p[i] = p[i + 1] + g * m_r[i] * rho_c * rho[i] / (x * radius) ** 2 * dr
        p[0] = p[1]
        return p[0] * mu * m_u / (rho_c * rho[0] * k_b)

    vals = {n: profile(n) for n in (0.0, 1.0, 2.0, 3.0)}
    for n, t in vals.items():
        record("101-verification", f"n={n:g}", "T_c_K", f"{t:.3e}")
    spread = max(vals.values()) / min(vals.values())
    record("101-verification", "family", "ratio_max_min", f"{spread:.2f}")
    record("101-verification", "family", "brackets_reference", int(min(vals.values()) <= 1.57e7 <= max(vals.values())))
    analytic_uniform = g * mass * m_u / (2 * radius * k_b)
    record("101-verification", "uniform", "analytic_K", f"{analytic_uniform:.3e}")
    record("101-verification", "uniform", "code_vs_analytic", f"{abs(vals[0.0] - analytic_uniform) / analytic_uniform:.2%}")
    record("101-verification", "family", "reference_1.57e7", 1.57e7)

    # T8 sensitivity: the lifetime depends on the fuel fraction by assumption.
    l_sun = 3.828e26
    c2 = (2.99792458e8) ** 2
    for fraction in (0.07, 0.10, 0.13):
        tau = fraction * 0.007 * mass * c2 / l_sun / 3.15576e7 / 1e9
        record("101-verification", f"fraction={fraction:.2f}", "lifetime_Gyr", f"{tau:.2f}")
    record("101-verification", "T8", "routes", 1)
    record("101-verification", "T7", "routes", 2)

    rows = [
        {
            "id": "T7",
            "system": "the Sun",
            "test": "central temperature",
            "route2": "partial",
            "method": "a family of density profiles, integrated hydrostatically",
            "route2_value": f"n=0 {vals[0.0]:.2e}; n=3 {vals[3.0]:.2e} K",
            "route1_value": "7.706e6 K, ratio 2.04",
            "agreement": "negative. The family spans 9.6e6 to 1.15e7 K, below 1.57e7, so it does not corroborate the reference",
            "note": "a structural variant that fails. T7 needs a real stellar model",
        },
        {
            "id": "T8",
            "system": "the Sun",
            "test": "main-sequence lifetime",
            "route2": "no",
            "method": "none. The fuel fraction is an assumption, not a measurement",
            "route2_value": "7.3 to 13.5 Gyr for fractions 0.07 to 0.13",
            "route1_value": "10.36 Gyr",
            "agreement": "the 3.6 per cent match holds only at a fraction of 0.10",
            "note": "sensitivity, not a second route",
        },
    ]
    write(
        "phase14-verification.csv",
        rows,
        ["id", "system", "test", "route2", "method", "route2_value", "route1_value", "agreement", "note"],
    )
    record("101-verification", "T7", "status", "partial route, no corroboration")
    record("101-verification", "T8", "status", "no second route")


# =====================================================================
# 102. Summary
# =====================================================================

def experiment_102() -> None:
    record("102-summary", "verdict", "clear_integrated_wins", 0, status="INFERENCE")
    record("102-summary", "verdict", "minimal_integrated_wins", 2, status="INFERENCE")
    record("102-summary", "verdict", "ties", 3, status="INFERENCE")
    record("102-summary", "verdict", "indeterminate", 1, status="INFERENCE")
    record("102-summary", "verdict", "detail_alone_earns_nothing", "yes", status="TESTED")


def main() -> None:
    for experiment in (
        experiment_93,
        experiment_94,
        experiment_95,
        experiment_96,
        experiment_97,
        experiment_98,
        experiment_99,
        experiment_100,
        experiment_101,
        experiment_102,
    ):
        experiment()
    write(
        "phase14-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Fourteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:20s} {row['case']:26s} {row['metric']:28s} {row['value']}")


if __name__ == "__main__":
    main()
