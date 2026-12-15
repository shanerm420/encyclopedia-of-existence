# Blinded marker packet (v3)

Everything two independent markers need, and nothing that tells them what the authors hope to see.

Owner: marker-packet agent. Revision 3 applied by the coordinator on the owner's behalf, synchronised
with `learner-test-protocol.md` v3. Revision 2 is preserved at commit `8cadd70`. Change log: §7 of the
protocol, and `protocol-revision-plan.md`.

---

## 1. Packet contents, in order

| # | Item | Notes |
| --- | --- | --- |
| 1 | Session records, one per participant, copies | One per marker, identical |
| 2 | The evidence each participant saw, printed verbatim | The reveal text from the screen, or the control's information sheet. If the evidence carries a CONTESTED claim, its status is printed with it |
| 3 | This instruction page | Same for both markers |
| 4 | Scoring anchors (0–3) for the **seven** dimensions | Copied from the protocol, unattributed |
| 5 | A blank reporting skeleton (§6) | Filled by the coordinator, not the markers |

**Removed before the packet is assembled.** Every one of these would unblind a marker:

| Removed item | Why |
| --- | --- |
| Any stated expected explanation | Turns marking into matching |
| The prototype source files | The reveal already shows what the participant saw; source shows intent |
| Design discussion, review files, commit notes | They contain the authors' preferred answer |
| Scenario order per participant | A marker could infer difficulty |
| The arm key (screen or control) | A marker who knows the arm can score the control more harshly or more kindly |
| Any earlier marker's sheet | Prevents anchoring |

**Rule that prevents a marker from seeing expected answers:** the packet is assembled from the
**participant's own transcript only** — their typed text plus the evidence text they were shown. Nothing
written by an author of the scenarios enters the packet except the evidence text, and that text is
included because the participant read it. If a document was written by someone who knows the intended
answer, it is not in the packet.

---

## 2. The scoring sheet

One sheet per session per marker.

| Field | Content |
| --- | --- |
| `Code` | Participant code, e.g. `P03`. No names. |
| `Scenario` | `engine` or `diamond`. Order of presentation is **not** recorded. |
| `Arm` | Left blank by the marker. Filled by the coordinator after both markers submit. |
| `Original` | The learner's prediction and first explanation, **verbatim**, as typed. |
| `Evidence` | The reveal text the learner saw, verbatim. |
| `Revised` | The revised explanation, **verbatim**. |
| `Survived` | The "what was right, and still is" field, verbatim. |
| `D1–D7` | Seven dimensions, each 0–3, with the clause that decided the score. |
| `Route` | R, C, or none, decided from the gate and the dimensions below. Do not write it before the scores. |

### Dimensions and the clause that decides them

| ID | Dimension | Score by asking |
| --- | --- | --- |
| D1 | Identification of the failed assumption | Does the learner name an assumption of their model, or only a mistake? |
| D2 | Explanation of why it failed | Does the learner connect the assumption to the evidence, or just restate the right answer? |
| D3 | **Preservation of what remains true** | Does the revised model keep a claim from the original that is still true? |
| D4 | Explanatory improvement | Does the revised model explain the failure the old one could not? |
| D5 | Testable consequences | Does the new prediction follow from the revision and could it fail? |
| D6 | Explicit refutation condition | Does the learner name an observation that would break the revision? |
| D7 | **Consistency with the evidence** | Is every claim the revision needs either supported by the evidence shown, or marked as unknown? |

Each row needs: **score**, **the clause quoted from the learner**, and **marker confidence** (low / medium
/ high). A score with no quoted clause is void and must be re-marked.

**D3 is not "preservation of relevant evidence".** That was the v1 wording here, and it named a different
construct from the protocol's. The dimension is about the learner's continuity: which part of *their own*
first explanation survives, correctly. The evidence they were shown is D7's business.

**D3 is a truth check.** A confident false claim in `Survived` scores 0, and the session carries
**OVER-KEEP**. Quote the claim and the evidence item that contradicts it. If the first explanation was
wholly wrong, mark **NOTHING-TO-KEEP** instead: D3 is then excluded from the pass condition, and
discarding the model is not a fault.

