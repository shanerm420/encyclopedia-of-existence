# Protocol revision plan — v1 to v3

**Status:** revision applied to the three study documents; **study still frozen**. No session has been run,
no participant has been recruited. This plan is the record of what changed and where.

**v3 note (12 December 2026).** The v1 → v2 body below is preserved as written. §11 records the v2 → v3
repairs that answer the 12 December audit; those repairs do change prototype files.

**Sample size:** 12 sessions authorized on 12 December 2026, 6 per scenario. **Recruitment is not
authorized.** See §10.

**Why this exists.** The bias audit (`protocol-bias-audit.md`) returned **NOT FIT**, with four blockers in
§1 and a fifth defect in §3.2 that it called "the defect most likely to produce a false positive". The
repository owner accepted the verdict and required a revision plan that covers all five, synchronises the
protocol, the recruitment pack and the marker packet, and shows where each defect was corrected. This is
that plan.

**What editing these files is not.** It is not unfreezing the study. The instrument was never
administered, so no pre-registered condition has been changed after data. Protocol §9 now makes an
independent human review a precondition of the first session, and §1 makes two markers a precondition of
data. Until both exist, nothing here can produce a result.

---

## 1. The five substantive blockers

| ID | Blocker | Defect in one line | Change applied | Where in v2 |
| --- | --- | --- | --- | --- |
| **B1** | Evidence fidelity | The rubric rewarded a new mechanism without asking whether it agreed with the evidence, so a confident invention passed | New **D7, consistency with the evidence**, scored 0–3, in the pass condition; a revision that invents scores lower than one that says the evidence does not settle it | protocol §4 D7 `:231`, §6 `:301`; marker §2 `:65`, `:83` |
| **B2** | Neutrality | The script and the information sheet pre-announced an error, presupposed that something survived, and stated that nothing was scored | Every leading line replaced; the debrief now allows "nothing" and "none"; the false "no score you can fail" removed | protocol §2 `:69`–`:95`; pack §2 `:45`–`:66` |
| **B3** | Consent | 14–17-year-olds could be enrolled with no guardian consent, no assent and no ethics check | Age floor is 18 by default; a minor needs guardian consent **and** assent, a named ethics basis, and a facilitator who is not their parent, guardian or teacher | protocol §1 `:25`; pack §1, §3 `:73`–`:140` |
| **B4** | Separate results | Two scenarios were pooled into one "3 of 5" rate, so a total failure in one domain could be reported as success | Unit of analysis is the scenario; a rate is computed within one scenario and the two are never added; fewer than 5 screen participants in a scenario means **NO RATE** | protocol §6 `:298`; marker §2 `:86`, §6 `:167` |
| **B5** | Control fairness | The control got prompts with no evidence and no reveal, so it could not reach the outcome and the control rule could never fire | Control gets the same evidence text and the same response fields, without the six-step framing; an invalid control blocks a support claim for that scenario | protocol §6 `:321`, §7 `:343`; marker §2 `:83` |

**The audit's own count.** §1 of the audit says "four independent blockers" and puts the fabricated
mechanism outside the count, while §3.2 calls it the most likely false positive. Five is the count this
plan works to. See §6.

---

## 2. Change log

Every row was checked against the v1 text before it was replaced. v1 line numbers are from the audit's
verified references or from a search of the file before the edit.

### Protocol

