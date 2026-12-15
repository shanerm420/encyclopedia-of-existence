# Reconstruction screen — usability review

Reviewer role: a stranger reading `prototype/reconstruction.html` for the first time, with no
knowledge of the project, its framework, or its method. I did not run the screen; I read it.

Scope: comprehension only. No comments on the science and none on the code.

---

## 1. Step-by-step walk, as a stranger

### Step 1 — Predict

> A steam plant takes heat from a hot reservoir at **800 K** and rejects it to a cold reservoir at **300 K**.
> Before you see any result, commit to a number.
> What fraction of the heat can it convert to work, at best? (0–1)

**Barriers.**

- **"reservoir"** is undeclared. In ordinary English it is a lake. A learner may picture water, which is
  wrong here in a way that matters later.
- **"800 K"** — the `K` is never expanded. A learner who knows Celsius may read 800 as an impossible
  temperature rather than a different scale.
- **"at best"** is the whole question, and it is three words. The difference between "how efficient is
  this plant" and "the highest efficiency any plant could reach between these two temperatures" is the
  difference between a correct and an incorrect first answer.
- **"fraction … (0–1)"** conflicts with the everyday habit of percentages. Nothing says 0.625 and 62.5%
  are the same answer.
- The placeholder **`e.g. 0.75`** is a strong hint. A stranger cannot tell whether it is an example of
  the *format* or a nudge toward the *answer*.

**What is good.** "Before you see any result, commit to a number" is clear and the button states the
consequence ("You cannot change this after committing").

### Step 2 — Result

> Your prediction: **0.75** of the heat as work.
> The ceiling for these two reservoirs is **0.625**.
> The ceiling is 1 − 300/800. Your own number is kept as it was written; nothing here has been corrected for you.

**Barriers.**

- **"ceiling"** is used as a noun with no definition. The formula is shown but not named as the Carnot
  limit or as a maximum.
- The learner is never told **whether their number was wrong**, only that a different number exists.
  A determined learner can conclude "0.75 is my plant, 0.625 is the ideal one" and believe they were right.
  **The screen does not close that reading.** That may be deliberate, but a stranger will take it.

### Step 3 — Diagnose

> Your number and the measured ceiling disagree. **Which assumption of yours was wrong?**

**This is the weakest sentence in the screen.** "measured ceiling" contradicts step 2, where the
ceiling is *calculated* as `1 − 300/800`. Nothing was measured. A learner who notices will distrust the
screen; one who does not may believe a real plant was tested.

The options also mix two different kinds of error:

| Option | Kind |
| --- | --- |
| "I used the temperatures in the wrong unit." | a **procedural slip** |
| "Only the hot reservoir sets the limit." | a **wrong model** |
| "A good enough engine has no limit." | a **wrong model** |
| "Something else — I will say what." | free |

A learner who picks the first option has been told, by the interface, that a slip counts as an
assumption. That teaches the opposite of the distinction the screen exists to draw.

### Step 4 — Rebuild the explanation

> Do not rewrite your first sentence to match the result. **Build an explanation that accounts for the
> result and for what your old one missed.** It does not have to match any answer key, and it may stay provisional.

**Barriers.**

- **"provisional"** is not defined. It is doing important work — permission to be uncertain — and a
  14-year-old may read it as "unfinished, therefore bad".
- **"answer key"** implies a school exercise, which may make the learner hunt for the expected answer
  despite the sentence explicitly releasing them from one.
- The new label and the note below it are the clearest text on the page:
  *"A correction says what you got wrong. A reconstruction says which assumption was wrong and why the
  old model could not survive."* **This sentence should appear before step 1, not after step 4.**

### Step 5 — A new prediction

> Your revised explanation must say something the old one did not.

Clear. The placeholder carries a good model. No barrier found.

### Step 6 — What would prove you wrong

> 6 · What would prove you wrong
> An observation that would disprove your revised explanation.

