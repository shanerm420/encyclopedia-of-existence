# False positives, false negatives, and the limits of the 12-session design

**Author:** audit subagent (AI), 12 December 2026.
**Status:** analysis of an unadministered, frozen study. No participant was run. No score exists.
**Not:** independent human review, ethics approval, or evidence about learning. The author is an AI in the
same project as the authors of the documents reviewed.

**Sources read in full:** `learner-test-protocol.md`, `learner-recruitment-pack.md`, `marker-packet.md`,
both prototypes, and the relevant parts of `protocol-revision-plan.md` and `protocol-bias-audit.md`.
**Method:** every pathway below is traced to a clause or a screen line. Scoring in §4 is hypothetical: I
applied the published anchors to invented text, as a marker would. No marker was recruited and no
inter-marker data exists.

---

## 1. Summary

1. The v2 protocol closes the specific v1 defect it was written to close: a confident invention no longer
   passes, because D7 is in the pass condition (`learner-test-protocol.md:301`). That fix holds on the
   text.
2. The dominant remaining false-positive route is not in the rubric. It is in the **screens**, which tell
   the learner that their explanation was wrong, list the expected assumption, and supply the shape of the
   prediction. A learner can assemble a passing record by following the screen, with no reconstruction.
3. The dominant false-negative route is **D3**. A learner whose first explanation was wholly wrong has
   nothing true to keep, is scored 0 on D3, and fails the pass condition even when discarding the model was
   correct.
4. The 12-session design can report six possible counts per scenario (0–5). Adjacent counts differ by one
   person, and one marker's one-point decision can move a session across the pass line. The design can
   describe; it cannot estimate an effect.
5. The control arm, at one person per scenario, can show that the task is attemptable without the screen.
   It cannot compare arms, estimate a control rate, or attribute a difference to the screen.

**Observation, not inference:** the study's own documents already say much of this. The protocol calls the
shared-author problem the biggest threat (`:377–381`). This review adds the screen-level mechanism by which
that threat becomes a false positive.

---

## 2. Definition used here

A **false positive** is a session counted as a demonstrated reconstruction when the learner did not
reconstruct: they complied, recognised, guessed, copied, or were told the answer. A **false negative** is a
session counted as a failure when the learner did reconstruct.

Both are defined against the published pass condition (`learner-test-protocol.md:301`), not against my
preference. A learner can pass that condition with a record I would not call a reconstruction; that is the
finding, not a disagreement about taste.

---

## 3. False-positive pathways

### 3.1 The five that can actually produce a pass

#### FP-01 — The screen forces a diagnosis from a learner who was right or under the ceiling

**Observation.** The engine's diagnosis step is static: "Your number is higher than the ceiling this pair
allows. **Which assumption of yours was wrong?**" (`prototype/reconstruction.html:74`). It is shown after
every commit. The result branch is conditional: an under-prediction gets "You predicted lower than the
ceiling allows… the explanation behind it still has to account for why the ceiling is 0.625 and not lower"
(`:176–178`), and an exact match gets "Your number matched. A matched number is not proof"
(`:179–180`). A participant who predicted 0.60 or 0.625 is then told, one screen later, that their number was
*higher* than the ceiling.

**Observation.** The diamond screen is unconditional in the same way: "Something in the reasoning does not
survive the result. **Which assumption of yours was wrong?**"
(`prototype/reconstruction-diamond.html:76–77`). A participant who correctly answered "graphite" gets
"Your answer matched, but a matched answer is not proof" (`:185–186`) and is then told that something in
their reasoning did not survive.

**Mechanism.** The participant cannot continue without selecting an assumption and writing 12 characters
(`reconstruction.html:191–196`; `reconstruction-diamond.html:207–212`). The screen therefore manufactures a
failed assumption for a learner who did not have one. The record then contains a diagnosis, a revision,
and a survived claim — the three fields the rubric reads.

