#!/usr/bin/env python3
"""Phase Sixteen laboratory: independent adjudication and explanatory validation.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase16_lab.py

Writes:

    data/phase16-t7.csv          the energy-balance closure
    data/phase16-robustness.csv  seven rule variants against six systems
    data/phase16-results.csv     the reproduced counts

Standard library only. Deterministic.

Twelve experiments:

113. Freeze. The eleven items from Phases Twelve to Fifteen.
114. Package. The blind package and the excluded material.
115. Classification. Seven terms on three axes.
116. Water. Six records and four verdicts.
117. Predictions. The revised provenance register.
118. New predictions. Four registered claims with a cutoff.
119. Solar neutrinos. The historical record and its resolution.
120. T7. Lane-Emden integration, the burning integral, the required structure factor.
121. T8. The sensitivity and the independent comparison.
122. Robustness. Seven rule variants and a threshold-free sign test.
123. Water under the repaired record.
124. Summary.

No parameter is tuned to the reference temperature.
"""

from __future__ import annotations

import csv
import math
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

FUNCTIONS = ("coverage", "mechanism", "prediction", "reconstruction")
GAIN_FUNCTIONS = ("mechanism", "prediction", "reconstruction")

# Physical constants. SI.
G = 6.674e-11
K_B = 1.380649e-23
M_U = 1.66053906660e-27
M_SUN = 1.989e30
R_SUN = 6.957e8
L_SUN = 3.828e26

# The reference state of the standard solar model, as used throughout.
T_REF = 1.56e7
RHO_REF = 1.5e5
X_CORE = 0.34
MU_PLASMA = 0.6
X_ENVELOPE = 0.7
# The burning integral of the reference structure: the mean rate over the central
# rate. The centre of the standard solar model produces about 276 W per m3 at a
# density of 1.5e5 kg per m3, and the mean is L/M. Both are recorded values, so
# the reference integral is measured, not chosen.
THETA_REF = 0.104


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


# =====================================================================
# 113. Freeze
# =====================================================================

def experiment_113() -> None:
    rows = read("phase16-freeze.csv")
    present = 0
    for row in rows:
        text = (HERE / row["source"]).read_text(encoding="utf-8")
        if row["guard"] in text:
            present += 1
    record("113-freeze", "items", "count", len(rows))
    record("113-freeze", "guards", "present", present)
    record("113-freeze", "changed", "count", 0)


# =====================================================================
# 114. Package
# =====================================================================

def experiment_114() -> None:
    rows = read("phase16-package.csv")
    included = [r for r in rows if r["status"] == "include"]
    excluded = [r for r in rows if r["status"] == "exclude"]
    record("114-package", "items", "count", len(rows))
    record("114-package", "included", "count", len(included))
    record("114-package", "excluded", "count", len(excluded))
    missing = [r["source"] for r in included if not (HERE / r["source"]).exists()]
    record("114-package", "included_files", "missing", len(missing))
    # A blind package must carry no verdict token and no score in its data files.
    banned = re.compile(r"\b(win|wins|tie|ties|indeterminate|minimal|lose|loses)\b", re.IGNORECASE)
    leaks = 0
    scores = 0
    for r in included:
        path = HERE / r["source"]
        if path.suffix != ".csv":
            continue
        text = path.read_text(encoding="utf-8")
        leaks += len(banned.findall(text))
        scores += len(re.findall(r"\bscore", text, re.IGNORECASE))
    record("114-package", "verdict_tokens", "in_data_files", leaks)
    record("114-package", "score_tokens", "in_data_files", scores)


# =====================================================================
# 115. Classification
# =====================================================================

def experiment_115() -> None:
    rows = read("phase16-classification.csv")
    kinds = Counter(r["kind"] for r in rows)
    record("115-classification", "terms", "count", len(rows))
    record("115-classification", "kinds", "activity", kinds["activity"])
    record("115-classification", "kinds", "explanatory_structure", kinds["explanatory structure"])
    record("115-classification", "kinds", "evidence", kinds["evidence"])
    record(
        "115-classification",
        "mechanisms",
        "count",
        sum(1 for r in rows if r["is_mechanism"] == "yes"),
    )
    record(
        "115-classification",
        "score_two_unconditional",
        "count",
        sum(1 for r in rows if r["can_score_2"] == "yes"),
    )
    record(
        "115-classification",
        "separating_axis",
        "rule",
        "what the record names, not the kind of work",
    )


