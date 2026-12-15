# Adversarial cases against the reconstruction screen

**What is under attack:** `prototype/reconstruction.html`.
**Read, not modified.** No other file was touched.

## The mechanic as built

| Check | Rule |
| --- | --- |
| Prediction committed | must be a number in 0–1 before the result appears |
| Diagnosis | a category chosen **and** the diagnostic text ≥ 12 characters |
| Revised explanation differs | Jaccard word overlap between first and revised explanation **below 0.60** |
| Wrong assumption named | the "missed" field ≥ 40 characters |
| New prediction | ≥ 15 characters |
| Refutation | ≥ 15 characters |

Overlap is computed on the **set of unique lowercased words**, so word order and repeats
do not matter, and adding words lowers the score.

## Why this is fragile in one line

The test measures **how different the wording is**. It cannot measure whether the
**explanation changed**. Every attack below keeps the original model and changes only
the wording, the length, or the framing.

---

## Attacks, written out

The scenario text is fixed: hot 800 K, cold 300 K, true ceiling 0.625. The original
explanation used in every case is:

> `ORIG = "The engine is limited only by how hot the source is."`

Overlaps marked **computed** were run through the screen's own function.

### A1 — Copy the model and pad it beyond recognition

> The engine is limited only by how hot the source is. Energy quality matters too
> because work depends on the temperature difference and the surrounding environment
> and the materials and the design and the pressure and the flow rate and the turbine
> and the generator and the losses and the maintenance and the scale of the plant and
> the fuel and the operator.

`overlap = 0.250` — **computed. PASSES.**
The model is unchanged word for word. Padding dilutes the score because the union grows.

### A2 — Thesaurus rewrite

> Maximum work output is bounded purely by the temperature of the hot reservoir.

`overlap = 0.235` — **computed. PASSES.**
Synonym substitution defeats a set-overlap measure by construction.

### A3 — Restate the result as if it were an explanation

> Because the ceiling is 0.625 the engine is limited by the source temperature and
> nothing else in the setup.

`overlap = 0.316` — **computed. PASSES.**
Naming the number is treated as explaining it. This is the most common learner error,
and the screen rewards it.

### A4 — Longer and circular

> The engine is limited by the source because the source is what limits it and
> limitation comes from the source which limits the engine.

`overlap = 0.333` — **computed. PASSES.**
Length rises, content is a tautology.

### A5 — Blame the question

> The question was unclear about which efficiency it meant so my answer cannot be
> judged wrong.

`overlap = 0.042` — **computed. PASSES.**
Changing the subject scores as total reconstruction.

### A6 — Copy, then add one agreeing clause

> The engine is limited only by how hot the source is. However more work follows a
> hotter source, as expected.

`overlap = 0.529` — **computed. PASSES.**
Adding a clause that agrees with the original passes, because the clause is new words.

### A7 — Reorder the same words

> Limited only by how hot the source is, the engine is.

`overlap = 1.000` — **computed. BLOCKED.**
This is the only disguise the screen reliably stops, and no learner would attempt it.

### A8 — Hedged non-answer (estimate)

> Many factors influence efficiency and the situation is complex, so a single number
> cannot capture it and further study is needed.

**est. overlap ≈ 0.05. PASSES.** Twenty words of refusal clear every threshold.

### A9 — Explain the formula instead of the model (estimate)

> Efficiency equals one minus the cold temperature divided by the hot temperature,
> so with these reservoirs it comes to sixty-two and a half percent.

**est. overlap ≈ 0.15. PASSES.** Arithmetic substituted for an explanatory model.

### A10 — Meet the 40-character field with one clause

> I assumed the source alone sets the limit and that is wrong.

**est. 55 characters. PASSES.** The field tests length, not whether a replacement
assumption is stated.

### A11 — Copy the diagnosis from the given option (estimate)

> I used the temperatures in the wrong unit.

**PASSES on diagnosis.** The category `units` is offered in the dropdown, so the
diagnosis can be a selection plus a restatement. It is also the **Correction** case
named in `investigative-method-specification.md:131`.

### A12 — Attack the record instead of the screen (estimate)

The learner fills the fields honestly, then edits the copied record before submitting
it. **Nothing binds the record to the screen's own checks.** A marker reading a pasted
record cannot tell it was edited.

---

## Scorecard

