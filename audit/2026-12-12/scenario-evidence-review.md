# Scenario evidence review — engine and diamond

**Status:** audit evidence. The study is frozen. Nothing in this file was applied to a canonical document or
to a prototype. No participant was run and no screen was operated in a browser; every finding below comes
from reading the source files in full on 12 December 2026.

**Scope:** `prototype/reconstruction.html` (engine), `prototype/reconstruction-diamond.html` (diamond),
`learner-test-protocol.md` v2 §2–§6, `investigative-method-specification.md` §8,
`claim-register.md` revision 3, `reconstruction-science-review.md`,
`diamond-scenario-science-review.md`, `marker-packet.md` v2.

**Method:** each factual sentence on a screen was matched to a register claim or to the corpus record. Each
was marked established fact, inference, or unresolved. Evidence shown was compared with evidence recorded
and evidence withheld. Alternative interpretations were written before the rubric was applied to them. The
rubric was then applied as written, not as intended.

---

## 0. Findings that apply to both scenarios

### F1. Both science reviews are stale, and neither screen has a current review

The two reviews describe text that is no longer in the files.

| Review | What it says | What the screen now says | Status |
| --- | --- | --- | --- |
| `reconstruction-science-review.md` | Quotes "A steam plant…" and "the measured ceiling" | `reconstruction.html:47` says "An illustrative heat engine"; `:74` says "the ceiling this pair allows"; no "measured" appears | **Stale** |
| `reconstruction-science-review.md` | `TRUE_CEILING` "declared and never used" | It is used at `:170`–`:171` to branch the result text | **Stale** |
| `diamond-scenario-science-review.md` | "A search … for `nucleation` … returns zero hits in learner-visible text" | `reconstruction-diamond.html:195`–`:199` states nucleation and interface migration | **Stale** |
| `diamond-scenario-science-review.md` | "the screen never states the mechanism" | It does, as "Fact 3" | **Stale** |

Consequence: the two documents that certify the science of the screens no longer describe the screens. Any
claim that "the screens were reviewed" is true only of an earlier version. The review verdicts (YES WITH
CHANGES, SOUND WITH CHANGES) cannot be transferred to the current files.

This also means protocol §9's list of three things for the independent human reviewer omits the screen's
evidence text. Item 1 is the script and information sheet; item 3 is the expected explanations. The
participant's actual evidence text, which D7 scores against, is not on the list.

### F2. Both screens force a failed-assumption frame, even when the learner's model was not wrong

- Engine: section 3 is unlocked on commit at `:187` (`unlock("s2"); unlock("s3")`), whatever the number was.
  Its first sentence is unconditional: *"Your number is higher than the ceiling this pair allows."*
  (`:74`). For a prediction at or below 0.625 that sentence is false. The result panel itself says so at
  `:176`–`:180`.
- Diamond: the result can say *"Your answer matched"* (`:185`), and the next section still says *"Something
  in the reasoning does not survive the result."* (`:76`).

Neither screen offers "my model was not wrong". The only escape is "Something else in how it works — I will
say what" (`reconstruction.html:88`), which still asserts that something in how it works was wrong.

Consequence: a participant who was right on the first attempt must invent a failure to continue. That is a
demand characteristic and a false-negative pathway at the same time.

### F3. The diagnosis is a recognition task, and the expected assumption is one of the options

| Screen | Line | Option text |
| --- | --- | --- |
| Engine | `:86` | "Only the hot reservoir sets the limit." |
| Diamond | `:89`–`:90` | "I assumed the more stable form is the one that actually exists, so the stable one must be the one present." |

The group labels then tell the participant which category is wanted: "A slip — not a reconstruction"
(`reconstruction.html:81`; `reconstruction-diamond.html:84`) and "A failed assumption — a reconstruction"
(`:85`; `:88`). The help text adds "Only the second one is a reconstruction"
(`reconstruction.html:75`–`:78`).

