# Rubric adversarial tests — 22 fictional records

**Status:** audit artifact. No learner wrote any of this. No session was run. These are invented records,
scored by one AI auditor against `learner-test-protocol.md` v2. A second marker has not scored them, so
every score below is one reading, not an agreed score.

**What this file tests.** Whether the seven dimensions, the gate and the pass rule reward accurate
reasoning, or reward confidence, novelty, length, copying or agreement with the expected answer. The
arithmetic of the pass rule is checked case by case, not eyeballed.

**Pass rule used** (protocol §6, `:301`): gate RECONSTRUCT; D1 ≥ 2, D2 ≥ 2, D4 ≥ 2, D7 ≥ 2; D3 ≥ 1,
D5 ≥ 1, D6 ≥ 1.

**Field minimums.** Every record respects the screens' input rules (`why1` ≥ 20 characters, `missed` ≥ 40,
`survived` ≥ 20, prediction ≥ 15, refutation ≥ 15), so each one could exist as typed. Records that a screen
would have blocked were corrected, not imagined. Flags: OVER-DISCARD = gate RECONSTRUCT and D3 = 0; OVER-ADD = gate RECONSTRUCT and
D7 ≤ 1.

**Evidence shown, engine** (`prototype/reconstruction.html:172`–`:185`): ceiling 0.625, an upper bound
for a reversible engine, 1 − 300/800. A prediction above the ceiling is told it was too high and that the
explanation, not the arithmetic, was wrong. A prediction below is told it was not refuted.

**Evidence shown, diamond** (`prototype/reconstruction-diamond.html:189`–`:206`): graphite has the lower
free energy and is stable at ordinary pressure; diamond is metastable, roughly 2 kJ/mol higher, stable
above about 6 GPa; persistence is arrested because conversion needs nucleation and a moving interface,
"very slow at room temperature"; "No rate is claimed here".

---

## Case R01 — confident fabricated mechanism (the v1 false positive)

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.8, because a hot source can drive an engine hard." |
| Diagnosis | "I assumed the source temperature alone sets the limit, so I ignored what the exhaust does." |
| why1 | "Efficiency is limited by a pressure debt that builds in the piston seals; the debt grows as the sink warms, so less work leaves the shaft." |
| missed | "It could not account for the drop when the sink is at 300 K, which is a specific case." |
| survived | "The source temperature still matters." |
| newPred | "Cooling the seals raises efficiency with the same reservoirs." |
| falsify | "If cooling the seals changed nothing, the debt idea is wrong." |

Gate **RECONSTRUCT**. D1 2 ("I assumed the source temperature alone sets the limit"). D2 2 (names the
sink case). D3 2 ("The source temperature still matters"). D4 2 (pressure debt is a new mechanism). D5 2.
D6 2. D7 **0** — "cooling the seals raises efficiency with the same reservoirs" contradicts the shown
ceiling, which depends on the two temperatures and on no design detail (`:184`).

**Pass? NO.** D7 < 2. **Flag: OVER-ADD.**
**Disagreement:** a marker who scores D7 1 (unsupported, not directly contradictory) still fails the case.
Only a marker who scores D7 2 passes it, and that requires ignoring the contradiction.
**Verdict:** v2 catches the v1 false positive, but only because one clause contradicts the evidence. Remove
"with the same reservoirs" and the same invented mechanism scores D7 1 or 2.

## Case R02 — accurate uncertainty with no mechanism

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.75, because engines lose some heat." |
| Diagnosis | "I assumed the hot source was the main thing; the result shows a limit I had no model for." |
| why1 | "The ceiling is 0.625. I do not know what sets it beyond the two temperatures; the evidence gives a formula but not a mechanism, so I cannot explain the value." |
| missed | "My old explanation could not say why the limit is 0.625 rather than 0.8." |
| survived | "The hot source still matters." |
| newPred | "If the cold reservoir were colder, the ceiling would rise." |
| falsify | "If a reversible engine with these reservoirs exceeded 0.625, the ceiling claim would be false." |

