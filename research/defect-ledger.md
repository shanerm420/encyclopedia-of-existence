# Defect ledger — the single record of what is wrong and what was done about it

| Field | Value |
| --- | --- |
| Kind | Governing record. One row per defect, one disposition per row |
| Status | `COMPLETE — EVERY DEFECT FOUND SO FAR, WITH ONE DISPOSITION EACH` |
| Origin | Shane Marshall's integration sprint, 12 December 2026, and the auditor's review of the four records |
| What it is not | Not a correction of the records themselves. Those are listed in §5 with their exact replacement text |
| Identifiers | **None** |
| Revision | 2 |

## 1. The rule this record introduces

**Where this ledger and any research record disagree, this ledger governs.**

The four records produced today each carried their own defect list and their own grade table. That is how one defect acquired two identifiers with opposite dispositions, and how a withdrawn finding stayed live in another file. **One piece of state, one owner.**

**From now on:** a defect is entered here, once. A record that corrects a defect cites the ledger row. A record that repeats the defect is wrong, whatever its date.

## 2. Why this exists

The auditor reviewed the four records as a set and found ten problems. Six of them were not research failures. They were **duplication artefacts**: the same state kept in four places.

| Cause | Effect |
| --- | --- |
| Four defect lists | One defect, two identifiers, two dispositions |
| Four grade tables | Three different statements about one number |
| Cross-references in prose | A retraction that never reached the file that needed it |

**This record is the fix, and it is smaller than another review.**

## 3. The defect register

One row per defect. `Status` is one of: `OPEN`, `CLOSED`, `WITHDRAWN`, `SUPERSEDED`.

| ID | Defect | Severity | Where | Status |
| --- | --- | --- | --- | --- |
| `D-01` | A `RECORDED` finding is classed `DIRECT` in C | **High** | `cannabis/12` §4 | `CLOSED` — the package was opened; the class is now correct |
| `D-02` | C's five evidence classes have no provenance-failure class | **High** | `cannabis/12` §3 | `OPEN` |
| `D-03` | C's educational readiness rests on two unaudited numbers | **High** | `cannabis/12` §7 | `SUPERSEDED` — both numbers are audited and stand; wording must narrow, §5.3 |
| `D-04` | I described the registry from a workspace copy, and reported a finding from it | **High** | `evidence-recovery-01` §4.1 | `CLOSED` — withdrawn in `repository-integrity-01` §1 |
| `D-05` | "All 39 files hash-checked" is false | **High** | `repository-integrity-01` §1.2 | `OPEN` — §5.1 |
| `D-06` | The "verified" class lists records whose claims were never checked | **High** | `repository-integrity-01` §6 | `OPEN` — §5.2 |
| `D-07` | Two records cite proposed identifiers without their status | **High** | `integrated-architecture.md`; `cannabis/09` | `OPEN` — and see `D-12` |
| `D-08` | AC-1 is recorded as a pass for C, which marks no evidence in its §7 table | Medium | `integration-review-01` §7 | `OPEN` — §5.4 |
| `D-09` | AC-5 was overtaken by the recovery and never re-tested | Medium | `integration-review-01` §7 | `OPEN` |
| `D-10` | Two records assert the `T-01`–`T-04` status that revision 6 replaced | Medium | `grand-something.md` §4, §13 | `OPEN` — §5.5 |
| `D-11` | The 1.5 grade has three separate statements and no reconciliation in one place | Medium | four records | `CLOSED` — §4 is now the one place |
| `D-12` | A High finding (`D-07`) rests on a grep, not a reading | Medium | `repository-integrity-01` §4 | `OPEN` — downgraded in §5.6 |
| `D-13` | "Kikelson" should read "Kivelson" | Low | `grand-something.md` §17 | `OPEN` — §5.7 |
| `D-14` | The case count changed from five to six with no note | Low | `grand-something.md` §8 | `OPEN` — §5.8 |
| `D-15` | `P-01`–`P-12` are one range row, so `P-01` reads as a range and as an element | Low | `registry.md` | `OPEN` |
| `D-16` | Eight identifiers rest on one open decision, D-20 | Medium | Repository-wide | `OPEN` |
| `D-17` | A table cell contains an unescaped pipe, so the row splits | Low | `repository-integrity-01` §2 | `OPEN` — `MX-42[FP-0n\|FD-0n]` |
| `D-18` | Revision 1 of this ledger gave the wrong status totals: it said sixteen open, four closed and one superseded, for seventeen rows | **High** | this file, §3 | `CLOSED` — corrected below |

**The totals, counted from the rows and not from memory: 13 `OPEN`, 3 `CLOSED`, 1 `SUPERSEDED`, 0 `WITHDRAWN`. That is 17 defects in 18 rows, because `D-18` is this error and is itself closed.**

**`D-18` is the reason the totals are now stated with their arithmetic.** Revision 1 asserted a count that no row supported. It was found by recomputing, not by reading, and it is the same class of error as `D-04` and `D-05`.

### 3.1 Identifiers retired by this ledger

