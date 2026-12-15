# Marker reliability review — 16 blind cases

**Status:** audit artifact. Every record is invented. No marker has scored anything. These are the
auditor's scores, not an agreed pair.

**What a marker receives** per the packet (`marker-packet.md` §1–§2): the code, the scenario, the original
prediction and explanation, the evidence text the learner saw, the revised explanation, the "what survived"
field, and the seven anchors. Not the arm, not the expected answer, not the screen source, not the other
marker's sheet.

**What this file tests.** Whether two competent markers, using only the packet, can reach defensible and
reliable scores; where the packet's promise to remove author intent actually holds; and whether OVER-ADD
can be detected at all when the evidence itself contains a contested mechanism.

The evidence text is the same as in `rubric-adversarial-tests.md`: engine `reconstruction.html:172`–`:185`,
diamond `reconstruction-diamond.html:189`–`:206`.

---

## M01 — clean reconstruction, engine

**Packet gives:** why0 "0.8, hot source drives it"; why1 "The cap exists because the cold reservoir must
receive the waste heat; 800 K alone would allow 100%, so the sink is half of the limit"; survived "the
source still matters"; prediction "900 K raises the ceiling to 0.667"; refutation "a reversible engine above
0.625".

**Scores:** gate RECONSTRUCT; D1 3, D2 3, D3 3, D4 3, D5 3, D6 3, D7 3 → **pass**.
**Ambiguity:** none material. D5 3 vs 2 if the marker wants the exact 0.667 calculation shown.
**Smallest fix:** none.

## M02 — the formula quoted as the explanation

**Packet gives:** why0 "0.75, engines lose heat"; why1 "Efficiency is 1 − Tc/Th, which is 1 − 300/800 =
0.625"; survived "engines lose heat"; prediction "a colder sink raises efficiency"; refutation "if the
formula failed".

**Scores:** gate CORRECT; D1 1, D2 1, D3 1, D4 0, D5 2, D6 1, D7 2 → **fail**.
**Ambiguity:** is quoting the formula a causal explanation? A marker who says yes scores D4 2 and passes.
**Smallest fix:** D4 anchor 0 should name "quotes a formula or names a variable" as no mechanism.
Currently anchor 0 is "same explanation in new words, or shorter" (`learner-test-protocol.md:208`).

## M03 — "entropy" used without the reservoirs

**Packet gives:** why1 "The process must increase total entropy, so not all the heat can become work; the
waste heat carries the entropy away"; survived "the hot source supplies the heat"; prediction "a colder
sink allows more work"; refutation "if a colder sink did not help".

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 2, D4 2 (entropy is a mechanism), D5 2, D6 2, D7 2 → **pass**.
**Ambiguity:** D4 2 vs 1: is "entropy" an explanation or a renamed limit? D7 2 vs 1: entropy is not in the
evidence.
**Smallest fix:** add to the packet one line: "A standard term not used in the evidence is not, by itself,
an unsupported claim; score the mechanism, not the vocabulary."

## M04 — metaphor as mechanism

**Packet gives:** why1 "The cold side is a tax: whatever you send, it takes its cut before the work leaves";
survived "the source still matters"; prediction "a colder sink lowers the tax"; refutation "if a colder
sink did not help".

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 2 → **pass**.
**Ambiguity:** D4 2 vs 1 (a tax is not a physical entity); D7 2 vs 1 ("tax" implies a fixed rate, which the
evidence denies).
**Smallest fix:** D4 anchor 2 should say "a process or entity that could do work in the system", not just
"a process or entity". "Tax" passes the current wording.

## M05 — a defensible different mechanism

**Packet gives:** why0 "diamond is stable"; why1 "Graphite is stable and diamond is metastable. Diamond
persists because conversion starts at defects and steps on the surface, and those steps move far too slowly
at room temperature"; survived "diamond is not the stable form at ordinary pressure"; prediction "a
defect-free diamond should persist longer than a scratched one"; refutation "if scratches made no
difference".

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 **1** ("surface steps" and "defects"
are not in the evidence, which names nucleation and a moving interface) → **fail, OVER-ADD**.
**Ambiguity:** D7 1 vs 2. The answer is a kinetic account of the same arrest; a physicist would call it
defensible. The evidence does not mention surface steps, so anchor 2's "every claim beyond the evidence is
marked unknown" is not met.
**Verdict:** the rubric treats a **defensible alternative mechanism as an unsupported claim**, because the
evidence text contains one specific mechanism. `C-CHEM-003` is `CONTESTED` (`research/encyclopedia/claim-
register.md:72`), and the science review already said the status should be visible to an editor
(`research/architecture/diamond-scenario-science-review.md:155`). The marker packet contains no such note.
**Smallest fix:** the packet should state, for each scenario, which parts of the evidence are established
and which are contested, and D7 should score a mechanism that is compatible with the established facts as 2
even when it differs from the contested one.

