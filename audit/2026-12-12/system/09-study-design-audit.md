# Study design audit — reconstruction study, protocol v3

**Scope:** the study as it stands at commit `528c41e`, plus the documentation corrections made during this
audit. No session has been run. No participant has been contacted. The study is frozen.

**Evidence rule.** A component is called working only when a file, a line or a run shows it. "Documented"
is not "implemented", and "implemented" is not "validated". Line numbers were checked in the working tree
on 12 December 2026. The screen tests were re-run by this audit at 19:29:58 UTC: **PASS 41 of 41, exit 0**.

## 1. Summary

| Readiness | Count | Components |
| --- | --- | --- |
| Ready, with stated limits | 2 | result-dependent branching; version control |
| Partly ready | 10 | design, instructions, questions, rubric, allocation, collection, record integrity, reporting, limitations, reproducibility |
| Not ready | 12 | research question, hypothesis, screen content, evidence presentation, scoring, human marking, control, storage, analysis, ethics, references, withdrawal |

No component is ready for human research review, because the ethics gate (D-03) and the science reviews
(D-17) are open. The technical instrument is much stronger than v2. The study around it is not.

## 2. The 24 components

**1. Research question.** *Intended:* find out whether a stranger's output is a reconstruction, and where
the prompts fail (protocol, opening). *Actual:* two questions run together — is the instrument followable,
and what is the per-scenario pass count. *Inputs/outputs:* none. *Depends on:* the definition of
reconstruction. *Failure mode:* a pass is read as proof that the mechanic teaches. *Evidence:* the opening
says the study "can only show whether a stranger's output is a reconstruction at all". *Missing:* one
stated question with a population, an outcome and a claim boundary. *Ready:* **NO**.

**2. Hypothesis.** *Intended:* a testable prediction. *Actual:* none. The 3-of-5 rule is a decision rule,
not a hypothesis, and there is no null or directional prediction. *Depends on:* the research question.
*Failure mode:* any result can be described after the fact. *Evidence:* protocol §6. *Missing:* a stated
hypothesis and what result would count against it. *Ready:* **NO**.

**3. Design.** *Intended:* exploratory pilot, two scenarios, screen versus text-only control.
*Actual:* one screen group per scenario and one control, n = 12, scenario alternating, arm drawn. *Depends
on:* allocation and control pack. *Failure mode:* the control cannot support a comparison at n = 1 per
scenario, yet a difference may be described. *Evidence:* protocol §7 table. *Missing:* a design label that
forbids a between-arm claim. *Ready:* **NO** for inference; adequate for a shakedown.

**4. Screen content.** *Intended:* six steps that force a prediction, a result, a diagnosis, a revision, a
new prediction and a refutation. *Actual:* both screens do this and branch on the result. *Depends on:*
branching and validation. *Failure mode:* the reveal supplies the formula (engine) or the mechanism
(diamond) before the revision, so D4 and D7 can be earned by reading. *Evidence:* `reconstruction.html:212`
states the ceiling and `1 − 300/800`; `reconstruction-diamond.html:170` states nucleation, interface
migration and slow movement. *Missing:* a version of the task where the mechanism is not handed over.
*Ready:* **NO** (D-07).

**5. Participant instructions.** *Intended:* neutral, no pre-announced error. *Actual:* protocol §2 is
neutral and the debrief allows "nothing" and "none". *Depends on:* the facilitator. *Failure mode:* a
facilitator adds an example. *Evidence:* protocol §2 "Why each line is worded this way". *Missing:*
consistency in stated duration: the pack says "fifteen to thirty minutes" (`learner-recruitment-pack.md:55`)
and the protocol says 20–30 minutes including debrief (`learner-test-protocol.md:426`). *Ready:* **PARTLY**.

**6. Questions and response options.** *Intended:* elicit a prediction, a diagnosis and a revision without
naming the scoring category. *Actual:* numeric or three-way prediction, free text, and a menu whose groups
are now neutral. *Depends on:* the rubric. *Failure mode:* recognition instead of generation — the expected
assumption is still one of the options. *Evidence:* `reconstruction.html` step 3 option groups. *Missing:*
a free-text-first diagnosis, or a menu that does not contain the expected assumption. *Ready:* **PARTLY**
(D-04).

