#!/usr/bin/env python3
"""Build integration/04-matrix-42.csv from the two axis registers.

Use: python3 integration/tools/make_matrix.py
Writes 42 rows. Idempotent: the file is regenerated, never appended.

The process axis is unnamed in the record. The slot ids are stable. The candidate
labels are H-01 and can be replaced by editing CANDIDATE only; no cell question
depends on them.
"""
import csv
import os

CANDIDATE = {
    "FP-01": "decomposition",
    "FP-02": "generation",
    "FP-03": "verification",
    "FP-04": "integration",
    "FP-05": "completion",
    "FP-06": "regeneration",
}

# id, name, aspect phrase, what fails when the aspect is unaddressed, paired id
ASPECTS = [
    ("FD-01", "Subjectivity", "the subject whose experience registers the unit",
     "the result is recorded but no subject holds it; it cannot be experienced or owned", "FD-02"),
    ("FD-02", "Objectivity", "what a second observer can measure of the unit",
     "the result cannot be checked by anyone else; it is testimony only", "FD-01"),
    ("FD-03", "Inside", "what the unit's boundary contains",
     "the change has no boundary; it leaks into everything and nothing is held", "FD-04"),
    ("FD-04", "Outside", "what the boundary excludes or admits",
     "the unit is sealed; no evidence or material can enter or leave", "FD-03"),
    ("FD-05", "Potentiality", "what the unit may become under changed conditions",
     "the operation has no input; it can only rearrange what is already expressed", "FD-06"),
    ("FD-06", "Actuality", "what the unit is now",
     "the operation produces nothing observable; it remains a possibility", "FD-05"),
    ("FD-07", "Time", "when the unit changes, how long the change takes, and in what order",
     "the change cannot be ordered, dated or compared with another change", "FD-06"),
]

SLOTS = list(CANDIDATE)

# Provenance of the row labels. No row label is the owner's. The two sets on record are
# both the agent's: H-01 below, derived from the six verbs in the recorded method, and the
# set proposed in conversation (interaction, boundary, exchange, organization, feedback,
# transformation). None may be read as a recovered name.
LABEL_ORIGIN = "H-01 agent-derived from the recorded six terms; NOT owner-named"


def prev_slot(slot):
    i = SLOTS.index(slot)
    return SLOTS[i - 1] if i else SLOTS[-1]


def cell_id(slot, dim):
    return "MX-42[{}|{}]".format(slot, dim)


rows = []
for slot in SLOTS:
    for dim, name, phrase, absent, pair in ASPECTS:
        rows.append({
            "cell_id": cell_id(slot, dim),
            "process_slot": slot,
            "candidate_label": CANDIDATE[slot],
            "label_origin": LABEL_ORIGIN,
            "dimension_id": dim,
            "dimension": name,
            "question": "What does {} do to {}?".format(CANDIDATE[slot], phrase),
            "depends_on": "{}; {}".format(cell_id(prev_slot(slot), dim), cell_id(slot, pair)),
            "if_absent": absent,
            "status": "QUESTION",
        })

assert len(rows) == 42, len(rows)
assert len({r["cell_id"] for r in rows}) == 42

out = os.path.join(os.path.dirname(__file__), "..", "04-matrix-42.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("wrote {} rows to {}".format(len(rows), os.path.normpath(out)))