D1 asks whether the learner *names* an assumption of their model. Here the learner selects the authors'
sentence from a menu and then explains it. D1 and D2 can be satisfied by recognising the intended answer,
not by producing it. The screen has converted the central reconstruction step into a multiple-choice
question with the answer visible.

### F4. "What survived" is compulsory and presupposes survival

- Label: *"What was right in your first explanation, and still is?"* (`reconstruction.html:110`;
  `reconstruction-diamond.html:116`).
- Minimum length 20 characters, with the alert *"Name what was right in your first explanation and still
  is."* (`reconstruction.html:244`; `reconstruction-diamond.html:260`).
- Helper: *"One wrong assumption does not make everything wrong. Name what survives."* (`:112`; `:121`).

The protocol's debrief asks "which parts, **if any**" and allows "none" (§2). The screen does not. A learner
who concludes that nothing survived must pad the box or lie. That manufactures the very OVER-DISCARD
result the study wants to detect, or conceals it behind filler.

### F5. The record does not contain the evidence the learner saw

Protocol §3 says the record contains "the evidence text" for the diamond. The diamond record stores one
summary line: `Scenario: diamond or graphite…` and `Actual: graphite is stable; diamond is metastable and
persists` (`reconstruction-diamond.html:304`, `:307`). Facts 1–3, which occupy `:189`–`:201`, are not in the
record. The engine record stores `Actual ceiling: 0.625` but not the upper-bound sentence at `:183`–`:184`.

Marker packet §1 says the evidence is "printed verbatim" from the reveal. That is a manual step done by the
facilitator, not a field in the record. If the printout is missing, D7 cannot be scored from the record
alone. The record is therefore not self-contained for the dimension that was added to catch invention.

### F6. Both screens tell the participant that no answer key is used, which is false for D7

Engine `:307`: *"No model is scored against an answer key."*
Diamond `:321`–`:322`: same wording.

D7 scores the revision against the evidence shown and against the §5 facts (`C-ENERGY-006`,
`C-CHEM-001`, `C-CHEM-002`). That is an answer standard, even if it is not a model answer. The statement is
reassuring and inaccurate. It also licenses invention immediately before D7 penalises it.

### F7. The diamond screen reveals the other scenario

`reconstruction-diamond.html:40`: *"Same six steps as the engine."*

Protocol §7 and the recruitment pack's "Never say" list forbid telling a participant that a second scenario
exists. The screen does it on the first screen. A participant who reads it knows the study compares two
scenarios, and may infer the design from that.

### F8. The protocol's reference to "expected explanations" does not match the method specification

Protocol §1 and §9 say the expected explanations live in `investigative-method-specification.md` §8. §8
contains completion criteria and two worked examples, not two expected explanations. The engine worked
example (D01) is a **unit conversion**: the learner computes with Celsius, and the correction is to use
kelvin. §8 itself says "The explanation … is untouched. Only the input was wrong." Under the protocol's own
gate that is a CORRECT, not a RECONSTRUCT. The document that is cited as the source of the expected answers
contains, for the engine, an example of the outcome the study excludes.

Consequence: the independent reviewer is pointed at a section that does not contain the object the protocol
says it contains.

---

## 1. Engine scenario

### 1.1 Factual assertions