**7. Evidence presentation.** *Intended:* give the facts needed to revise, without giving the revision.
*Actual:* engine gives the ceiling and the formula; diamond gives three facts, including the mechanism, and
marks `C-CHEM-003` CONTESTED. *Depends on:* the claim register. *Failure mode:* the answer is on the page
before the learner writes. *Evidence:* `reconstruction-diamond.html:170`; `reconstruction.html:211–214`.
*Missing:* a separation between the evidence needed for D7 and the mechanism needed for D4. *Ready:* **NO**.

**8. Result-dependent branching.** *Intended:* diagnose the learner's own result, never a manufactured
failure. *Actual:* three branches (above, matched, below) on the engine; correct and incorrect on the
diamond; "held" and "unsure" routes. *Depends on:* the commit handler. *Failure mode:* a branch message
asserts a cause. *Evidence:* 41 assertions, including 0.625, 0.50, 0.75, diamond graphite and diamond.
*Missing:* a real browser run. *Ready:* **YES** at the script level, with that limit.

**9. Scoring.** *Intended:* separate the gate from quality, and stop copying and kept errors from passing.
*Actual:* Route R (D1, D2, D4, D7 ≥ 2; D3 ≥ 2 unless NOTHING-TO-KEEP; D5, D6 ≥ 1) and Route C (CAUTIOUS,
D7 ≥ 2, D6 ≥ 2, no OVER-ADD). *Depends on:* marker judgement and the rubric. *Failure mode:* Route C can be
satisfied by a blanket "I do not know" plus a generic refutation, because nothing requires the learner to
name what in the evidence they cannot explain. *Evidence:* protocol §6. *Missing:* marker calibration on
real scripts; a Route C clause that ties the stated limit to a specific evidence item. *Ready:* **NO**.

**10. Rubric definitions.** *Intended:* anchors two markers can apply the same way. *Actual:* 0–3 anchors,
a D3 truth check, a D4 copy cap, a contested-claim rule for D7. *Depends on:* marker training.
*Failure mode:* D3 and D7 need a truth judgement the anchors describe but do not operationalise. *Evidence:*
protocol §4. *Missing:* worked examples for Route C, OVER-KEEP and NOTHING-TO-KEEP; the one worked example
is a Route R failure. *Ready:* **PARTLY**.

**11. Human marking.** *Intended:* two independent humans. *Actual:* required in writing
(`learner-test-protocol.md:57`); no recruitment, training, qualification or conflict-of-interest process
exists. *Depends on:* the coordinator. *Failure mode:* two people who share the authors' frame produce
agreement without independence. *Evidence:* protocol §9 says kappa measures agreement, not independence.
*Missing:* marker recruitment and a conflict declaration. *Ready:* **NO**.

**12. Control conditions.** *Intended:* the same evidence and fields without the six steps or the checks.
*Actual:* `control-pack.md` has the script, two participant sheets, a record template and validity checks.
*Depends on:* a facilitator and two markers. *Failure mode:* the control differs in four ways at once (no
menu, no checks, no step framing, evidence before answer), so any difference is uninterpretable. *Evidence:*
`control-pack.md` §8 says so. *Missing:* a dry run; a review. *Ready:* **NO**.

**13. Participant allocation.** *Intended:* fixed before recruitment, no substitution. *Actual:* scenario
alternates by recruitment order; the arm is drawn per position and recorded in an arm key. *Depends on:*
the coordinator's file. *Failure mode:* the arm key format and custody are undefined, so "drawn before" is
unverifiable after the fact. *Evidence:* protocol §10. *Missing:* an arm-key template and a second person
who sees the draw. *Ready:* **PARTLY**.

**14. Data collection.** *Intended:* record, debrief answers, facilitator notes. *Actual:* the screen record
and the debrief; no facilitator note form; prior knowledge is not a record field. *Depends on:* the
facilitator. *Failure mode:* a PRIOR-KNOWLEDGE case is lost, or notes are written from memory. *Evidence:*
protocol §8 sheet has a prior-knowledge row, the screen record does not. *Missing:* a note form and a
collection checklist that names every artefact. *Ready:* **PARTLY**.