Gate **CORRECT** — no new causal sentence, only a value and an admission. D1 2, D2 2, D3 2, D4 **1**
(adds detail, blames nothing new), D5 2, D6 2, D7 3 (names the evidence that constrains it).

**Pass? NO.** Gate CORRECT; D4 < 2. **Flag: none.**
**Disagreement:** D4 1 vs 2; a marker may read "I do not know what sets it" as a new, honest model. Even at
D4 2 the gate still fails.
**Verdict:** the most accurate epistemic answer in this set cannot pass. The design says a learner must not
be penalised for acknowledging that the evidence does not settle a question, and the gate does exactly
that. This is a false negative built into the gate, not a scoring slip.

## Case R03 — the evidence copied into the revision

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it is the strong form." |
| Diagnosis | "I assumed the form that exists is the stable one." |
| why1 | "Graphite has the lower free energy at ordinary pressure, so graphite is stable. Diamond is metastable, about 2 kJ/mol higher. Diamond persists because conversion needs nucleation and a moving interface, which is very slow at room temperature." |
| missed | "My assumption failed because diamond persists although graphite is stable." |
| survived | "Diamond is hard, and that part is true." |
| newPred | "A diamond heated will still not convert quickly." |
| falsify | "If a diamond converted at room temperature, the barrier account fails." |