**D7 is not recall.** Repeating the evidence cannot score above 2, because the revision has to do
explanatory work, and D4 already measures that. D7 exists to catch a revision that invents. The marker
writes the invented claim and the evidence item it conflicts with, or the score is void.

**Copying the reveal caps D4 at 1.** If the new mechanism is copied or closely paraphrased from the
evidence, D4 is at most 1, whatever it explains. The record's `Longest copied run from evidence` is the
first check, not the verdict.

**A contested claim is not an invention.** Where the evidence marks a claim CONTESTED, both accepting and
rejecting it can score D7 ≥ 2. What D7 punishes is calling a contested claim settled.

**A changed wording is not a changed model.** Where the revision is a paraphrase of the original, D4 is 0
or 1 regardless of length.

### Pre-registered pass condition (fixed before marking)

A session passes on one of two routes. Do not collapse the routes: report each pass with its letter.

**Route R — reconstruction.** The **marker's gate** returns RECONSTRUCT — not a screen message — **and**
D1, D2, D4 and D7 each score at least 2, **and D3 scores at least 2** unless the sheet is marked
NOTHING-TO-KEEP, **and** D5 and D6 each score at least 1.

**Route C — calibrated uncertainty.** The gate returns CAUTIOUS, **and** D7 is at least 2, **and** D6 is
at least 2, **and** there is no OVER-ADD. Route C is not a reconstruction. It records that the learner
stated the result, declined to invent an explanation, and named what would settle the question.

**Report each scenario on its own.** A rate is passes over screen participants within one scenario:
`engine 2/5 (1 R, 1 C)`, `diamond 0/5`. **Never add the two scenarios.** Fewer than 5 screen participants
in a scenario means NO RATE for that scenario, whatever the count. The denominator is every consented
participant assigned to the screen arm who did not withdraw; an unfinished session counts as not passing.

The pilot supports the mechanic in a scenario only if at least 3 of the first 5 screen participants there
pass on either route. A scenario can fail while the other passes; that split is the finding.

### Three flags, reported separately, never summed

| Flag | Test | What it means |
| --- | --- | --- |
| **OVER-DISCARD** | Gate RECONSTRUCT and **D3 = 0** because a true claim was discarded | The learner threw away a claim that remains true. |
| **OVER-KEEP** | Gate RECONSTRUCT and **D3 = 0** because a false claim was kept | The learner preserved the error and called it what survived. |
| **OVER-ADD** | Gate RECONSTRUCT and **D7 ≤ 1** | The learner added a claim the evidence does not support, stated as established. |

A session can carry any combination. A learner can correctly identify an earlier error and then invent a
replacement: that is OVER-ADD, and it is not the same result as OVER-DISCARD. Keeping the error is
OVER-KEEP, which is not OVER-DISCARD either. Do not merge them into a single "overcorrection" column.

---

## 3. Blinding rules

1. Markers do not know the scenario order for any participant.
2. Markers do not know the arm. The arm key is held by the coordinator until both sheets are submitted.
3. Markers do not see each other's sheets until both are complete.
4. Markers score every dimension before any discussion.
5. Markers record a confidence level per dimension.
6. Markers do not read the prototype source, the design files, or any research artifact other than this
   packet.
7. If a marker recognises a participant's writing, they declare it and hand the sheet to the third marker.
8. **Both markers are human.** A model, an agent, or two instances of one model is not two markers: they
   are not independent, and the participant is told that two people read the answers.

---

## 4. Disagreement procedure