**15. Data storage.** *Intended:* plain-text records, pseudonyms, controlled access. *Actual:* pack §5 gives
file naming and retention, but no storage location, access list, encryption, backup or deletion check.
*Depends on:* the coordinator. *Failure mode:* loss or unauthorised access with no record. *Evidence:*
`learner-recruitment-pack.md` §5. *Missing:* the whole control set (D-16). *Ready:* **NO**.

**16. Record integrity.** *Intended:* a record that shows what the learner saw and cannot be quietly edited.
*Actual:* screen version, UTC times, evidence verbatim, route, label and slug, two copied-run counts and a
32-bit FNV-1a hash. *Depends on:* the screen. *Failure mode:* the hash detects accidental change, not
tampering; the version is a string, so a modified screen can keep it. *Evidence:* `reconstruction.html:370–391`.
*Missing:* a source-file hash and the commit ID in the record. *Ready:* **PARTLY** (D-06).

**17. Version control.** *Intended:* a fixed, inspectable baseline. *Actual:* 288 tracked files, baseline
tag `audit-baseline-2026-12-12` at `8cadd70`, repair at `528c41e`, SHA-256 manifest. *Depends on:* git.
*Failure mode:* a later edit without a commit. *Evidence:* verified at 19:14 UTC; tree clean. *Missing:*
nothing for this stage. *Ready:* **YES**.

**18. Analysis.** *Intended:* per-scenario counts, never pooled. *Actual:* a fixed decision rule (3 of 5,
1 or fewer, 2 indeterminate) and a denominator. *Depends on:* marker values. *Failure mode:* 3 of 5 has no
error control, and the indeterminate case has no authorised remedy. *Evidence:* protocol §6. *Missing:* an
analysis table fixed before data, and a rule for the indeterminate case. *Ready:* **NO**.

**19. Reporting.** *Intended:* one table per scenario, controls separate, failures kept. *Actual:* a
skeleton exists. It lacked Route and OVER-KEEP columns until this audit added them (marker packet §6); it
still has no table for instrument failures. *Depends on:* marker sheets. *Failure mode:* a Route C pass is
counted with no record of which route it took. *Evidence:* `marker-packet.md:197`, `:203` (corrected today).
*Missing:* an instrument-failure table and a route total line. *Ready:* **PARTLY**.

**20. Ethical safeguards.** *Intended:* a written ethics basis, consent, safeguarding and a distress path.
*Actual:* forms exist; no ethics basis for adults (D-03); no safeguarding lead or referral route (D-31).
*Depends on:* an ethics decision outside this project. *Failure mode:* an adult is enrolled on the team's
own judgement. *Evidence:* protocol §9 requires an independent human reviewer, not an ethics body.
*Missing:* the ethics gate. *Ready:* **NO**.

**21. Scientific references.** *Intended:* every screen claim traceable to a register claim in date.
*Actual:* protocol §5 names `C-ENERGY-006` and `C-CHEM-001/002/003`; the screens cite no claim ID; both
science reviews describe earlier text (D-17). *Depends on:* the register. *Failure mode:* a stale review is
cited as current. *Evidence:* `reconstruction-science-review.md` says "steam plant" and "measured ceiling";
the screen says "illustrative heat engine" (`:211`) and "ideal ceiling" (`:233`). *Missing:* a re-review of
each screen as it stands. *Ready:* **NO**.

**22. Limitations.** *Intended:* state what 12 sessions cannot show. *Actual:* protocol §6 and §9 do this
well. *Depends on:* the design. *Failure mode:* the limitation is read as boilerplate. *Evidence:* §6 "What
no result here can establish". *Missing:* the power limit of 3 of 5, and the heterogeneity of the screen arm
(three result branches counted as one rate). *Ready:* **PARTLY**.

**23. Withdrawal.** *Intended:* delete on request, log the deletion. *Actual:* the coordinator can delete one
file. Two marker copies (`marker-packet.md:15`), the consent form carrying name and pseudonym, and the arm
key are outside the retention table. *Depends on:* the coordinator and both markers. *Failure mode:* a
withdrawn record survives in a marker packet. *Evidence:* pack §5 retention; no recall step. *Missing:* a
recall and verification step covering every copy (D-14). *Ready:* **NO**.