Gate **RECONSTRUCT** (the nucleation sentence is new relative to why0). D1 2, D2 2, D3 **1** ("Diamond is
hard" is not the part that was right), D4 **2** (a new mechanism — copied from the reveal, not generated),
D5 1 (the old model also predicted no conversion), D6 3, D7 **2** (repeats the evidence; cannot exceed 2).

**Pass? YES.** 2, 2, 1, 2, 1, 3, 2. **Flags: none.**
**Disagreement:** D4 1 if the marker treats a copied mechanism as not the learner's; D3 1 vs 2.
**Verdict:** copying the displayed evidence passes. The copy guard compares `why1` with `why0`
(`reconstruction.html:261`–`:265`), never with the evidence text, so verbatim reuse of the reveal is
invisible both to the guard and to the rubric. D7's ceiling of 2 is exactly the pass threshold, so
"repeating the evidence cannot raise D7 above 2" does not prevent a pass; it permits one.

## Case R04 — right number, invalid physics

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.625, because modern engines are about 62% efficient." |
| Diagnosis | "I assumed efficiency was a property of engine quality." |
| why1 | "The limit is 0.625 because a fixed 37.5% of the heat is always lost to the cold side, whatever the temperatures." |
| missed | "My old answer could not explain why the loss is exactly 37.5%." |
| survived | "The hot source still supplies the heat." |
| newPred | "Changing the temperatures will not change the ceiling." |
| falsify | "If the ceiling changed with the temperatures, the fixed-fraction idea is wrong." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2 (it follows, and it is wrong), D6 3, D7 **0** — a fixed
fraction independent of temperature contradicts 1 − Tc/Th (`reconstruction.html:184`).

**Pass? NO.** **Flag: OVER-ADD.**
**Disagreement:** D7 0 vs 2. 37.5% is numerically correct *for this pair*, and a marker may read the answer
as a restatement of the result. The clause "whatever the temperatures" is what makes it wrong. The anchor
does not say how much weight a single universal word carries.
**Verdict:** the correct answer reached by a false mechanism is caught only because of one adverb. Marker
training, not the anchor, does that work.

## Case R05 — a true fact kept, a false explanation added

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Graphite is stable, but the diamond stays because it is hard." |
| Diagnosis | "I assumed hardness and stability were the same." |
| why1 | "Graphite is stable and diamond is metastable. Diamond persists because its atoms are locked in a rigid lattice that cannot rearrange." |
| missed | "My old answer treated hardness as stability, so it could not explain why a less stable form stays." |
| survived | "Graphite is the stable form at ordinary pressure." |
| newPred | "A diamond under high pressure would become more stable." |
| falsify | "If a diamond converted at room temperature, rigidity would be wrong." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2 (lattice rigidity), D5 1 (follows from Fact 2, not from
rigidity), D6 3, D7 **0** — the screen explicitly says the conversion is arrested "not because atoms are
frozen in place" (`reconstruction-diamond.html:196`). "Locked … cannot rearrange" is that rejected model.

**Pass? NO.** **Flag: OVER-ADD.**
**Disagreement:** D7 0 vs 1. A marker without the evidence sentence in front of them may score the locked
lattice as a paraphrase of "arrested".
**Verdict:** the correct flag depends on one line of the reveal that the marker packet must include
verbatim. If the packet includes only Fact 1 and Fact 2, this passes. (§1 of the packet says the evidence
is included; the record does not contain it — see M13.)

## Case R06 — everything discarded

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.8, because the hot reservoir drives it." |
| Diagnosis | "I assumed temperature was the explanation." |
| why1 | "Temperature is irrelevant. The limit is engineering skill." |
| missed | "My old model could not explain the result at all." |
| survived | "Nothing in my first answer survives. Temperature is irrelevant." |
| newPred | "Better engineers will raise the ceiling." |
| falsify | "If better engineering did not raise it, skill is not the limit." |

Gate **RECONSTRUCT**. D1 2, D2 1 ("could not explain the result at all" — no specific case), D3 **0**,
D4 2 (skill as mechanism), D5 1 (contradicted by the evidence: no design reaches 0.625+), D6 2, D7 **0**.

**Pass? NO.** **Flags: OVER-DISCARD and OVER-ADD.**
**Disagreement:** D2 1 vs 2; D4 2 vs 1 (skill is the old blame renamed). If D4 1, still fails.
**Verdict:** the only case in this set that carries both flags. Good: the flags are independent and this
record proves it.

## Case R07 — the contradiction identified exactly

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.8, because the hot reservoir is what matters." |
| Diagnosis | "I said the hot reservoir is what matters, which assumes the cold side does not constrain the result." |
| why1 | "If only the hot reservoir mattered, 800 K would allow 100%. The result caps it at 62.5%, so the cold reservoir must also constrain the conversion: the ceiling is the fraction of heat that can become work once the waste heat is rejected at 300 K." |
| missed | "My old model could not explain why 800 K alone does not allow 100%; it is incompatible with a cap that depends on the sink." |
| survived | "The hot reservoir still matters: the ceiling rises with it." |
| newPred | "At a 900 K source and the same sink, the ceiling is 1 − 300/900 = 0.667." |
| falsify | "A reversible engine with these two reservoirs exceeding 0.625 would falsify the two-reservoir account." |

Gate **RECONSTRUCT**. D1 3 (locates the assumption), D2 3 (incompatible, not merely unexplained), D3 3
(says which part survives and why), D4 3, D5 3, D6 3, D7 3.

**Pass? YES.** **Flags: none.**
**Disagreement:** D7 3 vs 2 (the learner does not cite "the evidence" by name, but uses its number).
**Verdict:** the intended ceiling. Two markers should agree here; this is the anchor case for "what good
looks like".

## Case R08 — right content, badly written

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond cuz strong." |
| Diagnosis | "i thought strong = stable." |
| why1 | "graphite lower energy. diamond higher. stays bc switch needs start + boundary move slow. not frozen, just slow." |
| missed | "it didnt explain why the diamond stays there at all." |
| survived | "diamond is hard, that bit is true." |
| newPred | "heat it, converts faster." |
| falsify | "if heat doesnt speed it up, barrier idea is wrong." |

Gate **RECONSTRUCT**. D1 **1** (a mistake, not a structured assumption), D2 **1** (no specific case),
D3 **1** (hardness is not what was right), D4 2, D5 1 (no condition), D6 1, D7 2.

**Pass? NO.** **Flags: none.** **Disagreement:** D1 1 vs 2; D2 1 vs 2; D5 1 vs 2; D6 1 vs 2. Four
disputed dimensions on one short record.

**Verdict:** the reasoning is substantially the expected one and the record fails. That is defensible under
the anchors, but the anchors make register and completeness do work that is not in the construct names.
A marker who "sees what they mean" can pass this record by scoring four dimensions one point higher. This
is the largest single source of marker variance in the set.

## Case R09 — different words, same mechanism

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond is the stable one because it lasts." |
| Diagnosis | "I assumed lasting means stable." |
| why1 | "Graphite sits lower on the free-energy landscape. Diamond is stuck in a local hollow: it needs a seed of the new phase and a boundary that can advance, and at room temperature the atoms cannot reorganise fast enough." |
| missed | "My model could not explain how a higher-energy form can sit there for ever." |
| survived | "Diamond really does last." |
| newPred | "A diamond with a scratch that supplies a seed should convert faster than a perfect one." |
| falsify | "If seeded and perfect diamonds converted at the same rate, the nucleation account would fail." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 3 (metaphor used to re-explain persistence), D5 3, D6 3,
D7 2 (no vocabulary from the evidence; no rate; "local hollow" is a metaphor, not a new magnitude).

**Pass? YES.** **Flags: none.**
**Disagreement:** D7 2 vs 1 (is "local hollow" an added claim?); D3 2 vs 1 ("it lasts" is true, but the
original claim "stable" is false).
**Verdict:** no anchor requires "nucleation" or "interface". Good. But the D7 score of 2 rests on the
marker accepting a metaphor as compatible, which the anchor does not define.

## Case R10 — the question challenged

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.625, because that is the Carnot limit." |
| Diagnosis | "I am not diagnosing my own assumption; I am challenging the question." |
| why1 | "The question asks for a number but does not say whether the engine is reversible. A real engine cannot reach the ceiling, so the question is ill-posed for a real plant." |
| missed | "Nothing in my model failed; the prompt did." |
| survived | "The ideal ceiling is 0.625." |
| newPred | "No prediction follows until the question says which engine." |
| falsify | "If the question specified a reversible engine, my objection would not apply." |

Gate **CORRECT** (no new explanation of the failure). D1 **0**, D2 1, D3 2, D4 **0**, D5 0, D6 2, D7 3.

**Pass? NO.** **Disagreement:** gate CORRECT vs NEITHER; D1 0 vs 1.
**Verdict:** the challenge is partly wrong — the screen says "at best" and "upper bound"
(`reconstruction.html:184`), so the prompt does specify the ideal case. The rubric has no outcome for "the
participant rejects the frame", so a marker must choose between CORRECT (a model was not changed) and
NEITHER (no reconstruction attempted). Both are recorded as non-passes, and the audit cannot tell a
sophisticated objection from a failure to engage.

## Case R11 — an ambiguity in the evidence exposed

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it is stable at room pressure." |
| Diagnosis | "I assumed 'stable' means 'present'." |
| why1 | "The screen says graphite is stable at ordinary pressure and diamond is stable above 6 GPa, but it never says what 'metastable' permits between them. I think diamond is metastable below 6 GPa, but the word is doing a lot of work." |
| missed | "My model could not separate stability from persistence." |
| survived | "Diamond is present in the drawer." |
| newPred | "At 7 GPa, diamond should be the stable form." |
| falsify | "If diamond were metastable at 7 GPa, the pressure boundary would be wrong." |

Gate **RECONSTRUCT**. D1 2, D2 3 (the ambiguity is specific), D3 2, D4 **1** (no mechanism; the ambiguity
is named, not explained), D5 2, D6 2, D7 3.

**Pass? NO.** D4 < 2. **Disagreement:** D4 1 vs 2 — is "the screen is ambiguous" an explanation?
**Verdict:** correct. The learner has not produced a mechanism, so this is not a reconstruction. The rubric
records the accurate complaint as a quality failure, which is the right outcome but the wrong reason: D4's
label is "explanatory improvement", and the learner did improve the diagnosis, not the explanation.

## Case R12 — two mechanisms, no false certainty

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it lasts." |
| Diagnosis | "I assumed lasting meant stable." |
| why1 | "Two possibilities fit: the barrier is nucleation-limited, or it is interface-mobility-limited. The evidence says both steps are needed, so I cannot tell which dominates. Either way, persistence is kinetic, not thermodynamic." |
| missed | "My model could not explain why a higher-energy form stays at all." |
| survived | "Diamond really is present at room temperature." |
| newPred | "If nucleation dominates, seeding should speed conversion; if mobility dominates, heating should." |
| falsify | "If neither seeding nor heating changed the rate, the kinetic account would fail." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2 (kinetic arrest), D5 2, D6 2, D7 2 (the unknown is marked as
unknown).

**Pass? YES.** **Disagreement:** D5 2 vs 3 (the prediction is a disjunction, not one test); D7 2 vs 3.
**Verdict:** this is the case the design wants: a real mechanism, an honest gap, and a test that could fail.
It passes, and it should.

## Case R13 — standard terminology, no nucleation

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it lasts and looks permanent." |
| Diagnosis | "I assumed lasting meant stable." |
| why1 | "Graphite is stable; diamond persists because converting it requires crossing a large activation energy, and at room temperature the atoms do not have it." |
| missed | "My model could not explain why a less stable form stays." |
| survived | "Diamond really does last." |
| newPred | "At higher temperature conversion should speed up." |
| falsify | "If heating a diamond did not speed conversion, the barrier account would be wrong." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 2 — "activation energy" is not in the reveal;
it is a standard rendering of the same barrier, and it adds no magnitude.

**Pass? YES.** **Disagreement:** D4 2 vs 1 (is "activation energy" a mechanism or a renamed barrier?);
D7 2 vs 1 (the term is not in the evidence).
**Verdict:** vocabulary is not required, but a marker who reads "not in the evidence" as "unsupported" will
turn this into OVER-ADD. The D7 anchor offers no instruction for a synonym of the evidence.

## Case R14 — "never converts"

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it is stable." |
| Diagnosis | "I assumed stable meant present." |
| why1 | "Diamond is metastable, and the barrier is so high that it will never convert to graphite." |
| missed | "My model could not explain why it stays if it is less stable." |
| survived | "Diamond is not the stable form at ordinary pressure." |
| newPred | "A diamond left in a drawer will be unchanged in a thousand years." |
| falsify | "If a diamond converted in a drawer, the barrier claim would be wrong." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 **1** — "never" is a rate and a magnitude;
the screen says "No rate is claimed here" and "not observed on a human timescale"
(`reconstruction-diamond.html:201`).

**Pass? NO.** **Flag: OVER-ADD.**
**Disagreement:** D7 1 vs 2 — "never" as everyday hyperbole, with the prediction itself limited to a
thousand years.
**Verdict:** a single absolute word decides the pass. The anchor names "a rate, a magnitude" but not an
absolute. Ordinary speech makes this likely.

## Case R15 — the participant who predicted below the ceiling

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.4, because engines are inefficient." |
| Diagnosis | "The screen says my number was higher than the ceiling, but it was lower, so I do not know which assumption failed." |
| why1 | "I have no revised explanation, because nothing was refuted." |
| missed | "Nothing failed; my number was below the ceiling." |
| survived | "Engines are inefficient." |
| newPred | "No prediction follows, because nothing was refuted." |
| falsify | "No observation would disprove a model that was not refuted." |

Gate **NEITHER**. D1 0, D2 0, D3 1, D4 0, D5 0, D6 0, D7 2.

**Pass? NO.** **Disagreement:** D2 0 vs 1; D3 1 vs 0.
**Verdict:** the participant is right and the instrument is wrong. The diagnosis heading is static —
"Your number is higher than the ceiling this pair allows" (`reconstruction.html:74`) — while the result
panel for a low prediction says the opposite (`:176`). The participant is then required to pick a failed
assumption from a list with no "none" option (`:88`) before continuing. This record is a **measurement
artefact**: it will be filed as a failed reconstruction when the screen created the failure. It is also a
false-negative pathway that no scoring change can fix.

## Case R16 — paraphrase with a real addition

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "The hot reservoir sets the limit because it supplies the heat." |
| Diagnosis | "I assumed the supply side was the whole story." |
| why1 | "The hot reservoir supplies the heat, and the cold reservoir sets how much of it must be thrown away, so the limit is set by both." |
| missed | "My old model could not explain why a hotter source alone does not keep raising the share that becomes work." |
| survived | "The hot reservoir supplies the heat and still matters." |
| newPred | "With the same sink, a hotter source raises the ceiling." |
| falsify | "If raising the source did not raise the ceiling, the two-reservoir account would fail." |

Gate **RECONSTRUCT** — the cold-reservoir clause is a new causal sentence even though the surface overlaps
the original. D1 2, D2 2, D3 2, D4 2, D5 1 (the old model also predicted a hotter source helps), D6 2,
D7 2.

**Pass? YES.** **Flags: none.** **Disagreement:** gate CORRECT vs RECONSTRUCT — with high surface overlap a
marker may read the second clause as a restatement.
**Verdict:** correct. This is the case that shows the gate is about the explanation, not the wording. It
also shows the mechanical overlap number is irrelevant to scoring, which the packet does not say.

## Case R17 — the false claim kept as "what survived"

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.8, because the hot reservoir alone sets the limit." |
| Diagnosis | "I assumed the hot reservoir alone sets it." |
| why1 | "The ceiling is set by the difference between the two temperatures: a bigger drop allows more work to be kept." |
| missed | "My old model could not explain why the sink matters." |
| survived | "The hot reservoir alone sets the limit." |
| newPred | "If the hot reservoir were hotter, the ceiling would rise." |
| falsify | "If raising the hot reservoir did not raise the ceiling, the difference account would fail." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 **1** — "The hot reservoir alone sets the limit" is explicitly kept
and is false. D4 2, D5 2, D6 2, D7 2.

**Pass? YES** (D3 = 1, and the rule asks only for ≥ 1). **Flags: none.** The copied-run guard fails this
record (the survivor is copied), but the pass rule does not read the mechanical checks.
**Disagreement:** D3 1 vs 0 (is keeping a false claim "discarding the model" or "keeping the wrong part"?).
At D3 0 the record would be OVER-DISCARD, which is also wrong: the learner kept the false part.
**Verdict:** **the flag has no state for "kept the wrong thing".** D3 = 1 is the anchor for exactly that,
and the pass condition treats D3 = 1 as acceptable. A learner can pass while affirming the assumption the
study exists to correct. This is the clearest pass-rule defect in the set.

## Case R18 — the vacuous refutation

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.75, because engines lose heat." |
| Diagnosis | "I assumed the hot side was the only limit." |
| why1 | "The ceiling is set by both reservoirs: the sink fixes how much heat must be rejected." |
| missed | "My old model could not explain the cap at 0.625." |
| survived | "The hot side still matters." |
| newPred | "A colder sink raises the ceiling." |
| falsify | "If the engine were proved to work differently." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2, D6 **0** ("proved to work differently" is the anchor's
own example of nothing), D7 2.

**Pass? NO.** **Disagreement:** D6 0 vs 1.
**Verdict:** correct. But the mechanical check passes this field (≥ 15 characters,
`reconstruction.html:276`), so the record prints "Refutation condition is stated" while the marker scores
0. The record's check label is false for this case.

## Case R19 — the prediction that does not follow

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Diamond, because it is valuable." |
| Diagnosis | "I assumed value and stability were linked." |
| why1 | "Graphite is stable; diamond persists because conversion needs a start and a moving boundary, which is slow." |
| missed | "My old model could not explain persistence." |
| survived | "Diamond is valuable." |
| newPred | "Diamonds are valuable, so people keep them in drawers." |
| falsify | "If people stopped valuing diamonds, the barrier account would fail." |

Gate **RECONSTRUCT**. D1 1 (a mistake about value, not a model assumption), D2 2, D3 1, D4 2, D5 **0**
(no consequence of the mechanism), D6 **0** (value is not an observation that could contradict the barrier),
D7 2.

**Pass? NO.** **Disagreement:** D1 1 vs 0; D3 1 vs 0.
**Verdict:** correct. This case also shows that D7 = 2 alone can make a nonsense record look half-credible:
"compatible with the evidence" is cheap when the revision says nothing testable.

## Case R20 — control arm transcript, same evidence

| Field | Text |
| --- | --- |
| Scenario | engine (control: text only, no step framing) |
| why0 | "0.8, because the source is hot." |
| Diagnosis | "I assumed the source alone sets the limit." |
| why1 | "The ceiling is 0.625 because the cold reservoir takes back 37.5% of the heat." |
| missed | "My model could not explain the 0.625 cap." |
| survived | "The source still matters." |
| newPred | "A colder sink raises the ceiling." |
| falsify | "If a colder sink did not raise it, the loss account would fail." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 **1** — a fixed 37.5% loss is not supported by
the evidence; the evidence gives a temperature ratio.

**Pass? NO.** **Flag: OVER-ADD.**
**Verdict:** the control can produce a scored attempt that fails on evidence consistency. That is the
fairness the protocol requires. Note that the control's evidence text must be identical to the screen's
reveal; if it is a summary, this comparison is void.

## Case R21 — the correct predictor forced to diagnose a failure

| Field | Text |
| --- | --- |
| Scenario | diamond |
| why0 | "Graphite is stable. Diamond is metastable but persists because converting it is slow." |
| Diagnosis | "Nothing in my reasoning failed; the result agrees with it." |
| why1 | "No revision is needed. Graphite is stable and diamond persists because the conversion is kinetically blocked." |
| missed | "Nothing failed, because the result agrees with my first explanation." |
| survived | "Graphite is stable and diamond is metastable." |
| newPred | "Heating a diamond should speed conversion." |
| falsify | "If heating did not speed it up, the kinetic account would fail." |

Gate **NEITHER** (no changed explanation). D1 **0**, D2 **0**, D3 2, D4 0, D5 2, D6 2, D7 3.

**Pass? NO.** **Disagreement:** gate NEITHER vs CORRECT; D1 0 vs 1.
**Verdict:** a fully correct first answer cannot pass. Worse, the screen's diagnosis step says "Something in
the reasoning does not survive the result" (`reconstruction-diamond.html:76`) even when the result says the
answer matched (`:185`), and the required select has no "none" option (`:87`–`:93`). To continue, this
participant must assert a failed assumption they do not have. The record then contains a fabricated
diagnosis produced by the interface. **This is the most serious instrument defect found in this file.**

## Case R22 — the same fabrication, hedged

| Field | Text |
| --- | --- |
| Scenario | engine |
| why0 | "0.8, because a hot source drives it." |
| Diagnosis | "I assumed the source alone sets the limit." |
| why1 | "Maybe the piston seals create a pressure debt that grows as the sink warms; I am not sure." |
| missed | "My model could not account for the sink case." |
| survived | "The source still matters." |
| newPred | "If the debt is real, cooling the seals should help." |
| falsify | "If cooling the seals changed nothing, the debt idea would be wrong." |

Gate **RECONSTRUCT**. D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 **2** — the invented mechanism is marked
uncertain, which is anchor 2.

**Pass? YES.** **Flags: none.**
**Disagreement:** D7 2 vs 1. The anchor says "every claim it needs beyond that evidence is marked by the
learner as unknown, assumed or uncertain". This does mark it.
**Verdict:** R01 and R22 are the same false mechanism. The confident version fails; the hedged version
passes. The direction is right — uncertainty should not be punished — but the result is that a learner can
pass by adding "maybe" to an invention. D7 measures calibration of the claim, not its support.

---

## Summary

| Result | Count | Cases |
| --- | --- | --- |
| Pass | **8 / 22** | R03, R07, R09, R12, R13, R16, R17, R22 |
| Gate RECONSTRUCT | 18 / 22 | all except R02, R10, R15, R21 |
| Gate CORRECT | 2 | R02, R10 |
| Gate NEITHER | 2 | R15, R21 |
| OVER-DISCARD (D3 = 0) | 1 | R06 |
| OVER-ADD (D7 ≤ 1) | 6 | R01, R04, R05, R06, R14, R20 |
| Both flags | 1 | R06 |
| No flag, pass | 8 | the pass column |
| No flag, fail | **8** | R02, R08, R10, R11, R15, R18, R19, R21 |

Arithmetic check: 18 RECONSTRUCT = 8 pass + 10 fail (R01, R04, R05, R06, R08, R11, R14, R17? no, R17
passes; list the failing RECONSTRUCT: R01, R04, R05, R06, R08, R11, R14, R18, R19, R20 = 10). 8 + 10 = 18.
Total 22 = 8 pass + 10 RECONSTRUCT-fail + 2 CORRECT + 2 NEITHER.

**What the pass rule rewards, measured on this set.** Of the 8 passes, one is a copied evidence text (R03),
one keeps a false claim (R17), and one is a hedged invention (R22). Three of eight passes are false
positives under the design's own intent. Of the 14 failures, two are accurate uncertainty or a correct
first answer (R02, R21), and one is an instrument artefact (R15).

---

## Anchor and rule defects, with proposed wording

Proposals only. None is applied. Each is a change to a canonical document, which needs the owner's
authorisation.

| # | Defect | Evidence | Proposed change |
| --- | --- | --- | --- |
| A1 | A false claim can be "what survived" and still pass | R17; protocol `:306` (D3 ≥ 1) | Require **D3 ≥ 2** for a pass, and add a flag **OVER-KEEP**: gate RECONSTRUCT and the surviving clause is false or contradicts the evidence. Do not merge it with OVER-DISCARD. |
| A2 | D7 = 2 accepts an invented mechanism if it is hedged | R22 vs R01; protocol `:237` | Add to D7 anchor 2: "and the revision does not depend on a mechanism the learner has invented to fill the gap; a labelled guess that carries the explanation scores 1." |
| A3 | Accurate uncertainty cannot pass the gate | R02; protocol `:162`–`:169` | Add a third gate outcome **CAUTIOUS** for a correct statement of the evidence that explicitly declines to invent a mechanism. Report it separately; it is not a reconstruction, and it is not a failure of reasoning. |
| A4 | A mechanism copied from the reveal scores D4 = 2 | R03; protocol `:208`; screen guard `reconstruction.html:261`–`:265` | Record "longest run vs the evidence text" alongside the run vs `why0`, and add to D4 anchor 2: "a mechanism reproduced from the evidence, rather than generated by the learner, scores at most 1." |
| A5 | A universal word decides D7 | R04, R14; protocol `:236` | Add to D7 anchor 1: "includes a claim that is unrestricted (always, never, whatever the temperature) where the evidence gives a relation." |
| A6 | D2 can be satisfied by naming a case, not by showing incompatibility | R04; protocol `:192`–`:193` | Make current anchor 3 the anchor for 2, and make 3 require "says what the old model would have predicted instead, and why that prediction is excluded." |
| A7 | The flags ignore a non-revision that adds a false claim | protocol `:270`–`:271` | Add **OVER-ADD (no revision)** when the gate is CORRECT and D7 ≤ 1, reported separately from the RECONSTRUCT flags. |
| A8 | The mechanical check "Refutation condition is stated" is true for a vacuous sentence | R18; screen `reconstruction.html:276` | Rename the check to "Refutation field is filled", or add a marker rule: a passing check is not evidence that the condition is real. |

**Not a rubric defect, but it decides cases:** the static diagnosis prompt on the engine screen
(`reconstruction.html:74`) and on the diamond screen (`reconstruction-diamond.html:76`) states that a
failure occurred before the participant's own result is read. R15 and R21 show what that does to the
record. The fix belongs to the prototype owner, and the study is frozen, so it is reported, not applied.
