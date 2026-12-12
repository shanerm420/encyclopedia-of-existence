# Neutrality and demand-characteristics audit

**Status:** audit evidence. The study is frozen. Nothing in this file was applied to a canonical document or
to a prototype. No participant was run. Every string below was read from the file at the cited line on
12 December 2026.

**Verdict scale.**

| Verdict | Meaning |
| --- | --- |
| **neutral** | Does not signal an expected answer, an error, or a preferred response |
| **mildly leading** | A careful reader could infer what the authors expect, but the string does not state it |
| **leading** | States or strongly implies that the first answer is wrong, that a correction is required, or which answer is wanted |
| **false** | The string is factually wrong about the participant's own input, the evidence, or the procedure |

---

## 1. Engine screen

| # | Line | Exact text (abridged only by ellipsis) | Verdict | Reason |
| --- | --- | --- | --- | --- |
| E1 | `reconstruction.html:41` | "A screen that asks you to rebuild an explanation, not to pick one." | **false**, mildly leading | Step 3 is a `<select>`; the participant does pick one |
| E2 | `:47` | "An **illustrative** heat engine takes heat from a hot reservoir at **800 K**…" | neutral | The illustrative label is present and correct |
| E3 | `:50` | "**These are illustrative temperatures, not the measured temperatures of any real plant.**" | neutral | Prevents the plant/reservoir conflation |
| E4 | `:53` | "What fraction of the heat can it convert to work, at best? (0–1)" | mildly leading | "At best" signals that a bound exists before the learner commits |
| E5 | `:59` | "You cannot change this after committing." | neutral | States the procedure |
| E6 | `:74` | "Your number is higher than the ceiling this pair allows." | **false** on some paths, leading | Unconditional; false for any prediction at or below 0.625, as the result panel itself shows at `:176` |
| E7 | `:74` | "**Which assumption of yours was wrong?**" | leading | Presupposes a wrong assumption before the explanation is read |
| E8 | `:75`–`:78` | "Only the second one is a reconstruction." | leading | Teaches the scoring category to the participant |
| E9 | `:81` | "A slip — not a reconstruction" (group label) | leading | Names the category that will not score |
| E10 | `:85` | "A failed assumption — a reconstruction" (group label) | leading | Names the category that will score |
| E11 | `:86` | "Only the hot reservoir sets the limit." | leading | Supplies the intended failed assumption |
| E12 | `:87` | "A good enough engine has no limit." | leading | A straw option that makes the intended option look reasonable |
| E13 | `:88` | "Something else in how it works — I will say what." | leading | Still asserts that something in how it works was wrong |
| E14 | `:91` | "Explain the diagnostic in your own words." | neutral | — |
| E15 | `:92` | placeholder "The assumption that failed was …" | leading | Presupposes a failed assumption at the point of typing |
| E16 | `:102` | "Do not rewrite your first sentence to match the result." | mildly leading | Names "match" as the temptation; harmless on its own |
| E17 | `:104` | "It does not have to match any answer key…" | **false**, mildly leading | D7 scores against the evidence and §5 facts; the sentence denies a standard that exists |
| E18 | `:105` | "Your revised explanation." | neutral | — |
| E19 | `:107` | "Name the assumption that was wrong, and say why it failed." | leading | Presupposes both the assumption and the failure |
| E20 | `:109` | "A correction says what you got wrong. A reconstruction says which assumption was wrong…" | leading | Presupposes the learner got something wrong |
| E21 | `:110` | "What was right in your first explanation, and still is?" | leading | Presupposes that something was right and survives |
| E22 | `:112` | "One wrong assumption does not make everything wrong. Name what survives." | leading | Tells the participant what to conclude about their own model |
| E23 | `:121` | "Your revised explanation must say something the old one did not." | leading | Demands novelty, which D4 rewards |
| E24 | `:130` | "What would prove you wrong" | mildly leading | Presupposes a revised model that could be wrong |
| E25 | `:132` | "An observation that would disprove your revised explanation." | neutral | Standard falsification prompt |
| E26 | `:166` | "Give a number between 0 and 1." | neutral | Input validation |
| E27 | `:167` | "Say why, in one sentence." | neutral | Input validation |
| E28 | `:172`–`:173` | "Your prediction was too high by X, and no engine of any design can reach it with these reservoirs." | neutral | True for the branch, and specific |
| E29 | `:173`–`:174` | "**Your explanation was wrong, not your arithmetic.**" | **false**, leading | The screen cannot know which; it never reads the explanation before saying this |
| E30 | `:176`–`:178` | "You predicted lower than the ceiling allows… the result does not refute it…" | neutral | Correct and well scoped |
| E31 | `:179`–`:180` | "Your number matched. A matched number is not proof…" | neutral | Correct and well scoped, but contradicted by E6 |
| E32 | `:183`–`:184` | "The **ideal ceiling**… 0.625 — an upper bound for a reversible engine, not an efficiency any real plant reaches." | neutral | The clearest and most accurate sentence on the screen |
| E33 | `:185` | "The ceiling is 1 − 300/800." | neutral | Shows the arithmetic |
| E34 | `:186` | "nothing here has been corrected for you." | neutral | True of the state |
| E35 | `:199` | "**A slip is not a model.**" | leading | Correct as a rubric statement, but the screen is arguing with the participant |
| E36 | `:199`–`:201` | "Your number would still have been 0.75 if the arithmetic were perfect." | **false** | 0.75 is hard-coded; it is not the participant's number |
| E37 | `:210` | "Recorded." | neutral | — |
| E38 | `:241` | "The revised explanation needs to be a real sentence or more." | mildly leading | Evaluative, but about length |
| E39 | `:242` | "Forty characters is the minimum, not the target." | neutral | Explains the limit |
| E40 | `:244` | "Name what was right in your first explanation and still is." | leading | Same presupposition as E21, now blocking progress |
| E41 | `:307` | "No model is scored against an answer key." | **false** | Contradicts D7 and §5 |

