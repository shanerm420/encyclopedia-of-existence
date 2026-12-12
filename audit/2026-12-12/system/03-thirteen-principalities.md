# The thirteen principalities applied to FreeBuff

**Scope:** the repository at `528c41e`, the v3 study, the audit process. This is an application of the
thirteen names, not a definition of the project's framework.

**Source of the names.** The thirteen names in this audit are the ones in the owner's assignment. The
repository itself says the other twelve are undefined:

> "The name and the content of the other twelve principalities. None is defined, and none is guessed
> here." — `src/framework/thirteenth-principality.md`, "What this does not settle"

`content/principalities/` exists as a directory and is **empty**. So the honest position at the start is:
one principality has a proposed clarification, twelve have names only, and none has a definition file.

**Status ladder used below.** These are four different conditions, and they are not interchangeable:

| Label | Meaning |
| --- | --- |
| **DOCUMENTED** | The principle is written down somewhere in the repository |
| **IMPLEMENTED** | A file, function or procedure actually performs it |
| **TESTED** | A named check exists and has been run, with a result |
| **VALIDATED** | There is evidence that it serves its purpose in use |

Only VALIDATED is counted as working. A principle can be DOCUMENTED and not IMPLEMENTED; IMPLEMENTED and
not TESTED; TESTED and not VALIDATED.

The A–O questions are answered compactly under each heading.

---

## 1. POTENTIAL

**A. General.** The set of states a system could reach but has not reached — capacity before selection.

**B. Here.** The framework's unrealised claims: thirteen principalities, 42 intersections, the stated
numbers, the study's untested mechanics.

**C. Where.** `src/framework/foundational-numbers.md` (a holding record that refuses to interpret);
`content/principalities/` (empty); `research/hypotheses/`; `src/framework/open-architecture-decisions.md`.

**D. Implemented by.** Nothing executable. A holding record, empty content directories, and prose.

**E. Working.** The repository preserves potential without asserting it. `foundational-numbers.md` says the
numbers are "**not** recorded here as demonstrated properties".

**F. Incomplete.** Twelve principalities have no definition. No hypothesis is stated.

**G. Incorrect.** `README.md:63–66` says `research/` is empty; it holds 57 files. The README understates
what exists, which is the opposite error to overstating potential but is still false.

**H. Missing.** A potential register: every named artefact, its status, and what would activate it.

**I/J.** Depends on DIFFERENTIATION to know what the parts are. Every other principality depends on it for
its raw material.

**K. Evidence it works.** The holding record's refusal to interpret is real and checkable.

**L. Evidence it fails.** Thirteen names, one clarification, zero definitions. `content/principalities/`
is empty. That is not a framework; it is a name list.

**M. Unintended consequence of failure.** A name list is counted as an architecture. "Thirteen
principalities" becomes a delivered feature in reports while nothing is defined.

**N. Improvement.** A `principality-status.md` table: name, definition file, status, evidence, owner.

**O. Verification.** A check that fails when a named principality has no file. Run it; expect 12 failures
today. That number is the finding.

---

## 2. ACTIVATION

**A. General.** The conditions that convert potential into an active process.

**B. Here.** The study freeze, the 12-session authorization, the ethics gate, the screen's step unlock.

**C. Where.** `learner-test-protocol.md` §10 (authorization and limits), §1 (two human markers);
`reconstruction.html` `unlock()`; the `inert` attribute on sections 2–7.

**D. Implemented by.** `unlock()` removes `locked` and `inert`; the diagnosis handler refuses a slip;
the protocol's gate list.

**E. Working.** Steps cannot be reached early at the script level. A slip keeps step 4 locked — asserted
in `screen-tests.js`, case "engine slip".

**F. Incomplete.** No technical lock on the study. Nothing in the repository prevents a session; only the
absence of people does.

**G. Incorrect.** Nothing activates on a schedule, but there is no preflight that proves the gates are
shut. The authorization is a paragraph, not a state.

**H. Missing.** A preflight checklist that must be signed and dated before session 1, and a `FROZEN`
marker with its hash.

**I/J.** Depends on POTENTIAL and SYNCHRONIZATION. EXPRESSION depends on it — nothing is produced until a
step unlocks.

**K. Evidence it works.** 41 screen assertions; the `inert` repair (D-29 partly fixed).

**L. Evidence it fails.** No browser had run `inert` before this audit; the keyboard path was untested.
The study's freeze has no machine check.

**M. Unintended consequence.** A copy of the tree with the freeze paragraph deleted looks runnable. The
gate is social, not structural.