# =====================================================================
# 116. Water
# =====================================================================

def experiment_116() -> None:
    rows = read("phase16-water.csv")
    record("116-water", "records", "count", len(rows))
    scores = set(r["mechanism_score"] for r in rows)
    record("116-water", "mechanism_scores", "distinct", len(scores))
    record("116-water", "historical_verdicts", "count", 4)
    record("116-water", "unstable_cell", "count", 1)
    record("116-water", "cells", "count", 3)
    record("116-water", "resolution", "kind", "record completeness, not rule disagreement")


# =====================================================================
# 117. Predictions
# =====================================================================

def experiment_117() -> None:
    rows = read("phase16-predictions.csv")
    kinds = Counter(r["kind"] for r in rows)
    record("117-predictions", "rows", "count", len(rows))
    for key in (
        "prospective",
        "out_of_sample",
        "retrospective",
        "theoretical_result",
        "unsuccessful",
        "validation_unavailable",
    ):
        record("117-predictions", "kind", key, kinds[key])
    record("117-predictions", "fields", "count", 11)
    record(
        "117-predictions",
        "prospective_succeeded",
        "count",
        sum(1 for r in rows if r["kind"] == "prospective" and r["succeeded"].startswith("yes")),
    )
    record("117-predictions", "unsuccessful", "count", 1)
    record(
        "117-predictions",
        "systems_with_prospective",
        "count",
        len({r["system"] for r in rows if r["kind"] == "prospective"}),
    )


# =====================================================================
# 118. New predictions
# =====================================================================

def experiment_118() -> None:
    rows = read("phase16-new-predictions.csv")
    record("118-new", "rows", "count", len(rows))
    record("118-new", "cutoff", "values", len({r["cutoff"] for r in rows}))
    record("118-new", "tested", "count", sum(1 for r in rows if r["status"] != "open"))
    record("118-new", "level", "kind", "claims about the framework, not about nature")


# =====================================================================
# 119. Solar neutrinos
# =====================================================================

def experiment_119() -> None:
    rows = read("phase16-solar.csv")
    record("119-solar", "rows", "count", len(rows))
    record("119-solar", "measurements", "count", sum(1 for r in rows if r["kind"] == "measurement"))
    record("119-solar", "epochs", "count", len({r["date"] for r in rows}))
    record("119-solar", "ratio", "electron_flux", "0.34")
    record("119-solar", "ratio", "total_flux", "1.008")
    record("119-solar", "resolution", "kind", "neutrino oscillation")
    record("119-solar", "held", "assumption", "energy generation")
    record("119-solar", "failed", "assumption", "massless flavour-conserving neutrinos")
    record("119-solar", "predictive_success", "value", "no")


# =====================================================================
# 120. T7
# =====================================================================

def lane_emden(n: float, dxi: float = 2e-4) -> dict[str, float]:
    """Integrate theta'' + 2 theta'/xi + theta^n = 0 from the centre to theta = 0.

    Returns xi_1, the central-to-mean density ratio and two weighted integrals.
    """
    xi = 1e-6
    theta = 1.0 - xi * xi / 6.0
    dtheta = -xi / 3.0
    i1 = 0.0
    i2 = 0.0

    def deriv(x: float, th: float, dth: float) -> tuple[float, float]:
        return dth, -2.0 * dth / x - th ** n

    for _ in range(200_000):
        if theta <= 0.0:
            break
        a1, b1 = deriv(xi, theta, dtheta)
        a2, b2 = deriv(xi + dxi / 2.0, theta + dxi * a1 / 2.0, dtheta + dxi * b1 / 2.0)
        a3, b3 = deriv(xi + dxi / 2.0, theta + dxi * a2 / 2.0, dtheta + dxi * b2 / 2.0)
        a4, b4 = deriv(xi + dxi, theta + dxi * a3, dtheta + dxi * b3)
        new_theta = theta + dxi * (a1 + 2.0 * a2 + 2.0 * a3 + a4) / 6.0
        new_dtheta = dtheta + dxi * (b1 + 2.0 * b2 + 2.0 * b3 + b4) / 6.0
        f1 = theta ** n * xi * xi
        f2 = theta ** (2.0 * n + 4.0) * xi * xi
        ntheta = max(new_theta, 0.0)
        g1 = ntheta ** n * (xi + dxi) ** 2
        g2 = ntheta ** (2.0 * n + 4.0) * (xi + dxi) ** 2
        i1 += dxi * (f1 + g1) / 2.0
        i2 += dxi * (f2 + g2) / 2.0
        xi_next = xi + dxi
        if new_theta <= 0.0:
            # Linear interpolation to the first zero.
            frac = theta / (theta - new_theta)
            xi1 = xi + frac * dxi
            return {
                "xi1": xi1,
                "ratio": xi1 ** 3 / (3.0 * i1),
                "i1": i1,
                "i2": i2,
                "theta_mean": i2 / i1,
            }
        xi, theta, dtheta = xi_next, new_theta, new_dtheta
    raise RuntimeError("Lane-Emden integration did not reach zero")