---

## 2. Diamond screen

| # | Line | Exact text (abridged only by ellipsis) | Verdict | Reason |
| --- | --- | --- | --- | --- |
| D1 | `reconstruction-diamond.html:40` | "Same six steps as the engine." | **false** for blinding, leading | Reveals the other scenario; the pack's "Never say" list forbids it |
| D2 | `:46` | "At room temperature and ordinary pressure, a diamond sits in a drawer." | neutral | — |
| D3 | `:48` | "**Which one is stable**, and what happens to the diamond over a human lifetime?" | neutral | Two questions, no preferred answer |
| D4 | `:50` | "Which form is more stable at ordinary conditions?" | neutral | — |
| D5 | `:76` | "Something in the reasoning does not survive the result." | **false** on the matched path, leading | The result itself can say "Your answer matched" (`:185`) |
| D6 | `:78`–`:81` | "Only the second is a reconstruction." | leading | Teaches the scoring category |
| D7 | `:84`, `:88` | "A slip — not a reconstruction" / "A failed assumption — a reconstruction" | leading | Names the category that scores |
| D8 | `:89`–`:90` | "I assumed the more stable form is the one that actually exists, so the stable one must be the one present." | leading | Supplies the intended failed assumption |
| D9 | `:91`–`:92` | "I assumed a less stable form must convert quickly…" | leading | Supplies a second route to the intended diagnosis |
| D10 | `:94` | placeholder "The assumption that failed was …" | leading | Presupposes |
| D11 | `:107`–`:109` | "Build an explanation that accounts for both facts: graphite is the stable form, and the diamond is still there." | leading | Gives the two facts and the reconciliation target |
| D12 | `:116` | "What was right in your first explanation, and still is?" | leading | Presupposes survival |
| D13 | `:121` | "One wrong assumption does not make everything wrong. Name what survives." | leading | Tells the participant what survives |
| D14 | `:128` | "Your revised explanation must say something the old one did not." | leading | Novelty demand |
| D15 | `:178` | "**Your prediction was wrong.**" | neutral for a wrong label | True when the label is diamond or "same" |
| D16 | `:178`–`:179` | "**Your explanation was wrong, not your arithmetic.**" | **false**, leading | A label mix-up is not proof that the explanation was wrong |
| D17 | `:185` | "Your answer matched, but a matched answer is not proof. The harder fact is the next one." | neutral | Accurate, but sets up the contradiction with D5 |
| D18 | `:189`–`:201` | Facts 1–3 | neutral as evidence | See `scenario-evidence-review.md` for the contested-status defect |
| D19 | `:201` | "No rate is claimed here — only that the barrier is high…" | neutral | Honest, though "very slow" at `:198` is a qualitative rate |
| D20 | `:260` | "Name what was right in your first explanation and still is." | leading | Same presupposition, now blocking progress |
| D21 | `:321`–`:322` | "no model is scored against an answer key" | **false** | Contradicts D7 |

---

## 3. Recruitment, consent, script and debrief