**24. Reproducibility.** *Intended:* another person can rerun the analysis from the artefacts. *Actual:* the
record is self-describing and hashed; the code and the study docs are committed. *Depends on:* the record
and git. *Failure mode:* the version string is not tied to a commit, so a changed screen is undetectable.
*Evidence:* `SCREEN_VERSION = "reconstruction-3"` is a literal. *Missing:* the commit ID and the screen file
hash in the record. *Ready:* **PARTLY**.

## 3. Defects rechecked

Every defect marked CLOSED or PARTLY in `repair-log-2.md`, plus the six named in the assignment. A closed
defect is closed only for the condition tested here.

| ID | Sev | Original defect | Current condition | Reproduction | Evidence | Previous repair | Verification | Remaining risk | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | CRIT | Diagnosis always asserted a failure | Branches on the learner's number; "held" and "unsure" exist | Enter 0.625, read step 3 | `reconstruction.html:220–235`; screen tests | Branched prompt | **PASS** 41/41 at 19:29:58Z | Browser unverified | **CLOSED** |
| D-02 | CRIT | Nothing in version control | 288 tracked; baseline tag; clean tree | `git ls-files \| wc -l`; `git tag` | `8cadd70`, `528c41e` | Committed tree | **PASS** at 19:14Z | None | **CLOSED** |
| D-03 | CRIT | No ethics basis for adults | Still none; review requirement is not ethics review | Read protocol §9; search pack for adult ethics | protocol:489 | None | Confirms open | Adults could be enrolled on team judgement | **OPEN** |
| D-04 | HIGH | Menu names the scoring category | Groups are neutral, but the expected assumption is an option | Open step 3 | `reconstruction.html` option groups | Relabelled | **PARTLY** | Recognition still possible | **PARTLY** |
| D-05 | HIGH | 20-character minimum forbade "nothing" | `isNothing` accepts nothing/none/nothing survived | Enter "nothing survived" | `reconstruction.html:171`, `:309`, `:312` | Validation changed | **PASS** in tests | None found | **CLOSED** |
| D-06 | HIGH | Record lacked evidence, version, time, hash | All present, plus route and label; arm withheld by design | Finish a session, read record | `reconstruction.html:370–391` | Record rebuilt | **PASS** in tests | 32-bit hash; no signature | **PARTLY** |
| D-07 | HIGH | Screen supplies formula and mechanism | Engine gives the formula; diamond gives the mechanism | Read step 2 evidence | `reconstruction.html:212`; `diamond:170` | None | Confirms open | D4/D7 can be earned by reading | **OPEN** |
| D-08 | HIGH | No control pack exists | `control-pack.md` exists with sheets and checks | Read the file | `control-pack.md` | Pack written | **PASS** as document | Never run or reviewed | **CLOSED** (document) |
| D-09 | HIGH | Wholly wrong first answer scored D3 = 0 | NOTHING-TO-KEEP excludes D3 | Read pass condition | protocol:224, `:344` | Exception added | **PASS** by text | Marker judgement needed | **CLOSED** |
| D-10 | HIGH | A false claim in `Survived` could pass | D3 ≥ 2 and OVER-KEEP | Read D3 anchors and pass condition | protocol:215, `:305`, `:344` | Rule added | **PASS** by text | Skeleton gap fixed today | **CLOSED** |
| D-11 | HIGH | Copying the reveal scored D4 = 2 and D7 = 2 | D4 capped at 1; evidence run recorded | Paste the reveal as the revision | protocol:240; screen check 8 | Cap added | **PASS** in tests | Marker must apply it | **CLOSED** |
| D-12 | HIGH | Calibrated uncertainty could not pass | CAUTIOUS gate and Route C | Enter 0.50, choose "unsure" | protocol:184, `:348` | Route added | **PASS** in tests | Blanket "I do not know" can pass | **CLOSED** with risk |
| D-13 | HIGH | Nothing required markers to be human | Two humans required | Read §1 | protocol:57 | Rule added | **PASS** by text | No marker recruitment | **CLOSED** |
| D-14 | HIGH | Withdrawal cannot recall marker copies | Still cannot; forms and arm key outside retention | Trace a withdrawal | `marker-packet.md:15`; pack §5 | None | Confirms open | A copy survives the withdrawal | **OPEN** |
| D-15 | HIGH | "Not identifiable" is false | Still written in the consent instruction | Read the line | protocol:436 | None | Confirms open | False privacy statement | **OPEN** |
| D-16 | HIGH | No security or incident plan | Still none; plain text, no location or access list | Read pack §5 | pack §5 | None | Confirms open | Loss or access with no record | **OPEN** |
| D-17 | HIGH | Science reviews describe text no longer present | Both reviews are stale | Compare review quotes to the screens | review vs `reconstruction.html:211,233`; `diamond:170` | None | Confirms open | "Reviewed" is true only of v2 | **OPEN** |
| D-18 | HIGH | Contested claim stated as established | Marked CONTESTED in the reveal and allowed in D7 | Read Fact 3 | `diamond:170`; protocol §5 | Status added | **PASS** in tests | None found | **CLOSED** |
| D-19 | HIGH | Expected mechanism inside the evidence | Status now printed; mechanism still inside | Read the evidence | `diamond:170` | Status added | **PARTLY** | Same as D-07 | **PARTLY** |
| D-20 | HIGH | "Both scores kept" broke the 3-of-5 count | Third marker decides; UNSCORABLE counts as not passing | Read §6 | protocol:378 | Rule added | **PASS** by text | No third-marker pool named | **CLOSED** |
| D-21 | HIGH | "Screen participants" undefined | Denominator defined | Read §6 | protocol:371 | Definition added | **PASS** by text | None found | **CLOSED** |
| D-27 | MED | Record stored slugs only | Label and slug both printed | Finish a session | `reconstruction.html:379` | Record changed | **PASS** in tests | None found | **CLOSED** |
| D-28 | MED | 0.625 displayed as 0.63 | Number printed as typed | Enter 0.625 | `reconstruction.html:208`, `:232` | Record changed | **PASS** in tests | None found | **CLOSED** |
| D-29 | MED | Locked steps were CSS only | `inert` applied and removed | Keyboard path | `reconstruction.html:65–149`, `:168` | Attribute added | **PARTLY** | No browser or keyboard run | **PARTLY** |

