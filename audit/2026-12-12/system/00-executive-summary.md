# Executive summary — massive system audit, 12 December 2026

**Verdict: NOT READY for human research review. CONDITIONALLY READY FOR TECHNICAL REVIEW as an audit
package.**

**Actual work time: about 38 minutes, not six hours.** Three drafting workstreams ran in parallel. The
six-hour target was not met, and `21-six-hour-work-log.md` says what the remaining time would cover.

## What was verified

| Claim | Result |
| --- | --- |
| Baseline `8cadd70`, tag `audit-baseline-2026-12-12` | **TRUE**, tag resolves, ancestor of HEAD |
| Repair commit `528c41e`, 288 tracked files, clean tree | **TRUE** |
| 41 of 41 screen tests | **TRUE**, four runs, exit 0 |
| 14 closed, 4 partly, 18 open | **TRUE** by count; one later closure (D-29) brings closed to 15 |
| Sampled baseline hashes | **5 of 5 match** |

## What the first browser run found

- 0.625 is no longer called a failure. The prompt says "matched the ceiling".
- `inert` works: focus cannot enter a locked step, and Tab skips it.
- The record prints 0.625, not 0.63, with evidence, version, times, route and hash.
- **A new defect:** the revised-explanation field is 82 px tall and clips a 117 px answer. 41 stub tests
  could not see it (N8).
- No horizontal overflow at 390 px. One console 404, almost certainly the favicon.

## What is still wrong

1. **No ethics basis for adults** (D-03), **false privacy wording** (D-15), **withdrawal cannot recall
   copies** (D-14), **no security plan** (D-16).
2. **Both science reviews describe earlier screen text** (D-17). The diamond review says nucleation is
   absent; the screen states it.
3. **Route C is too easy** (N5). "I do not know" plus a generic refutation can pass.
4. **0 of 13 principalities has a definition file**; 1 has a proposed clarification.
5. **The study and the framework do not depend on each other.** The framework is the stated purpose and
   has the least evidence.

## Counts

| Item | Value |
| --- | --- |
| Defect rows | 46 (38 original + 8 new; 2 of the new fixed as documentation) |
| Closed / partly / open / info | 18 / 3 / 24 / 1 |
| Requirements traced | 20: 6 verified, 6 documented, 1 partial, 4 failed, 3 blocked |
| Automated checks | 9 run, 9 passed (one suite deliberately not run: the v2 invariants) |
| Browser checks | 12 run: 10 passed, 1 failed, 1 warning |
| Documents | 23 numbered + bibliography, JSON, 2 CSV, 6 screenshots |
| Words | about 30,000 before this summary |

## The five findings that matter most

1. **The instrument is now honest about the learner's result.** That was the critical defect, and it is
   closed with evidence, including a browser.
2. **The study's ethical and privacy base is still absent.** No amount of code closes it.
3. **The science reviews are stale.** A reviewer would judge a different screen.
4. **The framework is a name list.** Thirteen names, one proposed clarification, no definitions.
5. **Verification is self-produced.** Every green result comes from the context that wrote what it tests.
   The one independent node, the human reviewer, has not run.

## Next actions

1. Tighten Route C (N5).
2. Obtain the ethics decision and fix the privacy wording.
3. Re-review both screens' science.
4. Send the package to a technical reviewer who did not write it.
5. Keep the study frozen. The 12-session authorization is unchanged and is not recruitment permission.
