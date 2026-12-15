# Failure propagation — how a small defect becomes a false claim

Five chains, each grounded in a defect that exists or existed in this repository. Hypothetical links are
labelled. Detection, containment, recovery and residual risk are stated for each.

## Chain 1 — the manufactured diagnosis (real, fixed)

1. **Initiator:** step 3 says "Your number is higher than the ceiling" to every learner (v2, D-01).
2. A learner who predicted 0.625 is told the opposite of the result panel.
3. They must choose a failed assumption that does not exist, or write one.
4. The marker scores D1/D2 from a diagnosis produced by the interface.
5. A pass is recorded for a learner who never reconstructed anything.
6. The report says the mechanic works.
7. A future design keeps the prompt shape.

**Propagation path:** prompt text → learner response → marker score → count → claim about learning.
**Detection point:** the result panel contradicts the prompt; a reader can see it in one pass.
**Containment:** branching on the learner's result; tests at 0.625, 0.50, 0.75; browser run.
**Recovery:** v3 commit `528c41e`; 41 assertions; manual browser check.
**Residual risk:** a participant may still infer that the exercise expects a correction from the six-step
frame, even when the prompt is neutral. Not measurable without a session.

## Chain 2 — the copied mechanism (real, partly fixed)

1. **Initiator:** the reveal contains the mechanism (D-07, D-19).
2. The learner copies or paraphrases it into the revision.
3. Word overlap with their own first answer is low, so the copy guard passes.
4. D4 = 2 and D7 = 2 are awarded.
5. The session passes as a reconstruction.
6. The study reports that learners can reconstruct the mechanism.
7. The finding is used to justify teaching the mechanism by telling it.

**Detection:** the screen now records the longest run against the evidence; the rubric caps D4 at 1.
**Containment:** marker applies the cap; the record prints the run.
**Recovery:** rubric text; not yet tested on a real script.
**Residual risk:** paraphrase below a six-word run is undetectable mechanically, and a marker who does not
know the evidence is the answer may not notice.

## Chain 3 — the kept error (real, fixed in text)

1. **Initiator:** D3 ≥ 1 and no truth check (D-10).
2. A learner keeps a false claim in "what survived".
3. D3 = 1 or 2; the session passes.
4. The count includes a learner who preserved the error.
5. The report claims reconstruction; the learner in fact consolidated a misconception.
6. A later intervention builds on the misconception.

**Detection:** marker reads the surviving clause against the evidence.
**Containment:** D3 ≥ 2, OVER-KEEP, quoted clause.
**Recovery:** the rule exists; no marker has applied it.
**Residual risk:** a contested claim kept as "survived" may be scored as false by a marker who treats the
contested account as settled. The D7 contested rule addresses D7, not D3. This remains open.

## Chain 4 — the unrecallable record (real, open)

1. **Initiator:** two marker copies and a name key are outside the retention table (D-14).
2. A participant withdraws.
3. The coordinator deletes the master record and logs it.
4. Marker 1 and marker 2 still hold full transcripts; the consent form still links name to pseudonym.
5. The participant is told the record is deleted; it is not, everywhere.
6. A complaint or audit finds copies.
7. The study's consent claim is false, and every later claim inherits the distrust.

**Detection:** a copy map would show it; none exists.
**Containment:** none today.
**Recovery:** a recall instruction, a deletion check, and a log entry — proposed.
**Residual risk:** paper copies cannot be verified at all. The only robust fix is not to distribute full
transcripts, or to collect less identifying text.

## Chain 5 — the self-verifying audit (real, current)

1. **Initiator:** the checker is written by the same context that wrote the defect list.
2. The checker reports 40/40.
3. A report says the system is verified.
4. No human reads the checker.
5. A false negative passes as a clean result.
6. A reviewer trusts the "verified" label.
7. The study proceeds with an unexamined instrument.

**Detection:** the first checker pass was 38/40 with two false failures and the mutation runner aborted.
That is evidence the checker can be wrong.
**Containment:** the failure is preserved; the checker was repaired; mutations now run.
**Recovery:** independent review is required before any session (protocol §9).
**Residual risk:** an independent reviewer may accept the 40/40 claim without re-running it. The report
must carry the method, not only the number.

## 6. Reverse propagation

A flawed conclusion creates a requirement; the requirement creates a code change; the change invalidates
a test; the invalidated test undermines an earlier conclusion.

**Worked example from this audit.** The audit concluded the screen needed a "held" path. That created the
requirement for a HELD route. The route changed the record format (a `Route:` line). The screen test fixture
then needed a route assertion, and the marker packet needed a Route column. When the packet was not updated,
the reporting skeleton had no column for a HELD or CAUTIOUS pass — a silent incompatibility. It was caught
only by a drafting workstream reading the packet.

**Lesson:** every requirement change needs a forward trace (what it touches) and a backward trace (which
tests and documents it invalidates). Git preserves the history; nothing yet preserves the dependency.

## 7. Propagation table

| Chain | Origin | Reaches | Detection today | Residual risk |
| --- | --- | --- | --- | --- |
| 1 forced diagnosis | prompt | claim about learning | result-panel contradiction | framing effect |
| 2 copied mechanism | reveal | claim about learning | evidence run + D4 cap | paraphrase |
| 3 kept error | rubric | intervention design | clause quote | contested claim |
| 4 unrecallable record | retention | consent claim | none | paper copies |
| 5 self-verification | audit method | study legitimacy | preserved first failure | reviewer trust |

**The common structure:** each chain crosses a boundary where evidence is transformed (text → score → count
→ claim) and the transformation is not recorded. The fix is the same in all five: record the transformation,
not only its output.
