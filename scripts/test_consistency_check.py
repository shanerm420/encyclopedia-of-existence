#!/usr/bin/env python3
"""Regression fixtures for scripts/consistency_check.py.

Every case builds a throwaway corpus, runs the checker as a subprocess,
and asserts the EXIT STATUS. Nothing is inferred from filtered output:
no pipes, no `tail`, no `grep` of the report.

Run:  python3 scripts/test_consistency_check.py
Exit: 0 all fixtures behaved as required, 1 a fixture failed.
"""
import os
import subprocess
import sys
import tempfile

CHECKER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "consistency_check.py")

BASE_REGISTER = """# Register

| Field | Value |
| --- | --- |
| Schema | 1 |
| Kind | Fixture register |

## Claims

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
"""


def claim(cid, status, qualifier=""):
    return (f"| `{cid}` | A claim statement | A scope | "
            f"`{status}`{qualifier} | — |\n")


def build(register_body="", extra_files=None, drop_register=False,
          schema=True, schema_version=None):
    root = tempfile.mkdtemp(prefix="encyc-")
    corpus = os.path.join(root, "research", "encyclopedia")
    os.makedirs(corpus)
    if not drop_register:
        head = BASE_REGISTER
        if not schema:
            head = head.replace("| Schema | 1 |\n", "")
        elif schema_version is not None:
            head = head.replace("| Schema | 1 |", f"| Schema | {schema_version} |")
        with open(os.path.join(corpus, "claim-register.md"), "w",
                  encoding="utf-8") as fh:
            fh.write(head + register_body)
    for name, body in (extra_files or {}).items():
        with open(os.path.join(corpus, name), "w", encoding="utf-8") as fh:
            fh.write(body)
    return root


def run(root):
    """Return the checker's exit status. No pipe: returncode is the truth."""
    proc = subprocess.run([sys.executable, CHECKER, "--dir", root,
                           "--quiet"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True)
    return proc.returncode, proc.stdout


CASES = []


def case(name, expect, **kwargs):
    CASES.append((name, expect, kwargs))


# --- cases that must PASS (0) -------------------------------------------
case("valid: one claim per status, all eight",
     "pass",
     register_body="".join(claim(f"C-TEST-{i:03}", s) for i, s in enumerate(
         ["VERIFIED", "QUOTED", "ESTIMATE", "CONTESTED",
          "SUPERSEDED", "WITHDRAWN", "UNRESOLVED", "ANALYTIC"], start=1)),
     extra_files={"chapter.md": "See `C-TEST-001`.\n"})

case("valid: status carries a qualifier",
     "pass",
     register_body=claim("C-TEST-001", "QUOTED", " — original not opened")
     + claim("C-TEST-002", "VERIFIED"),
     extra_files={"chapter.md": "Clean text.\n"})

# --- cases that must FAIL (nonzero) -------------------------------------
case("duplicate ID with a different status",
     "fail",
     register_body=claim("C-TEST-001", "VERIFIED")
     + claim("C-TEST-002", "QUOTED")
     + claim("C-TEST-001", "WITHDRAWN"))

case("missing status on a claim row",
     "fail",
     register_body=claim("C-TEST-001", "VERIFIED")
     + "| `C-TEST-002` | A claim | A scope |  | — |\n")

case("invalid status word",
     "fail",
     register_body=claim("C-TEST-001", "VERIFIED")
     + "| `C-TEST-002` | A claim | A scope | `THEOREM` | — |\n")

case("unknown claim id cited by a chapter",
     "fail",
     register_body=claim("C-TEST-001", "VERIFIED"),
     extra_files={"chapter.md": "See `C-TEST-999` for the number.\n"})

case("no register at all",
     "fail",
     drop_register=True,
     extra_files={"chapter.md": "Clean text.\n"})

case("register present but no parsable claims",
     "fail",
     register_body="",
     extra_files={"chapter.md": "Clean text.\n"})

case("forbidden stale value in active text",
     "fail",
     register_body=claim("C-ENERGY-005", "ANALYTIC"),
     extra_files={"chapter.md": "The two differ by a factor of two.\n"})

case("same forbidden value inside a revision note is allowed",
     "pass",
     register_body=claim("C-ENERGY-005", "ANALYTIC"),
     extra_files={"chapter.md":
                  "Revision 2 withdrew \"a factor of two\" as superseded.\n"})

case("register declares a newer schema",
     "fail",
     schema_version="2",
     register_body=claim("C-TEST-001", "VERIFIED"),
     extra_files={"chapter.md": "Clean text.\n"})

case("register declares no schema version",
     "fail",
     schema=False,
     register_body=claim("C-TEST-001", "VERIFIED"),
     extra_files={"chapter.md": "Clean text.\n"})

REC = "```text\nCORRECTION_RECORD\nID: ATP-RETRACTION-001\nSTATUS: WITHDRAWN\n"
END = "END_CORRECTION_RECORD\n```\n\nPlain text.\n"

case("valid correction record holds a withdrawn value",
     "pass",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: a factor of two\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-ENERGY-001\n" + END})

case("incomplete correction record is rejected",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: a factor of two\n"
                  + "CORRECTED_CLAIMS: C-ENERGY-001\n" + END})

case("correction record names an unknown claim",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: 36 ATP\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-TEST-999\n" + END})

case("correction record points at a withdrawn claim",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED")
     + claim("C-DATA-002", "WITHDRAWN"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: 36 ATP\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-DATA-002\n" + END})

case("correction record repeats a corrected claim",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: 36 ATP\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-ENERGY-001, C-ENERGY-001\n" + END})

case("correction record has an invalid status",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": "```text\nCORRECTION_RECORD\nID: X-1\nSTATUS: ACTIVE\n"
                  + "OLD_VALUE: 36 ATP\nREASON: none\n"
                  + "CORRECTED_CLAIMS: C-ENERGY-001\n" + END})

case("correction record has no terminator",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: 36 ATP\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-ENERGY-001\n```\n\nPlain text.\n"})

case("withdrawn value outside any valid record",
     "fail",
     register_body=claim("C-ENERGY-001", "VERIFIED"),
     extra_files={"chapter.md": REC
                  + "OLD_VALUE: 36 ATP\nREASON: superseded\n"
                  + "CORRECTED_CLAIMS: C-TEST-999\n" + END
                  + "\nThe two differ by a factor of two.\n"})

case("broken table column count",
     "fail",
     register_body=claim("C-TEST-001", "VERIFIED"),
     extra_files={"chapter.md": "| a | b |\n| --- | --- |\n| 1 | 2 | 3 |\n"})


def main():
    failures = 0
    for name, expect, kwargs in CASES:
        root = build(**kwargs)
        code, out = run(root)
        if expect == "pass":
            ok = code == 0
        else:
            ok = code != 0
        failures += 0 if ok else 1
        mark = "ok  " if ok else "FAIL"
        print(f"{mark} {name:55} exit={code} expected={expect}")
        if not ok:
            for line in out.strip().splitlines()[:6]:
                print("       " + line)
    print()
    print(f"{len(CASES) - failures} of {len(CASES)} fixtures behaved as required")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