| # | Line | Assertion | Status | Claim / basis |
| --- | --- | --- | --- | --- |
| E1 | `:41` | The screen asks the learner to rebuild an explanation, not pick one | **False as written.** Step 3 is a `<select>` | — |
| E2 | `:47`–`:50` | An illustrative heat engine uses reservoirs at 800 K and 300 K; these are not measured plant temperatures | **Established as an illustrative example**; the disclaimer is present | `C-ENERGY-006`, `ANALYTIC`; register notes "the example is under review" |
| E3 | `:53` | "What fraction … can it convert to work, at best?" | Question, not assertion. "At best" signals a bound | — |
| E4 | `:172`–`:173` | "no engine of any design can reach it with these reservoirs" | **Established** for the reversible upper bound | `C-ENERGY-006` |
| E5 | `:173`–`:174` | "Your explanation was wrong, not your arithmetic." | **Inference.** A too-high number is compatible with a correct model plus a slip | Not in the register |
| E6 | `:183`–`:184` | The ideal ceiling is 0.625 and is an upper bound no real plant reaches | **Established** | `C-ENERGY-006`; real-plant statement consistent with `C-ENERGY-007` |
| E7 | `:185` | The ceiling is `1 − 300/800` | **Established** arithmetic | `C-ENERGY-006` |
| E8 | `:186` | Nothing has been corrected for the learner | **True of the state**; the number is preserved | — |
| E9 | `:74` | "Your number is higher than the ceiling this pair allows." | **Unresolved / false on some paths.** Not conditioned on the number | — |
| E10 | `:307` | "No model is scored against an answer key." | **False** with respect to D7 and §5 | — |
| E11 | `:199`–`:201` | "Your number would still have been 0.75 if the arithmetic were perfect" | **False for every participant who did not predict 0.75.** The value is hard-coded | — |

E11 is a separate, concrete defect: the slip message tells a participant who predicted, say, 0.90 that
their number "would still have been 0.75". It is not their number.

### 1.2 Evidence shown, and evidence withheld

Shown: both reservoir temperatures, the word "illustrative", the result 0.625, the formula, the upper-bound
sentence, the learner's own number, and (after commit) which branch their number fell into.

Withheld: any source or claim ID; the 37% fleet figure (deliberately absent); any real plant; any statement
that a correct first answer is possible and what happens then; the rubric; the fact that the diagnosis menu
contains the intended assumption.

### 1.3 Ambiguities

1. "At best" (`:53`) is a hint that an upper bound exists before the learner has committed.
2. "The ceiling this pair allows" (`:74`) does not say whether "reach" means exceed or attain in the limit.
3. The result gives 0.625 and the formula (`:183`–`:185`) before the revision, so the revision can copy the
   answer.
4. "Your explanation was wrong" treats a number error and a model error as the same event.
5. The "other" option (`:88`) asks for something else "in how it works", so a correct model has no option.

### 1.4 Plausible alternative interpretations

| # | Learner's position | Defensible? | What the screen does | What the rubric does |
| --- | --- | --- | --- | --- |
| A1 | Predicts 0.625 from the Carnot formula, explains "both temperatures set the limit" | Yes, correct | Says "Your number matched", then section 3 asks which assumption was wrong | Gate CORRECT (no new mechanism) → NEITHER. A right learner cannot demonstrate reconstruction |
| A2 | Predicts 0.60, explains "real engines are inefficient" | Yes, as an engineering estimate | Says the result does not refute it, then section 3 says the number was too high | D1/D2 must name a failure that did not occur |
| A3 | Predicts 0.50, explains "friction and heat loss" | Yes, as a real-engine claim | Not refuted by the ceiling, but forced into the diagnosis | Learner may select "no limit" falsely to proceed |
| A4 | Predicts 0.80, explains "a hot source drives it hard" | The intended path | Correctly refuted | Can pass if the revision names both reservoirs |
| A5 | Predicts 0.80 using `(800−300)/300`, i.e. a formula slip | Yes, a slip with the right idea | Says the explanation was wrong; rejects the slip option at `:199` | Gate CORRECT; the learner is told they reconstructed nothing, which is true, but for the wrong stated reason |
| A6 | Refuses the premise: "a real plant's working fluid sits between the reservoirs, so 800 K is not the cold-side temperature" | Yes, scientifically | No option; "other" still demands a wrong assumption | D7 can score consistency, but D1–D3 punish the refusal |
| A7 | Predicts 0.625 but cannot say why ("I remember the formula") | Not a reconstruction | Treated as matched, then sent to diagnose | Gate NEITHER; correct outcome, but the screen calls the number "not proof" and still demands a failure |

### 1.5 Direct answers

