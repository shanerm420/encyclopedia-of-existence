# J. Updated defect register

**Machine data:** `audit/2026-12-12/system/10-defect-register.csv`, regenerated from the register at
20:06Z by `system/tools/make_defect_csv.py`. The audit-time file remains in git history at `f12fbf8`; this is
the same register, not a second one.

## 1. Counts

| Disposition | Rows |
| --- | --- |
| CLOSED | 19 |
| PARTLY | 3 |
| OPEN | 25 |
| INFO | 1 |
| **Total** | **48** |

Open by severity: **1 CRITICAL, 8 HIGH, 10 MEDIUM, 6 LOW**.

Before this pass: 46 rows, 18 closed, 3 partly, 24 open, 1 info. Changes: **N8 closed** (−1 open, +1 closed),
**N9 and N10 added** (+2 open). 46 + 2 = 48.

## 2. What changed and why

| ID | Change | Evidence |
| --- | --- | --- |
| **N8** | OPEN → **CLOSED (verified)** | CSS 84 → 140 px; browser 138/138 at 1440 and 390, scrollTop 0; screenshots |
| **N9** | new, MEDIUM, OPEN | reload after commit lost every field; no draft, no warning |
| **N10** | new, LOW, OPEN | 847 ms to finish with 10,000 characters in each field; no cap |

N8 is closed by behaviour, not by documentation. The field was measured before and after.

## 3. The five named in the mission

| ID | Severity | Status | What would close it |
| --- | --- | --- | --- |
| **D-03** | CRITICAL | **OPEN** | a written ethics decision for adult participation |
| **D-14** | HIGH | **OPEN** | withdrawal reaches both marker copies and the name key; a traced test |
| **D-15** | HIGH | **OPEN** | redaction step plus corrected consent wording, or drop "not identifiable" |
| **D-16** | HIGH | **OPEN** | storage location, access list, retention, breach procedure |
| **D-17** | HIGH | **OPEN** | science reviews of the frozen screens, not of v2 |

None of these is a software fix. D-15, D-17 and D-16 could be drafted here, but D-15 changes
participant-facing text and D-17 needs a science reviewer. Drafting them without approval would repeat the
defect the mission forbids: closing by paperwork.

## 4. Open by area

| Area | IDs |
| --- | --- |
| Ethics and privacy (block R2) | D-03, D-14, D-15, D-16, D-17 |
| Study design | D-07, D-22–D-26, N5, N6, N7 |
| Software | N4, N9, N10 |
| Documentation | N3, D-30–D-36 |

D-30–D-36 are documentation rows carried open. They are not individually re-examined here; they remain open
rather than being closed in bulk, because bulk closure is how registers become fiction.

## 5. Closure authority

| Class | Authority |
| --- | --- |
| Software behaviour | this audit, by re-measurement |
| Documentation correctness | this audit, by comparison to the implementation |
| Participant-facing or study design | **owner** |
| Ethics, consent, eligibility, withdrawal | **ethics authority** |

No defect in the last two rows was closed.

## 6. Verdict

The register is complete and consistent at 48 rows. **One verified software defect was closed.** Two new
defects were added, both found by testing rather than by reading. The CRITICAL row (D-03) is unchanged and
remains the first blocker for R2.