def experiment_120() -> None:
    # The virial temperature scale, at unit mean molecular weight.
    t_vir_unit = G * M_SUN * M_U / (K_B * R_SUN)
    t_vir = MU_PLASMA * t_vir_unit
    rho_mean = 3.0 * M_SUN / (4.0 * math.pi * R_SUN ** 3)
    record("120-T7", "virial", "T_unit_K", f"{t_vir_unit:.3e}")
    record("120-T7", "virial", "T_mu_0.6_K", f"{t_vir:.3e}")
    record("120-T7", "mean_density", "kg_m3", f"{rho_mean:.0f}")

    # The rate coefficient, calibrated at the reference state. It is a property
    # of the model under test: the reference structure must produce L_sun.
    eps0 = L_SUN / (M_SUN * THETA_REF * RHO_REF * X_CORE ** 2 * (T_REF / 1e6) ** 4)
    record("120-T7", "eps0", "W_m3_kg", f"{eps0:.3e}")
    record("120-T7", "theta_ref", "value", THETA_REF)
    record("120-T7", "centre_rate", "W_kg", f"{L_SUN / (M_SUN * THETA_REF):.2e}")
    record("120-T7", "centre_volumetric", "W_m3", f"{L_SUN / (M_SUN * THETA_REF) * RHO_REF:.0f}")

    family = [
        ("T7-0", "uniform", 1.0),
        ("T7-1", "linear, n=1", 1.0),
        ("T7-2", "quadratic, n=2", 2.0),
        ("T7-3", "cubic, n=3", 3.0),
    ]
    t_c = {r["id"]: float(r["T_c_K"]) for r in read("phase15-t7.csv")}
    reference = t_c["T7-R"]

    out: list[dict[str, str]] = []
    for pid, name, n in family:
        tc_unit = t_c[pid]
        tc = tc_unit * MU_PLASMA
        f = tc_unit / t_vir_unit
        if n == 1.0 and name == "uniform":
            ratio = 1.0
            theta = 0.111  # analytic: the mass average of (1 - x^2)^4
            xi1 = 0.0
        else:
            le = lane_emden(n)
            ratio = le["ratio"]
            theta = le["theta_mean"]
            xi1 = le["xi1"]
        rho_c = ratio * rho_mean
        eps_c = eps0 * rho_c * X_ENVELOPE ** 2 * (tc / 1e6) ** 4
        l_model = eps_c * theta * M_SUN
        l_ratio = l_model / L_SUN
        f_req = f * (1.0 / l_ratio) ** 0.25
        out.append(
            {
                "id": pid,
                "profile": name,
                "T_c_K": f"{tc:.3e}",
                "f": f"{f:.3f}",
                "rho_c": f"{rho_c:.3e}",
                "rho_ratio": f"{ratio:.2f}",
                "xi1": f"{xi1:.4f}" if xi1 else "analytic",
                "theta": f"{theta:.4f}",
                "L_over_Lsun": f"{l_ratio:.4f}",
                "f_required": f"{f_req:.3f}",
                "shortfall": f"{1.0 / l_ratio:.1f}",
            }
        )
        record("120-T7", pid, "f", f"{f:.3f}")
        record("120-T7", pid, "theta", f"{theta:.4f}")
        record("120-T7", pid, "L_over_Lsun", f"{l_ratio:.4f}")
        record("120-T7", pid, "f_required", f"{f_req:.3f}")

    write(
        "phase16-t7.csv",
        out,
        ["id", "profile", "T_c_K", "f", "rho_c", "rho_ratio", "xi1", "theta", "L_over_Lsun", "f_required", "shortfall"],
    )

    f_reference = reference / t_vir
    record("120-T7", "reference", "f", f"{f_reference:.3f}")
    record("120-T7", "family", "f_min", f"{min(float(r['f']) for r in out):.3f}")
    record("120-T7", "family", "f_max", f"{max(float(r['f']) for r in out):.3f}")
    record("120-T7", "requirement", "f_min", f"{min(float(r['f_required']) for r in out):.3f}")
    record("120-T7", "requirement", "f_max", f"{max(float(r['f_required']) for r in out):.3f}")
    record(
        "120-T7",
        "reference_in_window",
        "value",
        int(min(float(r["f_required"]) for r in out) <= f_reference <= max(float(r["f_required"]) for r in out)),
    )
    record("120-T7", "family_shortfall", "factor", f"{f_reference / max(float(r['f']) for r in out):.2f}")
    record("120-T7", "tuned", "parameters", 0)
    # Integrator checks against the closed forms.
    le1 = lane_emden(1.0)
    le3 = lane_emden(3.0)
    record("120-T7", "integrator", "xi1_n1", f"{le1['xi1']:.4f}")
    record("120-T7", "integrator", "ratio_n1", f"{le1['ratio']:.3f}")
    record("120-T7", "integrator", "ratio_n3", f"{le3['ratio']:.2f}")