**Impact.** High. This is the shortest route from "correct answer" to "demonstrated reconstruction". The
learner follows the screen, and every field is populated. D1 can score 2 ("I assumed only the hot reservoir
mattered"), D2 2, D4 2 (the result supplies both reservoirs), D7 2, D3 2, D5 and D6 from the placeholders.

**Prevented now?** No. The protocol's neutrality work covers the session script and the information sheet
(`learner-test-protocol.md:62–100`; `learner-recruitment-pack.md:41–66`), not the screens. §9's independent
review list covers the script, the anchors and the expected explanations, not the on-screen feedback
(`:415–422`).

**Detectable after the fact?** Partly. If `why0` is correct and `why1` adds nothing causal, the gate should
return CORRECT. But a learner told "your explanation was wrong" will usually add a causal sentence. The
marker would have to check that the named assumption is actually in `why0`; D1 anchor 2 says "actually part
of the explanation" (`:183`), but no procedure requires the comparison, and the record's "Assumption
identified" code is more salient than the original sentence.

**Mitigation.** Branch the screen on the prediction: if the number is at or below the ceiling, ask "What, if
anything, in your explanation was wrong? It is possible that nothing was" and allow "nothing". Record the
branch. Require the marker to quote the assumption from `why0` for D1 ≥ 2. **Software and document.**

#### FP-02 — The failed assumption is a multiple-choice list, labelled with the scoring category

**Observation.** The engine offers a `<select>` with two `optgroup`s: "A slip — not a reconstruction" and
"A failed assumption — a reconstruction". The second group contains "Only the hot reservoir sets the
limit." (`reconstruction.html:79–91`). The diamond does the same with "I assumed the more stable form is the
one that actually exists" (`reconstruction-diamond.html:83–95`).

**Mechanism.** The learner does not have to generate the assumption. They recognise it from a list, and the
group label tells them which list scores. The only additional requirement is 12 characters of text
(`reconstruction.html:195`), which can restate the option.

**Impact.** High for D1 and D2. The expected assumption is in plain words, so a learner with no model of
the engine can select it and be told "That is an assumption in the model"
(`reconstruction.html:205–210`). The screen's confirmation is itself a cue.

**Prevented now?** No. D1 anchor 2 requires the learner's own words (`learner-test-protocol.md:183`), but
the selector's value is stored and printed in the record as "Assumption identified"
(`reconstruction.html:294`). A marker reading the record sees the code before the sentence.

**Detectable?** Only by comparing the selected code with `why0`. If `why0` says "hotter means more work",
"only the hot reservoir sets the limit" is a fair paraphrase. If `why0` says "0.75 because that is a
typical engine", it is not. No rule requires this check.

**Mitigation.** Free-text diagnosis only. If a selector is kept, remove the scoring labels and do not print
the code in the record. **Software.**

#### FP-03 — The screen supplies the content that D4, D5 and D6 reward

**Observation.** The engine result states the ceiling and its formula: "The ceiling is 1 − 300/800"
(`reconstruction.html:183–185`). The diamond result states the mechanism: "converting one region into the
other needs a start (nucleation) and then an interface that moves through the crystal, and that movement is
very slow" (`reconstruction-diamond.html:195–200`). The prediction field's placeholder is a worked example:
"If I raise the hot reservoir to 900 K, then …" (`reconstruction.html:123`); the refutation placeholder is
"If a plant with these reservoirs exceeded …" (`:133`). The diamond's is "If I heat a diamond in the
absence of oxygen, then …" (`reconstruction-diamond.html:129`).

**Mechanism.** D4 rewards "a new mechanism … that the old explanation lacked" (`:210`); the mechanism is in
the evidence. D5 rewards a consequence that follows from the new mechanism; the placeholder supplies the
form. D6 rewards an observation that would contradict; the placeholder supplies the form. A learner who
completes the supplied sentence earns 2 on each without deciding anything.

**Impact.** High, and it compounds with FP-01: the screen supplies the diagnosis, the mechanism, the
prediction and the refutation. The learner supplies connectives.

**Prevented now?** Partly. D7 caps repetition at 2 (`learner-test-protocol.md:240–243`), and the pass
condition requires only 2. D4's anchor is relative to `why0`, not to the evidence, so "new to the learner"
and "copied from the screen" are indistinguishable. The copied-run guard compares `why1` with `why0`, not
with the evidence (`reconstruction.html:262–266`).

**Detectable?** A marker who has the evidence text can see a copied clause. The packet includes the
evidence (`marker-packet.md:16`), so the comparison is possible; no rule requires it.

**Mitigation.** Remove answer-shaped placeholders. Add a guard and a marker rule: a clause copied from the
evidence cannot count toward D4. **Software and rubric.**

#### FP-04 — The screen asserts the verdict the rubric is supposed to test

**Observation.** On an over-ceiling prediction the engine prints "**Your explanation was wrong, not your
arithmetic.**" (`reconstruction.html:173`). On a wrong diamond prediction: "**Your prediction was wrong.**
… **Your explanation was wrong, not your arithmetic.**" (`reconstruction-diamond.html:178–180`).

**Mechanism.** The mechanic's claim is that the learner discovers a failed assumption. The screen tells
them the conclusion first. Agreeing with a stated conclusion is compliance, and the rubric has no anchor
for "the learner was told".

**Impact.** Medium to high, depending on how many participants over-predict. The engine prompt asks for a
best-case fraction; 0.75 is a common guess, so the branch will fire often.

**Prevented now?** No. D7 asks whether the revision agrees with the evidence; agreement with the screen's
sentence is the same thing.

**Detectable?** Weakly. A `why1` that paraphrases the screen's sentence is indistinguishable from insight.

**Mitigation.** State the evidence, not the verdict. "Here is the ceiling for these reservoirs. Compare it
with your explanation." **Software.**

#### FP-05 — "What survived" is prompted, and a generic true claim satisfies it

**Observation.** "One wrong assumption does not make everything wrong. Name what survives."
(`reconstruction.html:112`; `reconstruction-diamond.html:118`). The field requires 20 characters
(`reconstruction.html:244`).

**Mechanism.** The prompt tells the learner that something survives. D3 anchor 2 requires "a claim from the
original that is still true" (`:201`), but a generic true sentence — "temperature matters", "diamond is
carbon" — can be written even if `why0` never said it. The marker must check provenance; nothing enforces
it.

**Impact.** Medium. D3 is one of the three dimensions that only need 1, so a generic sentence clears it.

**Prevented now?** Partly, by the anchor's words "from the original". No record field links the survived
sentence to a sentence in `why0`.

**Detectable?** Yes, by reading `why0`. Not automated.

**Mitigation.** "Which parts, if any, of your first explanation would you keep? If none, say so." Add a
marker rule: the surviving clause must be traceable to `why0`, or D3 = 0 with a note. **Software and
rubric.**

### 3.2 The rest of the pathways

| ID | Pathway | Mechanism | Impact | Prevented now? | Detectable? | Mitigation | Type |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FP-06 | Copying the evidence | `why1` restates the result; D7 ≤ 2 is enough to pass; D4 is relative to `why0` | Med | Partly: D7 cap 2 (`:240`) | Marker can compare with evidence | Rule: copied clause cannot count for D4 | Rubric |
| FP-07 | Learning the test format | Seven labelled steps and field prompts teach the expected shape; one exposure is enough | Med | No | No | Randomise field order? Not possible; record exposure | Document |
| FP-08 | Scenario difficulty | Engine answer is a displayed number and formula; diamond is a displayed qualitative mechanism | Med | Rates are separate (`:298`) | Counts compared across scenarios | Do not compare scenarios; report separately | Document |
| FP-09 | Facilitator leakage | Facilitator knows the arm when the participant arrives (`:454`); script forbids science talk but not tone or pointing; no audio record | Med | Partly: checklist (`pack:186–210`) | No | Record facilitator speech; arm released after the session | Human |
| FP-10 | Marker expectation | Markers see "Actual ceiling: 0.625" (`reconstruction.html:293`) and the evidence; D7 asks for the evidence item; markers are author-adjacent | High | Partly: blinding rules (`marker-packet.md:106–117`) | Kappa only measures agreement | Independent marker; expected answer removed from record | Human |
| FP-11 | Recruitment self-report | Exclusion depends on the participant admitting they read the repository (`pack:23`) | Med | No | No | Verifiable screening; do not use acquaintances | Human |
| FP-12 | Denominator ambiguity | "Screen participants" (`:311`) could mean enrolled, completed, or valid; abandoned sessions are kept (`pack:178`) but the rule does not say whether they count | High | No | Yes, if enrolment is logged | Pre-define denominator; log every stage | Document |
| FP-13 | Prior knowledge in the denominator | PRIOR-KNOWLEDGE is kept as a "separate case" (`:36`) but §6 counts "screen participants" without excluding them | Med | No | Declared at screening | Pre-define: PRIOR-KNOWLEDGE counts or not, before data | Document |
| FP-14 | Control passes | "Lowers confidence" (`:325`) has no operational rule; n = 1 | Med | No | Yes | Pre-define: any control pass blocks a screen-attribution claim | Document |
| FP-15 | Control veto | An invalid control blocks support for the scenario (`:328–330`), so one person can veto five passes | Med | Yes, but asymmetric | Yes | Same n and same evidence for control; report the veto | Document |
| FP-16 | Outside assistance | Script asks the learner not to look anything up (`:80–84`); no enforcement; Carnot is searchable | Med | No | No | Supervised in-person session; log device use | Human |
| FP-17 | Repeated exposure / contamination | One scenario per person, but participants may talk; the recruiter may run several sessions | Low | Partly: exclusion (`pack:23`) | No | Ask about contact between sessions; separate recruitment pools | Human |
| FP-18 | Overfitting to two author-chosen scenarios | Both come from material the project corrected; the expected mechanisms are the project's | High | No | No | Do not generalise; label as two cases | Document |
| FP-19 | Ambiguous evidence | Diamond: "above about 6 GPa", "roughly 2 kJ/mol", "sources differ" (`diamond:189–200`); a learner who disputes the boundary is defensible | Med | Partly: D7 anchor 0 (`:235`) | Marker judgement | Accept defensible alternatives in D7; quote the conflict | Rubric |
| FP-20 | Demand characteristics | Timed, observed, facilitator notes stalls (`:96–100`); being studied invites performance | Low | Partly: neutral script | No | Do not time aloud; debrief on perceived demand | Human |

**Count:** 20 pathways. The five in §3.1 are ranked by their ability to produce a pass on their own; the
rest need a second condition (a lenient marker, a self-report failure, an ambiguous record).

---

## 4. False-negative pathways

| ID | Pathway | Mechanism | Evidence it leaves | Detectable? | Mitigation |
| --- | --- | --- | --- | --- | --- |
| FN-01 | Correct uncertainty | A learner says the evidence does not choose between two mechanisms. D7 anchor 2 rewards this (marked unknown), but D4 anchor 2 needs a named mechanism, so D4 = 1 and the pass fails (`:301`) | Hedged `why1`; D7 2, D4 1 | Yes, from the scores | Allow D4 2 for "names the competing mechanisms and says the evidence does not choose" — or move the credit to D7 3 |
| FN-02 | Valid alternative mechanism | Diamond persistence via a single large activation barrier rather than nucleation plus interface. The physics is compatible; the expected story is one route | D4 2, D7 2, D1/D2 depend on the original | Marker must know the alternative | D7 should accept any mechanism compatible with the evidence; the packet should say so |
| FN-03 | Wholly wrong original | `why0` contains nothing true; the learner correctly discards it. D3 anchor 0 defines this as
over-discard (`:199`), and the pass needs D3 ≥ 1 | D3 0, OVER-DISCARD, fail | Yes, by reading `why0` | Add "no true claim in `why0`" as a D3 2 case; score provenance, not survival |
| FN-04 | Correct model, no new prediction | The engine's answer is a constraint (second law), not a mechanism; "no testable prediction follows without the working fluid" is cautious and true. D5 0 → fail | D5 0 | Yes | Accept a stated limit as D5 1; separate "testable" from "invented" |
| FN-05 | Thought-experiment refutation | D6 anchor 3 requires an observation "someone could actually make" (`:229`). "A claimed 0.8 at these temperatures would refute it" is decisive but not an experiment the learner can run | D6 1 → fail | Yes | Accept an observation that would settle it in principle |
| FN-06 | Non-native English | Compressed, ungrammatical clauses; D2 2 needs "a specific case", D4 2 needs a recognisable mechanism | Low D1/D2/D4 | Only by reading generously | Marker guidance: score the reasoning, not the syntax; quote the clause |
| FN-07 | Correct rejection of the scenario premise | A learner says "my 0.75 was a slip, not a wrong model". The screen refuses a slip (`reconstruction.html:198–203`) and the select has no "nothing was wrong" option | Forced diagnosis, or ABANDONED | Yes, from `diag` | Allow "my model was not wrong"; do not force the assumption |
| FN-08 | Partial session | Correct `why1` written, then the participant stops before the prediction. ABANDONED is kept (`pack:178`) but not counted | Correct revision, no complete record | Yes, in the file | Report partial reconstructions separately; do not count them as passes |
| FN-09 | Marker requires the word "assumption" | D1 anchor 2 says "in the learner's own words", but the packet's question is "Does the learner name an assumption…" (`marker-packet.md:59`) | A paraphrase scored 1 | Yes, from the clause | Anchor example: a paraphrase without the word scores 2 |
| FN-10 | D4 excludes a correct derivation | The engine's best answer is a mathematical bound; no "process or entity doing work" is needed. D4 1 → fail, even with a correct derivation | D4 1, D1/D2/D7 high | Yes | D4 must accept a derivation that constrains the answer, not only a mechanism |

**The common cause of FN-03, FN-04 and FN-10:** the rubric assumes a mechanism-based explanation. The
diamond scenario fits that assumption. The engine scenario does not: its correct answer is a limit, not a
process. One rubric is being applied to two different kinds of explanation.

---

## 5. Design and statistics

### 5.1 The design as authorized

| Scenario | Screen | Control | Sessions |
| --- | --- | --- | --- |
| Engine | 5 | 1 | 6 |
| Diamond | 5 | 1 | 6 |
| **Total** | **10** | **2** | **12** |

Source: `learner-test-protocol.md:350`, `:437–443`. The control sits inside the six, not beside it.

### 5.2 Every possible output of the rule

The rule counts passes among the first five screen participants in one scenario
(`learner-test-protocol.md:311–317`).

| Passes (of 5) | Protocol label | What may be written |
| --- | --- | --- |
| 0 | Not supported | "No screen participant reached the outcome." |
| 1 | Not supported | "One of five." |
| 2 | Indeterminate | "Two of five. Collect more before any claim." |
| 3 | Provisionally supported | "Three of five." |
| 4 | Provisionally supported | "Four of five." |
| 5 | Provisionally supported | "Five of five." |

**Observation.** The rule has six outputs, not a rate. "Provisionally supported" at 3/5 and "not supported"
at 1/5 are one person apart. No estimate of a learning rate is possible from five observations; the
descriptive 95% Wilson interval for 3/5 is roughly 0.23 to 0.88, and for 1/5 roughly 0.04 to 0.62. Those
intervals overlap, and so do those for 0/5 and 3/5. **This is not a significance test and no p-value is
computed.** It shows only that the six counts are not distinguishable at this n.

**Observation.** The "indeterminate" branch says "collect more participants before any claim"
(`:316–317`), but §10 authorizes 12 sessions and says no
substitution after the draw (`:454–457`). A 2/5
result is therefore terminal unless the owner authorizes more. The protocol does not say what to do.

### 5.3 Worked examples

**E1 — engine 5/5, diamond 0/5.**
Engine: 5 ≥ 3 → *provisionally supported*. Diamond: 0 ≤ 1 → *not supported*. Report: `engine 5/5;
diamond 0/5`. The scenario split is the finding. A pooled 5/10 = 50% would describe neither scenario and is
forbidden (`:298`). This is the example that most clearly breaks a naive reading: the design's own
arithmetic says one scenario succeeded and the other failed completely, while a pooled number says
"half".

**E2 — engine 4/5, diamond 5/5.**
Both *provisionally supported*. No claim that diamond is better: one person separates them, and the
scenarios differ in content and difficulty. The correct report is two labels, not a comparison.

**E3 — engine 2/5.**
*Indeterminate.* No support and no failure. With the authorized 5 screen participants used, no further
engine participants are authorized; the scenario ends with no verdict. This is a legitimate outcome and
must be reported as one, not rounded up to "promising" or down to "failed".

**E4 — one lost session.**
Engine runs 4 screen + 1 control because one screen participant withdrew. Rule: "Fewer than 5 → NO RATE"
(`:315`), whatever the four did. Even 4/4 is NO RATE. Diamond is unaffected. A withdrawal is not a failure
(`:372`), so the lost session is not counted against the study; it still removes the rate, because the
minimum is a count of participants, not of successes.

**E5 — the control passes.**
Protocol: it "lowers confidence in what the screen adds, and it is not a kill condition by itself"
(`:325–327`). No rule says how much confidence is lowered or what claim survives. If engine is 3/5 and the
engine control passes, the study has one existence proof that the prompts alone can produce the outcome.
The honest report is "screen not distinguishable from the prompts in this scenario". With one control, the
study cannot say whether that is typical.

**E6 — the control cannot attempt the task.**
Protocol: the control is invalid and the scenario "is not reported as support" (`:328–330`), even at 5/5.
This is the mirror image of E5: one control can veto five screen passes, but one control pass cannot
support anything. The asymmetry is deliberate (a control that cannot attempt is a design failure), but it
means a single person's comprehension decides whether a scenario counts.

### 5.4 The denominator is not defined

The rule counts "screen participants" (`:311`) but the study has at least four candidate populations:

| Population | Count in a scenario | Effect on a 4-pass result |
| --- | --- | --- |
| Enrolled | 5 | 4/5 = supported |
| Completed | 4 (one abandoned) | Fewer than 5 → NO RATE |
| Scorable | 4 (one invalid) | Fewer than 5 → NO RATE |
| Withdrawn | record deleted | Not countable at all |

**Observation.** The same four passes can produce "supported" or "NO RATE" depending on a decision the
protocol does not make. This is a document defect, not a data problem. It must be fixed before the first
session, because it changes the verdict.

### 5.5 Missing, invalid, withdrawn, abandoned

- **Withdrawal** deletes the record and is not a failure (`:372–375`). The scenario loses a participant.
- **Abandoned** is kept and labelled (`pack:178`), but the protocol does not say whether it stays in the
  denominator. See §5.4.
- **Invalid** (no `why0`, no gate) triggers "not supported" for the scenario (`:328–330`) if it is the
  reason the gate cannot be applied. That is a harsh rule for one bad record among five.
- **Replacement** is not defined. "No participant … is substituted after the draw" (`:454–456`) forbids
  swapping a drawn arm, not recruiting a replacement for a withdrawal. Whether a replacement is allowed,
  and whether they enter as the sixth screen participant or replace the fifth, is unstated.

### 5.6 Marker disagreement and the one-person boundary

The pass rule is binary per session; the marker rules allow "both scores kept" when two markers differ by
one (`marker-packet.md:119–124`). Those two rules do not compose. If both scores are kept, a session can be
a pass for one marker and a fail for the other; the scenario count is then not a single number, and the
3-of-5 rule has no defined input.

**Observation.** One disputed dimension at the pass boundary can flip a scenario. Example: four sessions
pass, one has D5 = 0 from marker A and D5 = 1 from marker B. Marker A gives 4/5 (supported); marker B gives
5/5 (supported). No flip there. But with three passes and one disputed session at D3 = 0/1, the count is
3/5 or 4/5; both are "supported". The flip needs the count to be 2/5 vs 3/5, which happens when two
sessions are disputed. With five sessions and two markers, that is not exotic. The protocol has no rule for
a disputed count.

### 5.7 What one control per scenario can establish

**Can:**
- The task is attemptable without the screen (existence).
- A gross counterexample: a control that reaches the outcome shows the prompts alone can produce it.
- A gross procedural failure: a control that cannot attempt the task shows the material is unintelligible.

**Cannot:**
- A control rate. One observation has no denominator.
- An arm comparison. 5 vs 1 is not a comparison; no estimate of a difference is possible.
- Attribution. Even a control failure does not show the screen caused the screen participants' passes.
- Chance. A single control pass could be one capable person; a single failure could be one confused one.

**Recommendation.** Pre-specify the interpretation: any control pass means the scenario result cannot be
attributed to the screen, and the report says so. This is stronger than "lowers confidence", which has no
operational meaning.

### 5.8 What can and cannot be concluded

**Can:**
- Whether a stranger can complete the procedure, and where they stall.
- The distribution of failure modes (over-discard, over-add, gate CORRECT).
- A per-scenario count of passes among five, labelled exploratory.
- Whether the control material is attemptable.

**Cannot:**
- A learning rate, an effect size, or a comparison between scenarios or arms.
- That the mechanic teaches reconstruction rather than guided compliance.
- Transfer to the twelve domains, or to any domain beyond the two.
- That the rubric measures understanding rather than agreement with the screen.
- Any inference from the labels "supported" and "not supported" beyond the operational rule. They are
  decision labels on a five-person case series, not statistical findings.

---

## 6. Reporting format

**One table per scenario. No combined table.**

| Quantity | Engine | Diamond |
| --- | --- | --- |
| Screen participants enrolled | | |
| Completed and scorable | | |
| Withdrawn (record deleted) | | |
| Abandoned (kept, step reached) | | |
| Invalid or unclassifiable | | |
| **Denominator used (state which population)** | | |
| Passes | | |
| Non-passes | | |
| Rate, with denominator | | |
| Gate RECONSTRUCT / CORRECT / NEITHER | | |
| OVER-DISCARD (D3 = 0) | | |
| OVER-ADD (D7 ≤ 1) | | |
| Marker disputes (sessions) | | |
| Control: attempted / passed / invalid | | |
| Decision label (supported / not supported / indeterminate / NO RATE) | | |

Then four short sections, always separate:

1. **Observed counts** — the table, no interpretation.
2. **Missing and invalid data** — every excluded session, with the reason and the step reached.
3. **Exploratory observations** — what the facilitator saw, marked as observation.
4. **Claims not supported** — a fixed list: no rate, no arm comparison, no scenario comparison, no transfer.
   This list is printed even when the counts look strong.

**Recommendation.** Add a fifth line: "What would change this conclusion" — the observation that would
overturn the label. It makes the exploratory status visible to a reader who sees only the summary.

---

## 7. Findings for the defect register

| ID | Severity | Location | Finding | Consequence | Blocks |
| --- | --- | --- | --- | --- | --- |
| FP-01 | CRITICAL | `prototype/reconstruction.html:74`; `reconstruction-diamond.html:76–77` | The screen forces a failed-assumption diagnosis, including for correct and under-ceiling predictions, and asserts a false premise ("your number is higher") | A correct learner can be converted into a passing reconstruction; a slip cannot be reported as a slip | Recruitment, until fixed or explicitly accepted |
| FP-02 | HIGH | `reconstruction.html:79–91`; `diamond:83–95` | The failed assumption is a labelled multiple-choice list that names the scoring category | D1/D2 can be earned by recognition | Recruitment |
| FP-03 | HIGH | `reconstruction.html:174–176`, `:123`, `:133`; `diamond:195–200`, `:129` | The screen supplies the mechanism, formula, prediction shape and refutation shape the rubric rewards | D4/D5/D6 can be completed from the screen | Recruitment |
| FP-04 | HIGH | `reconstruction.html:173`; `diamond:178–180` | The screen states "your explanation was wrong" before the learner diagnoses | Compliance scores as insight | Recruitment |
| FN-03 | HIGH | `learner-test-protocol.md:192`, `:301` | D3 has no case for a wholly wrong original; discarding it is scored as over-discard | Correct reconstruction fails | Recruitment |
| FN-10 | HIGH | `learner-test-protocol.md:210` | D4 requires a mechanism; the engine's correct answer is a constraint | The best engine reasoning can fail D4 | Recruitment |
| F-06 | HIGH | `marker-packet.md:119–124` | "Both scores kept" is incompatible with a binary pass count | A disputed session has no defined contribution to 3/5 | Recruitment |
| F-07 | HIGH | `learner-test-protocol.md:311` | "Screen participants" is undefined (enrolled / completed / valid) | Same data yields "supported" or "NO RATE" | Recruitment |
| F-08 | MEDIUM | `learner-test-protocol.md:316–317`; `:454–456` | 2/5 is "indeterminate" with no authorized remedy | A scenario can end with no verdict | Document |
| F-09 | MEDIUM | `learner-test-protocol.md:325–327` | "Lowers confidence" has no operational meaning; n = 1 | Control cannot support an arm claim | Document |
| FN-01 | MEDIUM | `learner-test-protocol.md:210`, `:231` | D4 penalises correct uncertainty that D7 rewards | Calibrated caution fails | Rubric |
| FN-04/05 | MEDIUM | `learner-test-protocol.md:213–229` | D5/D6 reward inventing a test over stating a limit | Cautious learners fail | Rubric |
| FP-12 | MEDIUM | `learner-test-protocol.md:311`; `pack:178` | Abandoned sessions have no defined denominator role | Verdict ambiguity | Document |

**Severity rule used:** CRITICAL = can produce a false positive on its own in a plausible session. HIGH =
can produce one with a second ordinary condition (a lenient marker, a common guess, a correct but
non-mechanistic answer). MEDIUM = changes a verdict only in combination, or blocks a claim the study wants.
LOW = quality and reproducibility, not the verdict.

---

## 8. What this review cannot do

- It did not run a session, a marker, or a browser test. Every score is a hypothetical application of the
  published anchors.
- It is not independent human review. The author is an AI in the same project; the protocol's own §9 says
  that is not independence (`:415–422`).
- It did not test the science. The scenario facts are taken from the protocol and the screens.
- It cannot say how often FP-01 fires. That depends on the distribution of predictions, which does not
  exist yet.
- It cannot turn a five-person case series into an estimate. Where a number cannot be estimated, this file
  says so.