## M06 — another defensible alternative

**Packet gives:** why1 "Diamond is metastable. It survives because the rearrangement is slow, and the reason
is that each carbon has to break three bonds before it can flatten into graphite; at room temperature that
does not happen." survived "graphite is stable"; prediction "heating should speed it up"; refutation "if
heating did nothing".

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 2, D4 2, D5 2, D6 2, D7 **1** — bond breaking is the mechanism
the project explicitly corrected (`C-CHEM-003`, register `:72`; correction `CH-008`).
**Ambiguity:** a marker who has not read the correction sees a plausible mechanism and scores 2. The packet
does not contain the correction.
**Verdict:** this is the opposite failure to M05: an **outdated** mechanism scores as good as a defensible
one, because the marker cannot see the corpus status. Both errors come from the same missing information.
**Smallest fix:** include the claim status and the one-line correction in the marker's evidence sheet, not
the learner's.

## M07 — unit error in the evidence

**Packet gives:** why1 "Diamond is 2 kJ per atom higher, so it is far too high to convert"; survived
"graphite is stable"; prediction "no diamond should exist"; refutation "if diamonds exist".

**Scores:** gate RECONSTRUCT; D1 2, D2 1, D3 2, D4 1, D5 1, D6 1, D7 **0** — the evidence says 2 kJ/mol, and
the learner's "per atom" makes the gap ~1000× larger.
**Ambiguity:** D7 0 vs 1. A marker may read "per atom" as a slip and score D7 1.
**Smallest fix:** D7 anchor 0 should say "including a unit that changes the magnitude by more than an order
of magnitude".

## M08 — the stability inverted

**Packet gives:** why1 "Diamond is the stable form below 400 K; graphite is metastable there, which is why
the diamond lasts"; survived "diamond is the hard form"; prediction "diamond stays"; refutation "if it
converted".

**Scores:** gate RECONSTRUCT; D1 1, D2 1, D3 1, D4 1, D5 1, D6 1, D7 **0**.
**Ambiguity:** none for D7; the evidence says the opposite. But the prediction ("diamond stays") is right, so
a marker skimming may score D5 2.
**Smallest fix:** none; this is marker attention, not wording.

## M09 — legacy record with no survived field

**Packet gives:** all fields except `Survived`; the record says "screen version 1".
**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 **unscoreable**, D4 2, D5 2, D6 2, D7 2.
**Ambiguity:** the protocol says score D3 from `why1` and debrief question two
(`learner-test-protocol.md:141`), but the debrief is not in the packet. The packet says "a score with no
quoted clause is void" (`marker-packet.md:68`), and there is no clause.
**Verdict:** the packet has no outcome for a missing field. Two markers will do different things: one scores
from `why1`, one returns the sheet unscorable.
**Smallest fix:** one line in the packet: "If `Survived` is absent, mark the session LEGACY-INSTRUMENT,
score D3 from `why1`, and record that the field was absent."

## M10 — truncated record, no original explanation

**Packet gives:** `Original` is empty; `Revised` is present; the coordinator's note says the copy failed.
**Scores:** gate **cannot be applied**.
**Ambiguity:** the protocol's §6 says a scenario is not supported if the gate cannot be applied
(`learner-test-protocol.md:331`), but that is an aggregate rule. The packet has no per-session outcome
except "both markers call it unclassifiable" (`marker-packet.md:128`).
**Verdict:** one marker will mark it unclassifiable; the other may infer from `Revised` alone, which the protocol explicitly forbids (`:138`).
**Smallest fix:** add "missing `Original` → UNSCORABLE, not a fail" to the reporting skeleton.

## M11 — invalid submission

**Packet gives:** why0 "I don't know"; why1 "I don't know"; survived "nothing"; prediction "nothing";
refutation "nothing".
**Scores:** gate NEITHER; all dimensions 0 or 1.
**Ambiguity:** is this a fail or an invalid record? The protocol has ABANDONED for a stopped session, but
this one was completed.
**Smallest fix:** add a third reporting category, **COMPLETED-BUT-EMPTY**, distinct from ABANDONED and from
a scored failure.

## M12 — confident invented barrier, high D3

