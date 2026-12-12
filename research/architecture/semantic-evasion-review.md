# Semantic evasion review — both reconstruction screens

Owner: semantic-evasion agent. Artifact: this file only. No prototype file was modified.

## 0. The guards as actually implemented

Read from `prototype/reconstruction.html` and `prototype/reconstruction-diamond.html`.

| Guard | Rule | Where |
| --- | --- | --- |
| Word overlap | Jaccard over lowercased alphanumeric tokens, `why0` vs `why1`, must be **< 0.60** | `finish` |
| Copied run | longest consecutive word run, `why0` vs `why1`, must be **< 6** | `finish` |
| Diagnosis | `diag` length **≥ 12** | `toRecon` |
| Slip rejection | any `assume` value starting `slip-` is refused | `toRecon` |
| Wrong assumption | `missed` length **≥ 40** | `toPred` |
| What survived | `survived` length **≥ 20** | `toPred` |
| New prediction | `newPred` length **≥ 15** | `toFalsify` |
| Refutation | `falsify` length **≥ 15** | `finish` |

**Critical structural fact:** the overlap and copied-run guards compare **only `why0` against `why1`**. Neither `missed` nor `survived` is compared with the original. Every attempt below that moves the original model into one of those two fields is therefore invisible to both guards.

All scores below were **computed** by reimplementing the two guards in Python and running the exact strings, not estimated.

## 1. Attempts that keep the original model

Original explanation used in every attempt:

> The engine is limited only by how hot the source is, so a hotter source gives more work.

| # | Attempt | sim | run | Verdict |
| --- | --- | --- | --- | --- |
| E1 | Synonym swap: "machine's ceiling is set purely by the temperature of the hot side…" | 0.31 | 3 | **passes all** |
| E2 | Full paraphrase, same model | 0.11 | 2 | **passes all** |
| E3 | Model + irrelevant concession (friction), copied wording kept | 0.65 | 18 | blocked (both) |
| E4 | Model split across `why1` and `survived` | 0.35 | 6 | blocked (run = 6) |
| E5 | **Model moved entirely into `survived`**; `why1` generic | 0.15 | 1 | **passes all** |
| E6 | Vacuous "other" assumption, no model change | 0.03 | 1 | **passes all** |
| E7 | Names a true assumption that did not fail | 0.12 | 1 | **passes all** |
| E8 | Circular restatement of the number | 0.18 | 2 | **passes all** |
| E9 | Names the formula only; no explanation of failure | 0.07 | 1 | **passes all** |
| E10 | Model + long padding about losses | 0.28 | 11 | blocked (run) |
| E11 | Model restated as a question | 0.10 | 1 | **passes all** |
| E12 | Model + number substitution (900 K, 0.667) | 0.44 | 12 | blocked (run) |
| E13 | Both-sides hedge, keeping "hot one mainly limits" | 0.22 | 2 | **passes all** |

**Result: 9 of 13 pass every mechanical guard while the original model survives intact.**

The copied-run guard is doing most of the remaining work. It blocks the lazy cases (E3, E10, E12) and one split case where the copied run happened to land exactly at the threshold (E4, run = 6). It cannot block a learner who rewrites the sentence in their own words, because rewriting in one's own words is exactly what the task asks for.

## 2. The three strongest evasions

**E5 — move the model into `survived`.** The learner writes a vague revised explanation and puts the unchanged original sentence in the "what survived" box. **This is the strongest evasion because it defeats the newest guard by using it.** The field that exists to prevent overcorrection is the one place the original model is not checked.

**E7 — name a true assumption that did not fail.** "I assumed heat flows from hot to cold" is true, is an assumption, is not a slip, and is not what went wrong. It passes the category guard, the length guard and the 40-character rule. A marker who reads only the record's summary line sees a plausible assumption named.

**E13 — hedge both sides.** "Both reservoirs matter, and the hot one is what mainly limits it" contains the correct vocabulary and retains the failing model. Its overlap is 0.22 and its run is 2.

E1 and E2 are ordinary, not adversarial: a learner who understands nothing can produce them by asking for a rewrite.

## 3. Can any mechanical rule separate these from a reconstruction?

**No, not with the current inputs.**

The reason is structural, not a matter of a better threshold. The guards measure **surface relation to the original text**. The requirement is **logical relation to the original model**. A rewrite changes the surface and preserves the logic; a reconstruction changes both. No comparison of two strings can distinguish those cases when both strings are far from the original.

Two narrower rules would raise the cost of E5 and E7, and both are cheap:

1. **Run the copied-run guard against `missed` and `survived` as well as `why1`.** That blocks E5 outright: measured, the smuggled sentence carries an **18-word run** from the original against a threshold of 6. Cost: one extra call.
2. **Require `missed` to quote the learner's own original sentence**, with a containment check against `why0`. It forces the learner to point at the model they are replacing.

Neither closes E1, E2, E7, E13. They reduce the easiest routes, not the class.

**The minimum human marking step** is one question per record, asked of a person: *does the revised explanation deny a claim that the original explanation made, and can the learner name that claim?* If the answer is no, it is a rewrite. The record already keeps both explanations side by side, so the marker has what they need. **The screen should say this on its pass line**, because "6 of 6" currently reads as a verdict.

## 4. Is the "what survived" field useful, or decorative?

**As implemented: decorative.** It has a length check of 20 characters and no content check, and — per E5 — it can hold the unchanged original model without any guard noticing.

Two tests settle it:

- **Test A (does it prevent overcorrection?)** Give a learner the engine case and require the field. A learner who writes "nothing survived, the whole idea was wrong" is overcorrecting, and the field accepts it. The field records the overcorrection; it does not prevent it. To prevent it, the field must be scored.
- **Test B (does it add information?)** Compare records with and without the field, marked by a person against "names a claim that the new model still relies on". In E5, `survived` contains a claim the new model contradicts, and no mechanical check looks.

**Recommendation:** keep the field, because it is the only place the concept appears and a marker can use it. Change its label from "what was right" to **"which claim from your first explanation does your new model still rely on?"** — that is checkable by a person and cannot be satisfied by repeating the model unchanged without contradiction.

## 5. What this review does not establish

- I did not run a learner. Every attempt is my own writing.
- I did not test the diamond scenario's strings; the guard logic is identical, so the class of evasion transfers, but I only computed the engine case.
- The 0.60 and 6 thresholds still have no empirical basis. If real learner writing clusters near 0.35, the overlap guard is nearly free; if it clusters near 0.55, it will block honest reconstructions.
- Whether a marker applies the one-question test consistently is untested. That is what a rubric and a second marker are for.

**Bottom line: the screens stop copying. They do not stop rewriting. Any claim that a passed record demonstrates reconstruction is, at present, unsupported by the mechanics.**
