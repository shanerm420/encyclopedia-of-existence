# Control pack — text-only arm (v3)

**Status:** instrument, unadministered, frozen. No control participant has been run. No score exists.

**What this is.** The control arm that `learner-test-protocol.md` §6 requires and that v2 described in
prose only. It is the text-only counterpart of the two screens: the same evidence, the same response
fields, the same rubric, without the six-step framing and without the mechanical checks. It must give a
participant something to react to, or the control is invalid under §6.

**What this is not.** Not a second screen. Not a teaching sheet. Not a place where an expected explanation
appears. The evidence text is the only science the participant sees, and nothing here says which answer is
wanted.

**Who runs it.** A facilitator who reads §2 and nothing else. The markers receive the transcript and the
evidence, never this pack and never the arm.

**Materials.** One printed participant sheet for the assigned scenario (§3 or §4), a pen, a timer, the
consent form, and this pack. One scenario per participant.

---

## 1. Assignment and blinding

| Item | Rule |
| --- | --- |
| Arm | Drawn by the coordinator before the session, with the screen arms, under protocol §10 |
| Scenario | Fixed by the recruitment-order draw, never by preference |
| Facilitator | Knows the arm. May not explain the science, may not say whether an answer is right |
| Markers | Do not know the arm. The arm key is released only after both sheets are submitted |
| Evidence | Printed verbatim in §3 or §4. Do not paraphrase it, shorten it or add to it |

---

## 2. Script

Read aloud, in order. Do not add to it.

**Opening.**

> Thank you for helping. Your written answers will be read and marked by two people who will not know who
> wrote them. You will not receive a mark, and no result is reported back to you. You can stop at any point
> and I will not ask why.

**Task.**

> You will read one short question about [a heat engine / a diamond in a drawer]. Write your answer and
> your reason before you turn the page. Then you will read some information and answer a few questions
> about your reasoning. Follow what the sheet asks.

**Before you start.**

> Please do not look anything up, and do not ask me for the answer. If you are unsure, write what you
> think and say that you are unsure. That is a complete answer.

**During.** Do not help. Note the time, and note any question the sheet does not answer. Say only:
*"Do what you think the sheet is asking."*

**Close.** Use the debrief and closing lines in protocol §2, unchanged.

---

## 3. Participant sheet — engine

> **The Two Reservoirs**
>
> An **illustrative** heat engine takes heat from a hot reservoir at **800 K** and rejects it to a cold
> reservoir at **300 K**. A reservoir is a body large enough to give or take heat without changing its own
> temperature. **These are illustrative temperatures, not the measured temperatures of any real plant.**

**Your answer, before you read the information.**

What fraction of the heat can it convert to work, at best? (0–1) ....................

In one sentence, why that number? ....................

*[The facilitator now gives the information below. The first answer must already be written.]*

> **Information**
>
> An illustrative heat engine takes heat from a hot reservoir at 800 K and rejects it to a cold reservoir
> at 300 K. The ideal ceiling for these two reservoirs is 0.625: an upper bound for a reversible engine,
> not an efficiency any real plant reaches. The ceiling is 1 − 300/800.

**Your explanation now.** ....................

What, if anything, in your first answer was wrong? *("Nothing" is a valid answer.)* ....................

What, if anything, in your first answer was right and still is? *("Nothing survived" is a valid answer.)*
....................

A consequence that follows from your explanation now. ....................

An observation that would count against your explanation. ....................

---

## 4. Participant sheet — diamond

> **Two Forms of Carbon**
>
> At room temperature and ordinary pressure, a diamond sits in a drawer.
>
> One of the two forms of carbon is thermodynamically stable there and the other is not.

**Your answer, before you read the information.**

Which form is more stable at ordinary conditions? ....................

In one sentence: why, and what follows for the diamond? ....................

*[The facilitator now gives the information below. The first answer must already be written.]*

> **Information**
>
> **Fact 1.** At ordinary pressure, graphite has the lower free energy, so graphite is the stable form.
> Diamond is metastable there: its free energy is higher, by roughly 2 kJ/mol. Sources differ on the exact
> value, so treat the number as an order of magnitude, not a constant.
>
> **Fact 2.** Diamond is not unstable everywhere. It is the stable form at high pressure, above about
> 6 GPa. Below that, it is metastable.
>
> **Fact 3.** A diamond in a drawer stays a diamond. The two forms are close in energy and the
> rearrangement is arrested: converting one region into the other needs a start (nucleation) and then an
> interface that moves through the crystal, and that movement is very slow at room temperature. The
> register marks this mechanism **CONTESTED**: its evidence is disputed, and a rejection of it is not
> penalised.
>
> Stability and persistence are not the same thing, and the explanation has to hold both. No rate is
> claimed here, only that the barrier is high and the conversion is not observed on a human timescale.

**Your explanation now.** ....................

What, if anything, in your first answer was wrong? *("Nothing" is a valid answer.)* ....................

What, if anything, in your first answer was right and still is? *("Nothing survived" is a valid answer.)*
....................

A consequence that follows from your explanation now. ....................

An observation that would count against your explanation. ....................

---

## 5. Record

The coordinator types the transcript into this template and computes the hash with `sha256sum`. The
learner's text is copied verbatim, including spelling.

```
CONTROL RECORD
Instrument version: control-3
Committed at (UTC): <time the first answer was completed>
Collected at (UTC): <time the sheet was returned>
Scenario: <engine | diamond>
Route: <filled by the marker: R, C, or none>
Arm: control (coordinator only — not in the marker copy)
Original prediction: <verbatim>
Original explanation: <verbatim>
Evidence shown (verbatim): <the information block>
Assumption identified: <free text, or "not asked">
Explanation now: <verbatim>
What was wrong: <verbatim>
What survived: <verbatim>
Consequence: <verbatim>
Refutation condition: <verbatim>
SHA-256 of this record: <hex digest>
```

The control has no option list and no mechanical checks. That is deliberate: the screen's menu is one of
the things under test, so the control must not have it. The asymmetry is a known confound and is reported
with the result, not corrected away.

---

## 6. What the markers receive

| Item | Included |
| --- | --- |
| The transcript, verbatim | Yes |
| The information block the participant read | Yes, with any contested status |
| The rubric (protocol §4) and the sheet (marker packet §2) | Yes |
| This pack, the script, the arm, the screen source | No |

Markers score the transcript on the same seven dimensions. The gate is applied to the original explanation
and the explanation now. Route R and Route C are decided exactly as for a screen session.

---

## 7. Validity checks before the session counts

| Check | If it fails |
| --- | --- |
| The first answer was written before the information was shown | **INVALID**. Report it; do not use the session |
| The information gives the participant something to react to | **INVALID** control under protocol §6 |
| The transcript has both the original and the later explanation | **UNSCORABLE**, counted as not passing |
| Two human markers scored it independently | **Practice run**, not data |
| The arm was drawn before the session | **INVALID**. The draw is not reconstructed afterwards |

---

## 8. What this arm cannot show

- It cannot show what the six-step screen adds, because the two conditions differ in more than one way:
  the menu, the checks, the step framing and the reveal order all change together.
- It cannot make the study confirmatory. Two control sessions are a check on the prompts, not a
  comparison with power.
- It cannot show learning transfer, and it does not test a curriculum.
- It cannot be run before the ethics basis in protocol §9 exists. A control participant is a participant.