| # | Line | Exact text (abridged) | Verdict | Reason |
| --- | --- | --- | --- | --- |
| R1 | `learner-recruitment-pack.md:45`–`:47` | "I want to find out whether the exercise can be followed… The exercise is being studied, not you as a person." | mildly leading | Puts the exercise on trial. It licenses the participant to blame the screen, which D1/D2 must distinguish from a model failure |
| R2 | `:49`–`:51` | "Then you see some information, and you answer what the exercise asks next." | neutral | No mismatch announced |
| R3 | `:53`–`:54` | "We keep every answer, including incomplete ones and ones that later look mistaken…" | mildly leading | "Later look mistaken" implies the first answer may be wrong |
| R4 | `:59`–`:60` | "Two people mark the writing… You will not receive a mark or a result." | neutral | Honest |
| R5 | `:62`–`:63` | "You can stop at any point…" | neutral | — |
| R6 | `:65`–`:66` | "With your separate permission, short quotes…" | neutral | — |
| R7 | `learner-test-protocol.md:69`–`:72` | "Your written answers will be read and marked by two people who will not know who wrote them. You will not receive a mark…" | neutral | — |
| R8 | `:75`–`:77` | "Then the exercise will show you some information and tell you what to do next." | neutral | — |
| R9 | `:81`–`:83` | "If you are unsure, write what you think and say that you are unsure. That is a complete answer." | neutral | The best line in the study, and the screen contradicts it |
| R10 | `:89`–`:91` | "What, if anything, would you change… Which parts, if any, would you keep?" | neutral | Allows no change and no survival |
| R11 | `:95` | "I will not tell you the right answer during the study…" | neutral | — |
| R12 | pack §6 | "Most people get this wrong" (forbidden) | neutral | Correct prohibition |
| R13 | pack §6 | "The exercise may be confusing" (forbidden) | neutral | Correct prohibition |
| R14 | pack §6 | "What the other scenario was, or that there was another" (forbidden) | neutral | Correct prohibition; the diamond screen breaks it |

---

## 4. Demand characteristics created by sequence and format

The line table misses effects that come from order and layout. These are separate findings.

**S1. Every participant is made to read a diagnosis prompt.** Section 3 is unlocked on commit
(`reconstruction.html:187`; `reconstruction-diamond.html:203`), not on the number being wrong. The first
sentence of section 3 asserts a failure. A participant who was right cannot skip it.

**S2. Recognition precedes production.** The `select` menu comes before the free-text diagnosis
(`reconstruction.html:79`–`:90`; `reconstruction-diamond.html:82`–`:94`). The learner picks the authors'
sentence, then explains it. D1 and D2 are scored on text written after the answer was supplied.

**S3. The order of fields forces discard before preservation.** "What the old explanation missed" comes
before "What survived" (`reconstruction.html:107`, `:110`). The layout tells the participant to find a
failure first, then a survivor.

**S4. The result gives the answer before the revision.** The ceiling and its formula appear at
`reconstruction.html:183`–`:185`; the diamond mechanism appears at `reconstruction-diamond.html:195`–`:199`.
The revision can restate the screen. D4 can then score 2 for a mechanism the participant has just read.

**S5. Bold text carries the demand.** "**Which assumption of yours was wrong?**"
(`reconstruction.html:74`), "**Your explanation was wrong, not your arithmetic.**" (`:173`),
"**Fact 3.**" (`reconstruction-diamond.html:195`). The hedge "it may stay provisional" (`:104`) is one
clause against three imperatives.

**S6. Placeholders pre-shape the answer.** "The assumption that failed was …"
(`reconstruction.html:92`; `reconstruction-diamond.html:94`) and "This part still holds: …" (`:111`;
`:117`) state the conclusion the learner is asked to reach.

**S7. Validation alerts repeat the presupposition at the point of failure.** "Name what was right in your
first explanation and still is." (`reconstruction.html:244`; `reconstruction-diamond.html:260`). A learner
who typed "nothing" is stopped and told to try again.

**S8. The record note lowers the stakes and then D7 raises them.** "No model is scored against an answer
key" (`reconstruction.html:307`) tells the participant that invention is safe. D7 penalises invention with
0 or 1. The participant is misinformed about the rule that will judge them.

---

## 5. The five signals, answered

| Signal | Present? | Evidence |
| --- | --- | --- |
| A wrong answer is expected | **Yes** | `reconstruction.html:74`, `:173`; `reconstruction-diamond.html:76`, `:182`; compulsory failed-assumption field |
| A correction is expected | **Yes** | Step titles "Diagnose" and "Rebuild"; `:75`–`:78`; `:109` |
| A particular answer is preferred | **Yes** | The intended assumption is an option at `reconstruction.html:86` and `reconstruction-diamond.html:89`–`:90`; Fact 3 supplies the mechanism |
| The participant is personally evaluated | **Mixed** | The information sheet says "not you as a person" (pack `:47`); the screen says "your explanation was wrong" (`:173`), which participants can read as a judgement of them |
| The result is predetermined | **Yes** | The group labels name which category is "a reconstruction" (`:81`, `:85`; `:84`, `:88`) |
| Particular information should be kept or discarded | **Yes** | "One wrong assumption does not make everything wrong" (`:112`); "Name what survives" (`:244`) |

