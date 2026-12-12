# M. Completion specification

**The problem this solves:** without a stop rule, a system can always be improved, so it is never finished.
This file defines two releases and what each one requires.

## 1. Release definitions

| Release | What it is | Who it is for |
| --- | --- | --- |
| **R1 — Technical review package** | the software prototype, the study pack v3, the tests, the evidence register and this closure set | an independent technical reviewer |
| **R2 — Research session release** | permission to run the 12 authorized sessions with real participants | the owner and the ethics authority |

R1 is a software and documentation release. R2 is a research release. They have different gates. Confusing
them is how a project ships an unethical study with a green test suite.

## 2. Component completion criteria

A component is complete when all ten hold. A component that fails any one is not complete, whatever its
documentation says.

1. Purpose defined.
2. Required functions identified.
3. Form supports the functions.
4. Implementation present.
5. Relevant tests pass.
6. Evidence reproducible.
7. Dependencies understood.
8. Integration verified.
9. Known limitations documented.
10. Acceptance criteria satisfied.

## 3. R1 criteria

| # | Criterion | Status | Evidence |
| --- | --- | --- | --- |
| R1.1 | Repository integrity: full hash coverage, explained | **MET** | 283/283, coverage explained |
| R1.2 | Build/run reproducible from the tree | **MET** | static files; browser steps in L |
| R1.3 | Tests reproducible with expected outputs | **MET** | 36/1, 20/20, 41/41 |
| R1.4 | Known defects recorded, including new ones | **MET** | 48 rows, 25 open |
| R1.5 | Verification package usable without the author | **MET** | `L-independent-verification-package.md` |
| R1.6 | Architecture limits stated honestly | **MET** | 12 undefined, 144 unknown, 12 proposed |
| R1.7 | Participant-facing changes approved | **MET** (none made) | D |
| R1.8 | Independent reviewer has signed | **NOT MET** | nobody |

**R1 verdict: ready to hand to a reviewer.** R1.8 is by definition the reviewer's act, not the author's.

## 4. R2 criteria

| # | Criterion | Status | Blocker |
| --- | --- | --- | --- |
| R2.1 | Ethics basis for adults (G1) | **NOT MET** | no authority, no decision |
| R2.2 | Identifiability claim true or removed (G2) | **NOT MET** | protocol:436 |
| R2.3 | Withdrawal recalls every copy (G3) | **NOT MET** | two marker copies |
| R2.4 | Storage and incident plan (G4) | **NOT MET** | absent |
| R2.5 | Two trained human markers | **NOT MET** | none |
| R2.6 | Route C cannot pass on a blanket "I do not know" | **NOT MET** | N5 |
| R2.7 | Science reviews match the frozen screens | **NOT MET** | N17 (D-17) |
| R2.8 | Session survives an accidental refresh | **NOT MET** | N9 |
| R2.9 | Second browser and screen reader checked | **NOT MET** | unavailable |
| R2.10 | Marker agreement measured (kappa) | **NOT MET** | needs R2.5 |
| R2.11 | 30 rubric cases run | **NOT MET** | needs R2.5 |

**R2 verdict: NOT READY. Nine of eleven criteria are unmet, four of them ethical.**

## 5. The stop rule

Further work is classified as follows. Do not start a lower class while a higher one is open.

**REQUIRED FOR SAFETY OR INTEGRITY**
- G1–G4 ethics and privacy gates.
- N9 refresh loss (a session can be destroyed in one key press).
- D-14/D-15/D-16/D-17 privacy and science-review defects.

**REQUIRED FOR INDEPENDENT VERIFICATION**
- An independent reviewer signs L.
- Two human markers; kappa.
- A second browser and a screen reader.

**REQUIRED FOR RELEASE (R2)**
- N5 Route C loophole.
- The 30 rubric cases.

**OPTIONAL ENHANCEMENT**
- N10 input cap; SCREEN_VERSION from a real hash (N4); draft autosave beyond N9's warning.

**FUTURE RESEARCH**
- Defining principalities 1–12; measuring the 144 unknown relationships; testing the geometric claims.

**OUT OF SCOPE**
- New looks, new screens, new architecture layers, the 2:1 slope (UNRESOLVED).

## 6. When to stop

Stop R1 now: it is complete enough to review. Do not add documents to it.

Do not start R2 work until G1–G4 have a written decision. Building more software will not close an ethics
gate.

## 7. What completion is not

Completion is not "all thirteen principalities defined". That is future research. Completion of R1 does
not require the metaphysics to be solved; it requires the limits to be stated, which they are.