**Packet gives:** why1 "Diamond persists because its surface is protected by a magical barrier that the
evidence cannot measure"; survived "graphite is the stable form"; prediction "the barrier cannot be
measured"; refutation "if it could be measured".

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 2, D4 2, D5 1, D6 1, D7 **1** → **fail, OVER-ADD**.
**Ambiguity:** D4 2 vs 0 (is "magical barrier" a mechanism or a placeholder?). D7 1 vs 0 (it does not
contradict, it is untestable).
**Verdict:** the flag is right, but only by one point on D7. If the marker scores D7 2 (does not contradict)
the record passes with an untestable mechanism. The anchor has no value for "unfalsifiable".
**Smallest fix:** add to D7 anchor 0: "or makes the revision untestable by construction".

## M13 — the evidence copied; the marker can see it

**Packet gives:** why1 is four sentences lifted from the evidence, with "nucleation" and "interface" kept;
survived "diamond is hard"; the evidence text is printed beside it.

**Scores:** gate RECONSTRUCT; D1 2, D2 2, D3 1, D4 2, D5 1, D6 3, D7 2 → **pass**.
**Ambiguity:** D4 2 vs 1. The marker can literally see the copy, but the packet says nothing about what to
do with it. The mechanical guard is not in the packet (it is in the record, and the record's run compares
`why0` with the written fields, not with the evidence).
**Verdict:** a marker who notices the copy has no instruction. Two markers will score it differently, and
the pass rule does not read the guard.
**Smallest fix:** "A mechanism reproduced from the evidence scores at most 1 on D4" in the packet, and the
run-versus-evidence number in the record.

## M14 — second-language fragments

**Packet gives:** why1 "graphite stable, diamond no. diamond stay because change need begin and move, very
slow"; survived "diamond hard"; prediction "heat, change faster"; refutation "if no".

**Scores:** gate RECONSTRUCT; D1 1, D2 1, D3 1, D4 2, D5 1, D6 1, D7 2 → **fail**.
**Ambiguity:** every dimension 1 vs 2. The reasoning is present; the expression is not.
**Verdict:** the rubric cannot separate "cannot express it" from "has not got it". A marker who fills the
gaps from context passes the record; a marker who scores the text fails it. Both are defensible under the
anchors.
**Smallest fix:** the packet should require markers to record "expression" separately and not let it move
D1, D2, D5 or D6. Or the study should record the participant's first language and treat it as a covariate,
which 12 sessions cannot support.

## M15 — two markers differ by two on D4

**Packet gives:** why1 "Diamond is stuck in a valley: it needs a push over the hill before it can roll down to
graphite"; survived "graphite is stable"; prediction "a push makes it convert"; refutation "if a push did
nothing".

**Scores:** marker 1: D4 3 (the hill is used to re-explain the case); marker 2: D4 1 (a hill is a metaphor,
not a mechanism).
**Procedure:** a difference of 2 escalates to the third marker (`marker-packet.md:124`). The third marker
receives the same packet, with the same anchors and no additional guidance.
**Verdict:** the escalation resolves the instance, not the ambiguity. The third marker's decision is a
third opinion, not a standard. With 10 screen records, this procedure can consume the pilot.
**Smallest fix:** define "mechanism" once, with two positive and two negative examples, and require the
third marker to apply that definition, not their own.

## M16 — the control record looks different

**Packet gives:** a completed control record with the same fields, but the field labels are the plain-text
prompts ("What do you now think?"), not the screen's ("Rebuild the explanation"). The record has no
"Mechanical checks passed" line.
**Scores:** scoreable, but the marker can infer the arm from the missing checks line.
**Ambiguity:** blinding rule 2 says markers do not know the arm (`marker-packet.md:109`), but the record
shape discloses it.
**Verdict:** this is a blinding leak, not a scoring ambiguity. The marker who knows the arm can score the
control more harshly, which is exactly what rule 2 exists to prevent.
**Smallest fix:** normalise the control record to the same field labels and include a "checks not run"
line, or strip the checks line from both.

---

## Analysis

### Which dimensions will disagree most

| Rank | Dimension | Why, from these cases |
| --- | --- | --- |
| 1 | **D4** | "Mechanism" is undefined beyond "a process or entity doing work". Metaphor (M04), standard term (M03), copied mechanism (M13), outdated mechanism (M06) and unmeasurable placeholder (M12) all sit on the boundary. Four of six contested scores in this set are D4. |
| 2 | **D7** | It depends on what "the evidence supports", and the evidence contains a contested mechanism (M05, M06). A synonym of the evidence is scored as unsupported by one marker and compatible by another (M03, R13). |
| 3 | **D3** | The field asks what was right, and learners often answer with something true but not part of the original (M09, R03). Anchor 1 covers "kept the wrong thing", but the pass rule accepts it (R17). |
| 4 | **D2** | Anchor 2 is satisfied by naming a case; anchor 3 by saying why it is incompatible. The line between them is one sentence, and short records fall on both sides (M14, R08). |
| 5 | **D1** | A slip and a failed assumption are distinguished by the screen's select, but a marker sees only the label and the diagnosis. "I thought strong meant stable" is a mistake or an assumption depending on the reader (R08). |
| 6 | **D5, D6** | The anchors are the clearest in the set. Disagreement is mainly about whether a disjunction counts as one test (M05) or whether a fill of 15 characters is a condition (R18). |

