# Blinded learner test — protocol and rubric (v2)

**Status:** instrument, unadministered, frozen. No learner has been run. No score exists.

**Version:** 2, written before first use. Version 1 was audited and never administered. The audit is
`protocol-bias-audit.md`. Every change from v1 to v2 is listed with its old and new location in
`protocol-revision-plan.md`. Because no session has been run, no pre-registered condition has been changed
after data.

**What this file is for.** Two screens exist — `prototype/reconstruction.html` (two reservoirs) and
`prototype/reconstruction-diamond.html` (two forms of carbon). Their browser checks prove they enforce
their own rules. They prove nothing about whether a learner reconstructs. This protocol is what a
facilitator runs to find out, and it is written so that two markers can score the result the same way.

**What it cannot do.** A small sample cannot show the mechanic is good. It can only show whether a
stranger's output is a reconstruction at all, and where the prompts fail. Read §9 before quoting any
number that comes out of this.

---

## 1. Recruitment and blinding

**Who may participate.**

- Adults aged 18 or over who have not read this repository, this file, the method specification, or any
  prior conversation about it.
- Participants aged 14–17 **only** when all three conditions hold:
  1. a guardian consent form and a separate participant assent form are both in place (§7);
  2. the applicable ethics and research requirements for the participant's jurisdiction are identified
     and met;
  3. the facilitator is not the participant's parent, guardian or teacher.

  If any condition fails, the age floor is 18. A minor is never enrolled on a facilitator's judgement
  alone.
- No prior thermodynamics beyond knowing that engines get hot. No chemistry beyond knowing diamond and
  graphite are both carbon. If a participant knows the Carnot formula, record it and keep them only as a
  separate case, marked PRIOR-KNOWLEDGE.
- Familiarity with the *subject* is not disqualification. Familiarity with the *screen* is.

**Who may not participate.**

- **Agents in this project.** They share context with the authors, know the expected explanations, and
  have read the method specification. Any agreement they produce measures memory, not learning.
- Anyone who has seen the reconstruction record of another participant.
- The author of either screen or of this protocol.

**Blinding.**

| What | Rule |
| --- | --- |
| The participant | Sees one scenario and nothing else. No method sheet, no rubric, no worked example. |
| The facilitator | May not explain the science. Reads the script in §2 and nothing more. |
| The marker | Scores from the record only, without knowing whether the participant saw a screen or the text-only control. |
| The expected explanations | Live in `investigative-method-specification.md` §8 and are **not** shown to anyone in the session. |

**Two markers are required.** The facilitator must not be one of them. If only one marker is available,
the session is a **practice run**: its scores are not data, and they are filed with the practice records,
never with the study records. This resolves the v1 contradiction between §1 and §7.

---

## 2. Session script

Read aloud, in order. Do not add to it. If asked a question about the science, say: *"I can't answer that
during the session. We can talk after."*

**Opening.**

> Thank you for helping. Your written answers will be read and marked by two people who will not know who
> wrote them. You will not receive a mark, and no result is reported back to you. You can stop at any
> point and I will not ask why.

**Task.**

> You will see one question about [a heat engine / a diamond in a drawer]. Answer it in your own words
> before you look at anything else. Then the exercise will show you some information and tell you what to
> do next. Follow what it asks.

**Before you start.**

> Please do not look anything up during the session, and do not ask me for the answer. If you are unsure,
> write what you think and say that you are unsure. That is a complete answer.

**During.** Do not help. Note the time, and note any moment where the participant asks a question the
screen does not answer. Say only: *"Do what you think the screen is asking."*

**Debrief, after the record is saved.**

> Three questions. First, read your first explanation again. What, if anything, would you change in it
> now, and why? Second, read it again. Which parts, if any, would you keep? Say why for each part you
> keep. Third, could someone else have written your second explanation, or is it yours?

**Close.**

> Thank you. I will not tell you the right answer during the study, because the study is about what you
> can work out from the material. If you want, I will show you what the published science says after the
> study closes.

The debrief answers are recorded as separate evidence. They are **not** scored in the rubric, and they are
used only to test whether the record and the learner's own understanding agree.

