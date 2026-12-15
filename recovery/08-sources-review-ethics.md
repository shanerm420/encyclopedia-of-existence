# 08. Sources, independent review, and ethics blockers

## 1. Sources — 36 entries, 2 checked

**Machine data:** `audit/2026-12-12/closure/source-check.csv`, run 20:04Z.

| Status | Count | Meaning |
| --- | --- | --- |
| Retrieved with a real title | 22 | 4 are PDFs; 2 of the 22 were read against their claims |
| Retrieved but a block page | 2 | Smithsonian and EAHN returned 200 with "Request Rejected" or a bot check |
| HTTP 403 | 10 | Britannica ×3, Chabad ×2, etymonline ×4, MAA |
| HTTP 429 | 1 | Met Museum |
| Network error | 1 | `chs.harvard.edu` |

**Claim support checked: 2 of 36.**

| Source | Claim | Result |
| --- | --- | --- |
| SEP, *Pythagoreanism* §4 | the One and Indefinite Dyad are Plato's; Neopythagoreans put them back to Pythagoras | **supported**, quoted |
| MathWorld, *Highly Composite Number* | 12 is highly composite | **supported**; fifth only if 1 is counted |

**What may not be said:** that the bibliography is verified. 34 claims are unchecked, 12 sources are
inaccessible, and 2 returned a rejection page with a success code.

**What would move it:** a person with a browser and institutional access checking one claim per entry, and
recording the quoted sentence. That is roughly 34 short tasks. It is not agent work, because 10 of the 12
blocked sites refuse automated clients by design.

## 2. Independent review — package ready, reviewer absent

The package is `audit/2026-12-12/closure/L-independent-verification-package.md`. It contains the checkpoint,
manifests, six reproduction commands with expected output, browser steps, known defects, limits, and a
checklist.

The reproduction set is now:

```bash
python3 audit/2026-12-12/closure/tools/hash_sweep.py     # 283/283, coverage explained, exit 0
python3 audit/2026-12-12/closure/tools/check_v3.py       # 36 invariants, 1 gate failure, exit 2
python3 audit/2026-12-12/closure/tools/mutate_v3.py      # 20/20 caught, exit 0
node prototype/screen-tests.js                           # 53/53, exit 0
```

**Role separation, honestly:**

| Role | Who |
| --- | --- |
| Author, implementer, test designer, test executor | this agent, several turns |
| Owner | Shane Marshall |
| Independent reviewer | **none** |
| Ethics authority | **none** |

No independent review has occurred. The package makes it possible; it does not stand in for it.

## 3. The five ethics and privacy blockers

| # | Blocker | Condition to close it | Owner of the decision |
| --- | --- | --- | --- |
| 1 | **D-03** No ethics basis for adults | a written approval, exemption, or determination from a named body | ethics authority |
| 2 | **D-14** Withdrawal cannot recall both marker copies | a retention map covering both copies, the consent forms and the name key; a withdrawal deadline; a traced test | owner |
| 3 | **D-15** "Not identifiable" is false for free text | a redaction step before markers see a record, and corrected consent wording; or drop the claim | owner + ethics |
| 4 | **D-16** No storage or incident plan | storage location, access list, retention period, breach procedure | owner |
| 5 | **D-17** Science reviews describe earlier screens | a review of the frozen screens, with the file hash, by a science reviewer | reviewer |

D-15 is the sharpest: a false privacy statement is worse than no statement. It is a wording change and a
process change, and both are participant-facing, so neither may be made here.

## 4. What this pass did not touch

- No recruitment, scheduling, consent, eligibility or authorization change.
- No participant data. The draft store is local to a tab and is cleared on copy.
- No claim of ethics approval or legal compliance.
- The 12-session authorization is unchanged, and the study remains frozen.

## 5. Verdict

**Sources: open. Review: open. Ethics: open.** None of the three can be closed by more engineering, and
pretending otherwise would be the failure this section exists to prevent.