| # | v1 text (abridged) | v1 at | v2 text (abridged) | v2 at |
| --- | --- | --- | --- | --- |
| C01 | "This is not a test of you, and there is no score you can fail. I am testing whether the exercise is clear." | `:54` | "Your written answers will be read and marked by two people who will not know who wrote them. You will not receive a mark…" No claim that the exercise is on trial | `:69` |
| C02 | "Then you will see a result that may not match what you expected." | `:60` | "Then the exercise will show you some information and tell you what to do next." | `:75` |
| C03 | "The screen will ask you what went wrong and what you now think." | `:61` | Removed. No line names a failure before the participant has predicted | §2, Task |
| C04 | "Being wrong at the start is the normal case and is useful to me." | `:65` | "If you are unsure, write what you think and say that you are unsure. That is a complete answer." | §2, Before you start |
| C05 | Debrief: "what was wrong with your first explanation?" | `:73` | "What, if anything, would you change in it now, and why?" | §2, Debrief |
| C06 | Debrief: "what in your first explanation is still true?" | `:74` | "Which parts, if any, would you keep? Say why for each part you keep." | §2, Debrief |
| C07 | Close: "there isn't one I am scoring you against" | §2, Close | "I will not tell you the right answer during the study, because the study is about what you can work out from the material." | `:95` |
| C08 | "Anyone aged 14 or over" with no guardian process | `:20` | 18 by default; 14–17 only with guardian consent, assent, a named ethics basis, and no parent/guardian/teacher as facilitator | `:25` |
| C09 | "The current screens do not have a field for what survived"; score D3 from `why1` and the debrief | `:107` | "D3 is scored from the `What survived` field, which both screens have"; legacy screens get a LEGACY-INSTRUMENT label and are not pooled | §3 `:141` |
| C10 | Record list omits "What survived" | §3, record list | Record list includes it, in the order the screen writes it | §3, record block |
| C11 | "passed __ of 6" | `:304` | "passed __ of 7" | `:403` |
| C12 | "word overlap, and longest copied run" of the revision | §3, record list | Copied run is the maximum across `why1`, `missed` and `survived` | `:137` |
| C13 | D3 anchor 2 "Keeps the part that remains true (see §5)" | §4, D3 anchor 2 | "Keeps a claim from the original that is still true, whether or not it is phrased as the note in §5; quote the learner's clause" | §4, D3 |
| C14 | Six dimensions, no evidence check | §4, six dimensions | Seven dimensions, D7 added and defined negatively against recall | `:231`, `:240` |
| C15 | "No dimension scores 0" | `:236` | "D7 ≥ 2" plus "D3 ≥ 1, D5 ≥ 1 and D6 ≥ 1" | `:301` |
| C16 | "at least 3 of 5 participants" across both scenarios | §6 | Rate computed within one scenario; never pooled; NO RATE below 5 screen participants | `:298` |
| C17 | Two or more D3 = 0 cases as a killing condition | §6, kill conditions | OVER-DISCARD and OVER-ADD reported as separate counts, neither a kill condition | §5, §6 |
| C18 | Control: "same prompts as plain text, with no screen and no failure reveal" | `:264` | Control gets the same evidence text and response fields; an invalid control blocks support for that scenario | `:321` |
| C19 | "One marker… every score is one person's judgement" | `:288` | "Two markers are required"; with one marker the session is a practice run and is not data | `:56` |
| C20 | Consent paragraph only; no minors process | §7 | Consent points to the pack's three forms; withdrawal and retention separated | `:368` |
| C21 | No human-review requirement | — | §9: script, anchors, pass condition and expected answers need a reviewer who is not an author and not an agent in this project | `:415` |

### Recruitment pack

| # | v1 text (abridged) | v1 at | v2 text (abridged) | v2 at |
| --- | --- | --- | --- | --- |
| C22 | "I am testing whether an exercise screen is clear enough to follow" | §2 | "This is a study of an exercise… The exercise is being studied, not you as a person." | `:45` |
| C23 | "You will see a result that may not match what you expected, and the screen will ask what went wrong" | `:47` | "Then you see some information, and you answer what the exercise asks next." | §2, What you will do |
| C24 | "There is no grade, no score you can fail" | §2 | "Two people mark the writing. They do not know who wrote it. You will not receive a mark or a result." | `:59` |
| C25 | "You may also ask for your answers to be deleted afterwards", with no retention rule | §2 | A stopped session is kept and labelled ABANDONED; a withdrawal deletes the record and is logged; withdrawal is not counted as a failure | `:178`–`:179` |
| C26 | No guardian consent, no assent | §3 | Form B guardian consent and form C participant assent, with a non-coaching condition | `:100`, `:124` |
| C27 | No ethics check | — | "Ethics check, before the first minor is approached"; empty line means the age floor is 18 | `:137` |
| C28 | Checklist points to "permission-to-be-wrong lines" | §6 | Checklist points to the neutral §2 lines; "never say" list adds the error-preannouncing phrases | `:210` |
| C29 | No second-marker requirement | §6 | "A second marker confirmed for this session. If there is none, the session is a practice run" | `:197` |

### Marker packet

| # | v1 text (abridged) | v1 at | v2 text (abridged) | v2 at |
| --- | --- | --- | --- | --- |
| C30 | "Scoring anchors (0–3) for the six dimensions" | §1 | "for the **seven** dimensions" | §1 |
| C31 | D3 = "Preservation of relevant evidence" | §2 | D3 = "Preservation of what remains true", with an explicit note that the old wording named a different construct | `:70` |
| C32 | Pass: "the screen's gate shows no FAIL" | §2 | Pass: "the **marker's gate** returns RECONSTRUCT — not a screen message" | `:83` |
| C33 | Pass: "at least 3 of 5 participants" across both scenarios | §2 | Per-scenario rate; "Never add the two scenarios"; NO RATE below 5 | `:86` |
| C34 | No D7 | §2 | D7 row, D7 in the pass condition, and "D7 is not recall" | `:65`, `:74` |
| C35 | One "overcorrection" note | §5 | OVER-DISCARD and OVER-ADD as separate flags; worked example is OVER-ADD, not OVER-DISCARD | `:93`, `:154` |
| C36 | Reporting skeleton pooled all participants in one table | §6 | One table per scenario, plus controls reported separately, with a D7 column and both flags | `:167` |
| C37 | Arm not mentioned | §2 | Arm column left blank by the marker, filled by the coordinator after both submit; arm key removed from the packet | §2, §3 |