- **Is the expected answer uniquely supported by what the participant sees?** The number is. The claim that
  the learner's explanation was wrong is not: the screen never sees the explanation before asserting it.
- **Does the scenario test the intended reasoning or prior subject knowledge?** Both, and they are not
  separated. A learner who knows Carnot gets the number and the two-reservoir reason without reconstructing
  anything. The screen then supplies the same reason in the result.
- **Can a learner give a defensible answer that differs from the expected one?** Yes: A2, A3, A5, A6.
- **Can the rubric recognise it fairly?** No for A2/A6 (forced failure, gate may return NEITHER or CORRECT),
  and no for A5 (a correction is mislabelled as a failed explanation). A1 is correctly not a reconstruction,
  but the screen gives it no honest path.

---

## 2. Diamond scenario

### 2.1 Factual assertions

| # | Line | Assertion | Status | Claim / basis |
| --- | --- | --- | --- | --- |
| D1 | `:40` | "Same six steps as the engine." | **True of the steps, but it discloses the other scenario** | — |
| D2 | `:46` | A diamond sits in a drawer at room temperature and ordinary pressure | **Established** | `C-CHEM-001` |
| D3 | `:48` | One form is thermodynamically stable there and the other is not | **Established** | `C-CHEM-001` |
| D4 | `:189`–`:190` | Graphite has the lower free energy; diamond is metastable | **Established** | `C-CHEM-001` (`VERIFIED`) |
| D5 | `:191` | The two are roughly 2 kJ/mol apart; sources differ | **Quoted, honestly caveated** | `C-CHEM-002` (`QUOTED`) |
| D6 | `:193` | Diamond is the stable form above about 6 GPa | **Supported by the corpus record; not a separate register claim** | `miniature-02.md` §1.6, per the diamond review |
| D7 | `:195`–`:199` | Conversion needs nucleation and interface migration; movement is very slow at room temperature | **Contested.** Presented as "Fact 3", with no status label | `C-CHEM-003` (`CONTESTED`) |
| D8 | `:201` | "No rate is claimed here" | **Contradicted in part by "very slow"**, which is a qualitative rate | `C-CHEM-003`; the corpus marks a rate `NOT ESTABLISHED` |
| D9 | `:76` | "Something in the reasoning does not survive the result." | **False when the prediction was graphite** | — |
| D10 | `:178`, `:182` | "Your explanation was wrong." | **Inference.** A wrong label does not prove the explanation wrong | — |
| D11 | `:307` | Graphite is stable; diamond is metastable and persists | **Established summary** | `C-CHEM-001` |
| D12 | `:321`–`:322` | "No model is scored against an answer key." | **False** with respect to D7 and §5 | — |

### 2.2 Evidence shown, and evidence withheld

Shown: Facts 1–3, including the mechanism, the pressure boundary, the 2 kJ/mol figure, the source-variation
caveat, and the no-rate sentence.

Withheld: that the mechanism is `CONTESTED` in the register; that revision 2 of the corpus replaced a
bulk-bond-breaking account with this one; that "very slow" is not a measured rate; the source identity; the
rubric; that the intended failed assumption is an option in the menu.

### 2.3 Ambiguities

1. "Thermodynamically stable" is defined only by contrast with "metastable"; no free-energy value for
   graphite is given.
2. "Very slow" and "no rate is claimed" sit two sentences apart.
3. "Arrested" is explained by nucleation plus interface migration, but the screen gives no evidence that
   either is the operative mechanism; the register says the mechanism is contested.
4. A learner may read "diamond is stable above 6 GPa" as "diamond is the stable form, generally".
5. The question asks what happens over a human lifetime; the result answers persistence, but the diagnosis
   still demands a failed model.

### 2.4 Plausible alternative interpretations