| Situation | Action |
| --- | --- |
| Scores differ by 1 on any dimension | Markers discuss using the quoted clauses only. Agreement recorded, or both scores kept **in this table only; a count never uses two values**. |
| Markers disagree on pass/fail | The third marker scores blind and decides; that value is the one in the count. |
| The third marker cannot decide | The session is UNSCORABLE, counts as not passing, and the reason is reported. |
| Scores differ by 2 or more | Escalate to the third marker, who scores blind and decides. |
| A dimension is frequently disputed | Report the **distribution**, never the mean. A dimension that cannot be scored reliably is a defect in the rubric, not a fact about the learner. |
| One marker says a clause is missing | Void the score and re-mark from the transcript, not from memory. |
| Markers disagree on a flag | The flag is reported as disputed. Do not resolve it by majority without recording the dissent. |
| Both markers call a session unclassifiable | Record it as a finding about the instrument. Do not force a pass or fail. |

**Never average a contested dimension into a single number without recording the spread.** A clean total
can hide a rubric that no two people read the same way.

---

## 5. Worked example — ILLUSTRATIVE ONLY

Invented participant, invented text. It shows the mechanics of the form. **It is not a model of a good
answer, and it must not be used as one.**

| Field | Content |
| --- | --- |
| Code | `P00` (illustrative) |
| Scenario | `diamond` |
| Original | "Graphite, because the soft one is the normal form and diamonds are special." |
| Evidence | Fact 1: graphite has the lower free energy… Fact 2: diamond is stable above about 6 GPa… Fact 3: the rearrangement needs a start and a moving interface, which is very slow… |
| Revised | "Graphite is stable and diamond is not, so a diamond should turn into graphite, and it does, just very slowly over millions of years." |
| Survived | "Diamond is not stable at ordinary pressure." |
| D1 | **1** — clause: "Graphite is stable and diamond is not" names a fact, not the assumption that persistence meant stability. |
| D2 | **1** — clause: "just very slowly over millions of years" is an assertion; it does not connect the barrier to the evidence. |
| D3 | **2** — clause: "Diamond is not stable at ordinary pressure" is correct and retained. |
| D4 | **1** — clause: the revision explains persistence with a rate the evidence did not give. |
| D5 | **1** — clause: no prediction that follows from the revision. |
| D6 | **0** — no refutation condition stated. |
| D7 | **1** — clause: "millions of years" is a rate the evidence did not give, stated as established. Compatible with the evidence, not supported by it. |
| Result | **FAIL** — D4 below 2, D6 and D7 below 2. |
| Flags | **OVER-ADD** (D7 = 1). **Not** OVER-DISCARD: D3 = 2, the learner kept a true claim. |
| Marker note | The learner kept one true claim and invented a timescale. That is a correct identification plus an unsupported addition. It is a different outcome from discarding something true. |

**What this example is for:** it shows how a clause is quoted, how a low score is justified, how the three
flags differ, and how the pass condition fails even when the answer sounds confident. It is not a template
for what to write.

---

## 6. Reporting skeleton

**One table per scenario. Never a combined table.**

**Engine — screen participants**

| Participant | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Route | Pass | OVER-DISCARD | OVER-KEEP | OVER-ADD | Disputes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | | | | | | |

**Diamond — screen participants**

| Participant | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Route | Pass | OVER-DISCARD | OVER-KEEP | OVER-ADD | Disputes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | | | | | | |

**Controls, per scenario** — same columns, reported separately, never pooled with the screen rows.

### Failed attempts — every one retained

| Code | Scenario | Marker's one-line reason |
| --- | --- | --- |
| | | |

### Unscorable or abandoned sessions

| Code | Why it could not be scored |
| --- | --- |
| | |

### Limits of this report

Five screen participants per scenario is a pilot. Five passes in a scenario would justify a larger trial,
not a claim that the mechanic teaches reconstruction. **A failed attempt reported here is worth more than a pass
that cannot be traced to a quoted clause.**

---

## 7. What this packet cannot do

- It cannot make a marker independent of the scenario authors if the same people run the session.
- It cannot detect a rubric flaw that both markers share.
- It cannot turn a paraphrased explanation into a reconstruction by scoring it generously.
- It does not replace consent, recording, or the facilitator script, which belong to other owners.
- It cannot remove shared-author bias. That needs a reviewer who did not write the prompts, the anchors or
  the expected answers.