**No signal is subtle.** Three of the five are stated in bold. This is not a case of wording that becomes
leading only through context.

---

## 6. What is neutral, and should be kept

Balance matters for a revision. These strings are doing their job and should not be changed in a rewrite:

1. "**These are illustrative temperatures, not the measured temperatures of any real plant.**"
   (`reconstruction.html:50`).
2. "an upper bound for a reversible engine, not an efficiency any real plant reaches" (`:183`–`:184`).
3. "You predicted lower than the ceiling allows… the result does not refute it" (`:176`–`:178`).
4. "Your number matched. A matched number is not proof…" (`:179`–`:180`).
5. "roughly 2 kJ/mol. Sources differ…" (`reconstruction-diamond.html:191`).
6. "No rate is claimed here" (`:201`).
7. The protocol's debrief, which allows "nothing" and "none" (`learner-test-protocol.md:89`–`:91`).
8. The pack's three "Never say" prohibitions (pack §6).
9. "If you are unsure, write what you think and say that you are unsure. That is a complete answer."
   (`learner-test-protocol.md:81`–`:83`).

---

## 7. Contradictions with the protocol

| # | Protocol | Participant-facing text |
| --- | --- | --- |
| N1 | "No line states or implies that the first answer is wrong" (§2) | `reconstruction.html:74`, `:173`; `reconstruction-diamond.html:76`, `:182` |
| N2 | "No line pre-announces a mismatch" (§2) | Step 3, "Something in the reasoning does not survive the result" (`:76`) |
| N3 | Debrief allows "none" (§2, `:89`–`:91`) | Survived field rejects a short answer, alert demands a survivor (`:244`; `:260`) |
| N4 | One scenario per participant; never say there was another (§7; pack §6) | "Same six steps as the engine" (`:40`) |
| N5 | The record contains the evidence text (§3) | The diamond record stores one summary line (`:304`, `:307`) |
| N6 | D7 scores against the evidence (§4) | "No model is scored against an answer key" (`reconstruction.html:307`) |
| N7 | A slip is not a reconstruction (§4, §5) | The screen argues the point at the participant, and with a hard-coded number (`:199`–`:203`) |

The full table, including the claim-status contradiction, is in `scenario-evidence-review.md` §3.

---

## 8. Proposed wording — PROPOSED, NOT APPLIED

No file was changed. These are the smallest edits that remove the defect. Where a change is already listed
in `scenario-evidence-review.md` §4, the number is given.

| # | Location | Current | Proposed |
| --- | --- | --- | --- |
| N1 | `reconstruction.html:41` | "…rebuild an explanation, not to pick one." | "…rebuild an explanation." (or make step 3 free text, which makes the sentence true) |
| N2 | `:74`; `diamond:76` | Unconditional failure statement | Generate from the branch; allow "my model was not wrong" (P1, P2) |
| N3 | `:86`; `diamond:89`–`:90` | Options that state the intended assumption | Free-text assumption; no menu of the expected answer (P3) |
| N4 | `:81`, `:85`; `diamond:84`, `:88` | "not a reconstruction" / "a reconstruction" | "arithmetic or unit mistake" / "assumption in the explanation" (P4) |
| N5 | `:110`, `:244`; `diamond:116`, `:260` | "What was right… and still is?" | "Which part, if any, still holds? Say why. 'Nothing' is a valid answer." (P5) |
| N6 | `:199`–`:203` | "would still have been 0.75" | Use the learner's committed number (P6) |
| N7 | `:307`; `diamond:321` | "No model is scored against an answer key." | "A marker scores your explanation against the evidence shown, not against a fixed wording." (P7) |
| N8 | `diamond:40` | "Same six steps as the engine." | Delete (P8) |
| N9 | pack `:45`–`:47` | "whether the exercise can be followed… the exercise is being studied" | "This is a study of how people answer one question and then revise their answer." |
| N10 | pack `:53`–`:54` | "ones that later look mistaken" | "every answer, including incomplete ones" |

---

## 9. Limits

- I read the source; I did not run the screens. The branch behaviour at `:171`–`:180` and `:178`–`:186` is
  traced from code, not observed. A five-minute browser check would confirm E6 and D5.
- Verdicts are about wording, not about measured effects on participants. No participant was run, so no
  claim is made about how many people would be influenced.
- I did not assess readability, accessibility, or translation. Those belong to the software review.
- The protocol and pack were read in v2. Earlier wording is not assessed here; the change log covers it.
- The line numbers are from the files as they stood on 12 December 2026. Any edit shifts them.
