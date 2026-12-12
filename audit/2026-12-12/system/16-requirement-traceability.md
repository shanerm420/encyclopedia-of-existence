# Requirement traceability

**Files:** `16-requirement-traceability.csv` (20 requirements), this note.

## 1. The rule

A requirement is **VERIFIED** only when a recorded test ran, its output exists, and the output is linked
here. Nothing else counts. Four statuses are used:

| Status | Meaning |
| --- | --- |
| **VERIFIED** | A test ran and its result is recorded |
| **DOCUMENTED** | A rule exists in text; no test and no human has applied it |
| **PARTIAL** | Some evidence exists; a named gap remains |
| **FAILED** | The requirement is not met, with evidence |
| **BLOCKED** | The requirement cannot be met inside this project; an external decision is needed |

There is no "DONE". A closed defect is not a verified requirement.

## 2. Counts

| Status | Count | Requirements |
| --- | --- | --- |
| VERIFIED | 6 | R01, R02, R03, R04, R11, R12 |
| DOCUMENTED | 6 | R05, R06, R07, R08, R09, R10 |
| PARTIAL | 1 | R18 |
| FAILED | 4 | R15, R17, R19, R20 |
| BLOCKED | 3 | R13, R14, R16 |

Total: 20. Six verified, six documented, one partial, four failed, three blocked.

## 3. What the matrix shows

1. **The instrument is verified at the component level; the study is not.** Six requirements are verified,
   and five of them are about the screen.
2. **Every requirement that needs a human is DOCUMENTED only.** Markers, adjudication, the denominator and
   the control arm have text and no run.
3. **The three blocked requirements are all ethics and privacy.** They cannot be closed by writing more
   code.
4. **Two failures are documentary and cheap to fix:** the "not identifiable" sentence (R15) and the stale
   reviews (R17). They are cheap and they are the most damaging to a reviewer's trust.
5. **R19 is the framework failure.** 0 of 13 principalities has a definition file. The one clarification
   is explicitly proposed.

## 4. Unverified claims that the matrix refuses to mark

| Claim | Why not |
| --- | --- |
| "The rubric measures reconstruction" | No marker has scored a script; no validity study |
| "The study is ready for review" | R13, R14, R16 blocked; R17 failed |
| "The screen is accessible" | No screen reader, no keyboard-only user |
| "The copy guard stops copying" | It catches long runs only; paraphrase escapes |
| "13 principalities" | 1 clarified, 12 undefined |
| "The claim register is sourced" | 4 unsourced, 2 overstated, 5 need recheck |

## 5. How to keep this current

Every change should update three things or fail review: the implementation file, the test ID, and the
evidence reference. A CI check could assert that no row has `VERIFIED` with an empty `EVIDENCE_REFERENCE`.
That check does not exist; it is proposed in `18-proposed-next-generation-architecture.md`.
