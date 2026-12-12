#!/usr/bin/env python3
"""Mutation test for check_invariants.py.

Each mutation is applied to a throw-away copy of the three study documents. The
checker must fail on every mutation and pass on the unmutated copy. Canonical
files are never modified.

Usage: python3 run_mutations.py
Exit 0 when every mutation is caught, 1 otherwise.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE / "check_invariants.py"
SRC = HERE.parents[2] / "research" / "architecture"
NAMES = ("learner-test-protocol.md", "learner-recruitment-pack.md", "marker-packet.md")

P = "learner-test-protocol.md"
R = "learner-recruitment-pack.md"
M = "marker-packet.md"

# (id, file, old, new, all_occurrences, why the checker must catch it)
MUTATIONS = [
    ("M01 session count 12 -> 14", P, "**Authorized:** 12 sessions", "**Authorized:** 14 sessions", False, "authorization arithmetic"),
    ("M02 12 total -> 14 total", P, "10 screen and 2 control, 12 in total", "10 screen and 2 control, 14 in total", False, "confirmed allocation"),
    ("M03 5 + 1 -> 6 + 1", P, "5 + 1 in each scenario", "6 + 1 in each scenario", False, "per-scenario split"),
    ("M04 D7 pass threshold 2 -> 1", P, "D7 ≥ 2", "D7 ≥ 1", False, "evidence dimension in pass rule"),
    ("M05 packet loses the D7 row", M, "| D7 | **Consistency with the evidence**", "| D8 | **Consistency with the evidence**", False, "packet has D7"),
    ("M06 minimum 5 -> 3 screen", P, "Fewer than 5", "Fewer than 3", False, "NO RATE boundary"),
    ("M07 leading pre-announcement returns", P, "> Please do not look anything up", "> This may not match what you expected. Please do not look anything up", False, "neutral script"),
    ("M08 false claim returns", P, "> Thank you for helping.", "> Thank you for helping. This is not a test, and there is no score you can fail.", False, "no false claim"),
    ("M09 control loses the evidence", P, "same evidence text", "same prompts", False, "control fairness"),
    ("M10 packet pools the scenarios", M, "Never add the two scenarios", "Add the two scenarios", False, "no pooling"),
    ("M11 guardian consent removed", R, "### B. Guardian consent", "### B. Guardian note", False, "guardian consent form"),
    ("M12 OVER-ADD threshold 1 -> 0", P, "D7 ≤ 1", "D7 ≤ 0", True, "over-add definition"),
    ("M13 NO RATE removed from protocol", P, "NO RATE", "a rate", True, "NO RATE preserved"),
    ("M14 copied-run fields cut to one", P, "across `why1`, `missed` and `survived`", "across `why1`", False, "copied-run scope"),
    ("M15 checks 7 -> 6", P, "passed __ of 7", "passed __ of 6", False, "mechanical check count"),
    ("M16 two markers -> one", P, "Two markers are required", "One marker is required", False, "second marker"),
    ("M17 exploratory label removed", P, "not proof of learning transfer", "proof of learning transfer", True, "exploratory labelling"),
    ("M18 withdrawal counted as failure", P, "Withdrawal is not a failure", "Withdrawal is a failure", False, "retention of failures"),
    ("M19 packet reverts D3 wording", M, "Preservation of what remains true", "Preservation of relevant evidence", False, "one D3 construct"),
    ("M20 gate moves back to the screen", M, "**marker's gate**", "**screen's gate**", False, "marker owns the gate"),
]


def copy_docs(dest):
    for n in NAMES:
        shutil.copy2(SRC / n, dest / n)


def run_checker(dest):
    r = subprocess.run([sys.executable, str(CHECK), str(dest)], capture_output=True, text=True)
    return r.returncode, r.stdout


def main():
    if not SRC.is_dir():
        print(f"source directory not found: {SRC}")
        return 2
    with tempfile.TemporaryDirectory() as td:
        base = pathlib.Path(td) / "base"
        base.mkdir()
        copy_docs(base)
        code, out = run_checker(base)
        print(f"CONTROL unmutated copy: exit {code} (expected 0)")
        if code != 0:
            print(out)
            return 1

    results = []
    for mid, fname, old, new, every, why in MUTATIONS:
        with tempfile.TemporaryDirectory() as td:
            dest = pathlib.Path(td)
            copy_docs(dest)
            target = dest / fname
            text = target.read_text()
            hits = text.count(old)
            if hits == 0:
                results.append((mid, "ERROR", f"target text not found: {old!r}"))
                continue
            if not every and hits != 1:
                results.append((mid, "ERROR", f"target text appears {hits} times: {old!r}"))
                continue
            target.write_text(text.replace(old, new, -1 if every else 1))
            code, _ = run_checker(dest)
            results.append((mid, "CAUGHT" if code == 1 else "MISSED", why))

    for mid, state, why in results:
        print(f"{state:7s} {mid}  [{why}]")
    caught = sum(1 for _, s, _ in results if s == "CAUGHT")
    print(f"\n{caught}/{len(results)} mutations caught")
    return 0 if caught == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
