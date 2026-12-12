# Ten findings: integrity pass

**Result: 10 findings before, 0 after. Corpus now exits 0.**

| Run | Exit | Findings |
| --- | --- | --- |
| Before | 1 | 10 |
| After | 0 | 0 |

Claims parsed before and after: **22**. Claim statuses unchanged: 4 `ANALYTIC`, 5 `CONTESTED`, 1 `ESTIMATE`, 5 `QUOTED`, 6 `VERIFIED`, 1 `WITHDRAWN`.

## What changed, per finding

| # | Finding | Before | Change | After |
| --- | --- | --- | --- | --- |
| 1 | two-fold phrasing | `audit-01.md:45` | Row restated as "the superseded two-fold phrasing, retained here as the defect under audit", with the ratio `C-ENERGY-005` named | `audit-01.md:45` |
| 2 | two-fold phrasing | `audit-01.md:73` | C7 row: subject restated as "the superseded two-fold phrasing". The correction column already said 1.92 / 1.62 | `audit-01.md:73` |
| 3 | CJK outside a revision note | `audit-01.md:117` | The two characters replaced by their code points `U+590D` and `U+6742`. The evidence is preserved; the characters are no longer in the text | `audit-01.md:117` |
| 4 | universal negative | `miniature-01.md:100` | "no one has measured it directly" → "no source inspected for this chapter reports a direct measurement of it", with a revision note | `miniature-01.md:100` |
| 5 | unevidenced frequency claim | `miniature-01.md:100` | "quoted everywhere" → "widely copied", and the phrase recorded as **withdrawn** in the revision note | `miniature-01.md:100` |
| 6 | two-fold phrasing | `miniature-02.md:25` | → "differ by 1.92 for C3 and 1.62 for C4", plus a revision note citing `C-ENERGY-005` | `miniature-02.md:25` |
| 7 | hollow quotation | `miniature-02.md:85` | IUPAC quoted with its actual value: **6 GPa**, citing Gold Book entry `D01671` | `miniature-02.md:85` |
| 8 | wrong mechanism | `miniature-02.md:86` | "breaking a network of strong bonds" → "must nucleate and then advance an interface through the crystal, and low atomic mobility arrests it" | `miniature-02.md:86` |
| 9 | self-contradictory status | `miniature-02.md:168` | → "**Stoichiometry verified (`C-REL-023`); the analogy is not established**" | `miniature-02.md:168` |
| 10 | hollow quotation | `sources-02-03.md:48` | Same IUPAC value and citation as 7 | `sources-02-03.md:48` |

## The one piece of new evidence

Findings 7 and 10 needed a value that the corpus did not contain. I opened the IUPAC Gold Book entry `D01671` and the quoted sentence is:

> thermodynamically stable at pressures above 6 GPa at room temperature and metastable at atmospheric pressure

Source: `https://old.goldbook.iupac.org/html/D/D01671.html`. **This is the only external fact added by this pass.** Nothing else was invented.

## Register changes

Section 8: rows 1, 3, 4, 5, 6 and 7 set to **Applied — commit pending**.

Rows left at **No**, deliberately:

| Row | Why |
| --- | --- |
| 2 — two status labels for photosynthesis | Not among the ten findings; no edit made |
| 8 — Carnot example at 600 K | Not among the ten findings; that correction belongs to `encyclopedia-corrections.patch`, which is not applied |

The `Revision` field moved from 2 to 3, and section 10 gained a row 3 describing this pass.

**No claim status was changed.**

## Preservation

Every change is a targeted replacement, each asserted to match exactly once before writing. No chapter was rewritten. Original wording survives where the finding was a defect under audit: `audit-01.md:45` and `:73` describe the phrase rather than deleting the record of it, and `miniature-01.md:100` keeps the correction visible in a revision note.

| File | Before | After |
| --- | --- | --- |
| `audit-01.md` | 11,049 | 11,208 |
| `miniature-01.md` | 24,403 | 24,599 |
| `miniature-02.md` | 23,965 | 24,150 |
| `sources-02-03.md` | 6,307 | 6,327 |
| `claim-register.md` | 8,358 | 8,907 |
| `case-study-01-data-centres.md` | 12,032 | **unchanged** |

## Nothing left unresolved

All ten findings were resolvable without inventing content. None is marked `UNRESOLVED`.

## For the owner

This pass was not committed. The corpus is clean against the checker as it stands in this workspace, which includes the schema check and the correction-record rule. **The committed checker is older**, so a fresh checkout will not reproduce exit 0 until the checker patches are applied.

The Carnot 600 K correction (register row 8) is still outside this pass.