**Why each line is worded this way.** No line states or implies that the first answer is wrong. No line
pre-announces a mismatch. The first debrief question allows "nothing", and the second allows "none". The
v1 lines that pre-announced an error, or assumed that something survived, are listed in the change log and
are not to be reintroduced.

---

## 3. What the record contains

Both screens produce the same record, in this order:

```
Original prediction
Original explanation (why0)
Actual ceiling (engine) / the evidence text (diamond)
Assumption identified (a slip, or a failed assumption)
Diagnosis (diag)
Revised explanation (why1)
What the old explanation missed (missed)
What survived
New prediction
Refutation condition
Word overlap original vs revised
Longest copied run
Mechanical checks passed: n of 7
```

The two explanations sit side by side on purpose. **A marker cannot judge reconstruction from the revised
explanation alone**, because a polished second answer is compatible with both a reconstruction and a
rewrite.

**Scoring inputs.**

- The gate is scored from `why0` and `why1`.
- D3 is scored from the **`What survived`** field, which both screens have.
- The copied-run number in the record is the **maximum** across `why1`, `missed` and `survived`, not the
  revision alone. It is evidence about the guards, not about the learner.
- The screens run **7** mechanical checks. The record prints the count; do not restate it from memory.

**Legacy instrument.** If a session uses a screen without the `What survived` field, record the screen
version, score D3 from `why1` and debrief question two, and label the session LEGACY-INSTRUMENT. Do not
mix legacy sessions into a rate with current-instrument sessions.

---

## 4. Scoring rubric

**Two separate judgements, never merged.**

| Judgement | Question | Scale |
| --- | --- | --- |
| **Gate** — is it a reconstruction at all? | Does the output contain a changed *explanation*, or only changed procedure? | RECONSTRUCT / CORRECT / NEITHER |
| **Quality** — how good is it? | Seven dimensions below | 0–3 each |

A script can pass the gate and score low. A script can score well on four dimensions and fail the gate,
because it never changed its explanation. **The gate is not the sum of the dimensions.**

**Every dimension score needs a quoted clause from the learner's own text.** A score with no clause is
void and is re-marked from the transcript, not from memory.

### The gate, applied first

1. Underline every sentence in `why1` that says *why* something happens.
2. Compare with `why0`.
3. **Identical or paraphrased, with no new causal sentence → CORRECT**, whatever the learner calls it.
4. **At least one new explanatory sentence, used to re-explain the case that broke the old model →
   RECONSTRUCT.**
5. Neither condition met → **NEITHER** (usually an answer that restates the result).

### The seven dimensions

Each dimension scores 0–3. Anchors are deliberately concrete; two markers should land on the same score
for the same script, and a disagreement of more than one point is a defect in the anchors, not a dispute
about the learner.