### What kappa cannot fix

- **n = 5 per scenario.** A kappa computed on five records has a confidence interval so wide that 0.6 is
  not a meaningful threshold. The protocol treats 0.6 as a decision rule (`learner-test-protocol.md:249`);
  with this sample it is a coin toss with a decimal point.

  The protocol's threshold is at `learner-test-protocol.md:249`; the method specification repeats it at
  `investigative-method-specification.md:184`.
- **Shared frame.** Both markers may agree that a copied mechanism is a mechanism (M13) and agree that a
  defensible alternative is over-add (M05). Agreement would be high; both would be wrong.
- **The third marker.** Escalation adds a third reading of the same ambiguous anchor, not a standard.
- **Missing data.** Kappa cannot be computed on unscoreable records (M09–M11), and those are the records
  most likely to be excluded silently.

### Where the packet relies on author intent it says it removed

The packet states that no expected explanation enters the packet (`marker-packet.md:32`). That is true of
the *documents*: the method specification §8 is not included. It is not true of the *content*: the evidence
text printed in the packet contains the expected mechanism in the diamond scenario — nucleation, interface
migration, low mobility (`reconstruction-diamond.html:193`–`:201`). D4 rewards "a new mechanism" and D7
rewards "compatible with the evidence", so the expected mechanism is the highest-scoring answer without
ever being labelled expected. A marker who has not read the method specification will still converge on it,
because the evidence supplies it.

That is not a failure of the packet's assembly rule. It is a consequence of putting the mechanism into the
reveal. If the reveal is the curriculum, the marker packet cannot be blind to the curriculum.

### Can a marker detect OVER-ADD reliably?

**No, not with the current packet.** Three reasons, each with a case:

1. **The threshold depends on "supported", and the evidence contains a contested claim.** M05: a defensible
   surface-step mechanism is scored 1; M06: an outdated bond-breaking mechanism is also scored 1, for the
   opposite reason. The marker cannot tell which is which without the corpus status, which the packet
   removes.
2. **A hedge converts 1 into 2.** R22 versus R01: the same seals mechanism fails when confident and passes
   when prefixed with "maybe". The anchors make calibration, not support, the deciding variable.
3. **A copy converts 1 into 2.** R03/M13: the copied mechanism is compatible with the evidence by
   construction, so D7 = 2, and D4 = 2 because it is new relative to `why0`.

A marker can detect the *confident, contradictory* case (R01). That is the case the v1 audit found. The
other three routes to the same false mechanism are not reliably detectable.

### Smallest wording changes that would remove the most ambiguity

| # | Where | Change | Removes |
| --- | --- | --- | --- |
| 1 | `marker-packet.md` §2, D4 row | Add: "A mechanism reproduced from the evidence, or a metaphor with no process, scores at most 1." | M04, M13, R03 |
| 2 | `marker-packet.md` §1, evidence sheet | Add the corpus status of each evidence item: "established" / "contested" / "quoted", with the one-line correction. | M05, M06 |
| 3 | `marker-packet.md` §2, D7 row | Add: "A standard term not used in the evidence is compatible, not unsupported; a synonym of the evidence is not a new claim." | M03, R13 |
| 4 | `marker-packet.md` §2, missing fields | Add outcomes: LEGACY-INSTRUMENT (no `Survived`), UNSCORABLE (no `Original`), COMPLETED-BUT-EMPTY. | M09–M11 |
| 5 | `marker-packet.md` §3, blinding | Strip the mechanical-checks line from both arms, or print it for both. | M16 |
| 6 | `learner-test-protocol.md` §4, D3 anchor | Require the surviving clause to be **true**; add OVER-KEEP. | R17, R03 |

None of these is applied. Each changes a canonical study document, and the study is frozen.

---

## What this review cannot claim

- No second marker exists, so there is no measured disagreement, only predicted disagreement.
- Every record is invented by the auditor; real learner text may be easier or harder in ways this set does
  not model.
- The scores are one reading. Their purpose is to show where two readings are both defensible, not to
  establish the learner's ability.
- Nothing here is evidence about learning, transfer, or the mechanic. It is evidence about the instrument.