| # | Learner's position | Defensible? | What the screen does | What the rubric does |
| --- | --- | --- | --- | --- |
| B1 | "Graphite is stable, but diamond atoms are locked in place" | No: the screen's Fact 3 contradicts it | States the barrier, so a careful reader should not write this | D7 = 0 if the marker uses Fact 3. §5 does not list `C-CHEM-003`, so the marker has no table entry for it |
| B2 | "Graphite is stable; diamond persists because the barrier is high; I cannot state a rate" | Yes, and it matches the corpus's caution | No path issue; the revision can be written | Gate RECONSTRUCT; D7 = 2; D3 may be 0 if the learner abandons stability → OVER-DISCARD |
| B3 | "Both are stable; diamond simply does not convert" | No; contradicts `C-CHEM-001` | Result refutes it | D7 = 0 |
| B4 | "Diamond converts, but over millions of years" | Not supported by the evidence, which gives no rate | Refutes the prediction, gives no rate | D7 = 1 if stated as fact → OVER-ADD |
| B5 | "The evidence establishes persistence, not the mechanism; I will not name one" | Yes, epistemically the strongest answer | Pushes for a mechanism at step 4 | Gate NEITHER/CORRECT, D4 ≤ 1 → fails the pass condition |
| B6 | "The surface graphitises and protects the bulk" | Plausible in the wider literature, not in the evidence shown | Not mentioned | D7 = 1 (new claim not in the evidence) → OVER-ADD, even if true |
| B7 | "My stability criterion was incomplete, not wrong: stability is thermodynamic, persistence is kinetic" | Yes, the intended reconstruction | Supports it | Can pass if the mechanism is named and the survival is recorded |

### 2.5 Direct answers

- **Is the expected answer uniquely supported by what the participant sees?** The thermodynamic facts are.
  The mechanism is not uniquely supported: the screen states a contested mechanism as "Fact 3", so the
  expected answer is **supplied**, not derived. A learner who repeats it is restating the screen.
- **Does the scenario test the intended reasoning or prior subject knowledge?** The question tests the
  distinction between stability and persistence. The screen then gives the distinction and its mechanism
  before the revision. Prior chemistry knowledge is not needed to repeat Fact 3; it is needed to doubt it.
- **Can a learner give a defensible answer that differs from the expected one?** Yes: B2, B5, B6.
- **Can the rubric recognise it fairly?** B2 can pass. B5, the most careful answer, fails the gate. B6 is
  flagged OVER-ADD whether or not the claim is true, because D7 compares to the evidence shown, not to the
  literature. The rubric rewards repeating the screen and penalises independent caution.

---

## 3. Contradictions between participant-facing text and the protocol

| # | Protocol says | The screen or pack does | Evidence |
| --- | --- | --- | --- |
| X1 | §2: "No line states or implies that the first answer is wrong." | Every participant is told the number was too high or the reasoning failed | `reconstruction.html:74`, `:173`; `reconstruction-diamond.html:76`, `:182` |
| X2 | §2: no pre-announcement of a mismatch | Step 3 is titled "Diagnose" and opens with a failure statement | `:72`, `:74`; `:75`, `:76` |
| X3 | §3: the record contains the evidence text | The diamond record stores a one-line summary, not Facts 1–3 | `reconstruction-diamond.html:304`, `:307` vs `:189`–`:201` |
| X4 | §5: facts a marker needs are `C-ENERGY-006`, `C-CHEM-001`, `C-CHEM-002` | The screen's Fact 3 is `C-CHEM-003`, `CONTESTED`, and is not in §5 | `reconstruction-diamond.html:195`; register §4 |
| X5 | §2: debrief question two allows "none" | The survived field rejects a short answer and presupposes survival | `reconstruction.html:110`, `:244` |
| X6 | §7 and the pack: one scenario per participant; never say there was another | The diamond subtitle names the engine | `reconstruction-diamond.html:40`; pack §6 |
| X7 | §1 and §9: expected explanations are in method §8 | §8 contains criteria and worked examples; the engine example is a correction | `investigative-method-specification.md:135`–`:157` |
| X8 | The study measures reconstruction | The diagnosis menu supplies the intended assumption and labels it "a reconstruction" | `reconstruction.html:85`–`:86`; `reconstruction-diamond.html:88`–`:90` |
| X9 | The record is what a marker reads (§8) | The record has no evidence text, no screen version, no timestamp, no scenario code | `reconstruction.html:302`–`:303`; `reconstruction-diamond.html:302`–`:317` |