| Retired | Replaced by | Why |
| --- | --- | --- |
| `IR-1` … `IR-17` | `D-01` … `D-17` | Two series named the same defects. `IR-2`=`D-01`, `IR-4`=`D-03`, `IR-7`=`D-04`, `IR-10`=`D-01`, `IR-11`=`D-03`, `IR-14`=`D-07`, `IR-6`=`D-13` |

**Nothing is renumbered silently.** The `IR-` identifiers stay readable in the four records. They are retired as authorities, not erased.

## 4. The grade, in one place

| Level | Value | Input |
| --- | --- | --- |
| 1. Contributions | **0.5** | 8 of 12 package files opened and six claims verified. Four package files and three framework files unfetched |
| 2. Relationships | **0.5** | C against E compared in full; the identifier scan runs over 39 files. Six of seven pairs uncompared |
| 3. The whole | **0** | The acceptance criteria were written after the work |
| 4. Unexpected outcomes | **0.5** | The auditor examined the four records as a set and found ten defects. It has not examined the rest of the repository |
| 5. The corrected whole | **0** | Thirteen defects remain open |
| **Total** | **1.5** | |

**The history of the number, so no record contradicts another:** it was stated as 1.5 in `grand-something.md` §11 **before a rubric existed**. The rubric gave 1.0. Level 2 then rose from 0 to 0.5 when C and E were compared, which returns it to 1.5. **The 1.5 is a different 1.5, and this row is the only place that says so.**

## 5. The exact corrections, written out

Each entry gives the file, the section, the wrong words, and the replacement. This is so the correction is not left to a later reader's judgement.

### 5.1 `repository-integrity-01` §1.2

**Wrong:** "all 39 files scanned were hash-checked against the tree at `c4e196a`".
**Replace with:** "31 of the 39 files scanned match a blob in the tree. Eight do not, and are named here. They were copied from the workspace and never hashed, and no claim here rests on them."

**The rule this breaks is AC-9, in the record that wrote AC-9.**

### 5.2 `repository-integrity-01` §6

**Wrong:** the "Verified against an opened source" row includes `registry.md`, `concept-cross-reference.md`, `fractoid.md`, `fulcrumoid.md`, `universal-frequency.md` and `open-architecture-decisions.md` under "Read, hashed, and their claims checked".
**Replace with:** two classes, `HASH-VERIFIED` and `CLAIMS CHECKED`. Hashing is not checking. Only the eight cannabis files and the registry's identifier content were claims-checked.

### 5.3 `cannabis/12` §7

**Wrong:** potency and the pain NNT are marked "Ready" with no qualifier.
**Replace with:** "Ready, with the condition, comparator, endpoint and the review's own caveat stated" for the NNT, and "Ready as a trend, not as a rate" for potency.

### 5.4 `integration-review-01` §7, AC-1

**Wrong:** "Pass for C and E".
**Replace with:** "Pass for E. **C fails**: its §7 table carries no evidence marks."

### 5.5 `grand-something.md` §4 and §13

**Wrong:** `T-01`–`T-04` described as `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`.
**Replace with:** "`NAME ONLY`: the four names are recorded — Transformance, Transformation, Transcendence, Transalignment — and they are not numbered."

### 5.6 `repository-integrity-01` §4

**Wrong:** `integrated-architecture.md` and `cannabis/09` cite `ALP-01` and `GEN-01` "in the same voice as `F-002` and `P-13`".
**Replace with:** "Both cite proposed identifiers alongside registered ones. **Whether the citation carries a status was not established: neither file was read in full.**"

### 5.7 `grand-something.md` §17

**Wrong:** "Kivelson & Kikelson's". **Replace with:** "Kivelson & Kivelson's".

### 5.8 `grand-something.md` §8

**Add one sentence:** "This table has six rows. Earlier discussion in this project referred to five cases; the sixth, UCYN-A, was added when the table was written, and the change was not recorded at the time."

## 6. What is still genuinely undone

| Item | Owner | Note |
| --- | --- | --- |
| Four package files: `02`, `07`, `08`, `11` | Next pass | About 35,000 bytes |
| Three framework files: `anti-loop-protocol.md`, `problem-and-solution-quotation.md`, `master-architecture-source-inventory.md` | Next pass | The homes of `ALP-01` and `PAS-01` |
| Six of seven workstream pairs | Next pass | Only C–E is compared |
| Educational access after the corrections | Next pass | Bullet 7 of the sprint, untouched |
| Adversarial review of the report vocabulary | Next pass | Bullet 8, untouched |
| D-20 | Shane Marshall | Eight proposed identifiers, 56 citations |

**No new architecture is proposed by this record, and none is needed.**

## 7. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `a992abd` | 12 December 2026 | Establishes the ledger as the single authority; merges the `IR-` and `D-` series; states the grade and its history in one place; writes out eight exact corrections. **Its status totals were wrong.** |
| 2 | this commit | 12 December 2026 | Corrects the totals to 13 open, 3 closed and 1 superseded, counted from the rows; adds `D-18`, the error in revision 1, and closes it |
