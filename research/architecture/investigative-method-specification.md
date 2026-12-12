# The investigative method, specified for a learner

**Status:** specification, not curriculum. Nothing in the corpus currently teaches this procedure. `grep -i '\bobserve' miniature-01.md` returns **0** matches, and no file defines the seven stages in sequence.

**Why this document exists.** The transfer study cannot be designed, and a teacher cannot score anything, until the method is written as a sequence of actions with outputs and completion criteria. A method that exists only in the authors' practice cannot be taught, compared between arms, or reconstructed by a learner.

**Scope.** Seven stages — Observe, Distinguish, Model, Test, Evaluate, Correct, Reconstruct — written as a learner procedure with a marker's criteria. Every worked example uses only `D01` (energy) or `D02` (matter) material already in the corpus. No new science is introduced.

**One rule governs the whole document.** The learner must produce an artifact at every stage. A stage with no output cannot be marked, and an unmarked stage cannot be reconstructed.

---

## 1. How to read a stage

Each stage has five parts:

| Part | Meaning |
| --- | --- |
| **Action** | What the learner does, in imperative sentences |
| **Output** | The artifact the learner hands in |
| **Completion criteria** | What the marker checks, at least two per stage |
| **Failure mode** | The characteristic way this stage goes wrong |
| **Worked example** | The same stage performed on `D01` or `D02` content |

**Marking is binary per criterion.** Met or not met. Partial credit is not offered, because a half-met criterion hides which action was skipped.

---

## 2. Observe

**Action.** Look at the thing itself before reading any explanation of it. Write down what happens, without saying why. Separate what you saw from what you expected to see. Record the conditions: what was held fixed, what varied, what you could not control.

**Output.** An observation record of at least five entries, each one sentence, in the form *under these conditions, this happened*. No causal words: no "because", "makes", "due to", "forces".

**Completion criteria.**
1. At least five entries, each describing a condition and an outcome.
2. No entry contains a causal word. The marker searches the text for *because, makes, causes, due to, so that*.
3. At least one entry records something the learner did **not** expect.
4. The conditions are stated well enough that another person could repeat the observation.

**Failure mode.** The learner writes conclusions instead of observations — "cold flows into the glass" rather than "the glass cooled while the ice melted". A conclusion smuggled into the observation stage is never tested later, because it never looks like a claim.

**Worked example (`D01`).** A glass of water at room temperature, an ice cube added. Observations: *the glass felt colder within a minute; the ice shrank while the water level rose slightly; condensation appeared on the outside of the glass; the water did not get colder after the ice finished melting; a thermometer in the water read lower than the room.* Note what is absent: no mention of heat "moving in", because that is already a model.

---

## 3. Distinguish

**Action.** Name the two or three things that are being run together, and separate them. Define each one so that a test could tell them apart. Say which distinction your observation record actually supports, and which it does not.

**Output.** A distinction table: term | definition in your own words | what would count as an example | what would count as a counterexample. At least two distinctions per topic.

**Completion criteria.**
1. Every term has a definition, an example, and a counterexample.
2. At least one distinction is one the learner was previously conflating, stated explicitly ("I had been treating X and Y as the same").
3. The definitions do not use the term being defined.

**Failure mode.** Defining by synonym. "Heat is thermal energy" separates nothing, because the two words are then interchangeable in every sentence. The test: substitute one for the other everywhere and see whether any sentence becomes false.

**Worked example (`D01`).** Quantity against quality. A joule of electricity and a joule of lukewarm water are the same quantity and are not interchangeable; one runs a motor and the other does not. Example of quality: electricity. Counterexample to "all joules are equivalent for work": lukewarm water. A second distinction: **heat** (energy transferred because of a temperature difference) against **work** (energy transferred by a force acting through a distance) — both are energy transfers, and neither is "energy" as a substance.

---

## 4. Model

**Action.** Write the smallest explanation that accounts for your observations. State what it predicts. State what it forbids — a model that forbids nothing explains nothing. Name its assumptions, and mark which assumptions you have not checked.

**Output.** A model statement of at most one paragraph, plus three lists: *predicts*, *forbids*, *assumes-not-checked*.

**Completion criteria.**
1. The model has at least one prediction that could fail.
2. The *forbids* list is non-empty and each entry is a specific outcome that the model rules out.
3. Every unchecked assumption is named. An empty *assumes-not-checked* list is treated as an error unless the learner justifies it.
4. The model is written so that the Test stage can be performed without asking the learner what they meant.