**N. Improvement.** `preflight.py`: asserts tag present, tree clean, ethics gate file present and signed,
markers named, control dry run recorded. Non-zero exit otherwise.

**O. Verification.** Run preflight on the current tree; it must fail, and say which gates are open.

---

## 3. EXPRESSION

**A. General.** The observable output of an active system — what can be seen, recorded and judged.

**B. Here.** The learner record, the screen text, the audit reports, the corpus files.

**C. Where.** `reconstruction.html` record block; `research/`; `audit/2026-12-12/`; `src/framework/`.

**D. Implemented by.** `$("record").textContent = body + hash`; the report files.

**E. Working.** The record is self-describing: evidence, version, UTC times, route, label and slug, two
copied-run counts, a content hash. This is a large improvement over v2.

**F. Incomplete.** No export except clipboard; no schema; no rendering check.

**G. Incorrect.** The hash is 32-bit FNV-1a, explicitly not cryptographic. The screen version is a literal
string, so an edited screen can keep the same version. The README contradicts the tree.

**H. Missing.** A canonical record schema and a way to validate a record against it.

**I/J.** Depends on ACTIVATION and FILTER. INTERACTION and VERIFICATION depend on it.

**K. Evidence it works.** `screen-tests.js` asserts the version, timestamp, evidence, label and hash.

**L. Evidence it fails.** D-06 stays PARTLY: no signature, no commit ID, no file hash.

**M. Unintended consequence.** A record that carries a hash looks more verified than it is.

**N. Improvement.** SHA-256 of the record plus the screen file hash and the commit ID.

**O. Verification.** Recompute from the record; compare with a fixture stored in the repository.

---

## 4. INTERACTION

**A. General.** Exchange between components: inputs, outputs, shared assumptions, formats.

**B. Here.** Screen ↔ learner; record ↔ marker; protocol ↔ marker packet ↔ control pack; git ↔ audit.

**C. Where.** `learner-test-protocol.md` §3–§6; `marker-packet.md` §2; `control-pack.md` §5–§6.

**D. Implemented by.** Handlers, the marker sheet, the three documents.

**E. Working.** After the drift corrections of this audit, the protocol, packet and control pack agree on
the seven dimensions, the two routes, the three flags and the denominator.

**F. Incomplete.** No machine check that they agree. Agreement is maintained by reading.

**G. Incorrect.** Two drifts existed until today: the gate table omitted CAUTIOUS (protocol:166), and the
packet heading said "Two flags" over three rows. Both were found by a drafting workstream, not by a test.

**H. Missing.** A cross-document consistency test.

**I/J.** Depends on EXPRESSION and SYNCHRONIZATION. INTEGRATION depends on it.

**K. Evidence it works.** The texts now match; a reader can trace a pass from §6 to the sheet.

**L. Evidence it fails.** The drift itself is the evidence: two documents disagreed for hours.

**M. Unintended consequence.** A marker applies v2 anchors to a v3 record and nobody can tell.

**N. Improvement.** `docs_check.py` with fixed strings: "Route C", "OVER-KEEP", "8 mechanical checks",
"two human markers". Fail on absence.

**O. Verification.** Run it, then mutate one document and watch it fail.

---

## 5. DECONSTRUCTION

**A. General.** Breaking a whole into parts so each can be examined.

**B. Here.** Seven rubric dimensions; six screen steps; 42 intersections; 37 audit defects; 24 study
components.

**C. Where.** Protocol §4; the screens; `audit/2026-12-12/defect-register.md`; `09-study-design-audit.md`.

**D. Implemented by.** The rubric, the step structure, the defect table.

**E. Working.** Decomposition makes scoring and repair possible. The defect register's severity rule is a
real instrument.

**F. Incomplete.** The seven dimensions are not shown to be distinct. D2 (why it failed) and D4 (new
mechanism) can reward the same sentence.

**G. Incorrect.** Nothing proven incorrect, but the claim that seven dimensions "capture" reconstruction is
untested.

**H. Missing.** A discriminant-validity check between dimensions.

**I/J.** Depends on DIFFERENTIATION. RECONSTRUCTION depends on it.

**K. Evidence it works.** 22 rubric cases exist; markers can produce scores from the anchors.

**L. Evidence it fails.** No two-marker run, so no kappa, no correlation matrix.

**M. Unintended consequence.** A learner who names a mechanism scores on D2 and D4 for one act; the total
overweights mechanism.

**N. Improvement.** Score 30 archived scripts twice; report the correlation matrix before the study.

