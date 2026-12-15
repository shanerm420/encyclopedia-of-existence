#!/usr/bin/env python3
"""Phase Eleven laboratory: levels, scales and emergent organization.

Run from the repository root:

    python3 research/unified-fractoid/lab/phase11_lab.py

Writes:

    data/phase11-results.csv     the reproduced counts and the computed numbers

Standard library only. Deterministic.

Eleven experiments:

62. Levels. Six senses, their scale types and what each adds.
63. Emergence. Ten candidates, their slots and their verdicts.
64. Cross-level relations. Eleven candidates, direction and coverage.
65. Systems. Nine domains, five chains, four chain starts.
66. Scaling. Eight transformations, none of which changes the level, and the
    computed numbers: Koch dimension, Reynolds range, Kleiber factor, blocking.
67. Dimension. Eight candidates against the four tests.
68. Explanatory adequacy. Four systems and three readings.
69. Operations. Operation-as-rule against operation-as-execution.
70. DNA. Five layers, and which pair makes the sequence representational.
71. Separation. Fifteen pairs of senses, and the discordance of the two
    orderings.
72. Summary.

The lab reads the Phase Eleven tables. The ranks in the witness table are
judgments, not measurements. No result is evidence about the world.
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
RESULTS: list[dict[str, str]] = []

SENSES = ("S", "M", "O", "H", "A", "E")
SENSE_NAMES = {
    "S": "physical scale",
    "M": "mereological depth",
    "O": "organizational level",
    "H": "hierarchical level",
    "A": "abstraction level",
    "E": "emergent level",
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


# =====================================================================
# 62. Levels
# =====================================================================

def experiment_62() -> None:
    rows = read("phase11-levels.csv")
    record("62-levels", "rows", "count", len(rows))
    record("62-levels", "senses", "count", 6, status="DEFINITION")
    record("62-levels", "one_place", "yes", sum(1 for r in rows if r["one_place"] == "yes"))
    record("62-levels", "derived", "yes", sum(1 for r in rows if r["derived"] != "none"))
    for value in ("yes", "no", "claim"):
        record(
            "62-levels",
            "adds_value",
            value,
            sum(1 for r in rows if r["adds_value"] == value),
        )
    for kind, count in sorted(Counter(r["scale_type"] for r in rows).items()):
        record("62-levels", "scale_type", kind, count)
    record("62-levels", "orderings", "count", 2, status="DEFINITION")


# =====================================================================
# 63. Emergence
# =====================================================================

def experiment_63() -> None:
    rows = read("phase11-emergence.csv")
    record("63-emergence", "rows", "count", len(rows))
    for slot, count in sorted(Counter(r["slot"] for r in rows).items()):
        record("63-emergence", "slot", slot, count)
    for verdict, count in sorted(Counter(r["verdict"] for r in rows).items()):
        record("63-emergence", "verdict", verdict, count)
    record(
        "63-emergence",
        "category",
        "count",
        sum(1 for r in rows if r["slot"] == "category"),
    )
    record(
        "63-emergence",
        "rejected",
        "count",
        sum(1 for r in rows if r["verdict"] == "rejected"),
    )
    record(
        "63-emergence",
        "mechanism",
        "count",
        sum(1 for r in rows if r["verdict"] == "mechanism"),
    )


# =====================================================================
# 64. Cross-level relations
# =====================================================================

def experiment_64() -> None:
    rows = read("phase11-crosslevel.csv")
    record("64-crosslevel", "rows", "count", len(rows))
    record("64-crosslevel", "cross_level", "yes", sum(1 for r in rows if r["cross_level"] == "yes"))
    record("64-crosslevel", "cross_level", "no", sum(1 for r in rows if r["cross_level"] == "no"))
    for direction, count in sorted(Counter(r["direction"] for r in rows).items()):
        record("64-crosslevel", "direction", direction, count)
    record(
        "64-crosslevel",
        "contested",
        "count",
        sum(1 for r in rows if r["status"].startswith("CONTESTED")),
    )
    record(
        "64-crosslevel",
        "not_cross_level",
        "list",
        " ".join(r["id"] for r in rows if r["cross_level"] == "no"),
    )


# =====================================================================
# 65. Systems
# =====================================================================

def experiment_65() -> None:
    rows = read("phase11-systems.csv")
    record("65-systems", "rows", "count", len(rows))
    record(
        "65-systems",
        "chain_start",
        "yes",
        sum(1 for r in rows if r["chain_start"] == "yes"),
    )
    for chain, count in sorted(Counter(r["chain"] for r in rows).items()):
        record("65-systems", "chain", chain, count)
    for kind, count in sorted(Counter(r["composition"] for r in rows).items()):
        record("65-systems", "composition", kind, count)
    record(
        "65-systems",
        "continuous_series",
        "count",
        sum(1 for r in rows if r["chain_start"] == "no"),
    )
    record("65-systems", "chains", "count", len({r["chain"] for r in rows}))


# =====================================================================
# 66. Scaling
# =====================================================================

def experiment_66() -> None:
    rows = read("phase11-scaling.csv")
    record("66-scaling", "rows", "count", len(rows))
    record(
        "66-scaling",
        "preserves_level",
        "yes",
        sum(1 for r in rows if r["preserves_level"] == "yes"),
    )
    for kind, count in sorted(Counter(r["changes"] for r in rows).items()):
        record("66-scaling", "changes", kind, count)

    # The Koch curve: four copies at scale one third.
    koch = math.log(4) / math.log(3)
    record("66-scaling", "koch", "dimension", f"{koch:.4f}", status="MATHEMATICAL")
    record("66-scaling", "koch", "above_topological", f"{koch - 1:.4f}", status="MATHEMATICAL")

    # Reynolds number at a fixed density and viscosity, for two ends of one
    # organizational level: a bacterium and a whale.
    rho, mu = 1000.0, 1.0e-3
    re_bacterium = rho * 30.0e-6 * 1.0e-6 / mu
    re_whale = rho * 10.0 * 20.0 / mu
    record("66-scaling", "reynolds", "bacterium", f"{re_bacterium:.3g}", status="MATHEMATICAL")
    record("66-scaling", "reynolds", "whale", f"{re_whale:.3g}", status="MATHEMATICAL")
    record(
        "66-scaling",
        "reynolds",
        "log10_range",
        f"{math.log10(re_whale / re_bacterium):.2f}",
        status="MATHEMATICAL",
    )

    # Kleiber 3/4 against the surface 2/3, over a mouse to an elephant.
    mass_ratio = 5000.0 / 0.02
    three_quarters = mass_ratio ** 0.75
    two_thirds = mass_ratio ** (2.0 / 3.0)
    record("66-scaling", "kleiber", "mass_ratio", f"{mass_ratio:.3g}", status="MATHEMATICAL")
    record("66-scaling", "kleiber", "three_quarters", f"{three_quarters:.4g}", status="MATHEMATICAL")
    record("66-scaling", "kleiber", "two_thirds", f"{two_thirds:.4g}", status="MATHEMATICAL")
    record(
        "66-scaling",
        "kleiber",
        "prediction_factor",
        f"{three_quarters / two_thirds:.3f}",
        status="MATHEMATICAL",
    )

    # The blocking: eight spins to four blocks.
    preimages = 2 ** (8 - 4)
    record("66-scaling", "blocking", "preimages", preimages, status="MATHEMATICAL")
    record("66-scaling", "blocking", "bits_lost", math.log2(preimages), status="MATHEMATICAL")


# =====================================================================
# 67. Dimension
# =====================================================================

def experiment_67() -> None:
    rows = read("phase11-dimension.csv")
    record("67-dimension", "rows", "count", len(rows))
    record(
        "67-dimension",
        "verdict",
        "reject",
        sum(1 for r in rows if r["verdict"] == "reject"),
    )
    record(
        "67-dimension",
        "verdict",
        "adopt",
        sum(1 for r in rows if r["verdict"].startswith("adopt")),
    )
    record(
        "67-dimension",
        "verdict",
        "keep_separate",
        sum(1 for r in rows if r["verdict"].startswith("keep")),
    )
    record(
        "67-dimension",
        "verdict",
        "fold_in",
        sum(
            1
            for r in rows
            if r["verdict"] in {"derive", "relation register", "representation schema", "explanatory claim"}
        ),
    )
    senses = [r for r in rows if r["id"].startswith("L")]
    record(
        "67-dimension",
        "senses",
        "adds_value",
        sum(1 for r in senses if r["adds_value"].startswith("yes")),
    )
    record(
        "67-dimension",
        "senses",
        "already_covered",
        sum(1 for r in senses if r["adds_value"].startswith("no")),
    )
    record(
        "67-dimension",
        "senses",
        "adds_claim",
        sum(1 for r in senses if r["adds_value"].startswith("claim")),
    )
    record("67-dimension", "fields", "four_part", 4, status="PROPOSAL")


# =====================================================================
# 68. Explanatory adequacy
# =====================================================================

def experiment_68() -> None:
    rows = read("phase11-explanatory.csv")
    record("68-explanatory", "rows", "count", len(rows))
    record("68-explanatory", "adequate", "yes", sum(1 for r in rows if r["adequate"] == "yes"))
    record("68-explanatory", "adequate", "no", sum(1 for r in rows if r["adequate"] == "no"))
    for level in ("constituent", "system", "cross-level"):
        subset = [r for r in rows if r["reading"] == level]
        record(
            "68-explanatory",
            level,
            "adequate",
            sum(1 for r in subset if r["adequate"] == "yes"),
        )
        record("68-explanatory", level, "count", len(subset))
    for value in ("yes", "partial", "no"):
        record(
            "68-explanatory",
            "predictive",
            value,
            sum(1 for r in rows if r["predictive"] == value),
        )
    record(
        "68-explanatory",
        "single_level",
        "adequate",
        sum(
            1
            for r in rows
            if r["reading"] != "cross-level" and r["adequate"] == "yes"
        ),
    )


# =====================================================================
# 69. Operations
# =====================================================================

def experiment_69() -> None:
    rows = read("phase11-operations.csv")
    record("69-operations", "rows", "count", len(rows))
    for category, count in sorted(Counter(r["category"] for r in rows).items()):
        record("69-operations", "category", category, count)
    record(
        "69-operations",
        "occurrent",
        "count",
        sum(1 for r in rows if r["category"] == "occurrent"),
    )
    record(
        "69-operations",
        "depth_three",
        "applies_to",
        "O4 O6",
        status="DEFINITION",
    )
    record(
        "69-operations",
        "depth_three",
        "does_not_apply_to",
        "O1 O2 O3 O5",
        status="DEFINITION",
    )


# =====================================================================
# 70. DNA
# =====================================================================

def experiment_70() -> None:
    rows = read("phase11-dna.csv")
    record("70-dna", "layers", "count", len(rows))
    for category, count in sorted(Counter(r["category"] for r in rows).items()):
        record("70-dna", "category", category, count)
    record("70-dna", "disputed", "yes", sum(1 for r in rows if r["disputed"] == "yes"))
    record("70-dna", "representation", "needs", "D3 D4", status="DEFINITION")
    record("70-dna", "representation", "excludes", "D1 D2 D5", status="DEFINITION")


# =====================================================================
# 71. Separation
# =====================================================================

def experiment_71() -> None:
    rows = read("phase11-witnesses.csv")
    record("71-separation", "witnesses", "count", len(rows))
    for sense in SENSES:
        record(
            "71-separation",
            SENSE_NAMES[sense],
            "distinct_values",
            len({r[sense] for r in rows}),
        )

    pairs = 0
    separable = 0
    for i, left in enumerate(SENSES):
        for right in SENSES[i + 1 :]:
            pairs += 1
            found = False
            for a in range(len(rows)):
                for b in range(a + 1, len(rows)):
                    la, lb = rows[a][left], rows[b][left]
                    ra, rb = rows[a][right], rows[b][right]
                    if "n/a" in (la, lb, ra, rb):
                        continue
                    if la == lb and ra != rb:
                        found = True
                        break
                    if la != lb and ra == rb:
                        found = True
                        break
                if found:
                    break
            if found:
                separable += 1
    record("71-separation", "pairs", "count", pairs)
    record("71-separation", "pairs", "separable", separable)

    # The two orderings are not the same ordering: count the discordant pairs.
    discordant = 0
    concordant = 0
    comparable = 0
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            m = int(rows[a]["M"]) - int(rows[b]["M"])
            o = int(rows[a]["O"]) - int(rows[b]["O"])
            if m == 0 or o == 0:
                continue
            comparable += 1
            if (m > 0) != (o > 0):
                discordant += 1
            else:
                concordant += 1
    record("71-separation", "M_vs_O", "comparable", comparable)
    record("71-separation", "M_vs_O", "discordant", discordant)
    record("71-separation", "M_vs_O", "concordant", concordant)

    # A single level field has to choose one ordering. Count the cases where
    # the mereological rank and the organizational rank differ.
    differ = sum(1 for r in rows if r["M"] != r["O"])
    record("71-separation", "single_field", "mismatches", differ)
    record("71-separation", "single_field", "cases", len(rows))


# =====================================================================
# 72. Summary
# =====================================================================

def experiment_72() -> None:
    record("72-summary", "level", "independent_dimension", "False", status="INFERENCE")
    record("72-summary", "level", "family_of_senses", 6, status="INFERENCE")
    record("72-summary", "level", "genuine_orderings", 2, status="INFERENCE")
    record("72-summary", "level", "covered_by_existing", 3, status="INFERENCE")
    record("72-summary", "level", "adds_value", 2, status="INFERENCE")
    record("72-summary", "level", "adds_claim", 1, status="INFERENCE")
    record("72-summary", "level", "fields", 4, status="PROPOSAL")
    record("72-summary", "emergence", "is_category", "False", status="INFERENCE")
    record("72-summary", "emergence", "necessary_condition", "E1", status="INFERENCE")
    record("72-summary", "systems", "one_ladder", "False", status="OBSERVATION")
    record("72-summary", "systems", "chain_starts", 4, status="OBSERVATION")
    record("72-summary", "scaling", "level_operations", 0, status="INFERENCE")
    record("72-summary", "explanatory", "cross_level_adequate", 4, status="INFERENCE")
    record("72-summary", "explanatory", "single_level_adequate", 0, status="INFERENCE")
    record("72-summary", "operations", "readings", 2, status="INFERENCE")
    record("72-summary", "dna", "representational_layers", 2, status="INFERENCE")


def main() -> None:
    experiment_62()
    experiment_63()
    experiment_64()
    experiment_65()
    experiment_66()
    experiment_67()
    experiment_68()
    experiment_69()
    experiment_70()
    experiment_71()
    experiment_72()
    write(
        "phase11-results.csv",
        RESULTS,
        ["step", "case", "metric", "value", "status"],
    )
    print(f"Phase Eleven lab: {len(RESULTS)} rows written.")


if __name__ == "__main__":
    main()