**Failure mode.** The model is a restatement of the observation with a causal word added. "The water cooled because the ice absorbed the heat" forbids nothing, since no outcome would contradict it. A model must be able to lose.

**Worked example (`D01`).** Model: *a heat engine's efficiency is capped by the two reservoir temperatures, not by the quality of its construction.* Predicts: a well-built engine between 800 K and 300 K stops improving at 62.5%. Forbids: any engine between those reservoirs reaching 70%, however well built. Assumes-not-checked: that the reservoirs are at those temperatures, that the cycle is reversible in the limit, that no other loss path dominates.

---

## 5. Test

**Action.** Perform the check your model's prediction requires. Compute what the model says, using its own numbers. Compare with what actually happens or what a source reports. Record both numbers before you judge either.

**Output.** A test record: prediction | method | predicted value | observed or reported value | source of the observed value | same or different.

**Completion criteria.**
1. The predicted value is computed from the model, not copied from the observation.
2. The observed value has a named source: the learner's own measurement, or a document with a locator.
3. Both values appear with units.
4. The verdict is one of *same*, *different*, or *cannot tell*, and *cannot tell* is accompanied by the reason.

**Failure mode.** Testing the arithmetic instead of the model. Recomputing `1 − 300/800 = 0.625` three times confirms the division; it says nothing about whether reservoirs cap efficiency. The test must be capable of embarrassing the model, not just the calculator.

**Worked example (`D01`).** Prediction: no engine between 800 K and 300 K exceeds 62.5%. Reported value: United States 2019 conversion from fuel to electricity was about 37%, from 38 quads in and 14 quads out (`C-ENERGY-007`). Comparison: 37% is below 62.5%, so the prediction survives. **But the comparison is not like-for-like**: 37% is a fleet-wide fuel-to-electricity average, and the ceiling describes a hypothetical plant with named reservoirs. The honest verdict here is *consistent, not confirming*.

---

## 6. Evaluate

**Action.** Decide what the test means. Ask three questions in order: did the prediction hold; was the test a fair test of the model; what else could explain the result. State your confidence and what would change it.

**Output.** An evaluation of at most 300 words answering the three questions in order, ending with one sentence: *I would change my mind if…*

**Completion criteria.**
1. All three questions are answered, in that order.
2. The fairness question is answered separately from the result question. A failed prediction and an unfair test must not be merged.
3. At least one alternative explanation is named.
4. The final sentence names a specific, observable event.

**Failure mode.** Treating a match as proof. The 37% figure sits below the ceiling, and that is consistent with the model — it is also consistent with a world where the ceiling is 40% and nobody builds well. A test that cannot distinguish those two worlds has not evaluated anything.

**Worked example (`D01`).** The prediction held, but weakly: the observed figure is a different kind of object from the ceiling. Alternatives: most plants are far below their ceiling for engineering and economic reasons, so the test cannot separate "ceiling is real" from "nobody tries". *I would change my mind if* a plant were documented operating above the ceiling computed from its own measured reservoir temperatures.

---

## 7. Correct

**Action.** Fix what is wrong **inside the model you already have**. Adjust a parameter, repair a unit, re-run with the right input, correct a mis-stated assumption. The explanation stays the same; the numbers or the procedure change.

**Output.** A corrected calculation or corrected statement, with a short note: what was wrong, what it is now, and why the explanation did not need to change.

**Completion criteria.**
1. The change is a value, a unit, a step, or an assumption — not an explanation.
2. Before and after values are both shown.
3. The learner states explicitly that the explanation is unchanged, and why that is legitimate.

**Failure mode.** Calling a repair a reconstruction. Fixing Celsius-to-kelvin is a correction; it leaves the model untouched. Learners and teachers both tend to record this as "I revised my model", which erases the distinction the next stage depends on.

**Worked example (`D01`).** A learner computes `(600 − 300)/600 = 0.5` using Celsius. Correct: convert to kelvin, `1 − 300/800 = 0.625`, and note that the formula requires absolute temperature. The explanation — a ceiling set by two reservoirs — is untouched. Only the input was wrong.

---

## 8. Reconstruct

**Action.** Produce a **revised explanation**. Name what the old model could not account for. State the new model's mechanism. Show how the new model handles the case that broke the old one. State what evidence would now refute the new model.

**Output.** A reconstruction record with four parts, in this order:
1. **What the old model could not explain** — a specific case, not a general weakness.
2. **The revised model** — the mechanism, stated so it forbids something.
3. **The breaking case, re-explained** — the same case, now accounted for.
4. **What would refute the revised model** — a specific, observable outcome.