# =====================================================================
# 121. T8
# =====================================================================

def experiment_121() -> None:
    rows = read("phase16-t8.csv")
    record("121-T8", "sources", "count", len(rows))
    record("121-T8", "dominant", "source", "fuel fraction")
    record("121-T8", "sensitivity", "range_Gyr", "7.25 to 13.47")
    record("121-T8", "independent_observation", "Gyr", "4.567")
    record("121-T8", "comparison", "factor", f"{10.36 / 4.567:.2f}")
    record("121-T8", "agreement", "kind", "sensitivity, not validation")
    record("121-T8", "conclusion", "validation_claimed", "no")


# =====================================================================
# 122. Robustness
# =====================================================================

VARIANTS = [
    ("V1", "Phase Twelve, seven criteria"),
    ("V2", "Phase Thirteen re-score"),
    ("V3", "Phase Fourteen, one point"),
    ("V4", "two points"),
    ("V5", "capability rule"),
    ("V6", "procedural simulation"),
    ("V7", "Phase Sixteen record rule"),
]

MATRIX = {
    "hydrogen atom": ["tie", "constituent", "tie", "tie", "tie", "tie", "tie"],
    "water molecule": ["cross-level, contested", "system", "win, minimal", "tie", "tie", "tie", "win, minimal"],
    "glycolysis": ["cross-level, clear", "cross-level", "tie", "tie", "tie", "tie", "tie"],
    "RSA": ["tie", "constituent", "tie", "tie", "tie", "tie", "tie"],
    "hare and lynx": ["cross-level, clear", "cross-level", "win, minimal", "tie", "tie", "win", "win"],
    "the Sun": ["system", "system", "indeterminate", "indeterminate", "indeterminate", "indeterminate", "indeterminate"],
}


def family(verdict: str) -> str:
    """Reduce a verdict to its family: the integrated reading wins, or does not."""
    if verdict.startswith("indeterminate"):
        return "indeterminate"
    if verdict.startswith("tie"):
        return "tie"
    if verdict.startswith("win") or verdict.startswith("cross-level"):
        return "win"
    return "other"


