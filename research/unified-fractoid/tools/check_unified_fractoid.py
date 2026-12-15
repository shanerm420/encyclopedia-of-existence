#!/usr/bin/env python3
"""Reproducible checks for research/unified-fractoid.

Run from the repository root:

    python3 research/unified-fractoid/tools/check_unified_fractoid.py

Exits 0 when every check passes, 1 otherwise. It reads only. It writes nothing.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]

CLASSES = {
    "ESTABLISHED",
    "USER CONCEPT",
    "USER CONCEPT / SYNTHESIS",
    "INFERENCE",
    "PROPOSAL",
    "HYPOTHESIS",
    "QUESTION",
    "CONFLICT",
    "UNKNOWN",
}
STATUSES = {
    "RECOVERED",
    "RECOVERED as labels",
    "RECOVERED as list",
    "RECOVERED as rule",
    "NAME ONLY",
    "PROPOSED",
    "PROPOSED as project number",
    "TESTED",
    "OPEN",
    "NOT IN REPOSITORY",
    "PUBLISHED",
    "PUBLISHED as thesis",
    "CONFIRMED",
    "WORKING DEFINITION",
    "HISTORICAL",
    "CONFLICT",
}
CELL_CLASSES = {"INFERENCE", "QUESTION", "TESTED", "OBSERVATION"}
BASES = {"ESTABLISHED", "HYPOTHESIS"}

FOUNDATIONS = [
    ("SP", "Space"),
    ("TM", "Time"),
    ("MT", "Matter"),
    ("EN", "Energy"),
    ("IN", "Information"),
    ("WV", "Waves"),
]
PROCESSES = [
    ("P1", "Containment"),
    ("P2", "Exchange"),
    ("P3", "Regulation"),
    ("P4", "Observation"),
    ("P5", "Decomposition"),
    ("P6", "Generation"),
    ("P7", "Integration"),
]

failures: list[str] = []


def check(condition: bool, message: str) -> None:
    if condition:
        print(f"PASS  {message}")
    else:
        print(f"FAIL  {message}")
        failures.append(message)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


# ---------------------------------------------------------------- register

register_path = HERE / "data" / "concepts.csv"
rows = read_csv(register_path)
check(len(rows) == 272, f"concept register has 272 rows (found {len(rows)})")

ids = [row["id"] for row in rows]
check(
    ids == [f"C-{n:02d}" for n in range(1, 273)],
    "concept ids are C-01..C-272 with no gap and no duplicate",
)

bad_class = [row["id"] for row in rows if row["class"] not in CLASSES]
check(not bad_class, f"every concept class is allowed (bad: {bad_class})")

bad_status = [row["id"] for row in rows if row["register_status"] not in STATUSES]
check(not bad_status, f"every register status is allowed (bad: {bad_status})")

empty_definition = [row["id"] for row in rows if not row["definition"].strip()]
check(not empty_definition, f"no definition cell is empty (bad: {empty_definition})")

name_only_without_none = [
    row["id"]
    for row in rows
    if row["register_status"] == "NAME ONLY" and not row["definition"].startswith("NONE")
]
check(
    not name_only_without_none,
    f"every NAME ONLY row says NONE (bad: {name_only_without_none})",
)

# A confirmed framework may still have no per-item definition, so the converse
# is deliberately not required: C-14 is CONFIRMED and its definitions are absent.

for cid in ("C-03", "C-04", "C-06", "C-21", "C-22", "C-23"):
    row = next(r for r in rows if r["id"] == cid)
    check(
        row["definition"].startswith("NONE"),
        f"{cid} ({row['term']}) has no invented owner definition",
    )

owner_terms = {
    "C-02",
    "C-03",
    "C-04",
    "C-05",
    "C-07",
    "C-08",
    "C-09",
    "C-10",
    "C-11",
    "C-12",
    "C-13",
    "C-14",
    "C-15",
    "C-16",
    "C-24",
    "C-25",
}
bad_owner = [
    cid
    for cid in owner_terms
    if not next(r for r in rows if r["id"] == cid)["class"].startswith("USER CONCEPT")
]
check(not bad_owner, f"every owner term is class USER CONCEPT (bad: {bad_owner})")

# ------------------------------------------------ resolutions of 13 Dec 2026

c02 = next(row for row in rows if row["id"] == "C-02")
check(
    c02["class"] == "USER CONCEPT / SYNTHESIS",
    f"C-02 is class USER CONCEPT / SYNTHESIS (found {c02['class']})",
)
check(
    c02["register_status"] == "WORKING DEFINITION",
    f"C-02 is a WORKING DEFINITION (found {c02['register_status']})",
)
check(
    "An integrated conceptual and mathematical construct that incorporates established fractal" in c02["definition"],
    "C-02 holds the owner's Q-01 working definition",
)

for cid, label in (("C-11", "foundations"), ("C-12", "processes"), ("C-13", "cosmic cycle"), ("C-14", "principles")):
    row = next(r for r in rows if r["id"] == cid)
    check(
        row["register_status"] == "CONFIRMED",
        f"{cid} ({label}) is CONFIRMED by the owner decision (found {row['register_status']})",
    )

c67 = next(row for row in rows if row["id"] == "C-67")
check(
    c67["register_status"] == "HISTORICAL",
    f"C-67 records the committed matrix as HISTORICAL (found {c67['register_status']})",
)

c25 = next(row for row in rows if row["id"] == "C-25")
check(
    c25["register_status"] == "HISTORICAL",
    f"C-25 records the seven aspects as HISTORICAL (found {c25['register_status']})",
)

decisions_path = HERE / "data" / "decisions.csv"
decisions = read_csv(decisions_path)
check(len(decisions) == 4, f"decision log has 4 rows (found {len(decisions)})")
check(
    {row["id"] for row in decisions} == {"Q-01", "Q-03", "Q-05", "S-01"},
    "the decision log covers Q-01, Q-03, Q-05 and the scope ruling S-01",
)
check(
    all(row["status"] == "RESOLVED" for row in decisions),
    "every logged decision is RESOLVED",
)
check(
    all(row["date"] == "2026-12-13" for row in decisions),
    "every logged decision carries the 2026-12-13 date",
)
check(
    all(len(row["owner_wording"]) > 20 for row in decisions),
    "every logged decision keeps the owner's wording",
)

scope = next((row for row in decisions if row["id"] == "S-01"), None)
check(
    scope is not None and "explanatory framework" in scope["decision"],
    "S-01 records the explanatory scope of the Encyclopedia",
)
check(
    scope is not None and "established science" in scope["owner_wording"],
    "S-01 keeps the owner's test of the model",
)

c72 = next((row for row in rows if row["id"] == "C-72"), None)
check(
    c72 is not None and c72["class"] == "USER CONCEPT" and c72["register_status"] == "CONFIRMED",
    "C-72 records the scope as a confirmed owner concept",
)

c73 = next((row for row in rows if row["id"] == "C-73"), None)
check(
    c73 is not None and "nature" in c73["definition"].lower(),
    "C-73 records the model-nature boundary",
)

questions = (HERE / "G-open-questions.md").read_text(encoding="utf-8")
check("S-01" in questions, "G records the scope ruling S-01")
check("Q-33" in questions and "Q-38" in questions, "G records the Phase Three questions")
check("Q-39" in questions and "Q-46" in questions, "G records the Phase Four questions")
check("Q-47" in questions and "Q-49" in questions, "G records the audit questions")
check("Q-50" in questions and "Q-54" in questions, "G records the Phase Five questions")
check("Q-55" in questions and "Q-57" in questions, "G records the Phase Five audit questions")
check("UF-H19" in questions and "UF-H23" in questions, "G records the Phase Four hypotheses")
check("UF-H24" in questions, "G records the audit hypothesis")
check("UF-H25" in questions and "UF-H28" in questions, "G records the Phase Five hypotheses")
check("UF-H29" in questions and "UF-H31" in questions, "G records the Phase Five audit hypotheses")
check("Q-58" in questions and "Q-66" in questions, "G records the Phase Six questions")
check("UF-H32" in questions and "UF-H37" in questions, "G records the Phase Six hypotheses")
check("FALSIFIED" in questions, "G records the falsification of UF-H15")
check("Resolved decisions and scope ruling" in questions, "G records the resolved decisions section")
for qid in ("Q-01", "Q-03", "Q-05"):
    check(qid in questions, f"G keeps the provenance of {qid}")
check(
    "Blocking: nothing" in questions,
    "G states that nothing is blocking",
)

# ------------------------------------------------------------------- field

field_path = HERE / "data" / "field-42.csv"
cells = read_csv(field_path)
check(len(cells) == 42, f"field has 42 rows (found {len(cells)})")

cell_ids = [cell["cell_id"] for cell in cells]
check(len(set(cell_ids)) == 42, "every cell id is unique")

expected_pairs = {f"{f}-{p}" for f, p in product([f for f, _ in FOUNDATIONS], [p for p, _ in PROCESSES])}
actual_pairs = {f"{cell['foundation_id']}-{cell['process_id']}" for cell in cells}
check(
    actual_pairs == expected_pairs,
    f"the 6x7 grid is complete and has no duplicate pair (missing {sorted(expected_pairs - actual_pairs)}, extra {sorted(actual_pairs - expected_pairs)})",
)

for code, name in FOUNDATIONS:
    check(
        all(cell["foundation"] == name for cell in cells if cell["foundation_id"] == code),
        f"foundation {code} is always named {name}",
    )
for code, name in PROCESSES:
    check(
        all(cell["process"] == name for cell in cells if cell["process_id"] == code),
        f"process {code} is always named {name}",
    )

bad_cell_class = [cell["cell_id"] for cell in cells if cell["classification"] not in CELL_CLASSES]
check(not bad_cell_class, f"every cell classification is allowed (bad: {bad_cell_class})")

bad_basis = [cell["cell_id"] for cell in cells if cell["basis"] not in BASES]
check(not bad_basis, f"every cell basis is allowed (bad: {bad_basis})")

empty_relation = [cell["cell_id"] for cell in cells if len(cell["relation_statement"].strip()) < 20]
check(not empty_relation, f"every cell states a relation (bad: {empty_relation})")

empty_evidence = [cell["cell_id"] for cell in cells if len(cell["evidence_required"].strip()) < 20]
check(not empty_evidence, f"every cell names the evidence that would settle it (bad: {empty_evidence})")

counts = {name: sum(1 for cell in cells if cell["classification"] == name) for name in CELL_CLASSES}
check(counts["INFERENCE"] == 36, f"36 cells are INFERENCE (found {counts['INFERENCE']})")
check(counts["QUESTION"] == 6, f"6 cells are QUESTION (found {counts['QUESTION']})")
check(counts["TESTED"] == 0, f"0 cells are TESTED (found {counts['TESTED']})")
check(counts["OBSERVATION"] == 0, f"0 cells are OBSERVATION (found {counts['OBSERVATION']})")

# ---------------------------------------------------------------- arithmetic

check(6 + 7 == 13, "6 + 7 = 13")
check(6 * 7 == 42, "6 x 7 = 42")
check(7 * 13 == 91, "7 x 13 = 91")
check(4 * 91 + 1 == 365, "4 x 91 + 1 = 365")
check(13 * 13 == 169, "13 x 13 = 169")
check(13 * 42 == 546, "13 x 42 = 546")
check(42 + 49 == 91, "42 + 49 = 91, so 91 = 7 x (6 + 7)")
check(13 * 28 == 364, "13 x 28 = 364, the same fact as 4 x 91 and 7 x 52")
check(13 ** 2 + 14 ** 2 == 365, "13^2 + 14^2 = 365")
check(6 * 7 * 13 == 546, "6 x 7 x 13 = 546 = lcm(42, 91)")

# ------------------------------------------------------- source is untouched

legacy_matrix = ROOT / "integration" / "04-matrix-42.csv"
if legacy_matrix.exists():
    legacy_rows = read_csv(legacy_matrix)
    legacy_text = legacy_matrix.read_text(encoding="utf-8")
    legacy_header = legacy_text.splitlines()[0].lower()
    check(len(legacy_rows) == 42, f"the committed legacy matrix still has 42 rows (found {len(legacy_rows)})")
    check(
        "dimension" in legacy_header or "aspect" in legacy_header,
        "the committed legacy matrix still has its own dimension column",
    )
    check(
        "FD-07" in legacy_text,
        "the committed legacy matrix still carries its seventh dimension slot (FD-07)",
    )
else:
    check(False, "the committed legacy matrix is missing")

fractoid_record = ROOT / "src" / "framework" / "fractoid.md"
if fractoid_record.exists():
    text = fractoid_record.read_text(encoding="utf-8")
    check("UNRESOLVED SOURCE" in text, "the Fractoid source record is still marked UNRESOLVED SOURCE")
    check("definition" not in text.lower() or "A definition" in text, "the Fractoid record still records the definition as absent")
else:
    check(False, "the Fractoid source record is missing")

principality_register = ROOT / "registry" / "principalities.json"
if principality_register.exists():
    text = principality_register.read_text(encoding="utf-8")
    check('"named": 13' in text, "the principality register still reports 13 named")
    check('"defined": 0' in text, "the principality register still reports 0 defined")
else:
    check(False, "the principality register is missing")

# --------------------------------------------------------------- lab results

lab_path = HERE / "data" / "lab-results.csv"
check(lab_path.exists(), "the lab results file exists")
lab = read_csv(lab_path) if lab_path.exists() else []
check(len(lab) >= 40, f"the lab results file has at least 40 rows (found {len(lab)})")


def lab_value(experiment: str, case: str, metric: str) -> str | None:
    for row in lab:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


lab_experiments = {row["experiment"] for row in lab}
check(
    {"1-two-scale", "2-dimension", "3-process", "4-meta",
     "5-unification", "6-composition", "7-generation", "8-transcendence", "9-existence"}
    <= lab_experiments,
    f"the nine experiments are present (found {sorted(lab_experiments)})",
)

for case, metric, expected in (
    ("A free composition, identity labels", "structural", "pass"),
    ("A free composition, identity labels", "operational", "pass"),
    ("A free composition, identity labels", "generative", "pass"),
    ("B free composition, scale-dependent labels", "generative", "fail"),
    ("C identifying composition", "operational", "pass"),
    ("D twisted port wiring", "structural", "fail"),
):
    check(
        lab_value("1-two-scale", case, metric) == expected,
        f"case '{case}' {metric} is {expected} (found {lab_value('1-two-scale', case, metric)})",
    )

check(
    lab_value("1-two-scale", "witnesses", "operational_without_structural") == "0",
    "no case was found with operational invariance and no structural invariance",
)

dimensions = []
for h in ("0.2", "0.4", "0.6", "0.8", "1.0"):
    value = lab_value("2-dimension", f"H={h}", "two_minus_hurst")
    if value is not None:
        dimensions.append(float(value))
check(
    len(dimensions) == 5 and all(dimensions[i] > dimensions[i + 1] for i in range(4)),
    f"measured dimension falls monotonically as H rises (found {dimensions})",
)
check(
    dimensions and 1.0 < dimensions[-1] < 1.2,
    f"the boundary case is within 0.2 of D = 1 (found {dimensions[-1] if dimensions else 'none'})",
)

check(
    lab_value("3-process", "unsound decomposition", "found") == "None",
    "the unsound decomposition fails to find an artifact that exists",
)
check(
    lab_value("3-process", "cycle 2 unconstrained", "preserves_cycle_1") == "False",
    "the second cycle does not preserve the first cycle's verified property",
)
check(
    lab_value("4-meta", "level 0 under m0", "certificate_accepted") == "True",
    "the level 0 rule set is certified under m0",
)
check(
    lab_value("4-meta", "self-certification", "possible_at_same_level") == "False",
    "self-certification of a measure change fails",
)

model_doc = (HERE / "I-two-scale-model.md").read_text(encoding="utf-8")
check("correction" in model_doc.lower(), "I records the correction of the earlier dimension inference")
check("Mauldin" in model_doc, "I cites the exact result behind the boundary case")
check("D = D_T" in model_doc, "I states the attainable D = D_T case")
check("What the Unified Fractoid actually does" in model_doc, "I states behaviour, not resemblance")

readme = (HERE / "README.md").read_text(encoding="utf-8")
check("not a repository" in readme, "README states the explanatory scope")
check("does not assume that a mechanism invented here" in readme, "README states the model-nature boundary")

phase_two = (HERE / "J-phase-two.md").read_text(encoding="utf-8")
check("Unification" in phase_two, "J records the unification test")
check("order-refining" in phase_two, "J states the transcendence boundary")
check("invariant under" in phase_two, "J states the generative criterion")
check("withdrawn" in phase_two, "J records the correction of case C")
check("established science are the tests" in phase_two, "J states the model-nature boundary")

check(
    lab_value("5-unification", "summary", "distinct_profiles") == "8",
    "all eight invariance profiles are realized in one record",
)
check(
    lab_value("5-unification", "summary", "all_eight_realized") == "True",
    "the invariance projection is surjective",
)
for law, expected in (("disjoint", "111"), ("ports", "111"), ("cores", "101"), ("identify", "111")):
    check(
        lab_value("6-composition", law, "profile") == expected,
        f"composition '{law}' gives profile {expected} (found {lab_value('6-composition', law, 'profile')})",
    )
check(
    lab_value("6-composition", "mixed pair", "matches_originals") == "False",
    "a sound part does not repair a defective part",
)
check(
    lab_value("7-generation", "no adjacent 1s", "one_shot_false_accepts") == "3",
    "one check accepts three chains that break on the next step",
)
check(
    lab_value("7-generation", "even parity", "one_shot_false_accepts") == "0",
    "an invariant property needs no re-check",
)
check(
    lab_value("8-transcendence", "conservative changes", "transfer_is_complete") == "True",
    "every conservative measure change transfers the certificate",
)
check(
    lab_value("9-existence", "totals", "all_three_strict") == "2",
    "two transitions pass all three invariances",
)
check(
    lab_value("9-existence", "totals", "conjunction_is_stable") == "True",
    "the all-three set is stable under the criterion change",
)
check(
    lab_value("9-existence", "totals", "structural") == "12",
    "weak structural invariance passes all twelve transitions",
)

# ------------------------------------------------------- phase three results

p3_path = HERE / "data" / "phase3-results.csv"
check(p3_path.exists(), "the Phase Three results file exists")
p3 = read_csv(p3_path) if p3_path.exists() else []
check(len(p3) == 64, f"Phase Three results have 64 rows (found {len(p3)})")


def p3_value(experiment: str, case: str, metric: str) -> str | None:
    for row in p3:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("10-fibration", "summary", "weak_pass", "5"),
    ("10-fibration", "summary", "strong_pass", "3"),
    ("10-fibration", "summary", "covering_pass", "2"),
    ("11-generation", "all maps and properties", "pairs", "4096"),
    ("11-generation", "all maps and properties", "invariant_pairs", "1584"),
    ("11-generation", "all maps and properties", "sound_iff_invariant", "True"),
    ("12-composition", "port coupling, unconstrained environment", "invariant", "False"),
    ("12-composition", "interior coupling, A writes B", "invariant", "False"),
    ("13-certification", "measure pairs", "conservative", "540"),
    ("13-certification", "measure pairs", "conservative_transfer", "540"),
    ("13-certification", "measure pairs", "radical_transfer", "1498"),
    ("13-certification", "finite self-check", "every_map_decided", "True"),
    ("13-certification", "radical chain", "fresh_checks", "3"),
):
    check(
        p3_value(experiment, case, metric) == expected,
        f"Phase Three {experiment} {case} {metric} is {expected} (found {p3_value(experiment, case, metric)})",
    )

check(
    p3_value("10-fibration", "spurious edge", "fibration_failures") == "1",
    "a refined edge with no coarse image counts as a fibration failure",
)
check(
    p3_value("11-generation", "all maps and properties", "first_step_false_accepts_total") == "3072",
    "the first-step false-accept total is recorded under its exact name",
)

matrix = read_csv(HERE / "data" / "validation-matrix.csv")
check(len(matrix) == 20, f"external validation matrix has 20 rows (found {len(matrix)})")
check(
    sum(1 for row in matrix if row["all_three"] == "yes") == 4,
    "four external examples pass all three under the strong criterion",
)
check(
    sum(1 for row in matrix if row["S_fibration"] == "pass") == 4,
    "four external examples pass the fibration test",
)
check(
    sum(1 for row in matrix if row["S_weak"] == "pass") == 18,
    "eighteen external examples pass the weak quotient test",
)
check(
    sum(1 for row in matrix if row["mapping"] == "analogical") == 7,
    "seven external mappings are analogical",
)

for column, verdict, expected in (
    ("S_weak", "pass", 18), ("S_weak", "partial", 1), ("S_weak", "fail", 1),
    ("S_fibration", "pass", 4), ("S_fibration", "partial", 4), ("S_fibration", "fail", 12),
    ("S_covering", "pass", 4), ("S_covering", "fail", 16),
    ("O", "pass", 9), ("O", "partial", 3), ("O", "fail", 8),
    ("G", "pass", 12), ("G", "partial", 6), ("G", "fail", 2),
):
    count = sum(1 for row in matrix if row[column] == verdict)
    check(count == expected, f"matrix {column} {verdict} is {expected} (found {count})")

transitions = read_csv(HERE / "data" / "transitions-v2.csv")
check(len(transitions) == 20, f"transition table has 20 rows (found {len(transitions)})")
check(
    sum(1 for row in transitions if row["all_three"] == "yes") == 3,
    "three transitions pass all three under the strong criterion",
)
check(
    sum(1 for row in transitions if row["S_fibration"] == "pass") == 3,
    "three transitions pass the fibration test",
)
check(
    sum(1 for row in transitions if row["S_weak"] == "pass") == 19,
    "nineteen transitions pass the weak quotient test",
)
check(
    sum(1 for row in transitions if row["mapping"] == "analogical") == 13,
    "thirteen transition mappings are analogical",
)
check(
    all(len(row.get("undetermined", "")) > 10 for row in transitions),
    "every transition records what cannot be determined",
)

for column, verdict, expected in (
    ("S_fibration", "pass", 3), ("S_fibration", "partial", 3), ("S_fibration", "fail", 14),
    ("S_covering", "pass", 3), ("S_covering", "fail", 17),
    ("O", "pass", 8), ("O", "partial", 2), ("O", "fail", 10),
    ("G", "pass", 7), ("G", "partial", 6), ("G", "fail", 7),
):
    count = sum(1 for row in transitions if row[column] == verdict)
    check(count == expected, f"transitions {column} {verdict} is {expected} (found {count})")

audit = read_csv(HERE / "data" / "definition-audit.csv")
check(len(audit) == 20, f"definition audit has 20 rows (found {len(audit)})")
check(
    sum(1 for row in audit if row["status"] == "REVISED") == 6,
    "six definitions were revised in Phase Three",
)
check(
    all(len(row["distinction"]) > 10 for row in audit),
    "every audit row states a distinction",
)

FINDING_CLASSES = {
    "ESTABLISHED", "TESTED", "OBSERVATION", "INFERENCE", "HYPOTHESIS", "OPEN QUESTION",
}
for label, table in (
    ("external matrix", matrix),
    ("transition table", transitions),
    ("definition audit", audit),
):
    check(
        all(row.get("class") in FINDING_CLASSES for row in table),
        f"{label} carries the six-class label",
    )

for cid in ("C-74", "C-75"):
    row = next((r for r in rows if r["id"] == cid), None)
    check(row is not None, f"{cid} exists in the register")
    check(
        row is not None and row["register_status"] == "TESTED",
        f"{cid} is TESTED (found {row['register_status'] if row else 'missing'})",
    )

for cid in ("C-76", "C-77", "C-78"):
    row = next((r for r in rows if r["id"] == cid), None)
    check(row is not None, f"{cid} exists in the register")
    check(
        row is not None and row["register_status"] == "PROPOSED",
        f"{cid} is PROPOSED (found {row['register_status'] if row else 'missing'})",
    )

for cid, expected in (
    ("C-79", "PROPOSED"), ("C-80", "PUBLISHED"), ("C-81", "PROPOSED"),
    ("C-82", "PROPOSED"), ("C-83", "PUBLISHED"), ("C-84", "PUBLISHED"),
    ("C-85", "PUBLISHED"), ("C-86", "PUBLISHED"), ("C-87", "PROPOSED"),
    ("C-88", "PROPOSED"), ("C-89", "PUBLISHED"), ("C-90", "PUBLISHED"),
    ("C-91", "PUBLISHED"), ("C-92", "PUBLISHED"), ("C-93", "TESTED"),
    ("C-94", "PUBLISHED"), ("C-95", "TESTED"), ("C-96", "PROPOSED"),
    ("C-97", "PROPOSED"), ("C-98", "TESTED"), ("C-99", "PROPOSED"),
    ("C-100", "PROPOSED"), ("C-101", "PROPOSED"), ("C-102", "PROPOSED"),
    ("C-103", "TESTED"), ("C-104", "PROPOSED"), ("C-105", "TESTED"),
    ("C-106", "TESTED"), ("C-107", "PROPOSED"), ("C-108", "PROPOSED"),
    ("C-109", "PROPOSED"), ("C-110", "TESTED"), ("C-111", "PROPOSED"),
    ("C-112", "PROPOSED"), ("C-113", "PROPOSED"),
):
    row = next((r for r in rows if r["id"] == cid), None)
    check(row is not None, f"{cid} exists in the register")
    check(
        row is not None and row["register_status"] == expected,
        f"{cid} is {expected} (found {row['register_status'] if row else 'missing'})",
    )

for cid in ("C-68", "C-69", "C-70"):
    row = next((r for r in rows if r["id"] == cid), None)
    check(
        row is not None and "Relative to" in row["definition"],
        f"{cid} names its refinement and law",
    )

phase3_doc = (HERE / "K-phase-three.md").read_text(encoding="utf-8")
check("4 of 20" in phase3_doc, "K states the external full-profile count")
check("19 of 20" in phase3_doc, "K states the weak structural count")
check("3 of 20" in phase3_doc, "K states the transition full-profile count")
proof_doc = (HERE / "L-formal-proofs.md").read_text(encoding="utf-8")
check("Theorem 1" in proof_doc, "L states the generative theorem")
check("Gödel" in proof_doc, "L records the incompleteness limit")
check("Proposition 5" in proof_doc, "L states the gluing proposition")
check("233 files" in readme, "README records the audited file count")
check("272 concepts" in readme, "README records the audited concept count")
check("at least eight distinguished operations" in readme, "README qualifies the coarse-graining count")
check("Weak structural invariance" in readme, "README qualifies the weak test")
check("forward invariant" in phase_two, "J states the forward-invariance criterion")
check("19 of 20 transitions" in proof_doc, "L records the corrected weak transition count")
check("3 of 20 pass" in proof_doc, "L records the corrected covering count")
check(
    "`G` passes 12, is partial in 6 and fails 2" in phase3_doc,
    "K records the corrected G tally",
)
audit_doc = HERE / "M-phase-three-audit.md"
check(audit_doc.exists(), "the Phase Three audit record exists")
check(
    "Phase Four" in audit_doc.read_text(encoding="utf-8"),
    "the audit record states the Phase Four gate",
)

for cid, term in (
    ("C-68", "Structural invariance"),
    ("C-69", "Operational invariance"),
    ("C-70", "Generative invariance"),
    ("C-71", "Invariance profile"),
):
    row = next((r for r in rows if r["id"] == cid), None)
    check(row is not None and row["term"] == term, f"{cid} records {term}")
    check(
        row is not None and row["register_status"] == "TESTED",
        f"{cid} is TESTED (found {row['register_status'] if row else 'missing'})",
    )

# ------------------------------------------------------- phase four record

p4_doc = HERE / "N-phase-four.md"
protocol_doc = HERE / "O-mapping-protocol.md"
check(p4_doc.exists(), "the Phase Four record exists")
check(protocol_doc.exists(), "the Phase Four mapping protocol exists")
p4_text = p4_doc.read_text(encoding="utf-8")
protocol_text = protocol_doc.read_text(encoding="utf-8")
for phrase in (
    "not applicable",
    "0.2525",
    "0.2475",
    "0.2184",
    "0.2725",
    "13,228",
    "0.828727",
    "seven failure types",
    "incidence graph",
    "representation limitation",
    "architecture-dependent",
    "five outcomes",
    "multi-operation",
):
    check(phrase in p4_text, f"N states {phrase!r}")
for phrase in (
    "ten fields",
    "five gates",
    "physical scale",
    "organisational level",
    "f6a",
    "f6b",
    "not applicable",
    "unknown",
):
    check(phrase in protocol_text.lower(), f"O states {phrase!r}")

p4 = read_csv(HERE / "data" / "phase4-results.csv")
check(len(p4) == 73, f"Phase Four results have 73 rows (found {len(p4)})")


def p4_value(experiment: str, case: str, metric: str) -> str | None:
    for row in p4:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("14-crystal", "ideal", "covering_failures", "0"),
    ("14-crystal", "one vacancy", "covering_failures", "2"),
    ("14-crystal", "one vacancy", "failure_is_local", "True"),
    ("14-crystal", "supercell choice", "supercell_is_relabelling", "True"),
    ("14-crystal", "grain boundary", "mismatched_edges", "2"),
    ("15-polymer", "quotient", "failures_per_chain", "1"),
    ("15-polymer", "end join", "operational_invariance", "True"),
    ("15-polymer", "interior join", "operational_invariance", "False"),
    ("15-polymer", "profile", "generation_is_join_with_monomer", "True"),
    ("16-bundle", "flat n=100", "strength", "0.2525"),
    ("16-bundle", "flat n=100", "emergence_gap", "0.2475"),
    ("16-bundle", "two-level 10x10", "hierarchical_strength", "0.2525"),
    ("16-bundle", "two-level 10x10", "flat_strength", "0.2525"),
    ("16-bundle", "two-level 10x10", "consecutive_hierarchy_equals_flat", "True"),
    ("17-lumpability", "enumeration", "pairs", "70000"),
    ("17-lumpability", "enumeration", "exact_pairs", "13228"),
    ("17-lumpability", "enumeration", "exact_fraction", "0.188971"),
    ("18-decimation", "configurations", "preimages_per_coarse", "16"),
    ("18-decimation", "configurations", "blocking_invertible", "False"),
    ("18-decimation", "coupling flow", "injective_on_K_ge_0", "True"),
    ("18-decimation", "coupling flow", "inverse_at_K_prime_half", "0.828727"),
    ("18-decimation", "coupling flow", "forward_of_inverse", "0.5"),
    ("18-decimation", "fixed points", "finite_fixed_point", "0.0"),
    ("18-decimation", "tangent map", "tanh_RR_equals_tanh_fourth", "True"),
):
    check(
        p4_value(experiment, case, metric) == expected,
        f"Phase Four {experiment} {case} {metric} is {expected} "
        f"(found {p4_value(experiment, case, metric)})",
    )


def p4_status(experiment: str, case: str, metric: str) -> str | None:
    for row in p4:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["status"]
    return None


for experiment, case, metric, expected in (
    ("14-crystal", "supercell choice", "supercell_is_relabelling", "DEFINITION"),
    ("15-polymer", "profile", "generation_is_join_with_monomer", "DEFINITION"),
    ("18-decimation", "tangent map", "tanh_RR_equals_tanh_fourth", "DERIVED"),
):
    check(
        p4_status(experiment, case, metric) == expected,
        f"Phase Four {experiment} {case} {metric} has status {expected}",
    )
check(
    p4_value("16-bundle", "two-level 10x10", "hierarchy_is_automatically_emergent") is None,
    "the withdrawn universal negative is absent from the Phase Four results",
)

cases4 = read_csv(HERE / "data" / "phase4-cases.csv")
check(len(cases4) == 3, f"Phase Four cases have 3 rows (found {len(cases4)})")
check(
    [row["id"] for row in cases4] == ["P4-A", "P4-B", "P4-C"],
    "the three Phase Four cases are P4-A, P4-B and P4-C",
)
check(
    all(row["class"] == "OBSERVATION" for row in cases4),
    "every Phase Four case verdict is OBSERVATION",
)
check(
    next(row for row in cases4 if row["id"] == "P4-C")["S_fibration"] == "not_applicable",
    "bone is recorded as not applicable for S*, not as a failed test",
)
check("limitation" in cases4[0], "the cases table records the representation limit")
check(
    "multi-operation" in next(row for row in cases4 if row["id"] == "P4-C")["evidence_limit"],
    "the bone case states that a multi-operation model is untested",
)

inv4 = read_csv(HERE / "data" / "phase4-invariances.csv")
check(len(inv4) == 9, f"the Phase Four invariance table has 9 rows (found {len(inv4)})")
for verdict, expected in (("pass", 4), ("partial", 3), ("not_applicable", 2)):
    count = sum(1 for row in inv4 if row["verdict"] == verdict)
    check(count == expected, f"Phase Four invariance {verdict} is {expected} (found {count})")
check(
    "multi-operation" in next(row for row in inv4 if row["id"] == "I4-C1")["conditional_on"],
    "the bone S* verdict is qualified by the untested multi-operation model",
)

cg = read_csv(HERE / "data" / "phase4-coarsegraining.csv")
check(len(cg) == 8, f"the coarse-graining table has 8 rows (found {len(cg)})")
check(
    len({row["operation"] for row in cg}) == 8,
    "the eight coarse-graining operations are distinct",
)
check("basis" in cg[0], "the coarse-graining table records the basis of each row")
check(
    {row["basis"] for row in cg}
    == {"theorem", "enumerated", "model", "limit", "fit", "truncation", "inference"},
    "the coarse-graining rows record their basis",
)

counter = read_csv(HERE / "data" / "phase4-counterexamples.csv")
check(len(counter) == 12, f"the counterexample table has 12 rows (found {len(counter)})")
failure_types = {row["failure_type"] for row in counter}
check(
    failure_types
    == {"boundary", "defect", "interface", "regime", "emergence", "representation", "domain"},
    f"the seven failure types are all present (found {sorted(failure_types)})",
)
check("secondary_type" in counter[0], "the counterexample table records overlapping types")
check("science" in counter[0], "the counterexample table records the source science")
check(
    all(row["class"] in {"TESTED", "OBSERVATION"} for row in counter),
    "no counterexample mapping verdict is classed ESTABLISHED",
)
check(
    "one-dimensional" in next(row for row in counter if row["id"] == "X-1")["scope"],
    "the vacancy count is qualified as one-dimensional",
)

for label, table in (
    ("Phase Four cases", cases4),
    ("Phase Four invariances", inv4),
    ("coarse-graining table", cg),
    ("counterexample table", counter),
):
    check(
        all(row.get("class") in FINDING_CLASSES for row in table),
        f"{label} carries a six-class label",
    )

# ------------------------------------------------------- phase four audit

p_audit = HERE / "P-phase-four-audit.md"
check(p_audit.exists(), "the Phase Four audit record exists")
p_text = p_audit.read_text(encoding="utf-8")
for phrase in (
    "M1",
    "M10",
    "representation limitation",
    "five outcomes",
    "random partitions",
    "0.218386",
    "0.2725",
):
    check(phrase in p_text, f"P states {phrase!r}")

audit_rows = read_csv(HERE / "data" / "phase4-audit.csv")
check(len(audit_rows) == 18, f"the audit table has 18 rows (found {len(audit_rows)})")
check(
    sum(1 for row in audit_rows if row["severity"] == "major") == 10,
    "the audit table has 10 major findings",
)
check(
    sum(1 for row in audit_rows if row["severity"] == "minor") == 8,
    "the audit table has 8 minor findings",
)
check(
    all(row["class"] in FINDING_CLASSES for row in audit_rows),
    "every audit finding carries a six-class label",
)

a4 = read_csv(HERE / "data" / "phase4-audit-results.csv")
check(len(a4) == 41, f"the audit results have 41 rows (found {len(a4)})")


def a4_value(experiment: str, case: str, metric: str) -> str | None:
    for row in a4:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("A1-crystal", "ideal", "covering_failures", "0"),
    ("A1-crystal", "one vacancy", "covering_failures", "2"),
    ("A2-polymer", "quotient", "terminal_failures", "126"),
    ("A2-polymer", "end join", "commuting_pairs", "16129"),
    ("A2-polymer", "interior join", "commuting_pairs", "1260"),
    ("A3-bundle", "flat n=100", "strength", "0.2525"),
    ("A3-bundle", "consecutive 10x10", "strength", "0.2525"),
    ("A3-bundle", "random 1000", "mean", "0.218386"),
    ("A3-bundle", "random 1000", "min", "0.16695"),
    ("A3-bundle", "random 1000", "max", "0.2725"),
    ("A3-bundle", "random 1000", "equals_flat_in_every_case", "False"),
    ("A4-lumpability", "enumeration", "pairs", "70000"),
    ("A4-lumpability", "enumeration", "exact_pairs", "13228"),
    ("A4-lumpability", "enumeration", "exact_fraction", "0.188971"),
    ("A5-ising", "configurations", "preimages_per_coarse", "16"),
    ("A5-ising", "coupling flow", "inverse_at_K_prime_half", "0.828727"),
    ("A5-ising", "tangent map", "tanh_RR_equals_tanh_fourth", "True"),
):
    check(
        a4_value(experiment, case, metric) == expected,
        f"Audit {experiment} {case} {metric} is {expected} "
        f"(found {a4_value(experiment, case, metric)})",
    )

# ------------------------------------------------------- phase five record

q5_doc = HERE / "Q-phase-five.md"
check(q5_doc.exists(), "the Phase Five record exists")
q5_text = q5_doc.read_text(encoding="utf-8")
for phrase in (
    "six slots",
    "composition topology",
    "0.166667",
    "0.5",
    "No global verdict",
    "Framework A",
    "not applicable",
    "representation rule",
    "Per-slot representation",
    "Cell evidence",
    "384",
    "24 hits",
):
    check(phrase in q5_text, f"Q states {phrase!r}")

slots5 = read_csv(HERE / "data" / "phase5-slots.csv")
check(len(slots5) == 6, f"the slot table has 6 rows (found {len(slots5)})")
check(
    [row["id"] for row in slots5] == [f"A{n}" for n in range(1, 7)],
    "the six slots are A1..A6",
)
check(
    all(row["class"] == "PROPOSAL" for row in slots5),
    "the six-slot schema is recorded as a proposal",
)
check(
    sum(1 for row in slots5 if row["outcome_kind"] == "descriptive") == 3
    and sum(1 for row in slots5 if row["outcome_kind"] == "testable") == 3,
    "the six slots record three descriptive and three testable outcomes",
)

systems5 = read_csv(HERE / "data" / "phase5-systems.csv")
check(len(systems5) == 7, f"the system crosswalk has 7 rows (found {len(systems5)})")
slot_columns = [
    "A1_exists",
    "A2_relates",
    "A3_forms",
    "A4_operates",
    "A5_transforms",
    "A6_emerges",
]
check(
    all(all(row[col].strip() for col in slot_columns) for row in systems5),
    "every system has all six slots filled",
)
check(
    all(len(row["profile"].split()) == 6 for row in systems5),
    "every profile has six outcomes",
)
check(
    all(set(row["profile"].split()) <= {"1", "0", "p", "n", "?"} for row in systems5),
    "every profile uses the five outcome tokens",
)
check(
    all(row["representation"] in {"single", "multi"} for row in systems5),
    "every system declares a single or multi representation",
)
check(
    all(row["class"] in {"OBSERVATION", "TESTED"} for row in systems5),
    "every system entry is OBSERVATION or TESTED",
)
check(
    all(row["boundary"].strip() for row in systems5),
    "every system declares a boundary",
)
check(
    all(row["observer"].strip() and row["verification"].strip() for row in systems5),
    "every system declares an observer and a verification",
)
check(
    all(len(row["rep_profile"].split()) == 6 for row in systems5),
    "every system has a six-token representation profile",
)
check(
    all(set(row["rep_profile"].split()) <= {"s", "f", "i", "u", "-"} for row in systems5),
    "every representation profile uses the five allowed tokens",
)

p5 = read_csv(HERE / "data" / "phase5-results.csv")
check(len(p5) == 55, f"Phase Five results have 55 rows (found {len(p5)})")


def p5_value(experiment: str, case: str, metric: str) -> str | None:
    for row in p5:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("19-multi-operation", "schedule", "final_state", "(90, 100, 0, 4)"),
    ("19-multi-operation", "single operations", "reaching_final", "0"),
    ("19-multi-operation", "subsets", "reaching_final", "1"),
    ("19-multi-operation", "subsets", "minimal_size", "4"),
    ("19-multi-operation", "order", "pairs_checked", "2000"),
    ("19-multi-operation", "order", "violations", "0"),
    ("19-multi-operation", "protocol", "multi_G", "partial"),
    ("19-multi-operation", "protocol", "all_three_applicable", "False"),
    ("19-multi-operation", "protocol", "representation_limit_reduced", "True"),
    ("20-topology", "partitions", "count", "203"),
    ("20-topology", "flat", "strength", "0.291667"),
    ("20-topology", "partitions", "min_strength", "0.166667"),
    ("20-topology", "partitions", "max_strength", "0.5"),
    ("20-topology", "partitions", "equal_to_flat", "36"),
    ("20-topology", "partitions", "below_flat", "74"),
    ("20-topology", "partitions", "above_flat", "93"),
    ("20-topology", "partitions", "direction_not_fixed", "True"),
    ("20-topology", "control", "topology_changes_strength", "True"),
    ("21-architecture", "systems", "count", "7"),
    ("21-architecture", "cells", "filled", "42"),
    ("21-architecture", "representation", "single", "4"),
    ("21-architecture", "representation", "multi", "3"),
    ("21-architecture", "profile", "partial_cells", "12"),
    ("21-architecture", "profile", "not_applicable_cells", "2"),
    ("21-architecture", "record", "plurality", "True"),
):
    check(
        p5_value(experiment, case, metric) == expected,
        f"Phase Five {experiment} {case} {metric} is {expected} "
        f"(found {p5_value(experiment, case, metric)})",
    )

check(
    all(row["status"] in {"TESTED", "DEFINITION", "DERIVED"} for row in p5),
    "every Phase Five lab row has a valid status",
)


def p5_status(experiment: str, case: str, metric: str) -> str | None:
    for row in p5:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["status"]
    return None


check(
    p5_status("19-multi-operation", "protocol", "multi_G") == "DEFINITION",
    "the multi-map verdict is recorded as a definition",
)
check(
    p5_status("19-multi-operation", "order", "violations") == "DERIVED",
    "the monotone order check is recorded as derived",
)
check(
    p5_value("19-multi-operation", "subsets", "minimal_subset")
    == "self-assembly; mineralisation; apposition; remodelling",
    "the minimal subset records the applied order, not a sorted list",
)

# ------------------------------------------------------- phase five audit

r_doc = HERE / "R-phase-five-audit.md"
check(r_doc.exists(), "the Phase Five audit record exists")
r_text = r_doc.read_text(encoding="utf-8")
for phrase in (
    "M1",
    "M10",
    "per-slot",
    "cell evidence",
    "0.333333",
    "384",
    "24 hits",
    "Framework A",
    "not merged",
):
    check(phrase in r_text, f"R states {phrase!r}")

a5 = read_csv(HERE / "data" / "phase5-audit.csv")
check(len(a5) == 15, f"the Phase Five audit table has 15 rows (found {len(a5)})")
check(
    sum(1 for row in a5 if row["severity"] == "major") == 10,
    "the Phase Five audit table has 10 major findings",
)
check(
    sum(1 for row in a5 if row["severity"] == "minor") == 5,
    "the Phase Five audit table has 5 minor findings",
)
check(
    all(row["class"] in FINDING_CLASSES for row in a5),
    "every Phase Five audit finding carries a six-class label",
)

a5r = read_csv(HERE / "data" / "phase5-audit-results.csv")
check(len(a5r) == 49, f"the Phase Five audit results have 49 rows (found {len(a5r)})")


def a5_value(experiment: str, case: str, metric: str) -> str | None:
    for row in a5r:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("A6-cells", "cells", "rows", "42"),
    ("A6-cells", "cells", "sourced", "42"),
    ("A6-cells", "classes", "established", "12"),
    ("A6-cells", "classes", "tested", "21"),
    ("A6-cells", "classes", "observation", "4"),
    ("A6-cells", "classes", "inference", "3"),
    ("A6-cells", "classes", "hypothesis", "2"),
    ("A6-cells", "confidence", "high", "32"),
    ("A6-cells", "confidence", "medium", "5"),
    ("A6-cells", "confidence", "low", "5"),
    ("A7-topology", "partitions", "count", "203"),
    ("A7-topology", "flat", "strength", "0.291667"),
    ("A7-topology", "partitions", "equal_to_flat", "36"),
    ("A7-topology", "partitions", "below_flat", "74"),
    ("A7-topology", "partitions", "above_flat", "93"),
    ("A7-topology", "groups", "block_size_groups", "11"),
    ("A7-topology", "groups", "varying_groups", "9"),
    ("A7-topology", "groups", "widest_range", "0.333333"),
    ("A7-topology", "control", "topology_matters_beyond_size", "True"),
    ("A8-bone", "sequences", "tested", "64"),
    ("A8-bone", "rounds", "tested", "6"),
    ("A8-bone", "runs", "total", "384"),
    ("A8-bone", "hits", "count", "24"),
    ("A8-bone", "hits", "sizes", "4"),
    ("A8-bone", "hits", "rounds", "3"),
    ("A8-bone", "hits", "smaller_subset_hits", "0"),
    ("A8-bone", "claim", "all_four_required", "True"),
    ("A8-bone", "order", "status", "DERIVED"),
    ("A9-representation", "systems", "count", "7"),
    ("A9-representation", "profile", "tokens", "42"),
    ("A9-representation", "profile", "single_tokens", "29"),
    ("A9-representation", "profile", "family_tokens", "8"),
    ("A9-representation", "profile", "interaction_tokens", "3"),
    ("A9-representation", "profile", "unknown_tokens", "0"),
    ("A9-representation", "profile", "not_applicable_tokens", "2"),
    ("A9-representation", "systems", "single", "4"),
    ("A9-representation", "systems", "multi", "3"),
):
    check(
        a5_value(experiment, case, metric) == expected,
        f"Phase Five audit {experiment} {case} {metric} is {expected} "
        f"(found {a5_value(experiment, case, metric)})",
    )

cells5 = read_csv(HERE / "data" / "phase5-cell-evidence.csv")
check(len(cells5) == 42, f"the cell evidence has 42 rows (found {len(cells5)})")
cell_pairs = {(row["system"], row["slot"]) for row in cells5}
expected_pairs = {(f"S{s}", f"A{a}") for s in range(1, 8) for a in range(1, 7)}
check(cell_pairs == expected_pairs, "the cell evidence covers every system-slot pair once")
check(
    all(row["source"].strip() for row in cells5),
    "every crosswalk cell has a source",
)
check(
    all(row["class"] in FINDING_CLASSES for row in cells5),
    "every crosswalk cell carries a six-class label",
)
check(
    all(row["confidence"] in {"high", "medium", "low"} for row in cells5),
    "every crosswalk cell has a confidence",
)
check(
    sum(1 for row in cells5 if row["confidence"] == "low") == 5,
    "the audit records five low-confidence cells",
)

# ------------------------------------------------------- phase six record

s_doc = HERE / "S-phase-six.md"
check(s_doc.exists(), "the Phase Six record exists")
s_text = s_doc.read_text(encoding="utf-8")
for phrase in (
    "Five primitives generate twenty-one relation types",
    "primitive-level",
    "383 of 383",
    "R17",
    "not merged",
    "0 unknown",
    "Twenty-three witness structures",
    "Framework A",
):
    check(phrase in s_text, f"S states {phrase!r}")

prims6 = read_csv(HERE / "data" / "phase6-primitives.csv")
check(len(prims6) == 5, f"the primitive table has 5 rows (found {len(prims6)})")
check(
    [row["id"] for row in prims6] == [f"P{n}" for n in range(1, 6)],
    "the five primitives are P1..P5",
)
check(
    all(row["class"] for row in prims6) and all(row["axioms"] for row in prims6),
    "every primitive states a class and its axioms",
)

rels6 = read_csv(HERE / "data" / "phase6-relations.csv")
check(len(rels6) == 21, f"the relation table has 21 rows (found {len(rels6)})")
check(
    [row["id"] for row in rels6] == [f"R{n:02d}" for n in range(1, 22)],
    "the relation types are R01..R21",
)
check(
    sum(1 for row in rels6 if row["status"] == "primitive") == 5,
    "five relation types are primitive-level",
)
check(
    sum(1 for row in rels6 if row["status"] == "derived") == 16,
    "sixteen relation types are derived",
)
check(
    sum(1 for row in rels6 if row["group"] == "owner") == 13,
    "thirteen relation types are the owner's",
)
check(
    sum(1 for row in rels6 if row["group"] == "addition") == 8,
    "eight relation types are additions",
)
check(
    sum(1 for row in rels6 if row["group"] == "owner" and row["status"] == "primitive") == 5,
    "five owner pairs are primitive-level",
)
check(
    sum(1 for row in rels6 if row["group"] == "owner" and row["status"] == "derived") == 8,
    "eight owner pairs are derived",
)
check(
    all(int(row["depth"]) == len(row["primitives"].split()) for row in rels6),
    "every depth equals its primitive count",
)
check(
    all(set(row["primitives"].split()) <= {f"P{n}" for n in range(1, 6)} for row in rels6),
    "no relation type needs a primitive outside P1..P5",
)

est6 = read_csv(HERE / "data" / "phase6-established.csv")
check(len(est6) == 11, f"the reconciliation table has 11 rows (found {len(est6)})")
check(
    all(row["class"] == "ESTABLISHED" for row in est6),
    "every reconciled inventory is an established source",
)

ents6 = read_csv(HERE / "data" / "phase6-entailments.csv")
check(len(ents6) == 25, f"the entailment table has 25 rows (found {len(ents6)})")
check(
    all(row["from"] in {r["id"] for r in rels6} and row["to"] in {r["id"] for r in rels6} for row in ents6),
    "every entailment names two recorded relation types",
)

wits6 = read_csv(HERE / "data" / "phase6-witnesses.csv")
check(len(wits6) == 23, f"the witness table has 23 rows (found {len(wits6)})")
check(
    all(row["held"].strip() for row in wits6),
    "every witness holds at least one relation type",
)
check(
    all(set(row["held"].split()) <= {r["id"] for r in rels6} for row in wits6),
    "every witness names only recorded relation types",
)

systems6 = read_csv(HERE / "data" / "phase6-systems.csv")
check(len(systems6) == 7, f"the relation profile has 7 rows (found {len(systems6)})")
check(
    all(all(row[r["id"]] in {"y", "p", "f", "n", "?"} for r in rels6) for row in systems6),
    "every profile cell uses one of the five relation tokens",
)
check(
    all(row["class"] in {"OBSERVATION", "TESTED"} for row in systems6),
    "every profile row is OBSERVATION or TESTED",
)

for name in (
    "phase6-primitives.csv",
    "phase6-relations.csv",
    "phase6-established.csv",
    "phase6-entailments.csv",
    "phase6-witnesses.csv",
    "phase6-systems.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

p6 = read_csv(HERE / "data" / "phase6-results.csv")
check(len(p6) == 199, f"Phase Six results have 199 rows (found {len(p6)})")


def p6_value(experiment: str, case: str, metric: str) -> str | None:
    for row in p6:
        if row["experiment"] == experiment and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for experiment, case, metric, expected in (
    ("22-derivation", "primitives", "count", "5"),
    ("22-derivation", "relations", "count", "21"),
    ("22-derivation", "table", "all_primitives_declared", "True"),
    ("22-derivation", "minimality", "all_five_necessary", "True"),
    ("22-derivation", "additions", "primitives_outside_set", "0"),
    ("22-derivation", "owner", "primitive_level", "5"),
    ("22-derivation", "owner", "derived", "8"),
    ("23-separation", "entailments", "declared", "25"),
    ("23-separation", "entailments", "closure", "37"),
    ("23-separation", "witnesses", "count", "23"),
    ("23-separation", "witnesses", "entailment_violations", "0"),
    ("23-separation", "coverage", "relation_coverage", "21"),
    ("23-separation", "coverage", "unheld_relations", "0"),
    ("23-separation", "matrix", "ordered_pairs", "420"),
    ("23-separation", "matrix", "required_separations", "383"),
    ("23-separation", "matrix", "covered", "383"),
    ("23-separation", "matrix", "uncovered", "0"),
    ("23-separation", "matrix", "entailed_pairs", "37"),
    ("23-separation", "primitives", "required", "16"),
    ("23-separation", "primitives", "separated", "16"),
    ("23-separation", "primitives", "all_separated", "True"),
    ("24-composition", "parthood", "closed", "True"),
    ("24-composition", "determination", "closure_violations", "0"),
    ("24-composition", "determination", "associativity_violations", "0"),
    ("24-composition", "connection", "closed", "False"),
    ("24-composition", "distinction", "closed", "False"),
    ("24-composition", "dependence", "closed", "False"),
    ("24-composition", "summary", "closed", "2"),
    ("24-composition", "summary", "not_closed", "3"),
    ("25-profile", "cells", "count", "147"),
    ("25-profile", "cells", "token_y", "92"),
    ("25-profile", "cells", "token_p", "6"),
    ("25-profile", "cells", "token_f", "1"),
    ("25-profile", "cells", "token_n", "48"),
    ("25-profile", "cells", "token_?", "0"),
    ("25-profile", "coverage", "held_by_all", "5"),
    ("25-profile", "coverage", "held_by_none", "0"),
    ("25-profile", "coverage", "owner_cells_present", "64"),
    ("25-profile", "coverage", "addition_cells_present", "35"),
    ("25-profile", "additions", "used", "8"),
    ("25-profile", "additions", "unused", "0"),
    ("26-header", "fields", "count", "3"),
    ("26-header", "relations", "distinct", "4"),
    ("26-header", "grounding", "all_grounded", "True"),
    ("26-header", "grounding", "fields_grounded", "3"),
    ("26-header", "slots", "count", "6"),
    ("26-header", "slots", "header_is_seventh_slot", "False"),
):
    check(
        p6_value(experiment, case, metric) == expected,
        f"Phase Six {experiment} {case} {metric} is {expected} "
        f"(found {p6_value(experiment, case, metric)})",
    )

check(
    all(row["status"] in {"TESTED", "DEFINITION", "DERIVED"} for row in p6),
    "every Phase Six lab row has a valid status",
)
check(
    p6_value("24-composition", "dependence", "closed") == "False"
    and any(
        row["experiment"] == "24-composition"
        and row["case"] == "dependence"
        and row["status"] == "DEFINITION"
        for row in p6
    ),
    "the dependence counterexample is recorded as a definition, not a test",
)

# ------------------------------------------------------------ phase six audit

t_doc = (HERE / "T-phase-six-audit.md").read_text(encoding="utf-8")
for phrase in (
    "four to six",
    "precondition",
    "Representation is not a morphism",
    "reading-dependent",
    "23 of 23",
    "383 of 383",
    "403",
):
    check(phrase in t_doc, f"T states {phrase!r}")

findings6 = read_csv(HERE / "data" / "phase6-audit.csv")
check(len(findings6) == 17, f"the Phase Six audit has 17 findings (found {len(findings6)})")
check(
    sum(1 for row in findings6 if row["severity"] == "major") == 12,
    "the audit has 12 major findings",
)
check(
    sum(1 for row in findings6 if row["severity"] == "minor") == 5,
    "the audit has 5 minor findings",
)
check(
    all(row["disposition"] and row["class"] and row["status"] for row in findings6),
    "every audit finding has a disposition, a class and a status",
)

inv6 = read_csv(HERE / "data" / "phase6-audit-inventories.csv")
check(len(inv6) == 11, f"the inventory audit has 11 rows (found {len(inv6)})")
check(
    all(row["source_verified"].startswith("Yes") for row in inv6),
    "every inventory audit row records a verified source",
)
check(
    all(row["distinction_lost"] for row in inv6),
    "every inventory audit row records a lost distinction",
)
check(
    sum(1 for row in inv6 if "CONFLICT" in row["class"]) == 4,
    "four inventories conflict with the reconciliation",
)

der6 = read_csv(HERE / "data" / "phase6-audit-derivations.csv")
check(len(der6) == 21, f"the derivation audit has 21 rows (found {len(der6)})")
check(
    all(int(row["audit_depth"]) == len(row["audit_primitives"].split()) for row in der6),
    "every audit depth equals its own primitive count",
)
check(
    sum(1 for row in der6 if row["audit_verdict"].startswith("PRIMITIVE")) == 5,
    "five types stay primitive-level after the audit",
)
check(
    sum(1 for row in der6 if row["audit_verdict"].startswith("DERIVED")) == 5,
    "five types are derived after the audit",
)
check(
    sum(1 for row in der6 if row["audit_verdict"] == "CONDITIONAL") == 7,
    "seven types are conditional after the audit",
)
check(
    sum(1 for row in der6 if row["audit_verdict"] == "PARTIAL") == 4,
    "four types are partial after the audit",
)
check(
    sum(1 for row in der6 if row["claimed_depth"] != row["audit_depth"]) == 10,
    "ten depths change in the audit",
)

models6 = json.loads((HERE / "data" / "phase6-audit-models.json").read_text(encoding="utf-8"))["models"]
check(len(models6) == 30, f"the audit has 30 models (found {len(models6)})")
check(sum(1 for m in models6 if not m["probe"]) == 23, "23 models are the witness family")
check(sum(1 for m in models6 if m["probe"]) == 7, "7 models are probes")

aw6 = read_csv(HERE / "data" / "phase6-audit-witnesses.csv")
check(len(aw6) == 30, f"the witness audit has 30 rows (found {len(aw6)})")
check(
    sum(1 for row in aw6 if row["agrees"] == "true") == 23,
    "23 of 23 declared labels agree with the structure",
)
check(
    sum(1 for row in aw6 if row["agrees"] == "false") == 0,
    "no declared label disagrees with the structure",
)

a6 = read_csv(HERE / "data" / "phase6-audit-results.csv")


def a6_value(step: str, case: str, metric: str) -> str | None:
    for row in a6:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("A2-derivations", "depth", "changed", "10"),
    ("A2-derivations", "P1", "removed_from", "10"),
    ("A3-bases", "B0", "covered", "21"),
    ("A3-bases", "B1", "missing", "6"),
    ("A3-bases", "B3", "missing", "5"),
    ("A3-bases", "necessity", "supported_range_low", "4"),
    ("A3-bases", "necessity", "supported_range_high", "6"),
    ("A4-witnesses", "labels", "agree_with_structure", "23"),
    ("A4-witnesses", "labels", "differences", "0"),
    ("A4-witnesses", "entailments", "family_violations", "0"),
    ("A4-witnesses", "matrix", "required", "383"),
    ("A4-witnesses", "matrix_generous", "covered", "383"),
    ("A4-witnesses", "matrix_strict", "covered", "383"),
    ("A4-witnesses", "matrix_generous", "uncovered", "0"),
    ("A4-witnesses", "matrix_strict", "uncovered", "0"),
    ("A4-witnesses", "graph", "tautological", "8"),
    ("A4-witnesses", "graph", "definitional", "10"),
    ("A4-witnesses", "graph", "substantive", "7"),
    ("A4-witnesses", "graph", "substantive_requirement", "403"),
    ("A5-composition", "parthood", "closed", "True"),
    ("A5-composition", "determination", "closed", "True"),
    ("A5-composition", "connection", "adjacency_closed", "False"),
    ("A5-composition", "connection", "component_closed", "True"),
    ("A5-composition", "dependence", "strict_closed", "True"),
    ("A5-composition", "dependence", "generic_closed", "False"),
    ("A5-composition", "similarity", "closed", "False"),
    ("A6-profile", "cells", "count", "147"),
    ("A6-profile", "audit", "token_y", "84"),
    ("A6-profile", "audit", "token_p", "16"),
    ("A6-profile", "audit", "token_f", "0"),
    ("A6-profile", "audit", "token_n", "47"),
    ("A6-profile", "cells", "changed", "11"),
    ("A6-profile", "universality", "held_by_all", "6"),
    ("A6-profile", "universality", "substantive", "4"),
    ("A7-observer", "result", "items_with_one_place", "0"),
):
    check(
        a6_value(step, case, metric) == expected,
        f"Phase Six audit {step} {case} {metric} is {expected} "
        f"(found {a6_value(step, case, metric)})",
    )

prof6 = read_csv(HERE / "data" / "phase6-audit-profile.csv")
check(len(prof6) == 147, f"the audit profile has 147 rows (found {len(prof6)})")
check(
    sum(1 for row in prof6 if row["change"] == "yes") == 11,
    "the audit profile records 11 changes",
)
check(all(row["reason"] for row in prof6), "every audit profile row states a reason")

# ------------------------------------------------------------- phase seven

u_doc = (HERE / "U-phase-seven.md").read_text(encoding="utf-8")
for phrase in (
    "Six kinds",
    "roles, not boxes",
    "11 relations",
    "tabled",
    "four-place",
    "Seventy-one percent",
    "Forty-four percent",
    "No seventh slot is added",
):
    check(phrase in u_doc, f"U states {phrase!r}")

KIND_NAMES = {
    "Entity",
    "Property",
    "Relation",
    "Operation",
    "Constraint",
    "Representation",
    "State",
    "Norm",
}

types7 = read_csv(HERE / "data" / "phase7-types.csv")
check(len(types7) == 8, f"the type register has 8 rows (found {len(types7)})")
check(
    sum(1 for row in types7 if row["verdict"].startswith("ADOPTED")) == 6,
    "six kinds are adopted",
)
check(
    sum(1 for row in types7 if row["verdict"].startswith("CANDIDATE")) == 2,
    "two kinds are candidates",
)
check(
    sum(1 for row in types7 if row["verdict"] == "ADOPTED-PRIMITIVE") == 1,
    "only the entity kind is primitive",
)
check(
    all(row["definition"] and row["instances"] and row["non_instances"] for row in types7),
    "every kind states a definition, instances and non-instances",
)

sem7 = read_csv(HERE / "data" / "phase7-semantics.csv")
check(len(sem7) == 21, f"the semantics table has 21 rows (found {len(sem7)})")
check(
    [row["id"] for row in sem7] == [f"R{n:02d}" for n in range(1, 22)],
    "the semantics table covers R01..R21 in order",
)
check(
    all(row["primary_kind"] in KIND_NAMES for row in sem7),
    "every type has a valid primary kind",
)
check(
    all(row["secondary_kind"] in KIND_NAMES for row in sem7),
    "every type has a valid second kind",
)
check(
    sum(1 for row in sem7 if row["primary_kind"] == "Relation") == 11,
    "eleven types are relations",
)
check(
    sum(1 for row in sem7 if row["primary_kind"] == "Entity") == 0,
    "no type is an entity",
)
for field, expected in (
    ("composition", {"yes": 5, "conditional": 8, "no": 8}),
    ("meaning_preserved", {"yes": 6, "conditional": 5, "no": 10}),
    ("explanatory_reduction", {"yes": 6, "conditional": 6, "no": 8, "not_applicable": 1}),
):
    for token, count in expected.items():
        check(
            sum(1 for row in sem7 if row[field] == token) == count,
            f"{field} {token} is {count}",
        )

comp7 = read_csv(HERE / "data" / "phase7-compatibility.csv")
check(len(comp7) == 36, f"the compatibility matrix has 36 cells (found {len(comp7)})")
for token, count in (("self", 6), ("y", 0), ("p", 22), ("n", 8)):
    check(
        sum(1 for row in comp7 if row["token"] == token) == count,
        f"the compatibility matrix has {count} {token} cells",
    )
check(
    all(row["reason"] for row in comp7),
    "every compatibility cell states a reason",
)

voc7 = read_csv(HERE / "data" / "phase7-vocabularies.csv")
check(len(voc7) == 6, f"the vocabulary table has 6 rows (found {len(voc7)})")

p7 = read_csv(HERE / "data" / "phase7-results.csv")


def p7_value(step: str, case: str, metric: str) -> str | None:
    for row in p7:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("27-types", "kinds", "adopted", "6"),
    ("27-types", "kinds", "candidates", "2"),
    ("27-types", "derivation", "primitive", "1"),
    ("27-types", "derivation", "conditional", "5"),
    ("27-types", "subdivision", "proposed", "3"),
    ("28-semantics", "kinds", "multi_kind", "21"),
    ("28-semantics", "kinds", "single_kind", "0"),
    ("28-semantics", "primary", "Relation", "11"),
    ("28-semantics", "primary", "entity_primary", "0"),
    ("28-semantics", "closure", "composable", "13"),
    ("28-semantics", "closure", "composable_but_weakened", "7"),
    ("28-semantics", "closure", "composable_and_preserved", "6"),
    ("28-semantics", "closure", "compose_without_reduction", "4"),
    ("29-compatibility", "reduction", "lossless", "0"),
    ("29-compatibility", "reduction", "partial", "22"),
    ("29-compatibility", "reduction", "impossible", "8"),
    ("29-compatibility", "reduction", "no_kind_collapses", "True"),
    ("30-vocabularies", "V1", "covered", "11"),
    ("30-vocabularies", "V5", "partial", "1"),
    ("30-vocabularies", "V5", "complete_without_loss", "False"),
    ("30-vocabularies", "V6", "covered", "21"),
    ("30-vocabularies", "V6", "complete_without_loss", "True"),
    ("31-witnesses", "models", "held_type_instances", "85"),
    ("31-witnesses", "models", "non_relation_instances", "60"),
    ("31-witnesses", "models", "non_relation_share", "0.7059"),
    ("31-witnesses", "models", "mixed_models", "29"),
    ("32-systems", "cells", "count", "147"),
    ("32-systems", "totals", "y", "84"),
    ("32-systems", "totals", "y_relation", "47"),
    ("32-systems", "totals", "y_non_relation", "37"),
    ("32-systems", "totals", "p", "16"),
):
    check(
        p7_value(step, case, metric) == expected,
        f"Phase Seven {step} {case} {metric} is {expected} "
        f"(found {p7_value(step, case, metric)})",
    )

w7 = read_csv(HERE / "data" / "phase7-witnesses.csv")
check(len(w7) == 30, f"the kind witness table has 30 rows (found {len(w7)})")
check(
    sum(int(row["held_count"]) for row in w7) == 85,
    "the kind witness table holds 85 type instances",
)

s7 = read_csv(HERE / "data" / "phase7-systems.csv")
check(len(s7) == 7, f"the kind profile has 7 rows (found {len(s7)})")
check(len(s7[0]) == 31, f"the kind profile has 31 columns (found {len(s7[0])})")

for name in (
    "phase7-types.csv",
    "phase7-semantics.csv",
    "phase7-compatibility.csv",
    "phase7-vocabularies.csv",
    "phase7-witnesses.csv",
    "phase7-systems.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# ------------------------------------------------------------- phase eight

v_doc = (HERE / "V-phase-eight.md").read_text(encoding="utf-8")
for phrase in (
    "five to seven",
    "representation is a schema",
    "twelve-role schema",
    "Verification needs no normative kind",
    "No minimal primitive set is declared",
    "No kind is mapped onto a process",
    "No seventh slot is added",
):
    check(phrase in v_doc, f"V states {phrase!r}")

KIND8 = KIND_NAMES | {"Teleology"}

kinds8 = read_csv(HERE / "data" / "phase8-kinds.csv")
check(len(kinds8) == 9, f"the audit kind table has 9 rows (found {len(kinds8)})")
check(
    sum(1 for row in kinds8 if row["survives"] in {"Yes", "Revised"}) == 5,
    "five kinds survive independent reconstruction",
)
check(
    sum(1 for row in kinds8 if row["survives"] == "No") == 1,
    "one kind is rejected",
)
check(
    sum(1 for row in kinds8 if row["survives"] in {"Candidate", "New candidate", "Narrowed"}) == 3,
    "three kinds are candidates",
)
check(
    sum(1 for row in kinds8 if row["id"] in {"K8", "K9"}) == 2,
    "two candidates are recorded as modes",
)
check(
    all(row["necessary"] and row["sufficient"] and row["boundary"] for row in kinds8),
    "every audit kind states a necessary and a sufficient condition and a boundary",
)

asg8 = read_csv(HERE / "data" / "phase8-assignments.csv")
check(len(asg8) == 21, f"the audit assignment table has 21 rows (found {len(asg8)})")
for token, count in (("agree", 11), ("contested-retained", 6), ("revised", 4)):
    check(
        sum(1 for row in asg8 if row["verdict"] == token) == count,
        f"the audit assignment table has {count} {token} rows",
    )
check(
    all(row["audit_primary"] in KIND8 for row in asg8),
    "every audit primary kind is valid",
)
check(
    sum(1 for row in asg8 if row["audit_primary"] == "Relation") == 13,
    "the audit counts 13 relations",
)
check(
    sum(1 for row in asg8 if row["audit_primary"] == "Operation") == 4,
    "the audit counts 4 operations",
)
check(
    sum(1 for row in asg8 if row["audit_primary"] == "Property") == 3,
    "the audit counts 3 properties",
)
check(
    sum(1 for row in asg8 if row["audit_primary"] == "Constraint") == 1,
    "the audit counts 1 constraint",
)
check(
    sum(1 for row in asg8 if row["audit_primary"] == "Representation") == 0,
    "the audit counts 0 representation-primary types",
)
check(
    all(row["phase7_primary"] in KIND8 and row["audit_secondary"] in KIND8 for row in asg8),
    "every preserved Phase Seven assignment is recorded beside the audit assignment",
)

defs8 = read_csv(HERE / "data" / "phase8-definitions.csv")
check(len(defs8) == 21, f"the revised definition table has 21 rows (found {len(defs8)})")
check(
    sum(1 for row in defs8 if row["revision"] != "none") == 5,
    "five type definitions are revised",
)

meas8 = read_csv(HERE / "data" / "phase8-measurement.csv")
check(len(meas8) == 12, f"the measurement schema has 12 roles (found {len(meas8)})")
check(
    sum(1 for row in meas8 if row["phase7"].startswith("present")) == 4,
    "the four-place model states 4 of the 12 roles",
)
check(
    sum(1 for row in meas8 if row["phase7"] == "absent") == 8,
    "the four-place model omits 8 roles",
)
check(
    sum(1 for row in meas8 if row["vim"] == "present") == 11,
    "the VIM states 11 roles",
)
check(
    next(row for row in meas8 if row["id"] == "M7")["needed"] == "no",
    "the observer is not a necessary measurement role",
)
check(
    all(row["audit_kinds"] for row in meas8),
    "every measurement role names the kinds it needs",
)

ver8 = read_csv(HERE / "data" / "phase8-verification.csv")
check(len(ver8) == 7, f"the verification schema has 7 roles (found {len(ver8)})")
check(
    sum(1 for row in ver8 if row["phase7"] == "present") == 1,
    "Phase Seven states 1 verification role",
)
check(
    sum(1 for row in ver8 if row["audit"] == "present") == 7,
    "the audit states 7 verification roles",
)
check(
    sum(1 for row in ver8 if row["needed"] == "no") == 0,
    "no verification role is unnecessary",
)
check(
    not any("K8" in row["audit_kinds"].split() for row in ver8),
    "verification needs no normative kind",
)

comp8 = read_csv(HERE / "data" / "phase8-compatibility.csv")
check(len(comp8) == 30, f"the five-grade matrix has 30 cells (found {len(comp8)})")
for field, count in (("fe", 30), ("lr", 0), ("funeq", 2), ("ee", 0), ("ce", 30)):
    check(
        sum(1 for row in comp8 if row[field] == "y") == count,
        f"the five-grade matrix has {count} {field} cells",
    )
check(
    sum(1 for row in comp8 if row["base"] != "none") == 8,
    "eight reduction cells depend on the ontological base",
)
check(
    all(row["reason"] for row in comp8),
    "every five-grade cell states a reason",
)

voc8 = read_csv(HERE / "data" / "phase8-vocabularies.csv")
check(len(voc8) == 10, f"the audit vocabulary table has 10 rows (found {len(voc8)})")

s8 = read_csv(HERE / "data" / "phase8-systems.csv")
check(len(s8) == 42, f"the independent system table has 42 rows (found {len(s8)})")
check(
    len({row["domain"] for row in s8}) == 7,
    "the independent system table covers 7 domains",
)
for column, token, count in (
    ("phase7_verdict", "preserved", 31),
    ("phase7_verdict", "weakened", 9),
    ("phase7_verdict", "lost", 2),
    ("audit_verdict", "preserved", 37),
    ("audit_verdict", "weakened", 5),
    ("audit_verdict", "lost", 0),
):
    check(
        sum(1 for row in s8 if row[column] == token) == count,
        f"the system table has {count} {token} rows under {column}",
    )

prof8 = read_csv(HERE / "data" / "phase8-profile.csv")
check(len(prof8) == 21, f"the cell-level profile has 21 rows (found {len(prof8)})")
check(
    sum(1 for row in prof8 if row["changed"] == "yes") == 3,
    "the cell-level profile changes 3 cells",
)

dis8 = read_csv(HERE / "data" / "phase8-disagreements.csv")
check(len(dis8) == 12, f"the disagreement register has 12 rows (found {len(dis8)})")
check(
    sum(1 for row in dis8 if row["severity"] == "major") == 10,
    "the disagreement register has 10 major findings",
)
check(
    sum(1 for row in dis8 if row["severity"] == "minor") == 2,
    "the disagreement register has 2 minor findings",
)

p8 = read_csv(HERE / "data" / "phase8-results.csv")


def p8_value(step: str, case: str, metric: str) -> str | None:
    for row in p8:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("33-kinds", "verdict", "survive", "5"),
    ("33-kinds", "verdict", "rejected", "1"),
    ("33-kinds", "verdict", "candidates", "3"),
    ("34-assignments", "verdict", "agree", "11"),
    ("34-assignments", "verdict", "contested-retained", "6"),
    ("34-assignments", "verdict", "revised", "4"),
    ("34-assignments", "audit", "Relation", "13"),
    ("34-assignments", "audit", "Representation", "0"),
    ("35-measurement", "roles", "phase7_present", "4"),
    ("35-measurement", "roles", "phase7_absent", "8"),
    ("35-measurement", "roles", "vim_present", "11"),
    ("36-verification", "roles", "audit_present", "7"),
    ("37-compatibility", "formal_expressibility", "yes", "30"),
    ("37-compatibility", "lossless_representation", "yes", "0"),
    ("37-compatibility", "functional_equivalence", "yes", "2"),
    ("37-compatibility", "explanatory_equivalence", "yes", "0"),
    ("37-compatibility", "conditional_equivalence", "yes", "30"),
    ("37-compatibility", "base", "dependent", "8"),
    ("38-vocabularies", "p7_loose", "min_size", "6"),
    ("38-vocabularies", "a8_loose", "min_size", "5"),
    ("38-vocabularies", "strict", "min_size", "7"),
    ("38-vocabularies", "obligations", "count", "19"),
    ("38-vocabularies", "obligations", "p7_min_size", "7"),
    ("38-vocabularies", "obligations", "a8_min_size", "5"),
    ("38-vocabularies", "sensitivity", "six_with_state_failures", "0"),
    ("38-vocabularies", "sensitivity", "six_kind_configurations", "3"),
    ("39-systems", "phase7", "preserved", "31"),
    ("39-systems", "phase7", "weakened", "9"),
    ("39-systems", "phase7", "lost", "2"),
    ("39-systems", "audit", "preserved", "37"),
    ("39-systems", "audit", "weakened", "5"),
    ("39-systems", "audit", "lost", "0"),
    ("40-profile", "cells", "changed", "3"),
    ("41-disagreements", "severity", "major", "10"),
    ("41-disagreements", "disposition", "revised", "9"),
    ("42-summary", "range", "low", "5"),
    ("42-summary", "range", "high", "7"),
    ("42-summary", "range", "six_established", "False"),
    ("42-summary", "primitive_count", "declared", "False"),
):
    check(
        p8_value(step, case, metric) == expected,
        f"Phase Eight {step} {case} {metric} is {expected} "
        f"(found {p8_value(step, case, metric)})",
    )

for name in (
    "phase8-kinds.csv",
    "phase8-assignments.csv",
    "phase8-definitions.csv",
    "phase8-measurement.csv",
    "phase8-verification.csv",
    "phase8-compatibility.csv",
    "phase8-vocabularies.csv",
    "phase8-systems.csv",
    "phase8-disagreements.csv",
    "phase8-profile.csv",
    "phase8-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# -------------------------------------------------------------- phase nine

w_doc = (HERE / "W-phase-nine.md").read_text(encoding="utf-8")
for phrase in (
    "six coordinated dimensions",
    "four categories and one role",
    "State is a configuration",
    "seven roles",
    "collapses from seven to five",
    "No dimension is mapped onto a process",
    "No seventh slot is added",
):
    check(phrase in w_doc, f"W states {phrase!r}")

dims9 = read_csv(HERE / "data" / "phase9-dimensions.csv")
check(len(dims9) == 6, f"the dimension register has 6 rows (found {len(dims9)})")
check(
    sum(1 for row in dims9 if row["primary"] == "yes") == 4,
    "four dimensions are primary",
)
check(
    sum(1 for row in dims9 if row["primary"] == "no") == 2,
    "two dimensions are cross-cutting",
)
check(
    sum(int(row["value_count"]) for row in dims9) == 34,
    "the dimensions carry 34 values",
)

cats9 = read_csv(HERE / "data" / "phase9-categories.csv")
check(len(cats9) == 6, f"the category register has 6 rows (found {len(cats9)})")
check(
    sum(1 for row in cats9 if row["simple"] == "yes") == 5,
    "five categories are simple",
)
check(
    sum(1 for row in cats9 if row["simple"] == "no") == 1,
    "one category is derived",
)

roles9 = read_csv(HERE / "data" / "phase9-roles.csv")
check(len(roles9) == 8, f"the role register has 8 rows (found {len(roles9)})")
check(
    sum(1 for row in roles9 if row["cross_categorical"] == "yes") == 4,
    "four roles are cross-categorical",
)

check(len(read_csv(HERE / "data" / "phase9-dynamic.csv")) == 5, "the dynamic register has 5 rows")

kinds9 = read_csv(HERE / "data" / "phase9-kinds.csv")
check(len(kinds9) == 5, f"the kind re-read table has 5 rows (found {len(kinds9)})")
check(
    sum(1 for row in kinds9 if row["verdict"] == "category+role") == 4,
    "four kinds are category plus role",
)
check(
    sum(1 for row in kinds9 if row["verdict"] == "role-only") == 1,
    "one kind is role-only",
)
check(
    sum(1 for row in kinds9 if row["ontological_category"] == "none") == 1,
    "one kind has no ontological category",
)

state9 = read_csv(HERE / "data" / "phase9-state.csv")
check(len(state9) == 4, f"the state table has 4 rows (found {len(state9)})")
check(
    sum(1 for row in state9 if row["category"] == "configuration") == 1,
    "one state reading is a configuration",
)
check(
    sum(1 for row in state9 if row["category"] == "abstract") == 1,
    "one state reading is a representation",
)

rep9 = read_csv(HERE / "data" / "phase9-representation.csv")
check(len(rep9) == 6, f"the representation table has 6 rows (found {len(rep9)})")
check(
    sum(1 for row in rep9 if row["verdict"] == "preserved") == 5,
    "five representation domains are preserved",
)
check(
    sum(1 for row in rep9 if row["verdict"] == "weakened") == 1,
    "one representation domain is weakened",
)
check(all(row["context"] for row in rep9), "every representation domain states a context")

fw9 = read_csv(HERE / "data" / "phase9-frameworks.csv")
check(len(fw9) == 8, f"the framework comparison has 8 rows (found {len(fw9)})")
check(
    sum(1 for row in fw9 if row["constraint_top"] == "yes") == 0,
    "no framework has constraint as a top-level category",
)
check(
    sum(1 for row in fw9 if row["relation_top"] == "yes") == 0,
    "no framework has relation as a top-level category",
)
check(
    sum(int(row["coverage"]) for row in fw9) == 27,
    "the eight frameworks cover 27 of 48 dimension-cells",
)

comp9 = read_csv(HERE / "data" / "phase9-compatibility.csv")
check(len(comp9) == 30, f"the dimension matrix has 30 cells (found {len(comp9)})")
check(
    sum(1 for row in comp9 if row["category_change"] == "no" and row["role_change"] == "yes") == 10,
    "ten cells are role-only reductions",
)
check(
    sum(1 for row in comp9 if row["category_change"] == "yes" and row["role_change"] == "yes") == 20,
    "twenty cells change both category and role",
)
check(
    sum(1 for row in comp9 if row["category_change"] == "yes" and row["role_change"] == "no") == 0,
    "no cell changes only a category",
)
for field, count in (("fe", 30), ("lr", 0), ("funeq", 2), ("ee", 0), ("ce", 30)):
    check(
        sum(1 for row in comp9 if row[field] == "y") == count,
        f"the dimension matrix has {count} {field} cells",
    )

sys9 = read_csv(HERE / "data" / "phase9-systems.csv")
check(len(sys9) == 56, f"the dimension system table has 56 rows (found {len(sys9)})")
check(
    len({row["domain"] for row in sys9}) == 8,
    "the dimension system table covers 8 domains",
)
for token, count in (("preserved", 52), ("weakened", 4), ("lost", 0)):
    check(
        sum(1 for row in sys9 if row["verdict"] == token) == count,
        f"the dimension system table has {count} {token} cells",
    )
check(
    sum(1 for row in sys9 if row["question"] != "What emerges?" and row["verdict"] == "preserved") == 48,
    "the six descriptive questions are preserved in all eight domains",
)

modes9 = read_csv(HERE / "data" / "phase9-modes.csv")
check(len(modes9) == 6, f"the mode table has 6 rows (found {len(modes9)})")
check(
    sum(1 for row in modes9 if row["new_kind"] == "no") == 6,
    "no evaluative distinction needs a new kind",
)

p9 = read_csv(HERE / "data" / "phase9-results.csv")


def p9_value(step: str, case: str, metric: str) -> str | None:
    for row in p9:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("43-dimensions", "rows", "count", "6"),
    ("43-dimensions", "values", "count", "34"),
    ("44-registers", "categories", "count", "6"),
    ("44-registers", "roles", "count", "8"),
    ("45-kinds", "verdict", "category_and_role", "4"),
    ("45-kinds", "verdict", "role_only", "1"),
    ("45-kinds", "verdict", "no_category", "1"),
    ("46-state", "verdict", "simple_state_kind", "0"),
    ("47-representation", "verdict", "preserved", "5"),
    ("47-representation", "verdict", "weakened", "1"),
    ("47-representation", "roles", "count", "7"),
    ("48-frameworks", "coverage", "total", "27"),
    ("48-frameworks", "constraint", "top_level", "0"),
    ("48-frameworks", "relation", "top_level", "0"),
    ("48-frameworks", "dependence", "supplied", "4"),
    ("48-frameworks", "process", "supplied", "5"),
    ("49-compatibility", "change", "role_only", "10"),
    ("49-compatibility", "change", "category_and_role", "20"),
    ("49-compatibility", "change", "category_only", "0"),
    ("49-compatibility", "formal_expressibility", "yes", "30"),
    ("49-compatibility", "lossless_representation", "yes", "0"),
    ("49-compatibility", "functional_equivalence", "yes", "2"),
    ("49-compatibility", "explanatory_equivalence", "yes", "0"),
    ("49-compatibility", "conditional_equivalence", "yes", "30"),
    ("50-systems", "verdict", "preserved", "52"),
    ("50-systems", "verdict", "weakened", "4"),
    ("50-systems", "verdict", "lost", "0"),
    ("50-systems", "descriptive", "preserved", "48"),
    ("50-systems", "emergence", "preserved", "4"),
    ("51-modes", "distinctions", "count", "6"),
    ("51-modes", "new_kind", "no", "6"),
    ("51-modes", "new_kind", "yes", "0"),
    ("52-summary", "count", "phase8_strict_min", "7"),
    ("52-summary", "count", "phase9_min", "5"),
    ("52-summary", "count", "collapsed_by", "2"),
    ("52-summary", "count", "universal_list", "False"),
):
    check(
        p9_value(step, case, metric) == expected,
        f"Phase Nine {step} {case} {metric} is {expected} "
        f"(found {p9_value(step, case, metric)})",
    )

for name in (
    "phase9-dimensions.csv",
    "phase9-categories.csv",
    "phase9-roles.csv",
    "phase9-dynamic.csv",
    "phase9-kinds.csv",
    "phase9-state.csv",
    "phase9-representation.csv",
    "phase9-frameworks.csv",
    "phase9-compatibility.csv",
    "phase9-systems.csv",
    "phase9-modes.csv",
    "phase9-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# ------------------------------------------------------------------ phase ten

x_doc = (HERE / "X-phase-ten.md").read_text(encoding="utf-8")
for phrase in (
    "four senses",
    "Operation is a species of process",
    "A real possible state is not a representation",
    "five readings",
    "information-bearing",
    "19 of 40",
    "No framework has relation as a top-level entity category",
):
    check(phrase in x_doc, f"X states {phrase!r}")

fw10 = read_csv(HERE / "data" / "phase10-frameworks.csv")
check(len(fw10) == 8, f"the corrected framework table has 8 rows (found {len(fw10)})")
check(
    sum(1 for row in fw10 if row["relation_top"] == "yes") == 0,
    "no framework has relation as a top-level entity category",
)
check(
    sum(1 for row in fw10 if row["relation_fundamental"].startswith("yes")) == 8,
    "all eight frameworks treat relations as foundational",
)
check(
    sum(1 for row in fw10 if row["relation_reified"].startswith("yes")) == 1,
    "one framework reifies some relations as entities",
)
check(
    sum(1 for row in fw10 if row["relation_expression"].startswith("yes")) == 8,
    "all eight frameworks use relational expressions",
)
check(
    sum(1 for row in fw10 if "constraint" in row["top_categories"].lower()) == 0,
    "no framework has constraint as a top-level category",
)

dims10 = read_csv(HERE / "data" / "phase10-dimensions.csv")
check(len(dims10) == 8, f"the dimension audit has 8 rows (found {len(dims10)})")
check(
    sum(1 for row in dims10 if row["independent"].startswith("yes")) == 4,
    "four dimensions are independent",
)
check(
    sum(1 for row in dims10 if row["independent"].startswith("schema")) == 1,
    "one dimension is a schema",
)
check(
    sum(1 for row in dims10 if row["independent"].startswith("family")) == 1,
    "one dimension is a family",
)
check(
    sum(1 for row in dims10 if row["independent"].startswith("candidate")) == 1,
    "one dimension is a candidate",
)
check(
    sum(1 for row in dims10 if row["independent"].startswith("meta")) == 1,
    "one row is a meta-dimension",
)
check(
    sum(1 for row in dims10 if row["overlap"] != "none") == 2,
    "the audit names two value collisions",
)

occ10 = read_csv(HERE / "data" / "phase10-occurrence.csv")
check(len(occ10) == 6, f"the occurrence table has 6 rows (found {len(occ10)})")
check(
    sum(1 for row in occ10 if row["species"] == "Operation") == 1,
    "operation is one species of occurrent",
)
check(
    next(row for row in occ10 if row["species"] == "Operation")["parent"] == "process",
    "operation is a species of process",
)

state10 = read_csv(HERE / "data" / "phase10-state.csv")
check(len(state10) == 10, f"the state and potentiality table has 10 rows (found {len(state10)})")
check(
    sum(1 for row in state10 if row["id"].startswith("S")) == 5,
    "five state readings",
)
check(
    sum(1 for row in state10 if row["id"].startswith("P")) == 5,
    "five potentiality readings",
)
check(
    sum(1 for row in state10 if row["representation"] == "yes") == 3,
    "three of ten readings are representations",
)
check(
    sum(1 for row in state10 if row["id"].startswith("S") and row["representation"] == "yes") == 2,
    "two of five state readings are representations",
)
check(
    sum(1 for row in state10 if row["id"].startswith("P") and row["disposition"] == "yes") == 1,
    "one of five potentiality readings is a disposition",
)

rep10 = read_csv(HERE / "data" / "phase10-representation.csv")
check(len(rep10) == 7, f"the representation table has 7 rows (found {len(rep10)})")
for verdict, count in (("preserved", 5), ("weakened", 2), ("lost", 0)):
    check(
        sum(1 for row in rep10 if row["verdict"] == verdict) == count,
        f"the representation table has {count} {verdict} rows",
    )
for mode, count in (("causal", 1), ("conventional", 4), ("mixed", 2)):
    check(
        sum(1 for row in rep10 if row["mode_of_bearing"] == mode) == count,
        f"the representation table has {count} {mode} rows",
    )

cross10 = read_csv(HERE / "data" / "phase10-crosswalk.csv")
check(len(cross10) == 56, f"the revised crosswalk has 56 rows (found {len(cross10)})")
check(
    len({row["domain"] for row in cross10}) == 8,
    "the revised crosswalk covers 8 domains",
)
for level, count in (("high", 38), ("medium", 15), ("low", 3)):
    check(
        sum(1 for row in cross10 if row["confidence"] == level) == count,
        f"the revised crosswalk has {count} {level} confidence cells",
    )
check(
    sum(1 for row in cross10 if row["missing"] != "none") == 4,
    "four crosswalk cells miss the level dimension",
)
check(
    sum(1 for row in cross10 if row["verdict"] == "weakened") == 4,
    "four crosswalk cells are weakened",
)

tr10 = read_csv(HERE / "data" / "phase10-translation.csv")
check(len(tr10) == 40, f"the translation matrix has 40 rows (found {len(tr10)})")
for kind, count in (("exact", 19), ("partial", 13), ("conditional", 6), ("analogical", 2)):
    check(
        sum(1 for row in tr10 if row["mapping_type"] == kind) == count,
        f"the translation matrix has {count} {kind} mappings",
    )
check(
    all(row["source_definition"] and row["preserved"] and row["lost"] for row in tr10),
    "every translation records the source, what is preserved and what is lost",
)

dis10 = read_csv(HERE / "data" / "phase10-disagreements.csv")
check(len(dis10) == 10, f"the Phase Ten disagreement register has 10 rows (found {len(dis10)})")
check(
    sum(1 for row in dis10 if row["severity"] == "major") == 8,
    "the Phase Ten disagreement register has 8 major findings",
)
check(
    sum(1 for row in dis10 if row["severity"] == "minor") == 2,
    "the Phase Ten disagreement register has 2 minor findings",
)

p10 = read_csv(HERE / "data" / "phase10-results.csv")
check(len(p10) == 74, f"Phase Ten results have 74 rows (found {len(p10)})")


def p10_value(step: str, case: str, metric: str) -> str | None:
    for row in p10:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("53-frameworks", "relation", "top_level", "0"),
    ("53-frameworks", "relation", "fundamental", "8"),
    ("53-frameworks", "relation", "reified", "1"),
    ("53-frameworks", "relation", "expression", "8"),
    ("53-frameworks", "constraint", "top_level", "0"),
    ("54-dimensions", "dimensions", "count", "6"),
    ("54-dimensions", "independence", "independent", "4"),
    ("54-dimensions", "independence", "schema", "1"),
    ("54-dimensions", "independence", "family", "1"),
    ("54-dimensions", "independence", "candidate", "1"),
    ("54-dimensions", "independence", "meta", "1"),
    ("54-dimensions", "overlap", "collisions", "2"),
    ("55-occurrence", "operation", "count", "1"),
    ("55-occurrence", "operation", "depth", "3"),
    ("56-state", "representation", "count", "3"),
    ("56-state", "state", "representations", "2"),
    ("56-state", "potentiality", "dispositions", "1"),
    ("57-representation", "verdict", "preserved", "5"),
    ("57-representation", "verdict", "weakened", "2"),
    ("57-representation", "roles", "count", "7"),
    ("58-crosswalk", "confidence", "high", "38"),
    ("58-crosswalk", "confidence", "medium", "15"),
    ("58-crosswalk", "confidence", "low", "3"),
    ("58-crosswalk", "missing", "count", "4"),
    ("59-translation", "mapping", "exact", "19"),
    ("59-translation", "mapping", "partial", "13"),
    ("59-translation", "mapping", "conditional", "6"),
    ("59-translation", "mapping", "analogical", "2"),
    ("59-translation", "mapping", "exact_share", "0.475"),
    ("60-disagreements", "severity", "major", "8"),
    ("60-disagreements", "severity", "minor", "2"),
    ("61-summary", "dimensions", "core", "4"),
    ("61-summary", "dimensions", "schema", "1"),
    ("61-summary", "dimensions", "family", "1"),
    ("61-summary", "dimensions", "candidate", "1"),
    ("61-summary", "dimensions", "meta", "1"),
    ("61-summary", "translation", "exact_of_40", "19"),
    ("61-summary", "state", "representation_of_5", "2"),
    ("61-summary", "potentiality", "disposition_of_5", "1"),
    ("61-summary", "flat_list", "sufficient", "False"),
):
    check(
        p10_value(step, case, metric) == expected,
        f"Phase Ten {step} {case} {metric} is {expected} "
        f"(found {p10_value(step, case, metric)})",
    )

for name in (
    "phase10-frameworks.csv",
    "phase10-dimensions.csv",
    "phase10-occurrence.csv",
    "phase10-state.csv",
    "phase10-representation.csv",
    "phase10-crosswalk.csv",
    "phase10-translation.csv",
    "phase10-disagreements.csv",
    "phase10-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# --------------------------------------------------------------- phase eleven

y_doc = (HERE / "Y-phase-eleven.md").read_text(encoding="utf-8")
for phrase in (
    "six senses",
    "level is not an independent dimension",
    "four-part level field",
    "All 15 pairs separate",
    "5 are discordant",
    "11 of 14 cases",
    "five chains and four chain starts",
    "None of the eight changes the organizational level",
    "4 of 4 systems",
    "0 of 8",
    "Operation-as-rule",
    "D3 and D4",
    "five layers",
    "emergence is not an entity category",
):
    check(phrase in y_doc, f"Y states {phrase!r}")

levels11 = read_csv(HERE / "data" / "phase11-levels.csv")
check(len(levels11) == 6, f"the level taxonomy has 6 senses (found {len(levels11)})")
check(
    sum(1 for row in levels11 if row["one_place"] == "yes") == 1,
    "only one sense of level is one-place",
)
check(
    sum(1 for row in levels11 if row["derived"] != "none") == 4,
    "four senses of level are derived from an existing part",
)
check(
    sum(1 for row in levels11 if row["adds_value"] == "yes") == 2,
    "two senses add a value to the architecture",
)
check(
    sum(1 for row in levels11 if row["adds_value"] == "no") == 3,
    "three senses add nothing new",
)
check(
    sum(1 for row in levels11 if row["adds_value"] == "claim") == 1,
    "one sense adds a claim, not a value",
)

emerge11 = read_csv(HERE / "data" / "phase11-emergence.csv")
check(len(emerge11) == 10, f"the emergence table has 10 rows (found {len(emerge11)})")
check(
    sum(1 for row in emerge11 if row["slot"] == "category") == 0,
    "no emergence candidate is an entity category",
)
check(
    sum(1 for row in emerge11 if row["verdict"] == "mechanism") == 4,
    "four emergence candidates are mechanisms",
)
check(
    sum(1 for row in emerge11 if row["verdict"] == "rejected") == 1,
    "one emergence candidate is rejected",
)

cross11 = read_csv(HERE / "data" / "phase11-crosslevel.csv")
check(len(cross11) == 11, f"the cross-level register has 11 rows (found {len(cross11)})")
check(
    sum(1 for row in cross11 if row["cross_level"] == "yes") == 9,
    "nine cross-level relations are registered",
)
check(
    {row["id"] for row in cross11 if row["cross_level"] == "no"} == {"X4", "X11"},
    "instantiation and cross-scale interaction are not cross-level relations",
)
for direction, count in (("up", 4), ("down", 2), ("both", 1), ("none", 4)):
    check(
        sum(1 for row in cross11 if row["direction"] == direction) == count,
        f"the cross-level register has {count} {direction} relations",
    )

sys11 = read_csv(HERE / "data" / "phase11-systems.csv")
check(len(sys11) == 9, f"the system matrix has 9 domains (found {len(sys11)})")
check(
    sum(1 for row in sys11 if row["chain_start"] == "yes") == 4,
    "four domains start a new composition chain",
)
check(
    len({row["chain"] for row in sys11}) == 5,
    "the nine domains form five chains",
)
check(
    sum(1 for row in sys11 if row["composition"] == "parthood") == 7,
    "seven domains use parthood as their composition relation",
)

scale11 = read_csv(HERE / "data" / "phase11-scaling.csv")
check(len(scale11) == 8, f"the scaling table has 8 transformations (found {len(scale11)})")
check(
    sum(1 for row in scale11 if row["preserves_level"] == "yes") == 8,
    "none of the eight scale transformations changes the organizational level",
)

dim11 = read_csv(HERE / "data" / "phase11-dimension.csv")
check(len(dim11) == 8, f"the dimension evaluation has 8 rows (found {len(dim11)})")
check(
    sum(1 for row in dim11 if row["verdict"] == "reject") == 1,
    "one level candidate is rejected",
)
check(
    sum(1 for row in dim11 if row["verdict"].startswith("adopt")) == 1,
    "one level candidate is adopted as a proposal",
)
check(
    sum(1 for row in dim11 if row["verdict"].startswith("keep")) == 2,
    "two senses are kept separate",
)
check(
    sum(
        1
        for row in dim11
        if row["verdict"] in {"derive", "relation register", "representation schema", "explanatory claim"}
    )
    == 4,
    "four senses fold into an existing part",
)

exp11 = read_csv(HERE / "data" / "phase11-explanatory.csv")
check(len(exp11) == 12, f"the explanatory matrix has 12 cells (found {len(exp11)})")
check(
    sum(1 for row in exp11 if row["adequate"] == "yes") == 4,
    "four explanatory cells are adequate",
)
check(
    sum(1 for row in exp11 if row["reading"] == "cross-level" and row["adequate"] == "yes") == 4,
    "the cross-level reading is adequate in all four systems",
)
check(
    sum(1 for row in exp11 if row["reading"] != "cross-level" and row["adequate"] == "yes") == 0,
    "no single-level reading is adequate",
)

ops11 = read_csv(HERE / "data" / "phase11-operations.csv")
check(len(ops11) == 6, f"the operation table has 6 readings (found {len(ops11)})")
for category, count in (("abstract", 3), ("occurrent", 2), ("mixed", 1)):
    check(
        sum(1 for row in ops11 if row["category"] == category) == count,
        f"the operation table has {count} {category} readings",
    )

dna11 = read_csv(HERE / "data" / "phase11-dna.csv")
check(len(dna11) == 5, f"the DNA table has 5 layers (found {len(dna11)})")
check(
    sum(1 for row in dna11 if row["disputed"] == "yes") == 1,
    "one DNA layer is disputed",
)

wit11 = read_csv(HERE / "data" / "phase11-witnesses.csv")
check(len(wit11) == 14, f"the witness family has 14 cases (found {len(wit11)})")
check(
    all(len({row[sense] for row in wit11}) >= 3 for sense in ("S", "M", "O", "H", "A", "E")),
    "every sense of level takes at least three values in the witness family",
)

p11 = read_csv(HERE / "data" / "phase11-results.csv")
check(len(p11) == 135, f"Phase Eleven results have 135 rows (found {len(p11)})")


def p11_value(step: str, case: str, metric: str) -> str | None:
    for row in p11:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("62-levels", "one_place", "yes", "1"),
    ("62-levels", "derived", "yes", "4"),
    ("62-levels", "adds_value", "yes", "2"),
    ("62-levels", "adds_value", "no", "3"),
    ("62-levels", "adds_value", "claim", "1"),
    ("62-levels", "orderings", "count", "2"),
    ("63-emergence", "category", "count", "0"),
    ("63-emergence", "rejected", "count", "1"),
    ("63-emergence", "mechanism", "count", "4"),
    ("64-crosslevel", "cross_level", "yes", "9"),
    ("64-crosslevel", "cross_level", "no", "2"),
    ("64-crosslevel", "not_cross_level", "list", "X4 X11"),
    ("65-systems", "chain_start", "yes", "4"),
    ("65-systems", "chains", "count", "5"),
    ("65-systems", "continuous_series", "count", "5"),
    ("65-systems", "composition", "parthood", "7"),
    ("66-scaling", "preserves_level", "yes", "8"),
    ("66-scaling", "koch", "dimension", "1.2619"),
    ("66-scaling", "reynolds", "log10_range", "12.82"),
    ("66-scaling", "kleiber", "prediction_factor", "2.817"),
    ("66-scaling", "blocking", "preimages", "16"),
    ("66-scaling", "blocking", "bits_lost", "4.0"),
    ("67-dimension", "verdict", "reject", "1"),
    ("67-dimension", "verdict", "adopt", "1"),
    ("67-dimension", "verdict", "keep_separate", "2"),
    ("67-dimension", "verdict", "fold_in", "4"),
    ("67-dimension", "senses", "adds_value", "2"),
    ("67-dimension", "senses", "already_covered", "3"),
    ("67-dimension", "senses", "adds_claim", "1"),
    ("68-explanatory", "adequate", "yes", "4"),
    ("68-explanatory", "cross-level", "adequate", "4"),
    ("68-explanatory", "single_level", "adequate", "0"),
    ("68-explanatory", "predictive", "yes", "8"),
    ("68-explanatory", "predictive", "partial", "4"),
    ("69-operations", "category", "abstract", "3"),
    ("69-operations", "category", "occurrent", "2"),
    ("69-operations", "category", "mixed", "1"),
    ("70-dna", "layers", "count", "5"),
    ("70-dna", "disputed", "yes", "1"),
    ("71-separation", "pairs", "separable", "15"),
    ("71-separation", "M_vs_O", "discordant", "5"),
    ("71-separation", "single_field", "mismatches", "11"),
    ("72-summary", "level", "independent_dimension", "False"),
    ("72-summary", "level", "family_of_senses", "6"),
    ("72-summary", "level", "fields", "4"),
    ("72-summary", "systems", "one_ladder", "False"),
    ("72-summary", "scaling", "level_operations", "0"),
):
    check(
        p11_value(step, case, metric) == expected,
        f"Phase Eleven {step} {case} {metric} is {expected} "
        f"(found {p11_value(step, case, metric)})",
    )

for name in (
    "phase11-levels.csv",
    "phase11-emergence.csv",
    "phase11-crosslevel.csv",
    "phase11-systems.csv",
    "phase11-scaling.csv",
    "phase11-dimension.csv",
    "phase11-explanatory.csv",
    "phase11-operations.csv",
    "phase11-dna.csv",
    "phase11-witnesses.csv",
    "phase11-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# --------------------------------------------------------------- phase twelve

z_doc = (HERE / "Z-phase-twelve.md").read_text(encoding="utf-8")
for phrase in (
    "frozen architecture",
    "63 are filled",
    "21 of 24",
    "3 of 6",
    "Four of six verdicts flip with one point",
    "3 exact, 3 pass, 2 order-of-magnitude, 0 fail",
    "new dimension 0",
    "resource scale",
    "description relation",
):
    check(phrase in z_doc, f"Z states {phrase!r}")

freeze12 = read_csv(HERE / "data" / "phase12-freeze.csv")
check(len(freeze12) == 8, f"the freeze table has 8 components (found {len(freeze12)})")
check(
    sum(1 for row in freeze12 if row["changed"] != "no") == 0,
    "no frozen component changed in Phase Twelve",
)

sys12 = read_csv(HERE / "data" / "phase12-systems.csv")
check(len(sys12) == 6, f"the reconstruction matrix has 6 systems (found {len(sys12)})")
headings12 = (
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
check(
    all(all(row[h].strip() for h in headings12) for row in sys12),
    "every benchmark fills all thirteen headings or says why not",
)
check(
    len({row["domain"] for row in sys12}) == 6,
    "the six benchmarks cover six domains",
)

cov12 = read_csv(HERE / "data" / "phase12-coverage.csv")
check(len(cov12) == 6, f"the coverage matrix has 6 rows (found {len(cov12)})")
cov_counts = {"filled": 0, "partial": 0, "na": 0}
for row in cov12:
    for heading in headings12:
        cov_counts[row[heading]] += 1
check(sum(cov_counts.values()) == 78, f"the coverage matrix has 78 cells (found {sum(cov_counts.values())})")
check(cov_counts["filled"] == 63, f"63 coverage cells are filled (found {cov_counts['filled']})")
check(cov_counts["partial"] == 14, f"14 coverage cells are partial (found {cov_counts['partial']})")
check(cov_counts["na"] == 1, f"one coverage cell is not applicable (found {cov_counts['na']})")

level12 = read_csv(HERE / "data" / "phase12-levelfield.csv")
check(len(level12) == 6, f"the level field has 6 assignments (found {len(level12)})")
check(
    all(row["composition"] in {"parthood", "constitution", "aggregation", "implementation", "excitation", "operation sequence"} for row in level12),
    "every composition relation is on the closed list",
)
check(
    all(0 <= int(row["organization_score"]) <= 5 for row in level12),
    "every organization score is between 0 and 5",
)
check(
    all(row["hierarchy"] and row["abstraction"] and row["emergence"] for row in level12),
    "hierarchy, abstraction and emergence stay separately identifiable in every system",
)

repro12 = read_csv(HERE / "data" / "phase12-reproducibility.csv")
check(len(repro12) == 24, f"the reproducibility table has 24 entries (found {len(repro12)})")
check(
    sum(1 for row in repro12 if row["admissible"] == "1") == 21,
    "21 level-field entries are unique by rule",
)
check(
    sum(1 for row in repro12 if row["admissible"] == "2") == 3,
    "three level-field entries need a convention",
)
check(
    all(row["rule_clause"].startswith("R") for row in repro12),
    "every level-field entry names its rule",
)

expl12 = read_csv(HERE / "data" / "phase12-explanations.csv")
check(len(expl12) == 18, f"the explanatory comparison has 18 rows (found {len(expl12)})")
check(
    len({row["system"] for row in expl12}) == 6,
    "the explanatory comparison covers 6 systems",
)
check(
    all(
        sum(1 for row in expl12 if row["system"] == system and row["reading"] == reading) == 1
        for system in {row["system"] for row in expl12}
        for reading in ("constituent", "system", "cross-level")
    ),
    "every system has one row for each of the three readings",
)
check(
    all(
        all(row[c] in {"0", "1", "2"} for c in ("structural", "mechanistic", "causal", "predictive", "emergent", "uncertainty", "reconstruct"))
        for row in expl12
    ),
    "every explanation criterion is scored 0, 1 or 2",
)

rec12 = read_csv(HERE / "data" / "phase12-reconstruction.csv")
check(len(rec12) == 8, f"the reconstruction table has 8 tests (found {len(rec12)})")
check(
    all(row["expected"] in {"exact", "pass", "order", "fail"} for row in rec12),
    "every reconstruction test has an allowed verdict",
)
check(
    sum(1 for row in rec12 if row["independent"].startswith("yes")) == 4,
    "four reconstruction tests compare with an independent reference",
)
check(
    sum(1 for row in rec12 if row["independent"].startswith("no")) == 3,
    "three reconstruction tests are internal consistency checks",
)

gaps12 = read_csv(HERE / "data" / "phase12-gaps.csv")
check(len(gaps12) == 7, f"the gap register has 7 rows (found {len(gaps12)})")
check(
    sum(1 for row in gaps12 if row["fix_type"] == "new dimension") == 0,
    "no gap needs a new dimension",
)
check(
    sum(1 for row in gaps12 if row["fix_type"] == "new category") == 0,
    "no gap needs a new category",
)
check(
    sum(1 for row in gaps12 if row["fix_type"] == "new field") == 4,
    "four gaps need a new field",
)
check(
    sum(1 for row in gaps12 if row["fix_type"] == "new relationship") == 1,
    "one gap needs a new relationship",
)

src12 = read_csv(HERE / "data" / "phase12-sources.csv")
check(len(src12) == 23, f"the source register has 23 rows (found {len(src12)})")
check(
    all(row["kind"] in {"theory", "measurement", "model", "review", "database"} for row in src12),
    "every source has an allowed kind",
)
check(
    all(
        sum(1 for row in src12 if row["system"] == system) >= 3
        for system in {row["system"] for row in src12}
    ),
    "every benchmark has at least three sources",
)

p12 = read_csv(HERE / "data" / "phase12-results.csv")
check(len(p12) == 159, f"Phase Twelve results have 159 rows (found {len(p12)})")


def p12_value(step: str, case: str, metric: str) -> str | None:
    for row in p12:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("73-freeze", "components", "count", "8"),
    ("73-freeze", "components", "changed", "0"),
    ("73-freeze", "guards", "present", "8"),
    ("74-coverage", "cells", "count", "78"),
    ("74-coverage", "status", "filled", "63"),
    ("74-coverage", "status", "partial", "14"),
    ("74-coverage", "status", "na", "1"),
    ("75-levelfield", "organization", "min", "3"),
    ("75-levelfield", "organization", "max", "5"),
    ("75-levelfield", "organization", "mean", "4.17"),
    ("76-reproducibility", "admissible", "one", "21"),
    ("76-reproducibility", "admissible", "two", "3"),
    ("76-reproducibility", "with_conventions", "unique", "24"),
    ("77-explanations", "wins", "constituent", "2"),
    ("77-explanations", "wins", "system", "1"),
    ("77-explanations", "wins", "cross-level", "3"),
    ("77-explanations", "strength", "clear", "2"),
    ("77-explanations", "strength", "contested", "1"),
    ("77-explanations", "strength", "tie", "3"),
    ("78-sensitivity", "flip", "one_change", "4"),
    ("79-reconstruction", "independent", "yes", "4"),
    ("79-reconstruction", "independent", "no", "3"),
    ("79-reconstruction", "verdicts", "exact", "3"),
    ("79-reconstruction", "verdicts", "pass", "3"),
    ("79-reconstruction", "verdicts", "order", "2"),
    ("79-reconstruction", "verdicts", "fail", "0"),
    ("80-gaps", "rows", "count", "7"),
    ("80-gaps", "fix_type", "new field", "4"),
    ("80-gaps", "fix_type", "new relationship", "1"),
    ("80-gaps", "new_dimension", "count", "0"),
    ("81-sources", "rows", "count", "23"),
    ("81-sources", "kind", "theory", "8"),
    ("82-summary", "levelfield", "unique_by_rule", "21"),
    ("82-summary", "explanations", "integrated_wins", "3"),
    ("82-summary", "reconstruction", "failures", "0"),
):
    check(
        p12_value(step, case, metric) == expected,
        f"Phase Twelve {step} {case} {metric} is {expected} "
        f"(found {p12_value(step, case, metric)})",
    )

for name in (
    "phase12-freeze.csv",
    "phase12-systems.csv",
    "phase12-coverage.csv",
    "phase12-levelfield.csv",
    "phase12-reproducibility.csv",
    "phase12-explanations.csv",
    "phase12-reconstruction.csv",
    "phase12-gaps.csv",
    "phase12-sources.csv",
    "phase12-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

# -------------------------------------------------------------- phase thirteen

aa_doc = (HERE / "AA-phase-thirteen.md").read_text(encoding="utf-8")
for phrase in (
    "not a second rater",
    "0.949",
    "66 filled, 11 partial, 1 not applicable",
    "23 of 24",
    "5 of 6",
    "In **3 of 6**",
    "seven weighting scenarios",
    "identical",
    "**6 of 8**",
    "No counterexample needs a new dimension",
    "not yet demonstrated",
):
    check(phrase in aa_doc, f"AA states {phrase!r}")

freeze13 = read_csv(HERE / "data" / "phase13-freeze.csv")
check(len(freeze13) == 6, f"the Phase Thirteen freeze has 6 components (found {len(freeze13)})")
check(
    sum(1 for row in freeze13 if row["changed"] != "no") == 0,
    "no frozen component changed in the Phase Thirteen pass",
)

rec13 = read_csv(HERE / "data" / "phase13-reconstruction.csv")
check(len(rec13) == 6, f"the second reconstruction has 6 systems (found {len(rec13)})")
check(
    all(all(row[h].strip() for h in headings12) for row in rec13),
    "the second pass fills all thirteen headings in every system",
)
check(
    sum(1 for row in rec13 if row["divergence"] != "none") == 3,
    "three systems show a divergence from the first pass",
)

cov12 = read_csv(HERE / "data" / "phase12-coverage.csv")
cov13 = read_csv(HERE / "data" / "phase13-coverage.csv")
check(len(cov13) == 6, f"the second coverage matrix has 6 rows (found {len(cov13)})")
check(
    [row["id"] for row in cov12] == [row["id"] for row in cov13],
    "the two coverage matrices cover the same six systems in the same order",
)
agree = 0
disagree = 0
new_counts = {"filled": 0, "partial": 0, "na": 0}
for old, new in zip(cov12, cov13):
    for heading in headings12:
        new_counts[new[heading]] += 1
        if old[heading] == new[heading]:
            agree += 1
        else:
            disagree += 1
check(agree == 74, f"74 of 78 coverage cells agree (found {agree})")
check(disagree == 4, f"4 coverage cells disagree (found {disagree})")
check(new_counts["filled"] == 67, f"the second pass fills 67 cells (found {new_counts['filled']})")
check(new_counts["partial"] == 10, f"the second pass marks 10 partial (found {new_counts['partial']})")
check(new_counts["na"] == 1, f"the second pass marks 1 not applicable (found {new_counts['na']})")

cov_diff = read_csv(HERE / "data" / "phase13-coverage-diff.csv")
check(len(cov_diff) == 4, f"the disagreement register has 4 rows (found {len(cov_diff)})")
check(
    sum(1 for row in cov_diff if row["disposition"] == "accepted") == 3,
    "three coverage disagreements are accepted",
)
check(
    sum(1 for row in cov_diff if row["disposition"] == "open") == 1,
    "one coverage disagreement stays open",
)
check(
    sum(1 for row in cov_diff if row["phase13"] != "filled") == 0,
    "every coverage disagreement is an upgrade to filled",
)
check(
    all(row["cell"] in {"emergent", "cross_level"} for row in cov_diff),
    "every coverage disagreement is in emergence or cross-level",
)

level13 = read_csv(HERE / "data" / "phase13-levelfield.csv")
check(len(level13) == 24, f"the level-field audit has 24 entries (found {len(level13)})")
check(
    sum(1 for row in level13 if row["rule_determined"] == "yes") == 21,
    "21 level-field entries are determined by the rules",
)
check(
    sum(1 for row in level13 if row["verdict"] == "necessary") == 1,
    "one convention is necessary",
)
check(
    sum(1 for row in level13 if row["verdict"] == "avoidable") == 1,
    "one convention is avoidable",
)
check(
    sum(1 for row in level13 if row["verdict"] == "underspecified") == 1,
    "one convention is underspecified",
)

score13 = read_csv(HERE / "data" / "phase13-scoring.csv")
check(len(score13) == 18, f"the re-score has 18 rows (found {len(score13)})")
check(
    sum(1 for row in score13 if row["changed"] != "0") == 4,
    "four re-score rows carry a change",
)
check(
    sum(int(row["changed"]) for row in score13) == 4,
    "four score cells changed in total",
)
check(
    all(
        all(row[c] in {"0", "1", "2"} for c in ("structural", "mechanistic", "causal", "predictive", "emergent", "uncertainty", "reconstruct"))
        for row in score13
    ),
    "every re-score is 0, 1 or 2",
)

weights13 = read_csv(HERE / "data" / "phase13-weights.csv")
check(len(weights13) == 42, f"the weighting table has 42 rows (found {len(weights13)})")
check(
    sum(int(row["changed"]) for row in weights13) == 0,
    "no weighting scenario changes a winner",
)

ver13 = read_csv(HERE / "data" / "phase13-verification.csv")
check(len(ver13) == 8, f"the verification table has 8 tests (found {len(ver13)})")
check(
    sum(1 for row in ver13 if row["route2"] == "yes") == 6,
    "six tests have a second route",
)
check(
    sum(1 for row in ver13 if row["agreement"].startswith("agree")) == 6,
    "all six second routes agree",
)

adv13 = read_csv(HERE / "data" / "phase13-counterexamples.csv")
check(len(adv13) == 6, f"the counterexample register has 6 rows (found {len(adv13)})")
check(
    len({row["type"] for row in adv13}) == 6,
    "the six counterexamples are of six different kinds",
)
check(
    sum(1 for row in adv13 if row["changes"] == "dimension") == 0,
    "no counterexample needs a new dimension",
)
check(
    sum(1 for row in adv13 if row["changes"] == "rule") == 2,
    "two counterexamples need a rule change",
)

rev13 = read_csv(HERE / "data" / "phase13-revisions.csv")
check(len(rev13) == 4, f"four classifications are revised (found {len(rev13)})")

p13 = read_csv(HERE / "data" / "phase13-results.csv")
check(len(p13) == 151, f"Phase Thirteen results have 151 rows (found {len(p13)})")


def p13_value(step: str, case: str, metric: str) -> str | None:
    for row in p13:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("83-freeze", "baseline", "components", "6"),
    ("83-freeze", "baseline", "changed", "0"),
    ("83-freeze", "baseline", "guards_present", "6"),
    ("84-reconstruction", "systems", "count", "6"),
    ("84-reconstruction", "headings", "non_empty", "78"),
    ("85-coverage", "cells", "agree", "74"),
    ("85-coverage", "cells", "differ", "4"),
    ("85-coverage", "cells", "agreement_rate", "0.949"),
    ("85-coverage", "revised", "filled", "66"),
    ("85-coverage", "revised", "partial", "11"),
    ("85-coverage", "revised", "na", "1"),
    ("85-coverage", "upgrades", "count", "4"),
    ("85-coverage", "downgrades", "count", "0"),
    ("86-levelfield", "rule_determined", "count", "21"),
    ("86-levelfield", "conventions", "count", "3"),
    ("86-levelfield", "verdict", "necessary", "1"),
    ("86-levelfield", "verdict", "avoidable", "1"),
    ("86-levelfield", "verdict", "underspecified", "1"),
    ("86-levelfield", "reproduced", "with_usable_conventions", "23"),
    ("87-scoring", "cells", "compared", "126"),
    ("87-scoring", "cells", "changed", "4"),
    ("87-scoring", "winners", "agree", "5"),
    ("87-scoring", "winners", "differ", "1"),
    ("87-scoring", "identical", "winner_and_runner_up", "3"),
    ("87-scoring", "cross-level", "wins_with_advantage", "2"),
    ("87-scoring", "cross-level", "no_advantage", "4"),
    ("88-weights", "scenarios", "count", "7"),
    ("88-weights", "cells", "changed_total", "0"),
    ("88-weights", "stable", "systems", "6"),
    ("89-reliability", "criteria", "high_correlation", "1"),
    ("89-reliability", "halo", "criteria_where_c_is_highest", "3"),
    ("90-verification", "route2", "yes", "6"),
    ("90-verification", "route2", "agree", "6"),
    ("91-adversarial", "changes", "dimension", "0"),
    ("91-adversarial", "changes", "rule", "2"),
    ("91-adversarial", "revisions", "count", "4"),
):
    check(
        p13_value(step, case, metric) == expected,
        f"Phase Thirteen {step} {case} {metric} is {expected} "
        f"(found {p13_value(step, case, metric)})",
    )

for name in (
    "phase13-freeze.csv",
    "phase13-reconstruction.csv",
    "phase13-coverage.csv",
    "phase13-coverage-diff.csv",
    "phase13-levelfield.csv",
    "phase13-scoring.csv",
    "phase13-weights.csv",
    "phase13-verification.csv",
    "phase13-counterexamples.csv",
    "phase13-revisions.csv",
    "phase13-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

a_register = (HERE / "A-concept-register.md").read_text(encoding="utf-8")
check("260 rows" in a_register, "the concept-register file records 260 rows")
check("C-236" in a_register, "the concept-register file records the last id")
check("Q-152" in questions, "the question file records Q-152")
check("UF-H110" in questions, "the question file records the last hypothesis")
check("| 92 |" in questions, "the agenda reaches step 92")
check("Phase Thirteen audits Phase Twelve" in readme, "README indexes the Phase Thirteen audit")

# -------------------------------------------------------------- phase fourteen

ab_doc = (HERE / "AB-phase-fourteen.md").read_text(encoding="utf-8")
for phrase in (
    "A gain in coverage alone is a tie",
    "1.00 to 0.09",
    "two minimal wins, three ties and one indeterminate",
    "Clear wins: 0",
    "24 usable",
    "6 of 6 match",
    "T7 remains the weakest",
    "earns its complexity only through",
    "indeterminate",
):
    check(phrase in ab_doc, f"AB states {phrase!r}")

freeze14 = read_csv(HERE / "data" / "phase14-freeze.csv")
check(len(freeze14) == 8, f"the Phase Fourteen freeze has 8 items (found {len(freeze14)})")
check(
    sum(1 for row in freeze14 if row["changed"] != "no") == 0,
    "no preserved item changed in Phase Fourteen",
)

crit14 = read_csv(HERE / "data" / "phase14-criteria.csv")
check(len(crit14) == 7, f"the criteria table has 7 rows (found {len(crit14)})")
check(
    sum(1 for row in crit14 if row["id"].startswith("C")) == 4,
    "four functions are scored",
)
check(
    sum(1 for row in crit14 if row["id"].startswith("R")) == 3,
    "three criteria are retired",
)

scores14 = read_csv(HERE / "data" / "phase14-scores.csv")
check(len(scores14) == 18, f"the four-function score set has 18 rows (found {len(scores14)})")
check(
    len({row["system"] for row in scores14}) == 6,
    "the score set covers 6 systems",
)
check(
    sum(1 for row in scores14 for f in ("coverage", "mechanism", "prediction", "reconstruction") if row[f] == "?") == 1,
    "one score cell is unknown",
)

gain14 = read_csv(HERE / "data" / "phase14-gain.csv")
check(len(gain14) == 6, f"the gain table has 6 rows (found {len(gain14)})")
check(sum(1 for row in gain14 if row["verdict"] == "win") == 2, "two integrated wins")
check(sum(1 for row in gain14 if row["verdict"] == "tie") == 3, "three ties")
check(
    sum(1 for row in gain14 if row["verdict"] == "indeterminate") == 1,
    "one indeterminate verdict",
)
check(sum(1 for row in gain14 if row["strength"] == "clear") == 0, "no clear integrated win")
check(
    sum(1 for row in gain14 if row["basis"] == "coverage") == 0,
    "no win rests on coverage alone",
)

treat14 = read_csv(HERE / "data" / "phase14-treatment.csv")
check(len(treat14) == 6, f"the treatment table has 6 rows (found {len(treat14)})")
check(sum(1 for row in treat14 if row["T1_report"] == "win") == 2, "report gives two wins")
check(sum(1 for row in treat14 if row["T2_penalty"] == "win") == 0, "penalty gives no win")
check(sum(1 for row in treat14 if row["T3_constraint"] == "win") == 2, "constraint gives two wins")
check(sum(1 for row in treat14 if row["T4_weighted"] == "win") == 0, "weighting gives no win")

adv14 = read_csv(HERE / "data" / "phase14-adversarial.csv")
check(len(adv14) == 6, f"the adversarial set has 6 cases (found {len(adv14)})")
check(
    all(all(x in {"0", "1", "2"} for x in row["simpler"].split(",")) for row in adv14),
    "every simpler vector is on the scale",
)

level14 = read_csv(HERE / "data" / "phase14-levelfield.csv")
check(len(level14) == 24, f"the repaired level field has 24 entries (found {len(level14)})")
check(
    sum(1 for row in level14 if row["status"] == "rule") == 23,
    "23 entries are determined by rule",
)
check(
    sum(1 for row in level14 if row["status"] == "documented convention") == 1,
    "one entry is a documented convention",
)
check(
    sum(1 for row in level14 if row["status"] == "underspecified") == 0,
    "no entry is underspecified",
)
check(
    sum(1 for row in level14 if row["field"] == "composition" and row["value"].startswith("none")) == 1,
    "one item has no composition relation",
)

comp14 = read_csv(HERE / "data" / "phase14-comparison.csv")
check(len(comp14) == 6, f"the comparison has 6 systems (found {len(comp14)})")

p14 = read_csv(HERE / "data" / "phase14-results.csv")
check(len(p14) == 116, f"Phase Fourteen results have 116 rows (found {len(p14)})")


def p14_value(step: str, case: str, metric: str) -> str | None:
    for row in p14:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("93-freeze", "records", "count", "8"),
    ("93-freeze", "guards", "present", "8"),
    ("93-freeze", "changed", "count", "0"),
    ("94-criteria", "functions", "count", "4"),
    ("94-criteria", "retired", "count", "3"),
    ("95-scores", "rows", "count", "18"),
    ("95-scores", "unknown", "cells", "1"),
    ("96-gain", "verdict", "win", "2"),
    ("96-gain", "verdict", "tie", "3"),
    ("96-gain", "verdict", "indeterminate", "1"),
    ("96-gain", "strength", "clear", "0"),
    ("96-gain", "basis", "coverage", "0"),
    ("97-correlation", "old_phase12_pair", "causal~predictive", "1.00"),
    ("97-correlation", "old_phase13_pair", "causal~predictive", "0.86"),
    ("97-correlation", "new_pair", "mechanism~prediction", "0.09"),
    ("97-correlation", "new", "high", "0"),
    ("98-complexity", "T1_report", "integrated_wins", "2"),
    ("98-complexity", "T2_penalty", "integrated_wins", "0"),
    ("98-complexity", "T3_constraint", "integrated_wins", "2"),
    ("98-complexity", "T4_weighted", "integrated_wins", "0"),
    ("99-adversarial", "cases", "match", "6"),
    ("100-levelfield", "underspecified", "count", "0"),
    ("100-levelfield", "usable", "count", "24"),
    ("101-verification", "family", "brackets_reference", "0"),
    ("101-verification", "uniform", "code_vs_analytic", "0.03%"),
    ("101-verification", "fraction=0.10", "lifetime_Gyr", "10.36"),
    ("102-summary", "verdict", "clear_integrated_wins", "0"),
    ("102-summary", "verdict", "minimal_integrated_wins", "2"),
):
    check(
        p14_value(step, case, metric) == expected,
        f"Phase Fourteen {step} {case} {metric} is {expected} "
        f"(found {p14_value(step, case, metric)})",
    )

for name in (
    "phase14-freeze.csv",
    "phase14-criteria.csv",
    "phase14-scores.csv",
    "phase14-gain.csv",
    "phase14-complexity.csv",
    "phase14-treatment.csv",
    "phase14-adversarial.csv",
    "phase14-levelfield.csv",
    "phase14-verification.csv",
    "phase14-comparison.csv",
    "phase14-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("260 rows" in a_register, "the concept-register file records 260 rows")
check("C-248" in a_register, "the concept-register file records the last id")
check("Q-162" in questions, "the question file records Q-162")
check("UF-H120" in questions, "the question file records the last hypothesis")
check("| 102 |" in questions, "the agenda reaches step 102")
check("Phase Fourteen repairs the scoring" in readme, "README indexes the Phase Fourteen repair")

# --------------------------------------------------------------- phase fifteen

ac_doc = (HERE / "AC-phase-fifteen.md").read_text(encoding="utf-8")
for phrase in (
    "procedural simulation",
    "**5 of 6**",
    "69 of 72",
    "**Only 3 of 8 are prospective",
    "2 of 6 systems",
    "1.37x",
    "No parameter was tuned",
    "provisional",
    "not yet",
):
    check(phrase in ac_doc, f"AC states {phrase!r}")

freeze15 = read_csv(HERE / "data" / "phase15-freeze.csv")
check(len(freeze15) == 7, f"the Phase Fifteen freeze has 7 rules (found {len(freeze15)})")

pred15 = read_csv(HERE / "data" / "phase15-predictions.csv")
check(len(pred15) == 8, f"the prediction register has 8 rows (found {len(pred15)})")
check(
    sum(1 for row in pred15 if row["kind"] == "prospective") == 3,
    "three predictions are prospective",
)
check(
    sum(1 for row in pred15 if row["kind"] == "out_of_sample") == 2,
    "two predictions are out-of-sample",
)
check(
    sum(1 for row in pred15 if row["kind"] == "identity") == 1,
    "one row is an identity, not a prediction",
)
check(
    len({row["system"] for row in pred15 if row["kind"] == "prospective"}) == 2,
    "prospective evidence sits in two systems",
)

assess15 = read_csv(HERE / "data" / "phase15-assessment.csv")
check(len(assess15) == 6, f"the reassessment has 6 systems (found {len(assess15)})")
check(
    sum(1 for row in assess15 if row["best_supported"].startswith("cross-level")) == 1,
    "one integrated win survives",
)
check(
    sum(1 for row in assess15 if row["best_supported"] == "indeterminate") == 1,
    "one system is indeterminate",
)
check(
    sum(1 for row in assess15 if row["phase14"].split(",")[0] == row["simulated"]) == 5,
    "the two channels agree on five verdicts",
)

t715 = read_csv(HERE / "data" / "phase15-t7.csv")
check(len(t715) == 5, f"the T7 table has 5 rows (found {len(t715)})")
check(
    max(float(row["T_c_K"]) for row in t715) == 1.57e7,
    "the reference is the highest temperature in the table",
)
check(
    sum(1 for row in t715 if "uniform" in row["profile"]) == 1,
    "the uniform case is preserved",
)

t815 = read_csv(HERE / "data" / "phase15-t8.csv")
check(len(t815) == 6, f"the T8 table has 6 rows (found {len(t815)})")
check(
    sum(1 for row in t815 if row["source"].startswith("fuel")) == 1,
    "the fuel fraction is recorded as a source",
)
check(
    sum(1 for row in t815 if "round number" in row["source"] or "round number" in row["effect_on_lifetime"]) == 1,
    "the reference provenance is recorded",
)

thr15 = read_csv(HERE / "data" / "phase15-threshold.csv")
check(len(thr15) == 3, f"the threshold table has 3 rows (found {len(thr15)})")
check(
    sum(1 for row in thr15 if row["p14_wins"] != "0") == 1,
    "only one threshold gives a win",
)

p15 = read_csv(HERE / "data" / "phase15-results.csv")
check(len(p15) == 94, f"Phase Fifteen results have 94 rows (found {len(p15)})")


def p15_value(step: str, case: str, metric: str) -> str | None:
    for row in p15:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("103-freeze", "rules", "count", "7"),
    ("103-freeze", "guards", "present", "7"),
    ("104-simulation", "rows", "count", "18"),
    ("104-simulation", "verdict", "win", "1"),
    ("104-simulation", "verdict", "tie", "4"),
    ("104-simulation", "verdict", "indeterminate", "1"),
    ("105-predictions", "kind", "prospective", "3"),
    ("105-predictions", "kind", "out_of_sample", "2"),
    ("105-predictions", "kind", "identity", "1"),
    ("106-assessment", "integrated", "wins", "1"),
    ("106-assessment", "stability", "verdict_unstable", "1"),
    ("107-T7", "family", "spread", "1.20"),
    ("107-T7", "gap", "ratio", "1.37"),
    ("107-T7", "profile_shape", "closes_gap", "0"),
    ("107-T7", "tuned", "parameters", "0"),
    ("108-T8", "agreement", "independent", "0"),
    ("109-threshold", "T1", "p14_wins", "2"),
    ("109-threshold", "T2", "p14_wins", "0"),
    ("109-threshold", "T3", "p14_wins", "0"),
    ("110-agreement", "functions", "cells", "72"),
    ("110-agreement", "functions", "agree", "69"),
    ("110-agreement", "verdicts", "agree", "5"),
    ("111-provenance", "systems_with_prospective", "count", "2"),
    ("112-summary", "verdict", "independent_gain_demonstrated", "no"),
    ("112-summary", "verdict", "simpler_explanation_allowed", "yes"),
):
    check(
        p15_value(step, case, metric) == expected,
        f"Phase Fifteen {step} {case} {metric} is {expected} "
        f"(found {p15_value(step, case, metric)})",
    )

for name in (
    "phase15-freeze.csv",
    "phase15-evidence.csv",
    "phase15-simulation.csv",
    "phase15-predictions.csv",
    "phase15-assessment.csv",
    "phase15-t7.csv",
    "phase15-t8.csv",
    "phase15-threshold.csv",
    "phase15-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("Q-172" in questions, "the question file records Q-172")
check("UF-H130" in questions, "the question file records the last hypothesis")
check("| 112 |" in questions, "the agenda reaches step 112")
check("Phase Fifteen applies the rules" in readme, "README indexes the Phase Fifteen test")

# ----------------------------------------------------------------- phase sixteen

ad_doc = (HERE / "AD-phase-sixteen.md").read_text(encoding="utf-8")
for phrase in (
    "record completeness, not the rule",
    "0 verdict tokens",
    "Four activities, two explanatory structures, one evidence type",
    "structure factor",
    "13.5",
    "p = 0.25",
    "outstanding",
    "not demonstrated",
):
    check(phrase in ad_doc, f"AD states {phrase!r}")

freeze16 = read_csv(HERE / "data" / "phase16-freeze.csv")
check(len(freeze16) == 11, f"the Phase Sixteen freeze has 11 items (found {len(freeze16)})")
guards16 = 0
for row in freeze16:
    source = (HERE / row["source"]).read_text(encoding="utf-8")
    if row["guard"] in source:
        guards16 += 1
check(guards16 == 11, f"every Phase Sixteen guard is present (found {guards16})")

package16 = read_csv(HERE / "data" / "phase16-package.csv")
check(len(package16) == 13, f"the package manifest has 13 items (found {len(package16)})")
check(
    sum(1 for row in package16 if row["status"] == "include") == 7,
    "seven package items are included",
)
check(
    sum(1 for row in package16 if row["status"] == "exclude") == 6,
    "six items are excluded from the package",
)
missing16 = [row["source"] for row in package16 if row["status"] == "include" and not (HERE / row["source"]).exists()]
check(not missing16, f"every included package file exists (missing: {missing16})")
leaks16 = 0
scores16 = 0
for row in package16:
    if row["status"] != "include":
        continue
    path = HERE / row["source"]
    if path.suffix != ".csv":
        continue
    text = path.read_text(encoding="utf-8")
    leaks16 += len(re.findall(r"\b(win|wins|tie|ties|indeterminate|minimal|lose|loses)\b", text, re.IGNORECASE))
    scores16 += len(re.findall(r"\bscore", text, re.IGNORECASE))
check(leaks16 == 0, f"the package data files carry no verdict token (found {leaks16})")
check(scores16 == 0, f"the package data files carry no score (found {scores16})")

class16 = read_csv(HERE / "data" / "phase16-classification.csv")
check(len(class16) == 7, f"the classification has 7 terms (found {len(class16)})")
check(
    sum(1 for row in class16 if row["kind"] == "activity") == 4,
    "four terms are activities",
)
check(
    sum(1 for row in class16 if row["kind"] == "explanatory structure") == 2,
    "two terms are explanatory structures",
)
check(
    sum(1 for row in class16 if row["is_mechanism"] == "yes") == 2,
    "only two terms are mechanisms",
)

water16 = read_csv(HERE / "data" / "phase16-water.csv")
check(len(water16) == 6, f"the water table has 6 records (found {len(water16)})")
check(
    sum(1 for row in water16 if row["mechanism_score"] == "1") == 3,
    "three water records score the mechanism 1",
)

pred16 = read_csv(HERE / "data" / "phase16-predictions.csv")
check(len(pred16) == 10, f"the revised register has 10 rows (found {len(pred16)})")
check(len(pred16[0]) == 11, f"the revised register has 11 fields (found {len(pred16[0])})")
for kind, expected in (
    ("prospective", 3),
    ("out_of_sample", 2),
    ("retrospective", 2),
    ("theoretical_result", 1),
    ("unsuccessful", 1),
    ("validation_unavailable", 1),
):
    check(
        sum(1 for row in pred16 if row["kind"] == kind) == expected,
        f"the register has {expected} {kind} rows",
    )
check(
    len({row["system"] for row in pred16 if row["kind"] == "prospective"}) == 2,
    "prospective evidence still sits in two systems",
)
check(
    sum(1 for row in pred16 if row["kind"] == "prospective" and row["succeeded"].startswith("yes")) == 3,
    "all three prospective rows succeeded",
)

new16 = read_csv(HERE / "data" / "phase16-new-predictions.csv")
check(len(new16) == 4, f"four claims are registered (found {len(new16)})")
check(
    all(row["status"] == "open" for row in new16),
    "no registered claim has an outcome",
)
check(
    len({row["cutoff"] for row in new16}) == 1,
    "the four claims share one cutoff",
)

solar16 = read_csv(HERE / "data" / "phase16-solar.csv")
check(len(solar16) == 10, f"the solar record has 10 rows (found {len(solar16)})")
check(
    sum(1 for row in solar16 if row["kind"] == "measurement") == 5,
    "five measurements are recorded",
)
check(
    any(row["value"] == "5.09e6 per cm2 per s" for row in solar16),
    "the total flux measurement is recorded",
)
check(
    any("not a successful prediction" in row["note"] for row in solar16),
    "the episode is not presented as a success",
)

t716 = read_csv(HERE / "data" / "phase16-t7.csv")
check(len(t716) == 4, f"the T7 closure table has 4 rows (found {len(t716)})")
check(
    max(float(row["f_required"]) for row in t716) > 2.0,
    "the uniform profile needs a structure factor above 2",
)
check(
    min(float(row["f_required"]) for row in t716) < 1.0,
    "the most concentrated profile needs less than 1",
)
check(
    max(float(row["L_over_Lsun"]) for row in t716) < 0.1,
    "no profile reaches the solar luminosity",
)

t816 = read_csv(HERE / "data" / "phase16-t8.csv")
check(len(t816) == 8, f"the T8 record has 8 rows (found {len(t816)})")
check(
    any(row["id"] == "U7" for row in t816),
    "the independent observation is recorded",
)
check(
    any(row["id"] == "U8" for row in t816),
    "the valid comparison is recorded",
)

rob16 = read_csv(HERE / "data" / "phase16-robustness.csv")
check(len(rob16) == 6, f"the robustness table has 6 systems (found {len(rob16)})")
check(
    all(row["distinct"] != "1" for row in rob16),
    "no system keeps one verdict across all seven variants",
)

p16 = read_csv(HERE / "data" / "phase16-results.csv")
check(len(p16) == 122, f"Phase Sixteen results have 122 rows (found {len(p16)})")


def p16_value(step: str, case: str, metric: str) -> str | None:
    for row in p16:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("113-freeze", "guards", "present", "11"),
    ("113-freeze", "changed", "count", "0"),
    ("114-package", "included", "count", "7"),
    ("114-package", "excluded", "count", "6"),
    ("114-package", "verdict_tokens", "in_data_files", "0"),
    ("114-package", "score_tokens", "in_data_files", "0"),
    ("115-classification", "kinds", "activity", "4"),
    ("115-classification", "mechanisms", "count", "2"),
    ("116-water", "historical_verdicts", "count", "4"),
    ("117-predictions", "kind", "prospective", "3"),
    ("117-predictions", "kind", "validation_unavailable", "1"),
    ("117-predictions", "systems_with_prospective", "count", "2"),
    ("118-new", "rows", "count", "4"),
    ("118-new", "tested", "count", "0"),
    ("119-solar", "ratio", "electron_flux", "0.34"),
    ("119-solar", "ratio", "total_flux", "1.008"),
    ("119-solar", "predictive_success", "value", "no"),
    ("120-T7", "family", "f_max", "0.500"),
    ("120-T7", "reference", "f", "1.140"),
    ("120-T7", "requirement", "f_min", "0.904"),
    ("120-T7", "reference_in_window", "value", "1"),
    ("120-T7", "family_shortfall", "factor", "2.28"),
    ("120-T7", "tuned", "parameters", "0"),
    ("120-T7", "integrator", "ratio_n3", "54.18"),
    ("121-T8", "comparison", "factor", "2.27"),
    ("121-T8", "conclusion", "validation_claimed", "no"),
    ("122-robustness", "wins", "min_over_variants", "0"),
    ("122-robustness", "wins", "max_over_variants", "3"),
    ("122-robustness", "sign_test", "positive", "2"),
    ("122-robustness", "sign_test", "negative", "0"),
    ("122-robustness", "sign_test", "p_one_sided", "0.250"),
    ("122-robustness", "threshold_free", "systems_with_any_gain", "2"),
    ("124-summary", "human_evaluator", "status", "outstanding"),
    ("124-summary", "gain", "status", "not demonstrated"),
    ("124-summary", "foundations", "changed", "0"),
):
    check(
        p16_value(step, case, metric) == expected,
        f"Phase Sixteen {step} {case} {metric} is {expected} "
        f"(found {p16_value(step, case, metric)})",
    )

for name in (
    "phase16-freeze.csv",
    "phase16-package.csv",
    "phase16-classification.csv",
    "phase16-water.csv",
    "phase16-predictions.csv",
    "phase16-new-predictions.csv",
    "phase16-solar.csv",
    "phase16-t7.csv",
    "phase16-t8.csv",
    "phase16-robustness.csv",
    "phase16-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("C-272" in a_register, "the concept-register file records the last id")
check("Q-182" in questions, "the question file records Q-182")
check("UF-H140" in questions, "the question file records the last hypothesis")
check("| 124 |" in questions, "the agenda reaches step 124")
check("Phase Sixteen builds the test" in readme, "README indexes the Phase Sixteen package")

ae_doc = (HERE / "AE-phase-seventeen.md").read_text(encoding="utf-8")
for phrase in (
    "Availability is not use",
    "0.188",
    "p = 0.25",
    "false reading",
    "gap of three",
    "class F or class G",
    "Zero new concepts",
    "Q-173",
    "outstanding",
    "metadata only",
):
    check(phrase in ae_doc, f"AE states {phrase!r}")

cap17 = read_csv(HERE / "data" / "phase17-capabilities.csv")
check(len(cap17) == 22, f"the capability register has 22 entries (found {len(cap17)})")
check(len(cap17[0]) == 14, f"the capability register has 14 fields (found {len(cap17[0])})")
for state, expected in (("owner_chatgpt", 16), ("buddy", 3), ("neither", 3)):
    check(
        sum(1 for row in cap17 if row["available_to"] == state) == expected,
        f"{expected} capabilities are available to {state}",
    )
exercised17 = [row for row in cap17 if row["exercised"] == "yes"]
check(len(exercised17) == 2, f"two capabilities were exercised (found {len(exercised17)})")
for row in cap17:
    check(
        row["activation"] in {"none", "oauth", "api_key", "install"},
        f"capability {row['id']} has a known activation",
    )
artifacts17 = {"T17": HERE / "data" / "phase17-doi.csv", "T18": HERE / "lab" / "uff_lab.py"}
for row in exercised17:
    check(
        row["id"] in artifacts17 and artifacts17[row["id"]].exists(),
        f"exercised capability {row['id']} has an artifact",
    )

cross17 = read_csv(HERE / "data" / "phase17-crosswalk.csv")
check(len(cross17) == 12, f"the crosswalk has 12 areas (found {len(cross17)})")
check(
    len({row["area"] for row in cross17}) == 12,
    "the twelve crosswalk areas are distinct",
)
for field in ("question", "disciplines", "check_first", "method", "capabilities", "meaningful_evidence", "limitation", "ceiling_reason"):
    check(
        all(row[field].strip() for row in cross17),
        f"every crosswalk row fills {field}",
    )
cross_classes17 = [row["best_class"] for row in cross17]
check(
    sum(1 for value in cross_classes17 if value in ("A", "B", "C")) == 7,
    "seven areas reach class C or better",
)
check(
    sum(1 for value in cross_classes17 if value in ("D", "E")) == 3,
    "three areas reach class D or E",
)
check(
    sum(1 for value in cross_classes17 if value in ("I", "J")) == 2,
    "two areas cannot exceed a project claim",
)
check("F" not in cross_classes17, "no crosswalk area reaches class F")
check("G" not in cross_classes17, "no crosswalk area reaches class G")
biological17 = {"T12", "T13", "T14"}
for row in cross17:
    if row["id"] in {"X03", "X04", "X08", "X09", "X10"}:
        check(
            not biological17 & set(row["capabilities"].split("; ")),
            f"no biological tool is mapped to mathematical area {row['id']}",
        )

class17 = read_csv(HERE / "data" / "phase17-classes.csv")
check(len(class17) == 10, f"ten evidence classes are defined (found {len(class17)})")
check(
    "".join(row["code"] for row in class17) == "ABCDEFGHIJ",
    "the classes run from A to J",
)
forbidden17 = set()
for row in class17:
    for target in row["forbidden_to"].split(","):
        token = target.strip()
        if token and token != "none":
            forbidden17.add(f"{row['code']}->{token}")
check(len(forbidden17) == 12, f"twelve substitutions are forbidden (found {len(forbidden17)})")
for pair in ("D->F", "D->G", "H->A", "I->A", "J->A", "B->A", "C->E", "C->F", "E->F"):
    check(pair in forbidden17, f"the substitution {pair} is forbidden")

schema17 = read_csv(HERE / "data" / "phase17-schema.csv")
check(len(schema17) == 20, f"the schema has 20 fields (found {len(schema17)})")
check(
    sum(1 for row in schema17 if row["required"] == "yes") == 16,
    "sixteen schema fields are required",
)
check(
    any(row["field"] == "passage_or_data" and row["required"] == "yes" for row in schema17),
    "the passage field is required",
)
check(
    "challenges" in next(row for row in schema17 if row["field"] == "effect_on_explanation")["allowed"],
    "a finding may challenge the existing explanation",
)

seq17 = read_csv(HERE / "data" / "phase17-sequence.csv")
check(len(seq17) == 10, f"the research sequence has 10 steps (found {len(seq17)})")
check(
    all(row["gate"].strip() and row["failure_if_skipped"].strip() for row in seq17),
    "every step has a gate and a failure",
)

prio17 = read_csv(HERE / "data" / "phase17-priorities.csv")
check(len(prio17) == 20, f"the priority register has 20 benchmarks (found {len(prio17)})")
check(
    len({row["group"] for row in prio17}) == 4,
    "the four benchmark groups are present",
)
check(
    sum(1 for row in prio17 if row["priority"] == "1") == 12,
    "twelve benchmarks are priority 1",
)
check(
    all(row["best_class"] != "F" for row in prio17),
    "no benchmark reaches class F",
)

lim17 = read_csv(HERE / "data" / "phase17-limitations.csv")
check(len(lim17) == 13, f"the limitation register has 13 rows (found {len(lim17)})")
check(
    sum(1 for row in lim17 if row["status"] == "mitigated") == 2,
    "two limitations are mitigated",
)
check(
    any("not the full text" in row["limitation"] for row in lim17),
    "metadata is not the full text is recorded",
)

cont17 = read_csv(HERE / "data" / "phase17-continuity.csv")
check(len(cont17) == 9, f"nine Phase Sixteen items are preserved (found {len(cont17)})")
check(
    next(row for row in cont17 if row["id"] == "K09")["status"] == "outstanding",
    "Q-173 is outstanding in the continuity table",
)
check(
    next(row for row in cont17 if row["id"] == "K01")["status"] == "frozen",
    "the Phase Sixteen freeze is preserved",
)

doi17 = read_csv(HERE / "data" / "phase17-doi.csv")
check(len(doi17) == 10, f"the citation snapshot has 10 rows (found {len(doi17)})")
check(
    sum(1 for row in doi17 if row["status"] == "resolved") == 10,
    "ten citations resolved to a record",
)
check(
    sum(1 for row in doi17 if float(row["match_score"]) < 59.3) == 1,
    "one citation sits below the match-score flag",
)
check(
    next(row for row in doi17 if row["id"] == "R7")["match_score"] == "39.3",
    "the Shkuratov lookup records its low score",
)
check(
    all("metadata only" in row["note"] for row in doi17),
    "every citation row says metadata only",
)

env17 = read_csv(HERE / "data" / "phase17-env.csv")
check(len(env17) == 14, f"the environment probe has 14 rows (found {len(env17)})")
env_values17 = {row["item"]: row["value"] for row in env17}
check(env_values17.get("python_version") == "3.12.3", "the probe records the Python version")
check(env_values17.get("wet_lab") == "no", "the probe records that there is no laboratory")
check(env_values17.get("gpu_device") == "no", "the probe records that there is no GPU")

p17 = read_csv(HERE / "data" / "phase17-results.csv")
check(len(p17) == 115, f"Phase Seventeen results have 115 rows (found {len(p17)})")


def p17_value(step: str, case: str, metric: str) -> str | None:
    for row in p17:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("125-capabilities", "rows", "count", "22"),
    ("125-capabilities", "available_to", "owner_chatgpt", "16"),
    ("125-capabilities", "available_to", "buddy", "3"),
    ("125-capabilities", "exercised", "count", "2"),
    ("125-capabilities", "exercised", "without_artifact", "0"),
    ("126-crosswalk", "areas", "count", "12"),
    ("126-crosswalk", "fields", "empty", "0"),
    ("126-crosswalk", "ceiling", "formal_or_better", "7"),
    ("126-crosswalk", "ceiling", "observational", "3"),
    ("126-crosswalk", "ceiling", "project_claim_only", "2"),
    ("126-crosswalk", "ceiling", "experimental", "0"),
    ("126-crosswalk", "ceiling", "unreachable", "F,G"),
    ("126-crosswalk", "discipline", "biological_tool_on_maths_rows", "0"),
    ("127-classes", "classes", "codes", "ABCDEFGHIJ"),
    ("127-classes", "substitutions", "forbidden", "12"),
    ("127-classes", "substitutions", "missing", "none"),
    ("128-schema", "fields", "count", "20"),
    ("128-schema", "fields", "required", "16"),
    ("128-schema", "retrofit", "fill_fraction", "0.200"),
    ("128-schema", "retrofit", "required_fill", "0.188"),
    ("129-statistics", "gain", "positive", "2"),
    ("129-statistics", "gain", "negative", "0"),
    ("129-statistics", "gain", "ties", "13"),
    ("129-statistics", "sign_test", "p_one_sided", "0.250"),
    ("129-statistics", "interval", "cp_low", "0.017"),
    ("129-statistics", "interval", "cp_high", "0.405"),
    ("129-statistics", "interval", "both_exclude_half", "yes"),
    ("129-statistics", "false_reading", "detected", "ties counted as losses"),
    ("129-statistics", "required", "wins_at_0.05", "5"),
    ("129-statistics", "required", "pairs_for_power_0.8", "7"),
    ("129-statistics", "gap", "positive_cells_needed", "3"),
    ("130-citations", "lookups", "count", "10"),
    ("130-citations", "false_match", "ids", "R7"),
    ("130-citations", "false_match", "count", "1"),
    ("130-citations", "metadata_only", "all_rows", "yes"),
    ("131-continuity", "Q-173", "status", "outstanding"),
    ("131-continuity", "phase16_freeze", "guards_present", "11"),
    ("131-continuity", "phase16_freeze", "changed", "0"),
    ("132-separation", "constructs", "listed", "10"),
    ("132-separation", "dimensions", "added", "0"),
    ("132-separation", "concepts", "rows", "272"),
    ("133-deliverables", "report", "phrases_present", "10"),
    ("133-deliverables", "tables", "missing", "none"),
    ("133-deliverables", "priorities", "rows", "20"),
    ("133-deliverables", "priorities", "priority_1", "12"),
    ("133-deliverables", "priorities", "no_benchmark_reaches_F", "yes"),
    ("134-environment", "probes", "count", "14"),
    ("134-environment", "wet_lab", "status", "no"),
    ("135-summary", "capabilities", "exercised", "2"),
    ("135-summary", "capabilities", "available_unused", "20"),
    ("135-summary", "provenance", "doi_false_matches", "1"),
    ("135-summary", "statistics", "gap_to_significance", "3"),
    ("135-summary", "Q-173", "status", "outstanding"),
    ("135-summary", "concepts", "added", "0"),
    ("135-summary", "dimensions", "added", "0"),
):
    check(
        p17_value(step, case, metric) == expected,
        f"Phase Seventeen {step} {case} {metric} is {expected} "
        f"(found {p17_value(step, case, metric)})",
    )

for name in (
    "phase17-capabilities.csv",
    "phase17-crosswalk.csv",
    "phase17-classes.csv",
    "phase17-schema.csv",
    "phase17-sequence.csv",
    "phase17-priorities.csv",
    "phase17-limitations.csv",
    "phase17-continuity.csv",
    "phase17-citations.csv",
    "phase17-doi.csv",
    "phase17-env.csv",
    "phase17-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check(len(rows) == 272, f"Phase Seventeen adds no concept (found {len(rows)})")
check("Q-188" in questions, "the question file records Q-188")
check("UF-H148" in questions, "the question file records the last Phase Seventeen hypothesis")
check("| 135 |" in questions, "the agenda reaches step 135")
check("Phase Seventeen" in readme, "README indexes Phase Seventeen")
check("233 files" in readme, "README records the file count")
check("twenty-two labs" in readme, "README records the lab count")

af_doc = (HERE / "AF-phase-eighteen.md").read_text(encoding="utf-8")
for phrase in (
    "side by side",
    "15 of 23",
    "12 of 12",
    "0 of 5",
    "two-sided",
    "six",
    "neither is an estimate",
    "book review",
    "outstanding",
):
    check(phrase in af_doc, f"AF states {phrase!r}")

audit18 = read_csv(HERE / "data" / "phase18-audit.csv")
check(len(audit18) == 23, f"the source audit has 23 rows (found {len(audit18)})")
check(len(audit18[0]) == 27, f"the source audit has 27 fields (found {len(audit18[0])})")
for state, expected in (("confirmed", 14), ("discrepant", 9), ("unresolved", 0), ("not_measured", 0)):
    check(
        sum(1 for row in audit18 if row["outcome"] == state) == expected,
        f"the audit has {expected} {state} rows",
    )
check(
    sum(1 for row in audit18 if row["resolved"] == "yes") == 15,
    "fifteen sources stand after adjudication",
)
for route, total, stands in (("doi", 12, 12), ("query", 11, 3)):
    subset = [row for row in audit18 if row["route"] == route]
    check(len(subset) == total, f"the {route} route has {total} rows (found {len(subset)})")
    check(
        sum(1 for row in subset if row["resolved"] == "yes") == stands,
        f"{stands} of the {route} rows stand",
    )
for decision, expected in (
    ("rejected_wrong_object", 5),
    ("rejected_wrong_edition", 1),
    ("unresolved_edition_conflict", 1),
    ("unresolved_no_identifier", 1),
    ("accepted_as_publication_of_cited_item", 1),
):
    check(
        sum(1 for row in audit18 if row["adjudication"] == decision) == expected,
        f"the audit has {expected} rows adjudicated {decision}",
    )
check(
    all(row["title_check"] == "absent_in_register" for row in audit18),
    "the register carries no title for any row",
)
check(
    all(row["doi_check"] == "confirmed" for row in audit18 if row["route"] == "doi"),
    "every register DOI resolves to its own record",
)
check(
    all(row["adjudicator"] == "author" for row in audit18 if row["adjudication"]),
    "every adjudication names its adjudicator",
)
check(
    all(row["original_source"] for row in audit18),
    "every audit row keeps the original citation",
)

stats18 = read_csv(HERE / "data" / "phase18-statistics.csv")
check(len(stats18) == 11, f"the statistics table has 11 rows (found {len(stats18)})")
for unit, wins, expected in (("cell", "5", "0.062500"), ("cell", "6", "0.031250"), ("system", "5", "0.062500"), ("system", "6", "0.031250")):
    row = next(item for item in stats18 if item["unit"] == unit and item["wins"] == wins)
    check(
        row["p_two_sided"] == expected,
        f"the two-sided p for {wins} {unit} wins is {expected} (found {row['p_two_sided']})",
    )
check(
    next(item for item in stats18 if item["unit"] == "cell" and item["wins"] == "2")["p_two_sided"]
    == "0.500000",
    "the observed two-sided p is 0.5",
)
check(
    next(item for item in stats18 if item["unit"] == "system" and item["wins"] == "6")
    ["meets_0.05_two_sided"]
    == "yes",
    "the design ceiling passes on six wins and no ties",
)

register12 = HERE / "data" / "phase12-sources.csv"
digest12 = hashlib.sha256(register12.read_bytes()).hexdigest()
check(
    digest12 == "595ea389c0b01f063aadd798a193cbc6766291dc448ed6e20c83feaab6eb3ef4",
    "the Phase Twelve source register is unchanged",
)

p18 = read_csv(HERE / "data" / "phase18-results.csv")
check(len(p18) == 104, f"Phase Eighteen results have 104 rows (found {len(p18)})")


def p18_value(step: str, case: str, metric: str) -> str | None:
    for row in p18:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("136-audit", "sources", "count", "23"),
    ("136-audit", "sources", "rows_with_doi", "12"),
    ("136-audit", "outcome", "confirmed", "14"),
    ("136-audit", "outcome", "discrepant", "9"),
    ("136-audit", "outcome", "not_measured", "0"),
    ("136-audit", "adjudicated", "resolved", "15"),
    ("136-audit", "route_doi", "resolved", "12"),
    ("136-audit", "route_query", "resolved", "3"),
    ("137-failures", "wrong_object", "rows", "5"),
    ("138-fields", "author_check", "confirmed", "17"),
    ("138-fields", "year_check", "confirmed", "15"),
    ("138-fields", "doi", "all_register_dois_agree", "yes"),
    ("139-score", "flagged_by_score", "count", "0"),
    ("139-score", "wrong_object", "caught_by_score", "0"),
    ("139-score", "wrong_object", "caught_by_type_or_title", "5"),
    ("139-score", "R7", "still_flagged", "yes"),
    ("140-statistics", "cell", "wins_for_two_sided_0.05", "6"),
    ("140-statistics", "cell", "gap_two_sided", "4"),
    ("140-statistics", "system", "design_ceiling", "0.031250"),
    ("140-statistics", "system", "all_six_required", "yes"),
    ("141-dependence", "systems", "count", "6"),
    ("142-bookkeeping", "sources", "rows", "23"),
    ("142-bookkeeping", "README", "recorded_count", "twenty-two"),
    ("143-title", "register", "rows_without_title", "23"),
    ("143-title", "agreement", "title_testable", "no"),
    ("144-continuity", "phase16_freeze", "guards_present", "11"),
    ("144-continuity", "Q-173", "status", "outstanding"),
    ("145-summary", "audit", "resolved_after_adjudication", "15"),
    ("145-summary", "score", "detected_wrong_objects", "0 of 5"),
    ("145-summary", "statistics", "gap_two_sided", "4"),
):
    check(
        p18_value(step, case, metric) == expected,
        f"Phase Eighteen {step} {case} {metric} is {expected} "
        f"(found {p18_value(step, case, metric)})",
    )

for name in ("phase18-audit.csv", "phase18-statistics.csv", "phase18-results.csv"):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("Q-193" in questions, "the question file records Q-193")
check("UF-H153" in questions, "the question file records the last Phase Eighteen hypothesis")
check("| 145 |" in questions, "the agenda reaches step 145")
check("Phase Eighteen" in readme, "README indexes Phase Eighteen")

ag_doc = (HERE / "AG-phase-nineteen.md").read_text(encoding="utf-8")
for phrase in (
    "immutable baseline",
    "ten identifiers",
    "22 of 23",
    "Edition identity is part of the audit",
    "five different",
    "no p-value",
    "outstanding",
):
    check(phrase in ag_doc, f"AG states {phrase!r}")

repair19 = read_csv(HERE / "data" / "phase19-remediation.csv")
check(len(repair19) == 11, f"the remediation table has 11 rows (found {len(repair19)})")
check(len(repair19[0]) == 20, f"the remediation table has 20 fields (found {len(repair19[0])})")
check(
    sum(1 for row in repair19 if row["identifier"] != "NONE") == 10,
    "ten of eleven rows carry an identifier",
)
for kind, expected in (
    ("doi", 4),
    ("isbn", 4),
    ("openalex_work", 1),
    ("openlibrary_edition", 1),
    ("none", 1),
):
    check(
        sum(1 for row in repair19 if row["identifier_type"] == kind) == expected,
        f"the repair has {expected} {kind} rows",
    )
check(all(row["original_source"] for row in repair19), "every repaired row keeps the original citation")
check(
    all(row["adjudicator"] == "author" for row in repair19 if row["adjudication"]),
    "every repair decision names its adjudicator",
)
check(
    next(row for row in repair19 if row["id"] == "S17")["identifier"] == "9780813349107",
    "S17 is repaired by the ISBN of the 2015 second edition",
)
check(
    next(row for row in repair19 if row["id"] == "S15")["identifier"] == "NONE",
    "S15 carries no invented identifier",
)

rerun19 = read_csv(HERE / "data" / "phase19-rerun.csv")
check(len(rerun19) == 23, f"the re-run has 23 rows (found {len(rerun19)})")
check(len(rerun19[0]) == 27, f"the re-run has 27 fields (found {len(rerun19[0])})")
for state, expected in (("confirmed", 19), ("discrepant", 3), ("unresolved", 1), ("not_measured", 0)):
    check(
        sum(1 for row in rerun19 if row["outcome"] == state) == expected,
        f"the re-run has {expected} {state} rows",
    )
check(
    sum(1 for row in rerun19 if row["resolved"] == "yes") == 22,
    "twenty-two rows stand after adjudication",
)
check(
    sum(1 for row in rerun19 if row["object_relation"] == "wrong_object") == 0,
    "the re-run returns no wrong object",
)
check(
    sum(1 for row in rerun19 if row["object_relation"] == "related_object") == 1,
    "one row is a related object",
)
check(
    sum(1 for row in rerun19 if row["object_relation"] == "not_identified") == 1,
    "one row is not identified",
)
check(
    sum(1 for row in rerun19 if row["metadata_agreement"] == "all_checked_fields_agree") == 19,
    "nineteen rows agree on every checked field",
)
check(
    sum(1 for row in rerun19 if row["metadata_agreement"] == "difference_documented") == 3,
    "three rows document a difference",
)
check(
    all(row["match_score"] == "not_applicable" for row in rerun19),
    "the identifier route produces no match score",
)
check(all(row["original_source"] for row in rerun19), "every re-run row keeps the original citation")
check(
    sum(1 for row in rerun19 if row["title_check"] in ("confirmed", "partial", "conflict")) == 10,
    "ten rows test the title",
)

layers19 = read_csv(HERE / "data" / "phase19-layers.csv")
check(len(layers19) == 5, f"the layer table has 5 rows (found {len(layers19)})")
check(len({row["layer"] for row in layers19}) == 5, "the five layers are distinct")
check(
    sum(1 for row in layers19 if row["cannot_imply"] != "none") == 4,
    "four implications are forbidden",
)
check(
    all(row["witness"] for row in layers19 if row["cannot_imply"] != "none"),
    "every forbidden implication has a witness",
)
check(
    hashlib.sha256((HERE / "data" / "phase18-audit.csv").read_bytes()).hexdigest()
    == "0967fc09318bf820cb31f45cfff2dd9be457b91e8268ee308ecda5db4746fe28",
    "the Phase Eighteen audit is unchanged",
)

p19 = read_csv(HERE / "data" / "phase19-results.csv")
check(len(p19) == 113, f"Phase Nineteen results have 113 rows (found {len(p19)})")


def p19_value(step: str, case: str, metric: str) -> str | None:
    for row in p19:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("146-baseline", "register", "sha256", "595ea389c0b01f063aadd798a193cbc6766291dc448ed6e20c83feaab6eb3ef4"),
    ("146-baseline", "audit", "sha256", "0967fc09318bf820cb31f45cfff2dd9be457b91e8268ee308ecda5db4746fe28"),
    ("146-baseline", "audit", "resolved", "15"),
    ("146-baseline", "audit", "not_resolved", "8"),
    ("147-repair", "rows", "with_identifier", "10"),
    ("147-repair", "identifier_type", "doi", "4"),
    ("147-repair", "identifier_type", "isbn", "4"),
    ("147-repair", "titles", "verified", "10"),
    ("147-repair", "adjudication", "independent", "0"),
    ("148-rerun", "outcome", "confirmed", "19"),
    ("148-rerun", "outcome", "discrepant", "3"),
    ("148-rerun", "outcome", "unresolved", "1"),
    ("148-rerun", "adjudicated", "resolved", "22"),
    ("148-rerun", "adjudicated", "not_resolved", "1"),
    ("148-rerun", "transport", "retrieved", "22"),
    ("148-rerun", "transport", "failed", "0"),
    ("149-objects", "object_relation", "same_object", "21"),
    ("149-objects", "object_relation", "related_object", "1"),
    ("149-objects", "wrong_object", "introduced", "0"),
    ("150-metadata", "agreement", "all_checked_fields_agree", "19"),
    ("150-metadata", "agreement", "difference_documented", "3"),
    ("150-metadata", "title_check", "tested", "10"),
    ("151-editions", "isbn", "records", "4"),
    ("151-editions", "isbn", "records_with_an_edition_field", "0"),
    ("151-editions", "editions", "silently_replaced", "0"),
    ("152-layers", "layers", "count", "5"),
    ("152-layers", "implications", "forbidden", "4"),
    ("152-layers", "layers", "merged", "0"),
    ("153-statistics", "phase", "new_p_values", "0"),
    ("153-statistics", "phase", "new_claims", "0"),
    ("154-score", "rerun", "scores_produced", "0"),
    ("154-score", "rerun", "identified_without_score", "22"),
    ("155-continuity", "phase16_freeze", "guards_present", "11"),
    ("155-continuity", "concepts", "rows", "272"),
    ("156-summary", "rerun", "resolved", "22"),
    ("156-summary", "repair", "identifiers_added", "10"),
):
    check(
        p19_value(step, case, metric) == expected,
        f"Phase Nineteen {step} {case} {metric} is {expected} "
        f"(found {p19_value(step, case, metric)})",
    )

for name in (
    "phase19-remediation.csv",
    "phase19-rerun.csv",
    "phase19-layers.csv",
    "phase19-results.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("Q-200" in questions, "the question file records Q-200")
check("UF-H161" in questions, "the question file records the last Phase Nineteen hypothesis")
check("| 156 |" in questions, "the agenda reaches step 156")
check("Phase Nineteen" in readme, "README indexes Phase Nineteen")

ah_doc = (HERE / "AH-phase-twenty.md").read_text(encoding="utf-8")
for phrase in (
    "23 of 23",
    "provisional",
    "0 flips",
    "reproduction, not an independent re-score",
    "Busta 108",
    "Four of four editions",
    "outstanding",
):
    check(phrase in ah_doc, f"AH states {phrase!r}")

archives20 = read_csv(HERE / "data" / "phase20-archives.csv")
check(len(archives20) == 8, f"the archive table has 8 rows (found {len(archives20)})")
check(len(archives20[0]) == 7, f"the archive table has 7 fields (found {len(archives20[0])})")
check(
    sum(1 for row in archives20 if row["request_status"] == "timed_out") == 1,
    "one archive request was not measured",
)
check(
    any("W7248120058" in row["result"] for row in archives20),
    "the archive table records the OpenAlex key for S15",
)
check(
    any(row["request_status"] == "fetched_pdf_text_not_extracted" for row in archives20),
    "the finding aid is recorded as fetched without text extraction",
)

editions20 = read_csv(HERE / "data" / "phase20-editions.csv")
check(len(editions20) == 4, f"the edition table has 4 rows (found {len(editions20)})")
check(len(editions20[0]) == 12, f"the edition table has 12 fields (found {len(editions20[0])})")
check(
    all(row["edition_agrees"] == "yes" for row in editions20),
    "every ISBN edition is confirmed by a record",
)
check(
    sum(1 for row in editions20 if row["year_agrees"] == "yes") == 3,
    "three edition years agree exactly",
)
check(
    sum(1 for row in editions20 if row["year_agrees"] == "partial") == 1,
    "one edition year is split between catalogues",
)

review20 = read_csv(HERE / "data" / "phase20-review.csv")
check(len(review20) == 3, f"the review packet has 3 items (found {len(review20)})")
check(len(review20[0]) == 10, f"the review packet has 10 fields (found {len(review20[0])})")
check(
    all(row["reviewer_decision"] == "BLANK" and row["reviewer_note"] == "BLANK" for row in review20),
    "every reviewer field is blank",
)
check(
    all(row["second_route_agrees"] == "yes" for row in review20),
    "the second route agrees with all three decisions",
)
check(
    all(row["status"] == "awaiting_independent_review" for row in review20),
    "every review item awaits a reviewer",
)

reconcile20 = read_csv(HERE / "data" / "phase20-reconcile.csv")
check(len(reconcile20) == 6, f"the reconciliation has 6 systems (found {len(reconcile20)})")
check(len(reconcile20[0]) == 11, f"the reconciliation has 11 fields (found {len(reconcile20[0])})")
check(
    sum(int(row["sources"]) for row in reconcile20) == 23,
    "the six systems carry all 23 sources",
)
check(
    sum(int(row["standing"]) for row in reconcile20) == 23,
    "all 23 sources stand in the reconciliation",
)
check(
    sum(int(row["standards_based"]) for row in reconcile20) == 20,
    "twenty sources carry a standards-based identifier",
)
check(
    sum(int(row["index_keys"]) for row in reconcile20) == 3,
    "three sources carry a database key",
)
check(all(row["flips"] == "no" for row in reconcile20), "no Phase Twelve verdict flips")

p20 = read_csv(HERE / "data" / "phase20-results.csv")
check(len(p20) == 107, f"Phase Twenty results have 107 rows (found {len(p20)})")


def p20_value(step: str, case: str, metric: str) -> str | None:
    for row in p20:
        if row["step"] == step and row["case"] == case and row["metric"] == metric:
            return row["value"]
    return None


for step, case, metric, expected in (
    ("157-baseline", "phase19", "resolved", "22"),
    ("157-baseline", "phase19", "not_resolved", "1"),
    ("157-baseline", "phase19", "open_ids", "S15"),
    ("158-archives", "sources", "count", "8"),
    ("158-archives", "request", "returned", "7"),
    ("158-archives", "request", "timed_out", "1"),
    ("158-archives", "request", "measured_negative", "2"),
    ("158-archives", "identifier", "found", "1"),
    ("159-s15", "record", "year", "1927"),
    ("159-s15", "year", "difference", "1"),
    ("159-s15", "record", "volume", "2"),
    ("159-s15", "record", "pages", "31-113"),
    ("159-s15", "standing", "rows", "23"),
    ("159-s15", "identifiers", "standards_based", "20"),
    ("159-s15", "identifiers", "database_keys", "3"),
    ("160-editions", "edition", "agrees", "4"),
    ("160-editions", "year", "agrees", "3"),
    ("160-editions", "year", "partial", "1"),
    ("161-review", "items", "count", "3"),
    ("161-review", "decision", "blank", "3"),
    ("161-review", "independent", "decisions", "0"),
    ("162-reconcile", "sources", "total", "23"),
    ("162-reconcile", "sources", "standing", "23"),
    ("162-reconcile", "identifiers", "standards_based", "20"),
    ("162-reconcile", "identifiers", "index_keys", "3"),
    ("162-reconcile", "verdicts", "reproduced", "6"),
    ("162-reconcile", "flips", "count", "0"),
    ("163-layers", "transport", "retrieved", "23"),
    ("163-layers", "identification", "same_or_related", "23"),
    ("163-layers", "metadata", "all_checked_fields_agree", "19"),
    ("163-layers", "metadata", "difference_documented", "4"),
    ("163-layers", "inference", "new_p_values", "0"),
    ("164-limits", "reviewers", "independent", "0"),
    ("164-limits", "full_text", "read", "0"),
    ("165-continuity", "phase16_freeze", "guards_present", "11"),
    ("165-continuity", "concepts", "rows", "272"),
    ("166-summary", "rows", "standing", "23"),
    ("166-summary", "verdicts", "flips", "0"),
):
    check(
        p20_value(step, case, metric) == expected,
        f"Phase Twenty {step} {case} {metric} is {expected} "
        f"(found {p20_value(step, case, metric)})",
    )

closure20 = read_csv(HERE / "data" / "phase20-closure.csv")
check(len(closure20) == 7, f"the closure boundary has 7 rows (found {len(closure20)})")
check(len(closure20[0]) == 6, f"the closure boundary has 6 fields (found {len(closure20[0])})")
check(all(row["what_remains"] for row in closure20), "every boundary row says what remains")
check(
    all(token in closure20[0]["evidence"] for token in ("23", "19", "4")),
    "the closure records the standing, confirmed and adjudicated counts",
)
check("0967fc09" in closure20[1]["evidence"], "the closure records the Phase Eighteen hash")
check(
    all(token in closure20[2]["evidence"] for token in ("1927", "1926", "31-113", "Busta 108")),
    "the closure records the S15 year and its archival locator",
)
check(
    "2014" in closure20[3]["evidence"] and "2015" in closure20[3]["evidence"],
    "the closure keeps both Alberts years",
)
check(
    all(token in closure20[4]["evidence"] for token in ("S04", "S22", "S23")),
    "the closure names the three provisional differences",
)
check("0 flips" in closure20[5]["evidence"], "the closure records the reproduction")
check("timed out" in closure20[6]["evidence"], "the closure retains the not measured case")
check("Closure boundary" in ah_doc, "AH states the closure boundary")
check("No Phase Twenty-One is opened" in ah_doc, "AH does not open a new phase")

for name in (
    "phase20-archives.csv",
    "phase20-editions.csv",
    "phase20-review.csv",
    "phase20-reconcile.csv",
    "phase20-results.csv",
    "phase20-closure.csv",
):
    path = HERE / "data" / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        ragged = [
            index
            for index, row in enumerate(reader, start=2)
            if None in row or any(value is None for value in row.values())
        ]
    check(not ragged, f"{name} has no ragged rows (bad: {ragged})")

check("Q-204" in questions, "the question file records Q-204")
check("UF-H166" in questions, "the question file records the last Phase Twenty hypothesis")
check("| 166 |" in questions, "the agenda reaches step 166")
check("Phase Twenty" in readme, "README indexes Phase Twenty")
check("233 files" in readme, "README records the audited file count after Phase Twenty")
check("twenty-two labs" in readme, "README records twenty-two labs")

# ------------------------------------------------------------------- result

print()
if failures:
    print(f"{len(failures)} check(s) failed")
    sys.exit(1)

print("All checks passed.")
print(f"Register: {len(rows)} concepts. Decisions: {len(decisions)} resolved. Field: {len(cells)} cells "
f"({counts['INFERENCE']} inference, {counts['QUESTION']} question, "
f"{counts['TESTED']} tested, {counts['OBSERVATION']} observation). Lab: {len(lab)} rows. "
f"Phase Four: {len(p4)} rows. Audit: {len(a4)} rows. Phase Five: {len(p5)} rows. "
f"Phase Five audit: {len(a5r)} rows. Phase Six: {len(p6)} rows. "
f"Phase Six audit: {len(a6)} rows. Phase Seven: {len(p7)} rows. "
f"Phase Eight: {len(p8)} rows. Phase Nine: {len(p9)} rows. Phase Ten: {len(p10)} rows. "
f"Phase Eleven: {len(p11)} rows. Phase Twelve: {len(p12)} rows. "
        f"Phase Thirteen: {len(p13)} rows. Phase Fourteen: {len(p14)} rows. "
        f"Phase Fifteen: {len(p15)} rows. Phase Sixteen: {len(p16)} rows. "
        f"Phase Seventeen: {len(p17)} rows. Phase Eighteen: {len(p18)} rows. "
        f"Phase Nineteen: {len(p19)} rows. Phase Twenty: {len(p20)} rows.")
