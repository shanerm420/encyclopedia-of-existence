# E. v3 test package

**Contract source:** protocol v3 §4–§6, the two screens, the marker packet and the control pack.
**Files:** `tools/check_v3.py`, `tools/mutate_v3.py`, `prototype/screen-tests.js`.
**Runs at** 2026-12-12T20:04:07Z.

## 1. What is checked

`check_v3.py` reads six files and asserts 36 invariants. Each names the requirement it serves (R01–R18 in
`16-requirement-traceability.csv`).

| Group | Invariants | Examples |
| --- | --- | --- |
| Protocol | 10 | header is v3; gate lists CAUTIOUS; Route R and Route C exist; D3 ≥ 2; NOTHING-TO-KEEP; OVER-KEEP; two human markers; denominator; third marker |
| Marker packet | 4 | human markers; three flags; Route C; OVER-KEEP |
| Control pack | 3 | both scenario sheets; no six-step framing |
| Engine screen | 12 | evidence text; version; hash line; old forced diagnosis absent; held and unsure; "nothing" accepted in `survived`; six inert sections |
| Diamond screen | 4 | version; CONTESTED; "nothing"; held |
| Claim register | 2 | `C-CHEM-003` exists and is CONTESTED |
| Release gate | 1 | ethics basis file is a decision, not a stub |

**Result:** 36 invariants, **35 hold, 1 fails** — the ethics gate. Exit code **2**, which means "coverage
cannot be established", not "please ignore".

The ethics gate is deliberately part of the run. A suite that goes green while the ethics file is absent
would be lying by omission. The failure is the correct output.

## 2. Mutation tests

`mutate_v3.py` breaks one invariant at a time in memory and requires the checker to notice. Release gates
are excluded so the count measures the contract.

**Result: 20 mutations, 20 caught, exit 0.**

The suite was not born correct. The first run caught 18 of 20:

1. A case that changed `Denominator` was skipped because that capitalisation does not occur.
2. The `isNothing` invariant checked only that the **name** appeared. Renaming the function everywhere is
   behaviour-preserving, so the mutation was not a defect — but the check was still weak: a broken regex
   would also have passed.

**Fix:** the invariant now checks the acceptance expression itself,
`isNothing(state.survived) || state.survived.length >= 20`, in both screens. The mutation now removes the
`isNothing` half, and it is caught.

This is the value of the exercise: the mutation run found a check that confirmed its author's assumption
rather than the behaviour.

## 3. What this package proves

- The v3 rules are present, spelled the same way, in the documents that must agree.
- The repaired screen text and structure have not silently reverted.
- The checker detects each of 20 deliberate breaks.

## 4. What it does not prove

- **Presence is not behaviour.** A text that says "Route C" can still be applied wrongly. Only markers can
  show that.
- **One author.** Both the contract and the checker were written here. The mutations test the checker, not
  the design.
- **No two-marker agreement.** Kappa is unmeasured.
- **No participant.** Nothing here shows a learner reconstructs.

## 5. Not run

- The v2 invariant and mutation suites. They encode the old contract; running them after v3 would test the
  wrong rules. They are retained, not deleted, for history.
- Any test that needs a human marker or a session. The study is frozen.

## 6. Verdict

The v3 test package is **TESTED** at the text and component level. It is **not VALIDATED**: validation needs
two independent markers and a reviewer who did not write the contract.