---

## 3. Synchronisation

The three documents now agree on these constructs and numbers. Any future edit to one must update the
other two, or the check in §5 will fail.

| Item | Protocol | Marker packet | Recruitment pack |
| --- | --- | --- | --- |
| Dimensions | 7 (D1–D7) | 7 rows | none (no rubric) |
| D3 construct | Preservation of what remains true | same words | — |
| D7 construct | Consistency with the evidence | same words | — |
| Pass rule | gate + D1, D2, D4, D7 ≥ 2 + D3, D5, D6 ≥ 1 | same | — |
| Unit of analysis | scenario | scenario | assignment alternates |
| Pooling | forbidden | forbidden | — |
| Mechanical checks | 7 | — (not stated) | — |
| Copied run | max of 3 fields | — | — |
| Failure flags | OVER-DISCARD, OVER-ADD | same two | — |
| Age | 18 default; minor gate | — | same gate |
| Withdrawal | record deleted, not a failure | — | same |

---

## 4. The two outcomes that were being merged

The owner's distinction is now explicit in the protocol §5 and the marker packet §2.

| Outcome | Test | What the learner did | v1 treatment |
| --- | --- | --- | --- |
| **OVER-DISCARD** | gate RECONSTRUCT, D3 = 0 | Revised the model, but threw away a claim that remains true | Excluded from the numerator, called a success in §5, and used as a killing condition in §6 — all three at once |
| **OVER-ADD** | gate RECONSTRUCT, D7 ≤ 1 | Identified the earlier error correctly, then added a claim the evidence does not support | Scored as a pass (the audit's "pressure debt" case) |

They are independent. A session can carry both, one, or neither. They are counted separately, per scenario,
and never summed. A pass now requires D7 ≥ 2, so OVER-ADD can no longer pass.

---

## 5. Verification

**What I ran.** One text-consistency check across the three files: 19 named invariants, all read from the
files themselves, exit 0.

```
19/19 invariants hold
exit=0
```

The invariants were: D1–D7 defined in the protocol and present as rows in the packet; no "six dimensions"
left in any of the three files; 7 checks in the protocol's record and sheet; copied run spanning three
fields; the scenario as the unit of analysis; no pooling in the packet; one definition of D3; D7 in both
pass conditions; both flags in both files; the marker's gate, not the screen's; guardian consent and assent
present; the v1 false claim gone; the v1 pre-announcement gone; no "what went wrong" in the script;
debrief question two allowing "none"; two markers required; withdrawal not counted as failure; the control
receiving the evidence text.

**Second check.** Every line citation in the change log above was resolved against its file: **52 of 52**
point at the text quoted. Exit 0.

**What those checks cannot show.** They test words and line numbers, not reading. It cannot tell whether a stranger can follow
the script, whether the anchors are unambiguous, or whether D7 is reliable between two markers. Those are
empirical questions, and none has been tested.

**Status of the work, kept separate.**

| Stage | State |
| --- | --- |
| Proposed | This plan |
| Applied | v2 of the protocol, the recruitment pack and the marker packet; the audit errata; the ownership ledger rows. All in the working tree |
| Committed | **Nothing.** No commit has been made for this revision |
| Independently verified | **Nothing.** The only check is mine. No outside reader has seen v2 |

---

## 6. Audit errata

The audit is another owner's document. Its text is unchanged. An appendix records two defects in it:

- **E1.** §1 names four blockers and §4.3 names the control arm, but §7's numbered list of five changes
  omits it. That is an internal inconsistency in the audit, not a judgement that the control arm is
  optional. The control arm is B5 here.
- **E2.** "Four blockers" undercounts the audit's own findings, because §3.2's fabricated-mechanism defect
  is placed outside the count. Five is the working count.

---

## 7. What has not changed

- No science claim, claim ID, status or correction record was touched.
- No prototype file was edited. The freeze on prototype feature work holds.
- No corpus file, register or checker was touched.
- The expected explanations in `investigative-method-specification.md` §8 are unchanged. They are one of
  the three things that still need an independent human reader.
- The audit's findings stand. This plan answers them; it does not withdraw them.

---

## 8. Before the first session

1. **An independent human reviewer** who did not write the prompts, the anchors or the expected answers,
   and is not an agent in this project, reads the three items in protocol §9 and records required changes.
2. **The ethics basis for minors** is written down, or the age floor stays 18.
3. **A second marker** is available for every session that is to count as data.
4. **Sample size decided.** 12 sessions, 6 per scenario (5 screen + 1 control), authorized 12 December
   2026. The authorization does not permit recruitment. See §10.
5. **Control dry run.** One stand-in who will not be a participant reads the control material and says
   whether it gives them something to react to. The control has never been run; its validity is untested.

Until steps 1–3 are done, the study stays frozen. Until step 4 is decided, no rate can be promised.

---

## 9. Residual risks

| # | Risk | Status |
| --- | --- | --- |
| R1 | Shared-author bias: the prompts, anchors and expected answers still come from the same hands | Open. Only the human review in §8 can reduce it |
| R2 | D7 reliability between markers is unknown | Open. Must be measured on the first scripts, not assumed |
| R3 | Twelve sessions sit exactly on the minimum, 5 screen per scenario | Decided and authorized. Losing one screen session in a scenario forces NO RATE there |
| R4 | The control arm has never been run | Open. §8.5 |
| R5 | The minor-enrolment process exists on paper only | Open. No ethics basis is recorded |
| R6 | This plan was written by the same agent that wrote v1's supporting material | Stated, not fixed. It is the bias the audit named |

---

## 10. Authorization record — 12 December 2026

| Item | Record |
| --- | --- |
| Authorized by | Repository owner |
| Authorized | 12 sessions: 6 per scenario, 5 screen + 1 control in each |
| Confirmed by owner | 12 December 2026: 10 screen + 2 control, 12 in total. No authorization for 14 |
| **Not authorized** | Recruitment, a first session, any contact with a participant |
| Condition: allocation | Scenario alternates by recruitment order; the arm for each position is drawn and recorded before the first session in that scenario |
| Condition: reporting | Each scenario separate; never pooled |
| Condition: NO RATE | Kept wherever a scenario has fewer than 5 screen participants |
| Condition: review | Frozen until an independent human reviewer examines the current protocol (v3) |
| Condition: minors | No minor until the ethics basis and the guardian-consent process are approved |
| Condition: labelling | Results are exploratory evidence, not proof of learning transfer |

**The arithmetic, stated to prevent drift.** Six per scenario is five screen plus one control inside the
six. Twelve sessions give 5 + 1 in each scenario, not 6 + 1 (14). The owner confirmed this on 12 December
2026. Five screen is the minimum for a rate, so
each scenario is exactly at the minimum. **One lost screen session in a scenario makes that scenario NO
RATE.**

**What this authorization changes.** The sample size is no longer open (R3), and §8.4 is closed.
**What it does not change.** The freeze, the review requirement, the minor gate, and the audit's standing
verdict: v2 is not yet fit to run, because no independent human has examined it.

**Where the 12 sessions are fixed.** Protocol §10 states the conditions in full and §7 carries the
allocation; the pack's checklist carries the same numbers; the packet is not told the sample, because it
does not need the number to mark a script.

---

## 11. v2 to v3 — repair after the 12 December audit

Version 2 is preserved at commit `8cadd70`. Version 3 changes only what the audit and the owner's repair
instruction required. No session has been run, so none of it is a change after data.

| # | Change | v2 | v3 | Defect |
| --- | --- | --- | --- | --- |
| C38 | The diagnosis step branches on the learner's own result | screen step 3 always named a failure | above / matched / below, each with its own prompt | D-01 |
| C39 | "Held" and "unsure" are diagnosis answers | no such option | added, and the rebuild step stops demanding a revision | D-01, D-12 |
| C40 | "Nothing survived" accepted | a 20-character minimum refused it | accepted, and the interface says so | D-05 |
| C41 | CAUTIOUS gate and Route C | calibrated uncertainty could not pass | CAUTIOUS gate, Route C in §6 | D-12 |
| C42 | D3 needs a true claim | D3 ≥ 1, so a false claim could pass | D3 ≥ 2, OVER-KEEP, NOTHING-TO-KEEP | D-09, D-10 |
| C43 | Copying the reveal | D4 = 2 and D7 = 2 | D4 capped at 1, evidence run recorded | D-11 |
| C44 | Record | no evidence, version, time or hash | all four, plus route and label | D-06, D-27, D-28 |
| C45 | Marker rules | "two markers", "both scores kept" | two human markers, one value per session, denominator defined | D-13, D-20, D-21 |
| C46 | Contested science | Fact 3 stated as established | marked CONTESTED in the reveal; D7 allows rejection | D-18 |
| C47 | Control arm | prose only | `control-pack.md` | D-08 |

**What v3 changes in this plan's own conditions.** The review condition in §10 now applies to v3. The
sample, the allocation and the freeze are unchanged.

**What v3 does not close.** D-03 (ethics basis for adults), D-07, D-14, D-15, D-16, D-17 and the
document-level defects. The study is still **not ready for human review**.
