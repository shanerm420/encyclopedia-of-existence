#!/usr/bin/env python3
"""Build integration/05-field-observations.csv from the 42-cell matrix.

Use: python3 integration/tools/make_observations.py

The matrix supplies the 42 locations and their questions. This script adds, for each
location, its stage and any observation that has a real source. Nothing is inferred:
a row with no source stays QUESTION, and its observation fields stay empty.

Stage rules (also enforced by check_package.py):
  QUESTION    - the question exists; no example is recorded.
  OBSERVATION - a real, dated, repeatable occurrence, with a source and a method.
  TESTED      - a defined examination with a result and a stated limitation.

A location is not a law. No row states what must happen at its intersection.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)

STAGES = {"QUESTION", "OBSERVATION", "TESTED"}

# Only entries with a source that exists in this repository are listed.
OBS = {
    "MX-42[FP-03|FD-02]": {
        "stage": "TESTED",
        "observation": (
            "The screen's originality gate compares shared wording, not meaning. A negation inserted "
            "into a claim is caught; the same negation, reworded, is not."
        ),
        "source": (
            "prototype/score-core.js (jaccard, longestRun); prototype/reconstruction.html line 357 "
            "(passes when overlap < 0.60 and no copied run of 6 words)"
        ),
        "method": (
            "Ran jaccard and longestRun on one claim A, an in-place negation B, and a reworded negation C. "
            "Result: A-B 0.9643 with a 12-word run, so B fails the gate; A-C 0.1333 with a 2-word run, "
            "so C passes while denying A."
        ),
        "can_say": (
            "at this location the system applies one stated procedure to text and returns a repeatable "
            "number; any observer who runs it gets the same value."
        ),
        "cannot_say": (
            "that the procedure reaches meaning. A reworded reversal passes it. This is a boundary of the "
            "gate's claim, not a defect: the gate was built to detect copying."
        ),
        "eligible_test": "",
    },
    "MX-42[FP-03|FD-07]": {
        "stage": "TESTED",
        "observation": (
            "The comparison takes between 0.7 and 2.4 milliseconds on texts of 9,767 to 39,085 characters, "
            "and the time does not rise cleanly with size."
        ),
        "source": "prototype/score-core.js (longestRun)",
        "method": (
            "Three runs at each of three sizes: 9,767 characters 1.26/1.39/1.07 ms; 19,537 characters "
            "1.15/0.73/1.03 ms; 39,085 characters 2.38/1.62/1.38 ms. The screen harness reports 4 ms for a "
            "cold run at 40,000 characters."
        ),
        "can_say": "the operation is of order milliseconds at these sizes, and the magnitude repeats.",
        "cannot_say": (
            "a growth curve. The spread inside one size reaches 1.7 times, so the measurement is repeatable "
            "in magnitude, not in detail."
        ),
        "eligible_test": "",
    },
    "MX-42[FP-04|FD-07]": {
        "stage": "TESTED",
        "observation": (
            "One byte added to a screen changes its content identifier; rewriting the version line does not."
        ),
        "source": "prototype/stamp-version.py (digest, PATTERN)",
        "method": (
            "Imported digest() from the tool. Original 000b35c061; one space added 9e6f05c013 (changed); "
            "version line replaced by a different hash gave 000b35c061 (unchanged)."
        ),
        "can_say": (
            "the identifier follows the content and not the stamp, so two files with the same content get "
            "the same identifier."
        ),
        "cannot_say": "that integration preserves order in general. This is one identity rule of one tool.",
        "eligible_test": "",
    },
    "MX-42[FP-06|FD-04]": {
        "stage": "TESTED",
        "observation": (
            "Rebuilding the matrix and the register from their generators produced byte-identical files."
        ),
        "source": "integration/tools/make_matrix.py; integration/tools/make_observations.py",
        "method": (
            "Copied both files to a temporary path, ran both generators, and compared. No difference. "
            "Rows: 42 and 42."
        ),
        "can_say": (
            "the field's data is reproducible from its generators; a rebuild does not alter a location or "
            "its question."
        ),
        "cannot_say": (
            "that the content is right. Stability shows the build is deterministic, not that the questions "
            "are the right questions."
        ),
        "eligible_test": "",
    },
}

# A test is eligible now only if it needs no learner and no session. The study is frozen.
ELIGIBLE = {}

FIELDS = [
    "cell_id", "process_slot", "candidate_label", "label_origin", "dimension", "dimension_name",
    "question", "stage", "observation", "source", "method", "can_say", "cannot_say", "eligible_test",
]


def main():
    src = os.path.join(PKG, "04-matrix-42.csv")
    with open(src, newline="", encoding="utf-8") as f:
        cells = list(csv.DictReader(f))

    rows = []
    for c in cells:
        cid = c["cell_id"]
        o = OBS.get(cid, {})
        stage = o.get("stage", "QUESTION")
        assert stage in STAGES, stage
        rows.append({
            "cell_id": cid,
            "process_slot": c["process_slot"],
            "candidate_label": c["candidate_label"],
            "label_origin": c["label_origin"],
            "dimension": c["dimension_id"],
            "dimension_name": c["dimension"],
            "question": c["question"],
            "stage": stage,
            "observation": o.get("observation", ""),
            "source": o.get("source", ""),
            "method": o.get("method", ""),
            "can_say": o.get("can_say", ""),
            "cannot_say": o.get("cannot_say", ""),
            "eligible_test": o.get("eligible_test") or ELIGIBLE.get(cid, ""),
        })

    assert len(rows) == 42, len(rows)
    out = os.path.join(PKG, "05-field-observations.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    counts = {}
    for r in rows:
        counts[r["stage"]] = counts.get(r["stage"], 0) + 1
    print("wrote {} rows to {}".format(len(rows), os.path.normpath(out)))
    for k in sorted(counts):
        print("  {}: {}".format(k, counts[k]))


if __name__ == "__main__":
    main()