**O. Verification.** Pre-register the matrix and the threshold; publish it with the result.

---

## 6. RECONSTRUCTION

**A. General.** Rebuilding a whole from parts while preserving what remains true.

**B. Here.** The learner's task; the v2 → v3 repair; correction records; git history.

**C. Where.** Screens step 4; protocol D3, D4; commit `528c41e`; `CORRECTION_RECORD` blocks in the corpus.

**D. Implemented by.** `isNothing()`, NOTHING-TO-KEEP, OVER-KEEP, D4 cap, the repair commit.

**E. Working.** "Nothing survived" is accepted. A wholly wrong first answer can be marked NOTHING-TO-KEEP.
Corrections are appended, not erased.

**F. Incomplete.** No evidence a learner can do it. No session.

**G. Incorrect.** v2 forced a revision; that is fixed. The remaining incorrectness is conceptual: the
screen still supplies the mechanism, so D4 can be earned by reading (D-07).

**H. Missing.** A scripted exemplar test with a marker.

**I/J.** Depends on DECONSTRUCTION and FILTER. INTEGRATION depends on it.

**K. Evidence it works.** 41 assertions; the D3 truth check; the v2 tree preserved at `8cadd70`.

**L. Evidence it fails.** No participant, no marker, no browser.

**M. Unintended consequence.** OVER-KEEP can punish a learner for keeping a claim that is contested rather
than false. The D7 contested rule reduces this; it does not remove it.

**N. Improvement.** Two scored exemplars: one OVER-KEEP, one NOTHING-TO-KEEP, published as calibration.

**O. Verification.** Both markers score the exemplars blind; agreement recorded before the study.

---

## 7. FILTER — observation, inference, enlightenment

**A. General.** Selection of signal from noise at three stages: what is observed, what is inferred from it,
and what is integrated into understanding. "Enlightenment" is not a standard systems term; it is used here
as the integration stage, and that use is PROPOSED.

**B. Here.** The reveal (observation), the marker's reading (inference), the audit's synthesis
(integration). The claim statuses and defect severities are filters.

**C. Where.** Protocol §4 D7; `research/encyclopedia/claim-register.md` statuses;
`defect-register.md` severity rule; `verification-and-mutation-tests.md`.

**D. Implemented by.** Eight claim statuses; five severity levels; D7 anchors.

**E. Working.** D7 forces the marker to name the evidence item. The claim register separates VERIFIED from
CONTESTED.

**F. Incomplete.** The filter is applied to the study's claims but not consistently to the audit's own.
The audit's synthesis is one reader's inference.

**G. Incorrect.** At the first audit pass the invariant checker reported 38/40 with two false failures.
The filter was wrong and was repaired afterwards.

**H. Missing.** A filter log: what was excluded, by what rule, and why.

**I/J.** Depends on OBSERVATION. RECONSTRUCTION and VERIFICATION depend on it.

**K. Evidence it works.** The mutation tests: 20 mutations, all caught after repair.

**L. Evidence it fails.** The same tests passed only after the checker was fixed; the first result was
wrong. And no test can catch a filter that both the checker and the author share.

**M. Unintended consequence.** A false negative is filtered out as "no defect", and the audit reports a
clean result.

**N. Improvement.** Every exclusion logged with a reason and a second reader.

**O. Verification.** Sample 10 exclusions and re-check them blind.

---

## 8. DIFFERENTIATION

**A. General.** Distinguishing parts, functions and roles so that each can be assigned and checked.

**B. Here.** Learner / facilitator / marker / coordinator / auditor; seven rubric dimensions; eight claim
statuses; the separation of scorer from author.

**C. Where.** `learner-test-protocol.md` §1; `marker-packet.md` §3; `OWNERSHIP.md`; the claim register.

**D. Implemented by.** One owner per path; two human markers; a facilitator who may not mark.

**E. Working.** The ownership ledger names an owner for each study artefact. The marker is blind to the arm.

**F. Incomplete.** AI roles are not separated from human roles. A drafting agent wrote to three files
outside its assignment during this audit.

**G. Incorrect.** The audit's own roles blur: one context wrote the screen, the rubric and the audit of both.
That is declared in protocol §9, not fixed.

**H. Missing.** A role matrix with authority, and a rule that the auditor does not author.

**I/J.** Depends on DECONSTRUCTION. INTEGRATION depends on it.

**K. Evidence it works.** `OWNERSHIP.md` records two earlier ownership failures and the rule that followed.

**L. Evidence it fails.** A third breach occurred in this audit: one workstream edited protocol, marker
packet and repair log. It was disclosed and reviewed; the rule still failed.