**Barrier.** "disprove" is precise and correct, but it is a strong word for a learner who has just been
told their explanation may be provisional. A short bridge ("not just fail to support — actually
contradict") would prevent a weak answer.

### Record

> This record is what a marker reads. It keeps your original explanation beside the revised one, because
> the marker cannot judge reconstruction from the revision alone.

**Barrier.** **"marker"** is school-specific (British, and not universal even there). A self-directed
learner has no marker, and the first sentence tells them the output is for someone else — which invites
them to stop caring. The record does not say it is *for them* to compare their own two explanations.

---

## 2. Undefined terminology

| Term | Where | Defined in context? |
| --- | --- | --- |
| reservoir | step 1 | **No** |
| K (kelvin) | step 1 | **No** |
| at best | step 1 | **No** |
| fraction (0–1) | step 1 | **No** — no percent equivalence |
| ceiling | steps 2, 3 | **No** |
| assumption | step 3 | **No**, and the option list contradicts it |
| model / old model | step 4 note | **Partly** — "old model" stands in for "first explanation" without a bridge |
| provisional | step 4 | **No** |
| answer key | step 4 | Assumed known |
| disprove | step 6 | **No** |
| marker | record | **No**, and not universal |
| reconstruction | title, heading | **No** — only implied by the step-4 note |

---

## 3. Failure path

A learner enters 0.75, then claims they were right. Nothing in the screen prevents it:

- Step 2 shows 0.625 but does not say the prediction was wrong.
- Step 3 says "disagree", which is softer than "wrong".
- The select's first option lets a learner record a unit slip as their assumption.
- The record stores the claim without a verdict.

**This is not a comprehension bug, it is a design gap**, and it is the one a marker would most want
closed: a learner can finish with all six checks passing and still believe their original model was
correct.

---

## 4. The record

A learner will understand *what* the record is. They will not understand *why they should care*.

It is framed entirely around the marker. Nothing tells them the record is the one place their original
and revised explanations sit side by side, which is the thing that makes their own change visible to
themselves.

---

## 5. Five changes, ranked by benefit to a stranger

**1. Define the two words that carry the question.**

- Current: `A steam plant takes heat from a hot reservoir at **800 K** and rejects it to a cold reservoir at **300 K**.`
- Replacement: `A power plant takes heat from a hot source (a "reservoir", here at **800 K**, about 527 °C) and dumps waste heat to a cold sink (a second reservoir at **300 K**, about 27 °C).`

**2. Say whether the prediction was wrong.**

- Current: `The ceiling for these two reservoirs is **0.625**.`
- Replacement: `The highest efficiency any plant could reach between these two temperatures is **0.625**. Your **0.75** is therefore too high — no plant with these reservoirs can reach it.`

**3. Remove "measured", which is false.**

- Current: `Your number and the measured ceiling disagree.`
- Replacement: `Your number and the maximum possible value disagree.`

**4. Separate a slip from an assumption in the options.**

- Current: `I used the temperatures in the wrong unit.`
- Replacement: `I was careless with the arithmetic (a slip, not an assumption).`

**5. Say the record is for the learner first.**

- Current: `This record is what a marker reads.`
- Replacement: `This record is yours: it shows your first explanation next to your second, so you can see what changed. A marker may read it too.`

---

## 6. Could a curious 14-year-old complete it alone?

**PROBABLY.**

Nothing stops them reaching the end: every step says what to type, every button says what it does,
and the writing requirements are explained.

What blocks a *good* answer is the vocabulary. **"Reservoir", "K", "at best", "ceiling" and
"assumption" all arrive undefined, and the first two are the ones the whole question turns on.** A
learner who guesses that a reservoir is a water tank will answer a different question and be told they
were wrong for a reason they cannot see.

Second blocker: the option list teaches that a unit slip is an assumption. A capable learner will
notice the contradiction and stop trusting the screen's use of the word.

---

## 7. Summary

| Question | Answer |
| --- | --- |
| Biggest comprehension barrier | **"reservoir" and "K" are undefined in the first sentence, and "assumption" is undefined in the one place it decides the exercise** |
| 14-year-old alone | **PROBABLY**, with the vocabulary fixed |
| Design gap found | A learner can finish with **all six checks passing** and still believe their original model was right |
