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
            "The first three texts were not stored, so this row now depends on a stored fixture in "
            "integration/tools/replay_tests.py. Replay: A-B overlap 0.9130 with a 20-word run, so B fails the "
            "gate; A-C1 0.2424 with a 3-word run and A-C2 0.0556 with a 1-word run, so both reworded denials "
            "pass. The first run recorded 0.9643 and 0.1333 on texts that are now lost. The outcome is the "
            "same; the figures are not, because the texts are not."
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
            "The comparison takes milliseconds on texts of 9,767 to 39,085 characters, but the figure is not "
            "stable: two runs on the same sizes differed by more than six times at the largest size."
        ),
        "source": "prototype/score-core.js (longestRun); integration/tools/replay_tests.py (fixture and replay)",
        "method": (
            "Three sizes, three repetitions each. Run 1: 9,767 characters 1.26/1.39/1.07 ms; 19,537 "
            "1.15/0.73/1.03; 39,085 2.38/1.62/1.38. Run 2: 4.11/4.76/3.24; 1.26/2.38/1.46; "
            "15.47/9.73/2.93. The screen harness reports 4 ms for a cold run at 40,000 characters. Those two "
            "runs were not archived. The log now keeps every run: integration/field-tests/replay-log.txt."
        ),
        "can_say": (
            "the operation stays in the millisecond range on texts of this size, and the time moves with "
            "what else the machine is doing."
        ),
        "cannot_say": (
            "any figure for the cost, or a growth curve. The largest value in the second run is about eleven "
            "times the smallest in the first, and the two runs do not agree."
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