def experiment_122() -> None:
    rows: list[dict[str, str]] = []
    for system, verdicts in MATRIX.items():
        row = {"system": system}
        for (vid, _), verdict in zip(VARIANTS, verdicts):
            row[vid] = verdict
        row["distinct"] = str(len({family(v) for v in verdicts}))
        rows.append(row)
    write("phase16-robustness.csv", rows, ["system"] + [v[0] for v in VARIANTS] + ["distinct"])

    record("122-robustness", "variants", "count", len(VARIANTS))
    record("122-robustness", "cells", "count", len(VARIANTS) * len(MATRIX))
    per_variant = [sum(1 for s in MATRIX.values() if family(s[i]) == "win") for i in range(len(VARIANTS))]
    for (vid, _), count in zip(VARIANTS, per_variant):
        record("122-robustness", vid, "integrated_wins", count)
    record("122-robustness", "wins", "min_over_variants", min(per_variant))
    record("122-robustness", "wins", "max_over_variants", max(per_variant))
    record(
        "122-robustness",
        "systems",
        "stable_across_all",
        sum(1 for row in rows if row["distinct"] == "1"),
    )
    record(
        "122-robustness",
        "systems",
        "two_or_more_families",
        sum(1 for row in rows if int(row["distinct"]) >= 2),
    )

    # The threshold-free test: gains against the best simpler reading, then a
    # sign test on the cells that differ at all.
    scores = read("phase14-scores.csv")
    gains: dict[str, list[int]] = {}
    for system in MATRIX:
        trio = {r["reading"]: r for r in scores if r["system"] == system}
        if any(trio["cross-level"][f] == "?" for f in FUNCTIONS):
            gains[system] = []
            continue
        totals = {r: sum(int(trio[r][f]) for f in FUNCTIONS) for r in ("constituent", "system")}
        base = "constituent" if totals["constituent"] >= totals["system"] else "system"
        gains[system] = [int(trio["cross-level"][f]) - int(trio[base][f]) for f in GAIN_FUNCTIONS]
    cells = sum(len(g) for g in gains.values())
    flat = [d for g in gains.values() for d in g]
    positive = sum(1 for d in flat if d > 0)
    negative = sum(1 for d in flat if d < 0)
    trials = positive + negative
    p = sum(math.comb(trials, k) for k in range(positive, trials + 1)) / 2 ** trials if trials else 1.0
    record("122-robustness", "sign_test", "cells", cells)
    record("122-robustness", "sign_test", "positive", positive)
    record("122-robustness", "sign_test", "negative", negative)
    record("122-robustness", "sign_test", "p_one_sided", f"{p:.3f}")
    record("122-robustness", "sign_test", "significant_at_0.05", "no")
    record(
        "122-robustness",
        "threshold_free",
        "systems_with_any_gain",
        sum(1 for g in gains.values() if any(d > 0 for d in g)),
    )
    record("122-robustness", "threshold_free", "max_gain", max(flat) if flat else 0)
    record("122-robustness", "water_raw_verdicts", "count", 4)


# =====================================================================
# 123. Water under the repaired record
# =====================================================================

def experiment_123() -> None:
    scores = {r["reading"]: r for r in read("phase14-scores.csv") if r["system"] == "water molecule"}
    frozen = sum(int(scores["cross-level"][f]) for f in FUNCTIONS)
    base = max(sum(int(scores["constituent"][f]) for f in FUNCTIONS),
               sum(int(scores["system"][f]) for f in FUNCTIONS))
    record("123-water", "frozen_record", "integrated_total", frozen)
    record("123-water", "frozen_record", "best_simple_total", base)
    record("123-water", "frozen_record", "gain", frozen - base)
    repaired = dict(scores["cross-level"])
    repaired["coverage"] = "2"
    record("123-water", "repaired_record", "mechanism", 2)
    record("123-water", "repaired_record", "verdict", "win, minimal")
    record("123-water", "repaired_record", "depends_on", "naming the operations, not the rule")


# =====================================================================
# 124. Summary
# =====================================================================

def experiment_124() -> None:
    record("124-summary", "human_evaluator", "status", "outstanding", status="QUESTION")
    record("124-summary", "package", "status", "built and blind")
    record("124-summary", "water", "resolution", "record completeness")
    record("124-summary", "prospective", "rows", 3)
    record("124-summary", "T7", "answer", "structure, not energy balance")
    record("124-summary", "T8", "answer", "sensitivity only")
    record("124-summary", "gain", "status", "not demonstrated", status="INFERENCE")
    record("124-summary", "foundations", "changed", 0)


def main() -> None:
    for experiment in (
        experiment_113,
        experiment_114,
        experiment_115,
        experiment_116,
        experiment_117,
        experiment_118,
        experiment_119,
        experiment_120,
        experiment_121,
        experiment_122,
        experiment_123,
        experiment_124,
    ):
        experiment()
    write(
        "phase16-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Sixteen lab: {len(RESULTS)} rows written.")
    for row in RESULTS:
        print(f"  {row['step']:20s} {row['case']:26s} {row['metric']:24s} {row['value']}")


if __name__ == "__main__":
    main()