**Completion criteria.**
1. Part 1 names a case the old model got wrong or could not address. "It was incomplete" does not meet this criterion.
2. The revised model contains a mechanism — an entity or process doing work — not merely a new value or a renamed variable.
3. Part 3 re-explains the *same* case, not a new one.
4. Part 4 is falsifiable: a marker can imagine an observation that would end the model.
5. The revised model is not the old model with a patch: if the old explanation survives verbatim inside the new one, the learner has corrected, not reconstructed.

**Failure mode.** Renaming. Changing "efficiency is limited by engineering skill" to "efficiency is limited by engineering quality" is not a reconstruction, because the same thing is being blamed. The marker's test is in §9.

**Worked example (`D02`, diamond).** Old model: *diamond persists because it is the stable form — it has the lowest energy.* Breaking case: the corpus places diamond about **2 kJ/mol** above graphite at ambient conditions, quasi-degenerate, and graphite is the stable form below 400 K. A form that is slightly *less* stable should convert; this one does not. The old model cannot explain persistence at all. Revised model: *persistence is kinetic, not thermodynamic — conversion must nucleate and then advance an interface through the crystal, and low atomic mobility arrests it at room temperature.* Re-explained: diamond survives because it is far from **converting**, not far from **stable** — two different distances in different units. Refutation: a documented room-temperature conversion of diamond to graphite at ambient pressure with no nucleation step, or a measured conversion rate far above the mobility-limited prediction.

---

## 9. Correct against Reconstruct — the marker's test

The two stages are routinely merged, and merging them destroys the only stage that teaches a learner to change their mind rather than their arithmetic.

| | Correct | Reconstruct |
| --- | --- | --- |
| What changes | a value, a unit, a step, an assumption | the explanation |
| What stays | the explanation | the case that broke it, now re-explained |
| Output contains | a new number | a new mechanism |
| `D01` example | Celsius → kelvin: 0.5 → 0.625 | "skill limits efficiency" → "the two reservoirs limit it" |
| `D02` example | recomputing 2 kJ/mol with different units | "stable, so it persists" → "kinetically arrested, so it persists" |
| Passes if | before/after shown, explanation explicitly unchanged | parts 1–4 all present and the mechanism is new |

**The marker's test, in one question:**

> **Does the learner's output contain a changed *explanation*, or only a changed *procedure*?**

Apply it mechanically:

1. Underline every sentence in the learner's output that says *why* something happens.
2. Compare those sentences with the learner's earlier model.
3. **Identical or paraphrased → Correct.** The learner repaired the model's inputs.
4. **At least one explanatory sentence is new, and it is used to re-explain the breaking case → Reconstruct.**

A tie-break for the doubtful case: ask the learner to state what their old model could not explain. **A learner who has reconstructed can name the case. A learner who has corrected usually names the error instead** — "I used Celsius" rather than "my model had no place for a ceiling".

**Inter-marker agreement.** Two markers scoring the same scripts should compute kappa on the four-part checklist, not on a holistic judgement. A kappa below 0.6 means the checklist is ambiguous and must be rewritten before the scripts are used as data.

---

## 10. What the corpus does not yet have

**Reconstruct is absent from every learner-facing artifact.** The closest case is Game 01: when a player builds an engine above the ceiling, the game runs it, shows the failure, and **names the assumption that broke** (`miniature-01.md:229`). That is a demonstration of reconstruction performed by the authors and handed to the learner. The learner watches the model being repaired; they are never asked to repair one.

Three consequences, stated plainly:

| Consequence | Detail |
| --- | --- |
| This specification is ahead of the material | No existing episode or game requires parts 1–4 of §8 |
| The method cannot yet be measured | The transfer study in `method-transfer-study.md` needs a sequence a marker can score; this file supplies one, but no learner has yet worked through it |
| A new artifact is needed | One task in which a learner is given a model that fails and must produce a revised explanation — the `D02` diamond case in §8 is ready to use |

**What this document cannot do.** It cannot show that the seven stages are the right decomposition, that a learner improves by following them, or that Reconstruct is learnable at a given age. Those are empirical questions. This file makes them testable; it does not answer them.

---

## 11. Status

| Item | State |
| --- | --- |
| Seven stages specified | yes, with outputs and criteria |
| Worked examples | 7, using only `D01` and `D02` corpus content |
| Correct / Reconstruct distinction | operationally defined, with a marker test |
| Reconstruct in learner material | **absent** |
| Empirically tested | **no** |