**M. Unintended consequence.** A self-audit is presented as an independent audit because the roles were
written down.

**N. Improvement.** Enforce path ownership mechanically: the assignment lists output paths, and a check
compares `git diff --name-only` with that list.

**O. Verification.** Run the check on this audit. It should flag the three files the workstream touched.

---

## 9. INTEGRATION

**A. General.** Combining parts into a coherent whole, with interfaces that preserve meaning.

**B. Here.** Protocol + packet + control pack + recruitment pack; the 13 principalities; the audit set.

**C. Where.** The three study documents; `OWNERSHIP.md`; this audit's cross-references.

**D. Implemented by.** Cross-references and one reporting skeleton.

**E. Working.** The study documents now agree on routes, flags and the denominator. The audit set has a
common severity rule and a common evidence standard.

**F. Incomplete.** No integration test. `content/principalities/` is empty, so the framework's centre does
not integrate anything.

**G. Incorrect.** 42 basenames appear twice; 32 are byte-identical; no copy is marked canonical (D-24).

**H. Missing.** A canonical index, and a test that the parts still fit.

**I/J.** Depends on INTERACTION and DIFFERENTIATION. EMERGENCE depends on it.

**K. Evidence it works.** A record carries everything a marker needs without the screen source.

**L. Evidence it fails.** Two copies of `README.md` disagree; a reader cannot tell which governs.

**M. Unintended consequence.** Two "canonical" copies drift and each is cited as authority.

**N. Improvement.** A canonical index naming one live copy per basename and marking the rest historical.

**O. Verification.** For every duplicate pair, the index names one live file; a script fails on an unlisted
pair.

---

## 10. EMERGENCE

**A. General.** Behaviour of the whole that no part exhibits alone.

**B. Here.** The study's result; the audit's verdict; and the v2 failure where the interface manufactured a
diagnosis — a property of the interaction, not of any single line.

**C. Where.** D-01 (fixed); the 3-of-5 rule; the not-ready verdict.

**D. Implemented by.** Nothing directly. Emergence is observed, not built.

**E. Working.** The audit found interaction-level defects that unit tests could not: forced diagnosis,
copying that passed, uncertainty that could not.

**F. Incomplete.** All tests are component-level. Nothing tests the whole session.

**G. Incorrect.** The system can pass 41 assertions and still fail its purpose. That is not a bug in a
file; it is the limit of the test set.

**H. Missing.** One end-to-end dry run with a stand-in, scored by two humans.

**I/J.** Depends on INTEGRATION and SYNCHRONIZATION. VERIFICATION depends on it.

**K. Evidence it works.** D-01 was found by reading the flow, not by running a unit test.

**L. Evidence it fails.** No dry run exists, so no emergent behaviour has ever been observed.

**M. Unintended consequence.** A green test suite is read as a validated system.

**N. Improvement.** A recorded dry run: one stand-in, one scenario, two markers, full record.

**O. Verification.** The dry-run record and both marker sheets are filed; a reviewer can re-score them.

---

## 11. SYNCHRONIZATION

**A. General.** Agreement in time and state between components that must act together.

**B. Here.** Protocol v3, packet v3, pack v2 with a note, screen strings, git commits, report dates.

**C. Where.** Document headers; `SCREEN_VERSION`; `audit-baseline-2026-12-12`; commit timestamps.

**D. Implemented by.** Manual version headers and git.

**E. Working.** The protocol and packet are both v3; the plan records the change; the baseline is tagged.

**F. Incomplete.** The recruitment pack is still v2. The screen version is a literal, not a commit. Audit
reports have no version field.

**G. Incorrect.** A version string can stay the same while the file changes. Nothing detects that.

**H. Missing.** One generated version manifest: document, version, commit, file hash.

**I/J.** Depends on INTERACTION. UNIVERSAL RECONNECTION depends on it.

**K. Evidence it works.** Commit dates and the tag are consistent; the baseline sample hashes match.

**L. Evidence it fails.** The pack and protocol disagree on version label, and the duration differs
(15–30 vs 20–30 minutes).

**M. Unintended consequence.** A marker applies v2 anchors to a v3 record.

**N. Improvement.** Generate the manifest from the files; make the record cite the commit.

**O. Verification.** A check that every document header matches the manifest, and that the record's commit
exists.

---

## 12. VERIFICATION

**A. General.** Independent evidence that a claim or component meets its requirement.

**B. Here.** 41 screen assertions, 40 invariants, 31 mutations, baseline hashes, two human markers, the
independent review in protocol §9.