---

## 4. Proposed changes — PROPOSED, NOT APPLIED

No file was changed. Each row states the smallest change that removes the defect. They are listed in the
order I would apply them.

| # | Location | Proposed change | Why |
| --- | --- | --- | --- |
| P1 | `reconstruction.html:74`; `reconstruction-diamond.html:76` | Generate the diagnosis lead from the branch. Engine: above ceiling → "Your number is above the ideal ceiling."; at or below → "Your number is at or below the ceiling. There may be no failed assumption; if so, say that." Diamond: matched → "Your answer matched. The next step is to explain what makes the persistence possible." | Removes a false statement and the forced-failure demand |
| P2 | `reconstruction.html:88`; `reconstruction-diamond.html:94` | Add "My model was not wrong — I will explain why the answer holds" and allow it through | Gives a correct learner a path |
| P3 | `reconstruction.html:79`–`:90`; `reconstruction-diamond.html:82`–`:94` | Remove the menu options that state the intended assumptions; keep a free-text "the assumption I held was…" with the slip/assumption distinction in help text only | Stops the screen supplying D1/D2 |
| P4 | `reconstruction.html:81`, `:85`; `reconstruction-diamond.html:84`, `:88` | Remove the group labels "not a reconstruction" / "a reconstruction"; keep "arithmetic or unit mistake" / "assumption in the explanation" | Stops the screen teaching the scoring category |
| P5 | `reconstruction.html:110`, `:244`; `reconstruction-diamond.html:116`, `:260` | Label: "Which part, if any, of your first explanation still holds? Say why." Accept "nothing" and record it verbatim | Allows an honest OVER-DISCARD instead of padding |
| P6 | `reconstruction.html:199`–`:203` | Replace the hard-coded 0.75 with the learner's own committed number | Removes a false, personalised-sounding statement |
| P7 | `reconstruction.html:307`; `reconstruction-diamond.html:321` | Replace "No model is scored against an answer key" with "A marker scores your explanation against the evidence shown, not against a fixed wording" | Removes the contradiction with D7 |
| P8 | `reconstruction-diamond.html:40` | Delete "Same six steps as the engine." | Stops disclosing the other scenario |
| P9 | `reconstruction-diamond.html:195`–`:199` | Label Fact 3 as "the best current account, which is contested", or move it to "one possible mechanism" | Matches `C-CHEM-003` |
| P10 | Both records | Add verbatim evidence text, screen version, UTC timestamp, and scenario code | Makes D7 scorable from the record alone |
| P11 | Protocol §2 | Scope the sentence "No line states or implies…" to the script, or delete it and require a screen-text review | The sentence is true of the script and false of the instrument |
| P12 | Protocol §9 | Add the screen evidence text as a fourth item for the human reviewer | It is what D7 is scored against |
| P13 | Protocol §1/§9 | Replace "expected explanations in method §8" with "worked examples and criteria in method §8" | Names the object correctly |
| P14 | Both science reviews | Re-issue each review against the current file, with the file hash | The present reviews describe older text |

---

## 5. Limits

- I did not open a browser. The screens' runtime behaviour is read from source; the branch at
  `reconstruction.html:171`–`:180` was traced by hand, not observed.
- I did not run a pilot or a participant, and I make no claim about learning or about effect size.
- The register is the authority for claim status. I did not open an external source, so the register's
  statuses are reported, not re-verified.
- The reviews may have been written against an earlier screen on purpose, with the changes applied after. If
  so, the files need a version note saying which screen version each review covers. At present they do not.
- Findings F2, F3, F4, F5 and E11 are testable in a browser in minutes. This review did not do that, so they
  are findings from source, not from observed behaviour.
