# Screen tests after the repair — 12 December 2026

**What was run.** `node prototype/screen-tests.js`, from the repository root, twice: once before a fixture
fix in the test itself, and once after. Final result: **PASS 41 of 41, exit 0**.

**What the harness is.** A dependency-free Node script. It reads each screen, extracts the page script, and
runs that script in a small DOM stub at `prototype/screen-tests.js`. It types into the real fields, clicks
the real handlers, and reads the real record that the screen would print. It does not use the screen's
variables directly, so a handler that stops running is caught.

**What it is not.** It is not a browser. It does not render CSS, does not test `inert` as the browser
implements it, does not test the keyboard path, and does not involve a learner or a marker. The audit's
finding "no browser run" still stands. See "Unverified" below.

## Cases

| Case | Prediction | Route | What was checked |
| --- | --- | --- | --- |
| Engine, correct | 0.625 | HELD | Result and prompt say "matched", never "above"; no rebuild is demanded; "nothing survived" accepted; 8 of 8 checks; route in the record |
| Engine, too high | 0.75 | RECONSTRUCT | Result and prompt say "above"; a slip is offered; label and slug both recorded; version, UTC time, evidence and hash present |
| Engine, below ceiling | 0.50 | UNCERTAIN | Result and prompt say "below" and "does not refute"; declared uncertainty recorded as an answer |
| Engine, slip claimed | 0.75 | — | Step 4 stays locked; the message quotes the learner's own number, not a hard-coded 0.75 |
| Engine, evidence copied | 0.75 | RECONSTRUCT | The evidence guard fails when the reveal is copied into the revision |
| Diamond, correct | graphite | HELD | Prompt says "matched the evidence", never "did not match"; no rebuild demanded; route recorded |
| Diamond, wrong | diamond | RECONSTRUCT | Prompt says "did not match"; Fact 3 is marked CONTESTED in the reveal |
| Diamond, contested status | graphite | HELD | The reveal carries the CONTESTED status for `C-CHEM-003` |

## What this establishes

- The screen no longer tells a correct or under-ceiling learner that their number was above the ceiling.
- A learner can answer "my explanation held", "I am not sure", or "nothing survived", and the screen
  accepts each one.
- The record now contains the evidence, the screen version, UTC times, the route, the option label and
  slug, two copied-run numbers, and a content hash.
- The two screens run eight mechanical checks, and the record prints eight.

## What this does not establish

- That a learner reconstructs, that the rubric is valid, or that the study can run. All three are open.
- That the retired message is gone from every copy. The check is the test and a search of the two files;
  it is not a full-corpus search.
- That the layout is correct. **No browser was opened. I did not look at either screen.**

## Unverified, and what to check by hand

1. Open each screen in a browser. Confirm that a locked section cannot be reached by Tab, and that it can
   after the step unlocks. The repair uses the `inert` attribute; the stub does not test it.
2. On the engine screen enter `0.625`, then confirm no text anywhere on the page says the number is too
   high.
3. On the diamond screen choose `Graphite`, then confirm step 3 does not say something in the reasoning
   failed.
4. Enter `nothing survived` and confirm the form accepts it.
