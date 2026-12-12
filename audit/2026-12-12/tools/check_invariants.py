#!/usr/bin/env python3
"""Cross-document invariants for the reconstruction study (protocol v2).

Usage:
    python3 check_invariants.py <dir>

<dir> must contain learner-test-protocol.md, learner-recruitment-pack.md and
marker-packet.md. Exit 0 when every invariant holds, 1 when any fails, 2 when a
file is missing.

This is a text-consistency checker. It does not judge whether the documents are
right; it only detects the specific defects named in each invariant.

Revision 2 (audit finding T-01): multi-line phrases are matched on a whitespace-
flattened copy, and the two "leading language" checks are scoped to the session
script and the information sheet, because the pack quotes the removed v1 phrases
in its version note on purpose.
"""
import pathlib
import re
import sys

NAMES = ("learner-test-protocol.md", "learner-recruitment-pack.md", "marker-packet.md")


def flat(s):
    """Collapse every run of whitespace, including newlines, to one space."""
    return re.sub(r"\s+", " ", s).strip()


def main(root):
    d = pathlib.Path(root)
    missing = [n for n in NAMES if not (d / n).is_file()]
    if missing:
        print("MISSING: " + ", ".join(missing))
        return 2
    P, R, M = [(d / n).read_text() for n in NAMES]
    Pf, Rf, Mf = flat(P).lower(), flat(R).lower(), flat(M).lower()
    low = (P + R + M).lower()
    ck = []

    def add(name, ok):
        ck.append((name, bool(ok)))

    # Sections used by the scoped neutrality checks.
    script = flat(P.split("## 2. Session script")[1].split("## 3.")[0]).lower()
    sheet = flat(R.split("## 2. Information sheet")[1].split("## 3. Consent")[0]).lower()

    # --- structure and rubric ------------------------------------------------
    add("protocol defines D1-D7", all(f"**D{i}." in P for i in range(1, 8)))
    add("packet has a D1-D7 definition row",
        all(re.search(rf"^\| D{i} \|", M, re.M) for i in range(1, 7))
        and any(ln.startswith("| D7 |") and "Consistency with the evidence" in ln
                for ln in M.splitlines()))
    add("protocol says seven dimensions", "seven dimensions" in Pf)
    add("packet says seven dimensions", "seven" in Mf)
    add("no six-dimension wording anywhere", "six dimensions" not in low)
    add("protocol record: 7 checks", "n of 7" in Pf and "passed __ of 7" in Pf)
    add("copied run spans why1, missed, survived",
        "across `why1`, `missed` and `survived`" in Pf)

    # --- shared constructs ---------------------------------------------------
    add("D3 one construct",
        "preservation of what remains true" in Pf and "preservation of what remains true" in Mf)
    d3row = next((ln for ln in M.splitlines() if ln.startswith("| D3 |")), "")
    add("D3 row does not use the old construct", "relevant evidence" not in d3row.lower())
    add("D7 in both pass conditions",
        "d7 ≥ 2" in Pf and "d1, d2, d4 and d7 each score at least 2" in Mf)
    add("OVER-DISCARD in both", "over-discard" in Pf and "over-discard" in Mf)
    add("OVER-ADD threshold is D7 <= 1", "d7 ≤ 1" in Pf and "d7 ≤ 1" in Mf)
    add("gate is the marker's, not the screen's",
        "marker's gate" in Mf and "screen's gate" not in Mf)

    # --- unit of analysis ----------------------------------------------------
    add("scenario is the unit", "unit of analysis: the scenario" in Pf)
    add("protocol never pools", "the two are never added" in Pf)
    add("packet never pools", "never add the two scenarios" in Mf)
    add("NO RATE rule in both", "**NO RATE**" in P and "NO RATE" in M)
    add("minimum is 5 screen participants",
        "fewer than 5" in Pf and "fewer than 3" not in Pf and "fewer than 5" in Mf)

    # --- neutrality (scoped: the pack quotes removed v1 phrases on purpose) ---
    add("v1 false claim absent from script and sheet",
        "no score you can fail" not in script + sheet)
    add("v1 pre-announcement absent from script and sheet",
        "may not match what you expected" not in script + sheet)
    add("no 'what went wrong' in the script", "what went wrong" not in script)
    add("debrief allows 'none'", "which parts, if any, would you keep" in Pf)
    add("debrief allows no change", "what, if anything, would you change" in Pf)

    # --- consent -------------------------------------------------------------
    add("guardian consent form exists", "### b. guardian consent" in Rf)
    add("participant assent form exists", "### c. participant assent" in Rf)
    add("age floor is 18 by default", "18 or over by default" in Rf)
    add("ethics check line exists", "ethics check, before the first minor" in Rf)

    # --- governance ----------------------------------------------------------
    add("two markers required", "two markers are required" in Pf)
    add("withdrawal is not a failure",
        "withdrawal is not a failure" in Pf and "not counted as one" in Rf)
    add("control gets the evidence text", "same evidence text" in Pf)

    # --- authorization -------------------------------------------------------
    add("authorization section exists", "## 10. authorization and its limits" in Pf)
    add("authorization is sample size only",
        "it is not permission to begin recruitment" in Pf)
    add("12 sessions authorized", "**authorized:** 12 sessions" in Pf)
    add("12 total = 10 screen + 2 control",
        "10 screen and 2 control, 12 in total" in Pf)
    add("5 + 1 per scenario", "5 + 1 in each scenario" in Pf)
    add("owner confirmed the split", "confirmed this split on 12 december 2026" in Pf)
    add("no authorization for 14", "no authorization for 14" in Pf)
    add("results labelled exploratory", "not proof of learning transfer" in Pf)
    add("freeze until independent review",
        "frozen until an independent human reviewer examines v2" in Pf)
    add("lost session forces NO RATE", "losing one screen session" in Pf)

    bad = [n for n, ok in ck if not ok]
    for n, ok in ck:
        print(("PASS " if ok else "FAIL ") + n)
    print(f"\n{len(ck) - len(bad)}/{len(ck)} invariants hold")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "research/architecture"))
