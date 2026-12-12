# D. Study-document verification

**Scope:** the three study documents changed during the previous audit, and the two workstream-written
audits whose line references were not verified.

**Method:** `git diff 528c41e..f12fbf8 -- <path>`, then a line check with `grep -n` at `f12fbf8`.

## 1. The three changes

| # | File | Before | After | Reason | Participant-facing? |
| --- | --- | --- | --- | --- | --- |
| 1 | `learner-test-protocol.md:166` | gate: `RECONSTRUCT / CORRECT / NEITHER` | `RECONSTRUCT / CAUTIOUS / CORRECT / NEITHER` | the v3 gate gained CAUTIOUS at §4 step 6; the summary table had not been updated | **No**. Rubric table, not script |
| 2 | `marker-packet.md:111`, `:185` | "Two flags" | "Three flags" | OVER-KEEP was added to the protocol; the packet heading and the worked-example sentence lagged | **No**. Marker-facing |
| 3 | `marker-packet.md:197`, `:203` | reporting tables without Route or OVER-KEEP | `Route`, `OVER-KEEP` columns added | a Route C pass had no column, and an OVER-KEEP session had nowhere to be recorded | **No**. Marker-facing |
| 4 | `audit/2026-12-12/repair-log-2.md:14` | `git ls-files = 284` | `284 at the baseline, 288 after the repair` | the old text read as a current count | **No**. Audit record |

That is four edits in three files. The packet accounts for three of them.

## 2. Consistency with the approved specification

Each edit now matches a rule that was agreed before the audit:

- CAUTIOUS is defined in protocol §4 step 6 and used in §6 Route C.
- OVER-KEEP is defined in protocol §5 and required in the packet's flag table.
- The baseline count is a historical measurement; the repair changed it.

The v3 checker now enforces the first two. Mutations that revert either one are caught:

```
mutate_v3.py: CAUGHT protocol: R05 gate lists CAUTIOUS
mutate_v3.py: CAUGHT marker: R06 packet has three flags
```

## 3. Did any change touch authorization or participant-facing text?

**No.** The diff for `f12fbf8` contains no change to:

- protocol §2 (the read-aloud script),
- protocol §10 (authorization and limits),
- the recruitment pack,
- the consent or assent forms,
- the control participant sheets,
- any prompt or option text in either screen.

The changes are rubric, packet and audit-record text only. The 12-session authorization is unchanged.

## 4. Line verification of the two workstream audits

The previous audit said `09-study-design-audit.md` and `17-ethics-and-privacy-gates.md` were not
line-verified. Three load-bearing citations were checked at `f12fbf8`:

| Claim in the workstream audit | Cited line | Actual line | Result |
| --- | --- | --- | --- |
| Protocol says the data is "not identifiable" | `protocol:436` | `436` | **exact** |
| Two identical marker copies exist | `marker-packet.md:15` | `15` | **exact** |
| The diamond reveal marks `C-CHEM-003` CONTESTED | `diamond:170` | `172` | **off by 2**, claim correct |

Two of three are exact. The third is a small line drift in a long string constant; the claim is true.
This is a sample, not a full verification: 3 of roughly 60 citations. The rest remain workstream-reported.

## 5. Verdict

The three changes are **verified as documentation alignment**, correctly reasoned, correctly applied, and
now enforced by a check. They did not alter the study's authorization or its participant-facing material.
The two workstream audits are **partly verified**: the sampled citations hold, one line number drifted, and
the rest are still the workstream's word.