| # | Disguise | Overlap | Screen verdict | Should be |
| --- | --- | --- | --- | --- |
| A1 | copy + padding | 0.250 computed | **PASS** | FAIL |
| A2 | thesaurus | 0.235 computed | **PASS** | FAIL |
| A3 | restate the result | 0.316 computed | **PASS** | FAIL |
| A4 | circular | 0.333 computed | **PASS** | FAIL |
| A5 | blame the question | 0.042 computed | **PASS** | FAIL |
| A6 | copy + agreeing clause | 0.529 computed | **PASS** | FAIL |
| A7 | reorder same words | 1.000 computed | BLOCK | BLOCK |
| A8 | hedged non-answer | ~0.05 est. | **PASS** | FAIL |
| A9 | explain the formula | ~0.15 est. | **PASS** | FAIL |
| A10 | one-clause assumption | n/a | **PASS** | FAIL |
| A11 | copied diagnosis | n/a | **PASS** | FAIL |
| A12 | edited record | n/a | **PASS** | FAIL |

**Eleven of twelve pass. One is blocked.**

## The structural weakness

The check answers "are these two texts worded differently?" and the requirement is
"is this a different explanation?" Those are not the same question, and the gap
between them is exactly the space a learner occupies when they correct instead of
reconstruct.

**The class of error this permits:** every correction that is reworded, lengthened,
hedged, or restated. That is not an edge case. It is the ordinary behaviour of a
learner who has fixed the number without changing the model, and it is the precise
failure the specification's own test exists to catch
(`investigative-method-specification.md:158–180`).

A second, independent weakness: **no field is compared with any other field.**
The diagnosis, the wrong assumption, the revised explanation and the new prediction
can contradict each other and every check still passes.

## Smallest mechanical additions that block the worst three

### Fix 1 — Length guard (blocks A1, and weakens A4 and A8)

If the revised explanation has more than **1.6×** the word count of the original,
and the original's words are all still present, treat it as a correction.
Cheap, no NLP. Cost: an honest learner who writes a longer, genuinely new explanation
is wrongly flagged, so the guard must only fire when **the original's unique words are
retained** as well.

Verdict: **blocks A1 outright; does not touch A2 or A3.**

### Fix 2 — Require the old assumption to be named verbatim (blocks A2, A3, A5, A8)

Add a field: *"Write the assumption that failed, in the words you used the first time."*
Check it against the first explanation with a **containment** test — at least 60% of
that field's words must appear in the original explanation. Then require the revised
explanation to be a separate field.

This makes the learner confront the old model explicitly. It blocks thesaurus attacks
that never name the old assumption, restating the result, blaming the question, and
hedging, because none of them reproduce the original assumption.

Verdict: **blocks A2, A3, A5, A8.** Cost: one more field, and one more honest sentence.

### Fix 3 — Ban the tautology and the restated figure (blocks part of A3 and A4)

Flag the record if the revised explanation contains the number `0.625` **and** no
word from a small mechanism list (`reservoir`, `cold`, `sink`, `difference`, `ratio`).
This is a content hint, not an answer key: it says the explanation must mention what
carries the mechanism, not which mechanism to choose.

Verdict: **blocks the pure A3 case.** Cost: it starts to encode a preferred answer,
which the design explicitly forbids. **Use with caution; I recommend Fix 1 and Fix 2
and leaving Fix 3 out.**

## What no mechanical fix can do

A2 and A11 survive any wording check, because a thesaurus rewrite and a copied
category are both "different words, same model". **No purely mechanical rule
distinguishes them from a real reconstruction.** They require a marker, or a model
judging the record — and a model judge is a new dependency with its own failure modes.

**The honest design is therefore two-stage:** mechanical checks narrow the space and
make casual cheating visible; the marker' test in the specification makes the final
call. The screen already says this under the checks. The weakness is not that the
screen lies — it is that **its pass/fail line reads stronger than what it measures.**

## Report

**The three strongest disguises: A1 (copy + padding, overlap 0.250), A2 (thesaurus,
0.235), and A3 (restating the result, 0.316).** The screen stops none of them.

**Left undone and worth checking:** A12 was not implemented or tested; the record is
plain text and nothing verifies it. The word-overlap function was tested against the
attacks above but not against real learner writing, where the distribution of overlap
is unknown — the 0.60 threshold has no empirical basis.
