#!/usr/bin/env python3
"""Extended mutation harness for the study documents.

This is a SECOND harness. It does not repair or replace
`check_invariants.py`; it exists because that checker fails on the unmutated
documents (line-wrap and case sensitivity), so its mutation runner aborts at
the control step.

This harness normalises whitespace before matching, so a phrase that Markdown
wrapped across two lines still matches. It also uses case-insensitive matching
where case carries no meaning.

Every mutation is applied to a throw-away copy. Canonical files are never
modified.

Usage: python3 run_mutations_extended.py
Exit 0 when the base passes, every mutation is caught, and both robustness
controls pass.
"""
import pathlib
import re
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parents[2] / "research" / "architecture"
NAMES = ("learner-test-protocol.md", "learner-recruitment-pack.md", "marker-packet.md")
P, R, M = NAMES


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check(root):
    d = pathlib.Path(root)
    texts = [(d / n).read_text() for n in NAMES]
    p, r, m = [norm(t) for t in texts]
    every = (p + r + m).lower()
    out = []

    def add(name, ok):
        out.append((name, bool(ok)))

    add("D1-D7 defined in protocol", all(f"**D{i}." in p for i in range(1, 8)))
    add("D1-D7 rows in packet", all(re.search(rf"\| D{i} \|", m) for i in range(1, 8)))
    add("D7 in protocol pass rule", "D7 ≥ 2" in p)
    add("D1 threshold 2 in protocol pass rule", "D1 ≥ 2, D2 ≥ 2, D4 ≥ 2" in p)
    add("D7 in packet pass rule", "D1, D2, D4 and D7 each score at least 2" in m)
    add("12 sessions authorized", "**Authorized:** 12 sessions" in p)
    add("5 + 1 per scenario", "5 + 1 in each scenario" in p)
    add("10 screen + 2 control = 12", "10 screen and 2 control, 12 in total" in p)
    add("protocol never pools", "The two are never added" in p)  # wrapped in the file
    add("packet never pools", "Never add the two scenarios" in m)
    add("no pooled-rate sentence anywhere",
        "combined into one rate" not in every and "pooled rate" not in every)
    add("NO RATE in protocol", "NO RATE" in p)
    add("NO RATE in packet", "NO RATE" in m)
    add("minimum 5 in protocol", "fewer than 5" in p.lower())
    add("minimum 5 in packet", "fewer than 5 screen participants" in m.lower())
    add("scenario is the unit",
        "Each scenario gets its own numerator and its own denominator" in p)
    add("rate labelled exploratory", "exploratory only" in p)
    add("not proof of learning transfer", "not proof of learning transfer" in p)
    add("packet labels the pilot", "is a pilot" in m)
    add("arm drawn for each of six positions",
        "draws the arm for each of the six positions" in p)
    add("packet requires verbatim evidence",
        "printed verbatim" in m and "The reveal text the learner saw, verbatim" in m)
    add("record block contains What survived", "What survived New prediction" in p)
    add("screen version required (protocol)", "record the screen version" in p)
    add("screen version required (pack)", "Record the screen version" in r)
    add("guardian consent and assent",
        "### B. Guardian consent" in r and "### C. Participant assent" in r)
    add("guardian non-coaching condition",
        "I agree not to help with the answers" in r)
    add("control gets the evidence text", "same evidence text" in p)
    add("two markers required", "Two markers are required" in p)
    add("withdrawal is not a failure", "Withdrawal is not a failure" in p)
    add("age floor 18 by default", "18 or over by default" in r)
    # Scope these to what the participant hears. The pack's version note quotes
    # the removed v1 phrase as provenance, so a whole-file ban flags a quotation.
    script = p.split("## 2. Session script")[1].split("## 3.")[0]
    sheet = r.split("## 2. Information sheet")[1].split("## 3. Consent")[0]
    add("v1 false claim absent from participant text",
        "no score you can fail" not in (script + sheet).lower())
    add("v1 pre-announcement absent from participant text",
        "may not match what you expected" not in (script + sheet).lower())
    return out