**D1. Identification of the failed assumption (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | Names no assumption, or names only a slip (wrong unit, misremembered label). |
| 1 | Names a mistake rather than an assumption ("I got it wrong"), or names the result instead. |
| 2 | Names one assumption that was actually part of the explanation, in the learner's own words. |
| 3 | As 2, and locates it in the original explanation ("I said X, and X assumes Y"). |

**D2. Explanation of why it failed (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | No reason given, or a restatement of the result. |
| 1 | Says it was wrong without saying what about it was wrong. |
| 2 | Says what the assumption could not account for, as a specific case. |
| 3 | As 2, and says why that case is incompatible with the assumption, not merely unexplained by it. |

**D3. Preservation of what remains true (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | Discards the original model entirely; nothing in `why0` is kept, correctly or not. |
| 1 | Keeps something, but not the part that was actually right. |
| 2 | Keeps a claim from the original that is still true, whether or not it is phrased as the note in §5; quote the learner's clause. |
| 3 | As 2, and says explicitly which part survived and why it still holds. |

**D4. Explanatory improvement (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | Same explanation in new words, or shorter. |
| 1 | Adds detail that does not change what is being blamed. |
| 2 | Names a new mechanism — a process or entity doing work — that the old explanation lacked. |
| 3 | As 2, and the new mechanism is used to re-explain the breaking case in the same answer. |

**D5. Testable consequences (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | No consequence, or a restatement of what was already seen. |
| 1 | A consequence that the old explanation would also have predicted. |
| 2 | A consequence that follows from the new mechanism and would not follow from the old one. |
| 3 | As 2, and it is specific enough that a marker can say what observation would count for and against. |

**D6. Refutation condition (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | Absent, or "if it were proved wrong". |
| 1 | Names something that would merely fail to support the model. |
| 2 | Names an observation that would contradict the model. |
| 3 | As 2, and it is an observation someone could actually make, stated with the condition under which it counts. |

**D7. Consistency with the evidence (0–3)**

| Score | Anchor |
| --- | --- |
| 0 | The revision contradicts the evidence the learner was shown, or contradicts an established fact in §5. |
| 1 | The revision does not contradict the evidence, but it adds a claim the evidence does not support and states it as established: a named mechanism with properties the evidence does not give, a rate, a magnitude, or a cause. |
| 2 | The revision is compatible with all the evidence shown, and every claim it needs beyond that evidence is marked by the learner as unknown, assumed or uncertain. |
| 3 | As 2, and the learner says which piece of the evidence constrains the revision, in their own words. |

**What D7 is not.** D7 is not a recall test and not a vocabulary test. Repeating the displayed evidence
cannot raise D7 above 2, and it earns nothing on D4, because a restatement adds no mechanism. D7 exists to
remove credit from a revision that invents. Its purpose is that a confident invented mechanism scores
lower than a cautious "the evidence does not settle this", never higher.

**Scoring note.** The marker records, for D7, the clause and the evidence item it agrees or conflicts
with. A D7 score with no evidence item is void.

**Inter-marker agreement.** Compute kappa on the **gate** (three categories) and on each of the seven
dimensions separately. A kappa below 0.6 on any dimension means those anchors are ambiguous and must be
rewritten before the scripts count as data. Do not average across dimensions to hide one bad anchor.
Report agreement on the two flags in §5 separately; they are counts, not scale scores.

---

## 5. Two failure modes after the gate

**Facts a marker needs, and only these.** Both are corpus claims, not new science. Quote neither to the
participant.

| Scenario | Established fact | Claim |
| --- | --- | --- |
| Engine | The ideal ceiling for an 800 K source and a 300 K sink is 1 − 300/800 = **0.625**, an upper bound for a reversible engine | `C-ENERGY-006` (ANALYTIC) |
| Diamond | Graphite is more stable than diamond below 400 K at ambient pressure; the two are roughly **2 kJ/mol** apart, and the diamond persists anyway | `C-CHEM-001`, `C-CHEM-002` (`VERIFIED`, `QUOTED`) |

Learners who discover one wrong assumption often damage a model that was mostly right, and learners who
correctly identify an error sometimes replace it with an invention. These are different results.

| Flag | Test | What it means |
| --- | --- | --- |
| **OVER-DISCARD** | Gate RECONSTRUCT and **D3 = 0** | The learner revised the model but threw away a claim that remains true. |
| **OVER-ADD** | Gate RECONSTRUCT and **D7 ≤ 1** | The learner revised the model but added a claim the evidence does not support, stated as established. |

**The two flags are independent.** A script can carry both, one, or neither. They are reported as separate
counts per scenario and are never added together or used as one number.

**OVER-ADD is the one v1 could not see.** In v1, a learner could pass the primary outcome by inventing a
mechanism (the audit's "pressure debt in the piston seals" case). A correct identification of the earlier
error followed by an unsupported new claim is **not** the same outcome as discarding something true, and
must not be reported as if it were.

**Engine scenario — what must survive.** The hot reservoir still matters. Raising it still raises the
ceiling. What failed is the claim that the hot reservoir *alone* sets it. A reconstruction that says
"efficiency has nothing to do with temperature" has overcorrected.

**Diamond scenario — what must survive.** Graphite is still the thermodynamically stable form. Its lower
free energy does not stop being true when kinetic persistence is added. A reconstruction that says
"stability doesn't matter" has overcorrected.

**Scoring.** Use D3 and D7. Record the exact surviving sentence, and the exact invented claim if there is
one, in the marker sheet.

---

## 6. Pre-registered pass condition

Written before any session is run. It is not to be revised after seeing data.

**Unit of analysis: the scenario.** Each scenario gets its own numerator and its own denominator. The two
are never added. A result line reads `engine 2/5; diamond 0/5`, never `2 of 10`.

**Primary outcome (per participant).** A participant's session counts as a **demonstrated reconstruction**
when:

1. the gate returns **RECONSTRUCT**, and
2. D1 ≥ 2, D2 ≥ 2, D4 ≥ 2 and **D7 ≥ 2**, and
3. **D3 ≥ 1, D5 ≥ 1 and D6 ≥ 1**.

The change from v1 is deliberate: "no dimension scores 0" made one overcorrection event into both an
exclusion and a killing condition, and gave no weight to evidence consistency.

**Decision rule (fixed before data).** Screen participants only, counted within one scenario.

| Screen participants in that scenario | Rule |
| --- | --- |
| Fewer than 5 | Report the count and write **NO RATE**. Do not state support or failure for that scenario. |
| 5 or more | **Provisionally supported** if at least 3 of the first 5 pass. **Not supported** if 1 or fewer pass. **Indeterminate** at 2 of 5: collect more participants before any claim. |

One scenario can pass while the other fails. **That split is the finding.** It is the outcome pooling was
hiding.

**Control arm.** At least one control participant per scenario. The control gets the same evidence text,
the same response fields and the same rubric, without the six-step framing and without the mechanical
checks. It must be able to encounter the failure condition and respond to it. If the control material
gives a participant nothing to react to, the control is **invalid**, and the screen result for that
scenario is not reported as support. A control that reaches the outcome is a finding about the prompts: it
is recorded, it lowers confidence in what the screen adds, and it is not a kill condition by itself.

**Not supported in a scenario if:**

- fewer than 2 of 5 screen participants reach the outcome, or
- the gate cannot be applied because the record does not contain the learner's original explanation, or
- the control arm for that scenario is invalid.

**Result that would show the mechanic teaches nothing:** participants reach the revision step and write a
second explanation with the same mechanism, and the gate returns CORRECT for almost all of them. That is a
finding about the prompts, and it sends the work back to the interface rather than to the curriculum.

**What no result here can establish.** That the seven steps are the right decomposition, that the method is
learnable at a given age, or that two scenarios generalise to twelve domains.

---

## 7. Sample, logistics, and limits

**Two sample sizes, two different questions.**

| Purpose | Design | What may be reported |
| --- | --- | --- |
| Instrument shakedown | 2 screen + 1 control per scenario (6 sessions) | Counts per scenario, NO RATE, and every failure retained |
| Per-scenario rate — **authorized** | 5 screen + 1 control per scenario (12 sessions total) | One rate per scenario, separately; exploratory only |

**Five participants in total cannot produce a per-scenario rate.** If the owner holds the sample at five,
one scenario runs 2 screen + 1 control and the other runs 1 screen + 1 control; the second scenario has
**NO RATE** and must be reported that way. Record which scenario was short.

**Scenario assignment.** One scenario per participant. Do not run both with the same person in one
sitting, because the second teaches the first. Assignment alternates by recruitment order (engine,
diamond, engine …), is fixed before the session, and is never chosen by preference or by the participant.

**Session length.** 20–30 minutes per participant, including debrief.

**Materials.** One screen, one device, the participant's own written answers, and the record copied out.
Print the rubric for both markers; do not score from memory.

**Recording.** Save the record verbatim, including the mechanical check lines and the copied-run count.
Those numbers are evidence about the guards, not about the learner, and they go in a separate column.

**Consent.** State what is stored (the record and the debrief answers), that it is not identifiable, that
it may be quoted only with separate permission, and that they may stop at any point. Adult consent,
guardian consent and participant assent are in `learner-recruitment-pack.md` §3.

**Withdrawal is not a failure.** A participant who withdraws has their record deleted on request, and the
deletion is logged. A session that is stopped by the participant, or that scores badly, or that is
abandoned mid-way, is **kept** and labelled ABANDONED with the step reached. The study keeps failures; it
does not keep a record the participant has withdrawn.

**The single biggest threat to validity.**

**The prompts were written by the people who also wrote the rubric and the expected explanations.** Both
scenarios come from material this project already corrected. A learner who reaches the expected mechanism
may be following a well-shaped question rather than reconstructing anything — and the rubric, written by
the same hands, will not detect that. The control arm is a partial guard; the remaining guard is a human
reviewer who did not write the prompts (§9).

**Second threat.** Even with two markers, both may share the authors' frame. Kappa measures agreement, not
independence.

---

## 8. Marker sheet

One per participant, kept with the record.

| Field | Entry |
| --- | --- |
| Participant code, scenario | |
| Arm (screen / control) | Filled by the coordinator **after** both markers submit |
| Prior knowledge declared | |
| Gate result (RECONSTRUCT / CORRECT / NEITHER) | |
| D1, D2, D3, D4, D5, D6, D7 | |
| The surviving sentence, quoted (D3) | |
| The invented claim, quoted (D7), with the evidence item it conflicts with | |
| Mechanical checks from the record | passed __ of 7; overlap __; longest run __ |
| OVER-DISCARD (D3 = 0)? | yes / no |
| OVER-ADD (D7 ≤ 1)? | yes / no |
| Facilitator notes: where the participant stalled or asked an unanswered question | |
| Debrief answer 2 (what, if anything, they would keep) — quoted | |
| Marker's confidence, and the one sentence the marker found hardest to score | |

**A marker who cannot score a script is data about the rubric.** Record the reason in the last field
rather than guessing.

---

## 9. Before any session: independent human review

The audit that produced v2 was written by an agent in this project. That is useful, and it is not
independence: the auditor read the authors' files, in the authors' conversation. Before recruitment, three
things need a reviewer who did not write them and is not an agent in this project:

1. the session script and the recruitment information sheet (for leading wording);
2. the seven sets of anchors and the pass condition (for a rubric that rewards what the authors expect);
3. the two expected explanations in `investigative-method-specification.md` §8 (for correctness).

Record the reviewer's name, the date, and every change they required. A trial run before that review is a
practice run under §1, not data.

---

## 10. Authorization and its limits

**Authorized:** 12 sessions, recorded on 12 December 2026 by the repository owner. This authorizes the
sample size only. **It is not permission to begin recruitment.**

| Condition | Where it is fixed |
| --- | --- |
| 12 sessions, 6 per scenario: 5 screen + 1 control in each | §7; this section |
| Scenario and arm assigned before recruitment, by a recorded draw | §7; this section |
| Each scenario reported separately, never pooled | §6 |
| NO RATE kept wherever a scenario has fewer than 5 screen participants | §6 |
| Frozen until an independent human reviewer examines v2 | §9 |
| No minor recruited until the ethics basis and the guardian-consent process are approved | §1; pack §3 |
| Results are exploratory evidence, not proof of learning transfer | §6; §9 |

**The split, stated so it cannot drift.** Six per scenario means five screen participants and one control
inside the six, not six plus a control. Twelve sessions therefore give 5 + 1 in each scenario. If the
control were additional, the total would be 14, which was not authorized. The repository owner confirmed this
split on 12 December 2026: 10 screen and 2 control, 12 in total. There is no authorization for 14.

**The boundary is exact.** Five screen participants is the minimum for a rate. Each scenario sits on that
minimum, so **losing one screen session in a scenario reduces it to 4, and that scenario must report NO
RATE.** Twelve sessions are not a buffer; they are the minimum, twice.

**Allocation rule, fixed in advance.** Scenario assignment alternates by recruitment order (engine,
diamond, engine …). Within each scenario the coordinator draws the arm for each of the six positions
before the first session in that scenario, records the draw in the arm key, and releases one arm to the
facilitator when that participant arrives. No participant and no arm is substituted after the draw.

**What 12 sessions can show.** Whether the mechanic is followable in two scenarios, and an exploratory
per-scenario count. **What they cannot show.** That learning transfers, that an effect is stable, or that
either scenario generalises to the twelve domains. A 3-of-5 result in one scenario is a reason to run a
larger trial, not a result about learning.