**C. Where.** `prototype/screen-tests.js`; `audit/2026-12-12/tools/`; `baseline-sha256.txt`; protocol §9.

**D. Implemented by.** Node and Python checks, git hashes, a written review requirement.

**E. Working.** The checks reproduce. The baseline sample matches. The mutation suite catches 20 of 20
after repair.

**F. Incomplete.** Every check was written by the same context that wrote what it checks. No human has
reviewed. No browser had run before this audit.

**G. Incorrect.** The first verification pass was wrong: 38/40 with two false failures, and the mutation
runner aborted. Verification failed and was repaired, and the failure is preserved.

**H. Missing.** An independent verifier with authority to reject.

**I/J.** Depends on FILTER and EMERGENCE. UNIVERSAL RECONNECTION depends on it.

**K. Evidence it works.** 41/41, 5/5 sampled hashes, 20/20 mutations.

**L. Evidence it fails.** The same author, the same conversation, no browser, no human. Internal
consistency is not validity.

**M. Unintended consequence.** A green suite is mistaken for an independent result, which is the exact
error the audit warns about.

**N. Improvement.** A technical reviewer who did not write the code, plus a real browser run.

**O. Verification.** The reviewer signs a record naming what they checked and what they could not.

---

## 13. UNIVERSAL RECONNECTION

**A. General.** Reconnecting the whole to its purpose, evidence, users, outcomes, limits and consequences.

**B. Here.** The nine-step chain in `thirteenth-principality.md`: intended, specified, understood, executed,
what happened, indirect, emergent, discovered, corrected. Applied to the study, the audit and this report.

**C. Where.** `src/framework/thirteenth-principality.md` (nine steps, ten cases, three distinctions).

**D. Implemented by.** A proposed clarification. Nothing executes it.

**E. Working.** The distinction between the Thirteenth Principality and unintended consequences is stated
and testable: if a passage still makes sense as being only about unintended consequences, it has collapsed.

**F. Incomplete.** No record in the repository applies the nine steps to any real change.

**G. Incorrect.** The word "universal" is a claim, not a finding. The file itself says it is a working
interpretation, not settled.

**H. Missing.** One worked instance of the nine-step chain, with file and hash for each step.

**I/J.** Depends on all twelve. Nothing depends on it, which is why it can hide a failure rather than
surface one.

**K. Evidence it works.** This audit's final pass uses the chain and names a correction for each finding.

**L. Evidence it fails.** No artefact in the tree carries the chain. The concept is documented, not
implemented.

**M. Unintended consequence.** "Reconnection" becomes a summary heading that hides information lost between
stages.

**N. Improvement.** Apply the nine steps to the screen repair as the first worked instance.

**O. Verification.** A reader can trace each of the nine steps to a file and a commit hash.

---

## Summary

| # | Principality | Highest status reached | Strongest evidence | Biggest gap |
| --- | --- | --- | --- | --- |
| 1 | POTENTIAL | DOCUMENTED | holding record refuses interpretation | 12 of 13 undefined |
| 2 | ACTIVATION | TESTED (script) | `inert`, locked steps, 41 assertions | freeze has no machine check |
| 3 | EXPRESSION | TESTED | self-describing record | 32-bit hash, literal version |
| 4 | INTERACTION | DOCUMENTED | three documents now agree | no consistency test |
| 5 | DECONSTRUCTION | TESTED | 7 dimensions, 37 defects | dimensions not shown distinct |
| 6 | RECONSTRUCTION | TESTED (script) | NOTHING-TO-KEEP, OVER-KEEP, 41 assertions | no learner, no marker |
| 7 | FILTER | TESTED | D7 evidence item, 20/20 mutations | first pass was wrong |
| 8 | DIFFERENTIATION | DOCUMENTED | ownership ledger | third ownership breach today |
| 9 | INTEGRATION | DOCUMENTED | study docs agree | 42 duplicate basenames |
| 10 | EMERGENCE | OBSERVED | D-01 found by reading the flow | no end-to-end dry run |
| 11 | SYNCHRONIZATION | DOCUMENTED | v3 docs, tag | version strings can lie |
| 12 | VERIFICATION | TESTED | 41/41, 5/5 hashes, 20/20 | same author, no human |
| 13 | UNIVERSAL RECONNECTION | DOCUMENTED | nine-step chain stated | never applied to one artefact |

**No principality reaches VALIDATED.** The highest reached is TESTED, and every TESTED result was produced by
the context that wrote the thing tested. That is the central finding of this document.