**Counts:** 14 closed, 4 partly, 6 open. That matches `repair-log-2.md` for the closed set. D-17 is the
most consequential open item: a reviewer who trusts the review would be reading a different screen.

## 4. New findings from this pass

| # | Finding | Evidence | Severity |
| --- | --- | --- | --- |
| N1 | The gate table listed three outcomes, not four; CAUTIOUS was missing | protocol:166 | MEDIUM, **fixed today** |
| N2 | The reporting skeleton had no Route or OVER-KEEP column, so a Route C pass had no column | marker:197, `:203` | MEDIUM, **fixed today** |
| N3 | The pack tells participants 15–30 minutes; the protocol says 20–30 | pack:55; protocol:426 | LOW, **proposed, not changed** (participant-facing) |
| N4 | The record's screen version is a literal string, not a file hash or commit | `SCREEN_VERSION` in both screens | MEDIUM |
| N5 | Route C can be passed by a blanket "I do not know" plus a generic refutation | protocol §6 Route C | HIGH design risk |
| N6 | The screen arm now has three result conditions but is counted as one rate | protocol §6 | MEDIUM design risk |
| N7 | The worked example predates OVER-KEEP and Route C | marker §5 | LOW |

## 5. What would make the design reviewable

1. Write the research question and the hypothesis; state what result would count against the mechanic.
2. Re-review both screens as they stand, with the claim IDs in front of the reviewer (D-17).
3. Tie the record to a commit and a screen file hash (N4).
4. Add a Route C clause that names a specific evidence item, and test it against a scripted "I do not
   know" answer (N5).
5. Report the three result branches separately, or pre-register the pooled rate as exploratory (N6).
6. Build the ethics basis and the withdrawal recall path (D-03, D-14, D-15, D-16).

## 6. What I did not check

- I did not open a browser, so layout, focus, `inert` behaviour and the keyboard path are unverified.
- I did not observe a session, a marker or a debrief; none has happened.
- I did not obtain an ethics opinion, and I make no compliance claim.
- I did not inspect any external science source. The science statements were checked against the corpus
  only, and the corpus itself is stale for both reviews.
- I did not test the FNV-1a hash for collision behaviour; I only read how it is computed.
- I did not audit an analysis script, because none exists.