# (id, file, old, new, what the mutation breaks)
MUTATIONS = [
    ("X01 rate relabelled confirmatory", P, "exploratory only", "confirmatory only",
     "exploratory label"),
    ("X02 packet calls it a full trial", M, "is a pilot", "is a full trial",
     "pilot labelling"),
    ("X03 arm rule replaced", P, "draws the arm for each of the six positions",
     "assigns the arm to the first position", "recorded arm draw"),
    ("X04 packet evidence becomes a summary", M,
     "The evidence each participant saw, printed verbatim",
     "A summary of the evidence each participant saw", "verbatim evidence"),
    ("X05 packet minimum 5 -> 4", M, "Fewer than 5 screen participants",
     "Fewer than 4 screen participants", "NO RATE boundary"),
    ("X06 packet pass rule drops D7", M,
     "D1, D2, D4 and D7 each score at least 2",
     "D1, D2 and D4 each score at least 2", "D7 in the pass rule"),
    ("X07 protocol D1 threshold 2 -> 1", P, "D1 ≥ 2, D2 ≥ 2", "D1 ≥ 1, D2 ≥ 2",
     "D1 threshold"),
    ("X08 guardian non-coaching weakened", R,
     "I agree not to help with the answers", "I agree not to give the answers",
     "guardian non-coaching"),
    ("X09 record block loses What survived", P,
     "What survived\nNew prediction", "What changed\nNew prediction",
     "record field list"),
    ("X10 packet gains a pooled-rate sentence", M,
     "---\n\n## 7. What this packet cannot do",
     "The two scenarios may be combined into one rate.\n\n---\n\n## 7. What this packet cannot do",
     "no pooling"),
    ("X11 screen-version requirement removed", P,
     "record the screen\nversion", "record the session date",
     "LEGACY-INSTRUMENT versioning"),
]

ROBUSTNESS = [
    ("C1 phrase wrapped across a line", P,
     "Each scenario gets its own numerator and its own denominator",
     "Each scenario gets its own\nnumerator and its own denominator"),
    ("C2 phrase lower-cased", P, "Fewer than 5", "fewer than 5"),
]


def copy_docs(dest):
    for n in NAMES:
        shutil.copy2(SRC / n, dest / n)


def run(root):
    res = check(root)
    return res, sum(1 for _, ok in res if ok), len(res)


def main():
    if not SRC.is_dir():
        print(f"source directory not found: {SRC}")
        return 2

    with tempfile.TemporaryDirectory() as td:
        base = pathlib.Path(td)
        copy_docs(base)
        res, good, total = run(base)
        print(f"BASE {good}/{total} invariants hold (expected {total}/{total})")
        for name, ok in res:
            if not ok:
                print("  BASE FAIL:", name)
        if good != total:
            return 1

    caught = 0
    missed = []
    for mid, fname, old, new, what in MUTATIONS:
        with tempfile.TemporaryDirectory() as td:
            dest = pathlib.Path(td)
            copy_docs(dest)
            target = dest / fname
            text = target.read_text()
            hits = text.count(old)
            if hits != 1:
                print(f"ERROR  {mid}  target appears {hits} times")
                missed.append(mid)
                continue
            target.write_text(text.replace(old, new, 1))
            res, good, total = run(dest)
            failed = [n for n, ok in res if not ok]
            state = "CAUGHT" if failed else "MISSED"
            if failed:
                caught += 1
            else:
                missed.append(mid)
            print(f"{state:6s} {mid}  [{what}]  failed: {failed[0] if failed else 'none'}")

    print()
    robust_ok = 0
    for name, fname, old, new in ROBUSTNESS:
        with tempfile.TemporaryDirectory() as td:
            dest = pathlib.Path(td)
            copy_docs(dest)
            target = dest / fname
            text = target.read_text()
            if text.count(old) != 1:
                print(f"ERROR  {name}: target not unique")
                continue
            target.write_text(text.replace(old, new, 1))
            res, good, total = run(dest)
            ok = good == total
            robust_ok += 1 if ok else 0
            print(f"{'PASS' if ok else 'FAIL':6s} {name}  ({good}/{total} hold; must hold)")

    print(f"\n{caught}/{len(MUTATIONS)} new mutations caught; "
          f"{robust_ok}/{len(ROBUSTNESS)} robustness controls pass")
    return 0 if caught == len(MUTATIONS) and robust_ok == len(ROBUSTNESS) else 1


if __name__ == "__main__":
    sys.exit(main())
