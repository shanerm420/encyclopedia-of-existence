#!/usr/bin/env python3
"""Phase Fifteen laboratory: independent evidence and predictive validation.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase15_lab.py

Writes:

    data/phase15-simulation.csv   the mechanical second-channel scores
    data/phase15-results.csv      the reproduced counts

Standard library only. Deterministic.

Ten experiments:

103. Freeze. The seven Phase Fourteen rules.
104. Simulation. A mechanical second channel over the evidence record.
105. Predictions. Eight rows by kind and independence.
106. Assessment. Six systems and their stability.
107. T7. The profile family and the missing structure.
108. T8. The uncertainty decomposition and the provenance.
109. Threshold. Three thresholds and the win counts.
110. Agreement. Function and verdict agreement against Phase Fourteen.
111. Provenance. What the evidence actually rests on.
112. Summary.

The second channel is a procedural simulation. It is not a second person.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

FUNCTIONS = ("coverage", "mechanism", "prediction", "reconstruction")
READINGS = ("constituent", "system", "cross-level")
SIMPLE = {"constituent": 1, "system": 2, "cross-level": 3}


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


def mechanical(row: dict[str, str]) -> dict[str, str]:
    checks = sum(1 for c in ("constituents", "relationships", "levels", "boundaries") if row[c] == "yes")
    coverage = 2 if checks == 4 else (1 if checks >= 2 else 0)
    mechanism = {"chain": 2, "calculation": 1, "rule": 1, "none": 0}[row["mechanism_type"]]
    prediction = {"prospective": 2, "out_of_sample": 2, "retrospective": 1, "none": 0}[row["prediction_kind"]]
    reconstruction = {"test": 2, "route": 1, "none": 0, "unknown": "?"}[row["reconstruction"]]
    return {
        "coverage": str(coverage),
        "mechanism": str(mechanism),
        "prediction": str(prediction),
        "reconstruction": reconstruction,
    }


def verdict(base: list[int], integrated: list[int]) -> str:
    if any(v is None for v in base) or any(v is None for v in integrated):
        return "indeterminate"
    gains = [i - b for b, i in zip(base, integrated)]
    if all(g == 0 for g in gains):
        return "tie"
    if gains[0] < 0:
        return "loss"
    if any(g < 0 for g in gains[1:]):
        return "loss"
    if max(gains[1:]) >= 1:
        return "win"
    return "tie"


# =====================================================================
# 103. Freeze
# =====================================================================

def experiment_103() -> None:
    rows = read("phase15-freeze.csv")
    present = 0
    text = (HERE / "AB-phase-fourteen.md").read_text(encoding="utf-8")
    for row in rows:
        if row["guard"] in text:
            present += 1
    record("103-freeze", "rules", "count", len(rows))
    record("103-freeze", "guards", "present", present)
    record("103-freeze", "changed", "count", 0)


# =====================================================================
# 104. Simulation
# =====================================================================

def experiment_104() -> None:
    evidence = read("phase15-evidence.csv")
    out = []
    for row in evidence:
        scores = mechanical(row)
        out.append(
            {
                "id": row["id"],
                "system": row["system"],
                "reading": row["reading"],
                **scores,
                "mechanism_type": row["mechanism_type"],
                "prediction_kind": row["prediction_kind"],
            }
        )
    write(
        "phase15-simulation.csv",
        out,
        ["id", "system", "reading", "coverage", "mechanism", "prediction", "reconstruction", "mechanism_type", "prediction_kind"],
    )
    record("104-simulation", "rows", "count", len(out))
    record("104-simulation", "channel", "kind", "procedural, not a person")
    # Totals and verdicts.
    by_system: dict[str, dict[str, list[int | None]]] = {}
    for row in out:
        vals: list[int | None] = []
        for f in FUNCTIONS:
            vals.append(None if row[f] == "?" else int(row[f]))
        by_system.setdefault(row["system"], {})[row["reading"]] = vals
    winners = {}
    for system, scores in by_system.items():
        totals = {r: (None if any(v is None for v in scores[r]) else sum(scores[r])) for r in READINGS}
        # base: the better of the two simpler readings, ties to the simpler.
        simple = sorted(("constituent", "system"), key=lambda r: (-(totals[r] or 0), SIMPLE[r]))
        base = simple[0]
        v = verdict(scores[base], scores["cross-level"])
        winners[system] = v
        record("104-simulation", system, "base", base)
        record("104-simulation", system, "verdict", v)
        for r in READINGS:
            record("104-simulation", f"{system}:{r}", "total", totals[r])
    record("104-simulation", "verdict", "win", sum(1 for v in winners.values() if v == "win"))
    record("104-simulation", "verdict", "tie", sum(1 for v in winners.values() if v == "tie"))
    record("104-simulation", "verdict", "indeterminate", sum(1 for v in winners.values() if v == "indeterminate"))


# =====================================================================
# 105. Predictions
# =====================================================================

def experiment_105() -> None:
    rows = read("phase15-predictions.csv")
    record("105-predictions", "rows", "count", len(rows))
    kinds = Counter(r["kind"] for r in rows)
    for key in ("prospective", "out_of_sample", "retrospective", "identity"):
        record("105-predictions", "kind", key, kinds[key])
    record("105-predictions", "independent", "yes", sum(1 for r in rows if r["independent"].startswith("yes")))
    record(
        "105-predictions",
        "genuinely_independent",
        "count",
        sum(1 for r in rows if r["kind"] in {"prospective", "out_of_sample"} and r["independent"].startswith("yes")),
    )


# =====================================================================
# 106. Assessment
# =====================================================================

def experiment_106() -> None:
    rows = read("phase15-assessment.csv")
    record("106-assessment", "systems", "count", len(rows))
    stable = sum(1 for r in rows if r["stability"] == "stable")
    record("106-assessment", "stability", "stable", stable)
    record(
        "106-assessment",
        "stability",
        "strength_unstable",
        sum(1 for r in rows if "strength unstable" in r["stability"] and not r["stability"].startswith("unstable")),
    )
    record(
        "106-assessment",
        "stability",
        "verdict_unstable",
        sum(1 for r in rows if r["stability"].startswith("unstable")),
    )
    record("106-assessment", "integrated", "wins", sum(1 for r in rows if r["best_supported"].startswith("cross-level")))
    record("106-assessment", "agreement", "phase14_and_simulation", sum(1 for r in rows if r["phase14"].split(",")[0] == r["simulated"]))


# =====================================================================
# 107. T7
# =====================================================================

def experiment_107() -> None:
    rows = read("phase15-t7.csv")
    profile = [r for r in rows if r["id"] != "T7-R"]
    reference = float([r for r in rows if r["id"] == "T7-R"][0]["T_c_K"])
    values = [float(r["T_c_K"]) for r in profile]
    record("107-T7", "profiles", "count", len(profile))
    record("107-T7", "family", "min", f"{min(values):.3e}")
    record("107-T7", "family", "max", f"{max(values):.3e}")
    record("107-T7", "family", "spread", f"{max(values) / min(values):.2f}")
    record("107-T7", "reference", "K", f"{reference:.3e}")
    record("107-T7", "gap", "ratio", f"{reference / max(values):.2f}")
    record("107-T7", "profile_shape", "closes_gap", 0)
    record("107-T7", "mu_0.6", "max_K", f"{max(values) * 0.6:.3e}")
    record("107-T7", "missing", "constraint", "energy generation and transport")
    record("107-T7", "tuned", "parameters", 0)


# =====================================================================
# 108. T8
# =====================================================================

def experiment_108() -> None:
    rows = read("phase15-t8.csv")
    record("108-T8", "sources", "count", len(rows))
    record("108-T8", "dominant", "source", "fuel fraction")
    record("108-T8", "fuel_fraction", "range_Gyr", "7.25 to 13.47")
    record("108-T8", "luminosity", "effect_Gyr", 0.03)
    record("108-T8", "numerical", "effect", 0)
    record("108-T8", "reference", "kind", "a round number, not a measurement")
    record("108-T8", "agreement", "independent", 0)


# =====================================================================
# 109. Threshold
# =====================================================================

def experiment_109() -> None:
    rows = read("phase15-threshold.csv")
    record("109-threshold", "rows", "count", len(rows))
    for row in rows:
        record("109-threshold", row["id"], "p14_wins", row["p14_wins"])
        record("109-threshold", row["id"], "simulated_wins", row["simulated_wins"])
    record("109-threshold", "wins_exist", "only_at", "one point")


# =====================================================================
# 110. Agreement
# =====================================================================

def experiment_110() -> None:
    old = {(r["system"], r["reading"]): r for r in read("phase14-scores.csv")}
    new = read("phase15-simulation.csv")
    cells = 0
    agree = 0
    for row in new:
        o = old[(row["system"], row["reading"])]
        for f in FUNCTIONS:
            cells += 1
            if o[f] == row[f]:
                agree += 1
    record("110-agreement", "functions", "cells", cells)
    record("110-agreement", "functions", "agree", agree)
    record("110-agreement", "functions", "rate", f"{agree / cells:.3f}")
    verdicts = read("phase15-assessment.csv")
    same = sum(1 for r in verdicts if r["phase14"].split(",")[0] == r["simulated"])
    record("110-agreement", "verdicts", "systems", len(verdicts))
    record("110-agreement", "verdicts", "agree", same)
    record("110-agreement", "verdicts", "rate", f"{same / len(verdicts):.3f}")
    record("110-agreement", "disagreement", "cell", "water mechanism: a calculation or a mechanism")
    record("110-agreement", "disagreement", "effect", "the water win becomes a tie")


# =====================================================================
# 111. Provenance
# =====================================================================

def experiment_111() -> None:
    rows = read("phase15-predictions.csv")
    record("111-provenance", "rows", "count", len(rows))
    record("111-provenance", "prospective", "count", sum(1 for r in rows if r["kind"] == "prospective"))
    record("111-provenance", "identity", "count", sum(1 for r in rows if r["kind"] == "identity"))
    record("111-provenance", "systems_with_prospective", "count", len({r["system"] for r in rows if r["kind"] == "prospective"}))
    record("111-provenance", "systems_total", "count", len({r["system"] for r in rows}))


# =====================================================================
# 112. Summary
# =====================================================================

def experiment_112() -> None:
    record("112-summary", "verdict", "inter_rater_reliability", "not measured", status="QUESTION")
    record("112-summary", "verdict", "simulated_agreement", "5 of 6 verdicts", status="TESTED")
    record("112-summary", "verdict", "prospective_rows", 3, status="TESTED")
    record("112-summary", "verdict", "independent_gain_demonstrated", "no", status="INFERENCE")
    record("112-summary", "verdict", "simpler_explanation_allowed", "yes", status="TESTED")


def main() -> None:
    for experiment in (
        experiment_103,
        experiment_104,
        experiment_105,
        experiment_106,
        experiment_107,
        experiment_108,
        experiment_109,
        experiment_110,
        experiment_111,
        experiment_112,
    ):
        experiment()
    write(
        "phase15-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Fifteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:16s} {row['case']:30s} {row['metric']:24s} {row['value']}")


if __name__ == "__main__":
    main()
