# A thirteen-position loop: construction and test

Status: construction attempt, not confirmation. This file tries to build a thirteen-position
cycle that earns its count, and reports where it fails to.

Every element is marked **DERIVED** (follows from a stated rule), **PROPOSED**, **ARBITRARY**
(an admitted choice), or **OPEN**.

---

## 1. The design rule, stated before any construction

Without a rule, any count is reachable by adding or merging positions until the number
arrives. So the rule comes first.

**Distinctness rule (D).** Two positions are distinct if and only if both hold:

1. There is a phenomenon that satisfies the description of one position and not the other.
2. The difference is stable across **at least two independent examples**, not one.

One example is a story. Two examples are a distinction.

**Counting rule (C).** Closure is an **edge**, not a position. A return to the start adds a
position only if the closing state has a property that neither the start nor any intermediate
state has. Otherwise the cycle has as many positions as it has distinct states.

**Mode rule (M).** A foundation may appear twice, once as a **condition** and once as a
**product**, and the two appearances are distinct positions only if rule (D) passes for that
particular foundation's condition and product.

Rule (M) is the whole question. If (M) passes for all six foundations, the count is
`6 x 2 + 1 = 13`. If it passes for none, the count is `6 + 1 = 7`. **The count is a result of
(M), not an input to it.**

---

## 2. Why a foundation could have two roles

For each foundation F, two different questions can be asked:

- **Condition:** what must hold for F to be possible at all?
- **Product:** what does F make available once it holds?

These are not inverses. A condition can hold while the product it enables stays empty — a
sealed membrane with no contents. That asymmetry is what makes the two roles candidates for
distinct positions rather than a restatement.

**PROPOSED**, and it is the load-bearing assumption of the whole construction.

---

## 3. The candidate thirteen positions

Positions 1-12 are the six foundations in two modes. Position 13 is Time as the junction.

| # | Position | Mode | Transition to the next |
| --- | --- | --- | --- |
| 1 | A perspective exists | Subjective condition | Something appears to it |
| 2 | An experienced world | Subjective product | Two perspectives are compared |
| 3 | A procedure that any observer can run | Objective condition | The procedure is applied |
| 4 | An object that survives the procedure | Objective product | Object and observer are separated by a limit |
| 5 | A maintained limit | Inside condition | The limit admits something |
| 6 | An interior with contents | Inside product | The limit also excludes |
| 7 | What the limit does not admit | Outside condition | The excluded acts across the limit |
| 8 | An environment acting across the limit | Outside product | What is not yet so is noticed |
| 9 | A capacity not yet realized | Potential condition | The repertoire is opened |
| 10 | A set of possible outcomes | Potential product | One outcome occurs |
| 11 | Realization occurring | Actual condition | A determinate state is reached |
| 12 | A determinate state | Actual product | The state alters what is possible |
| 13 | The transition relation between states | Time, as junction | Returns to 1 |

**Closure condition:** position 12 feeds back into position 9, not into position 1. The
determinate state changes the repertoire of capacities, so the loop is a **feedback loop**,
not a return to identity. That is the only kind of closure that does work: a cycle that
returns to an unchanged start carries no information.

**DERIVED from (M) and the closure condition**, conditional on (M) passing per foundation.

**Position 13 is PROPOSED.** It is the only position that is not a mode of a foundation.

---

## 4. Does rule (M) pass? Tested foundation by foundation

Rule (D) demands two independent examples of a condition-without-product or
product-without-condition for each foundation. Here is the honest count.

| Foundation | Two examples produced? | Strength |
| --- | --- | --- |
| Subjectivity | Dream, hallucination: a perspective with no shared world | **Weak** — both are disputed as "worlds" |
| Objectivity | Calibration failure, spoiled sample: procedure runs, object does not survive it | **Strong** |
| Inside | Sealed vesicle, empty room: limit maintained, no contents | **Strong** |
| Outside | A wall with nothing beyond it, a closed system with no environment | **Weak** — the second is contested |
| Potentiality | A dead seed, a discharged battery: capacity absent though outcome not occurred | **Weak** — these are losses, not states |
| Actuality | Partial realization: degree without a determinate end state | **Medium** — the instrument already calls actuality a matter of degree |

**Result: (M) passes clearly for two foundations, weakly for three, and not at all for one.**

**This is the finding.** The construction can be written with thirteen positions, but the
distinctness of six of those positions rests on examples a careful reader would challenge.
**Thirteen is constructible. It is not thereby established.**

---

## 5. The closure objection, answered directly

The objection: closure is a relation between positions, not another position.

**It is correct as a general rule** — rule (C) adopts it. A circle of six points has six
positions and six edges; the edge that returns to the start is not a seventh point.

**So position 13 earns its place only if the transition relation has properties that neither
the conditions nor the products have.** Two candidates:

| Property of the transition | Why no position has it | Status |
| --- | --- | --- |
| Irreversibility | A state does not contain the direction it was reached by; the same state is reachable from a different state | **OPEN** — arguable, not shown |
| Rate | A state has no duration; a transition does | **OPEN** — strong, but this is physics of time, not the framework's time |

**If neither property is granted, position 13 collapses and the cycle has twelve positions.**
That is not a failure of the construction; it is the construction reporting its own
dependency.

**Count under each assumption:**

```
(M) fails for all six, Time not a position      ->  7 positions
(M) passes for all six, Time as medium only     -> 12 positions
(M) passes for all six, Time as junction        -> 13 positions
(M) passes for all six, Time in both halves     -> 14 positions
```

---

## 6. Alternatives tested on equal terms

| Criterion | 12-position | 13-position | 14-position |
| --- | --- | --- | --- |
| Positions named | 6 x 2 | 6 x 2 + Time | 7 x 2 |
| Uses rule (M) only | **Yes** | No — adds an unmoded position | Yes |
| Time's role | Medium: the traversal itself | Junction: a position with its own properties | Position in both halves |
| Distinctness earned | Same weak spot: 3 of 6 pairs | Same weak spot, plus one extra claim | **Worse** — counts Time twice by construction |
| Closure | 12 -> 9 feedback | 12 -> 9 feedback, 13 as junction | 14 -> 9 feedback |
| Predictive content | Any broken condition breaks its product | As 12, plus a claim about transition properties | As 12 |
| Independent documented structure | None | None | None |
| Non-arbitrariness | **Highest** — every position is a mode | Lower — one position is a different kind of object | Lowest — the double count is exactly the objection |

**Scores, using the same criteria for all three:**

- **12** wins on non-arbitrariness and on obeying rule (C). It is the structurally honest
  default.
- **13** wins only if position 13's own properties are granted. It then wins on nothing else:
  it is 12 plus one claim, not 12 plus one discovery.
- **14** loses. It is the double count the earlier analysis identified, dressed as symmetry.

**DERIVED: 12 is the default. 13 is conditional. 14 is refuted by its own construction.**

---

## 7. Is thirteen structurally necessary?

**No — not on the evidence in this file.**

Three independent choices are needed, and any one of them failing changes the count:

1. That the mode distinction (M) is real. **Partly** — 2 of 6 foundations clearly, 1 not at all.
2. That Time occupies a position. **OPEN** — depends on transition properties not established.
3. That closure feeds back rather than merely returning. **DERIVED** — this one is sound and
   is the construction's genuine contribution.

**What twelve gives that thirteen does not:** it needs no unmoded position, so every position
obeys the same rule. **What thirteen gives that twelve does not:** a nameable place for the
transition itself, which twelve must treat as an edge.

That is a real trade, and it is a design decision, not an arithmetic result. **Thirteen is a
defensible choice. It is not a necessary one.**

---

## 8. Predictive content

The cycle makes claims that can fail. Four tests:

| Test | Prediction | Failure condition |
| --- | --- | --- |
| Remove a condition, keep the product | The product disappears or degrades | A product survives intact with its condition removed |
| Remove a product, keep the condition | The condition persists measurably | The condition vanishes with its product |
| Break the feedback (12 -> 9) | The cycle becomes a list: capacity stops tracking results | Capacity tracks results with feedback severed |
| Compare 12 and 13 | Position 13 adds a prediction that 12 cannot express | 13 makes no prediction unavailable to 12 |

**OPEN: none of these has been run.** The fourth is the decisive one for the count.

---

## 9. The methodological loop is a different object

The cycle above is **not** the same as this:

```
Observe -> Distinguish -> Model -> Test -> Evaluate -> Correct -> Reconstruct -> Observe
```

| | Thirteen-position cycle | Methodological loop |
| --- | --- | --- |
| Asks | What is there? | How does knowledge get made and repaired? |
| Elements | Ontological roles | Epistemic stages |
| Count | 12 or 13, disputed | **7 stages and a return** |
| Closure | 12 -> 9 feedback | Reconstruct -> Observe is a new observation |

**The methodological loop has seven stages.** Its return edge is an edge, not an eighth stage —
the same rule (C) applies. **Nothing about it is thirteen**, and padding it to thirteen would
be exactly the error this file was written to avoid.

**INFERENCE:** if a thirteen-part structure is ever to be justified, it will not be justified
by either loop. It will be justified by writing thirteen parts with content that cannot sit in
the other twelve.

---

## 10. What would settle this

| Question | Settling evidence | Status |
| --- | --- | --- |
| Does (M) hold for all six? | Two independent examples per foundation, judged by someone who did not write them | **OPEN** |
| Is Time a position? | A property of transitions that no state has, stated precisely and tested | **OPEN** |
| Is feedback real? | The intervention in §8 row 3 | **OPEN** |
| Does 13 beat 12? | A prediction 13 makes and 12 cannot | **OPEN** |
| Is the count necessary? | A part whose necessity follows from the other twelve | **OPEN** |

---

## 11. Summary

1. **The count is a result of the mode rule, not an input.** Stated first, applied honestly.
2. **(M) passes clearly for 2 of 6 foundations and fails for 1.** Thirteen is constructible,
   not established.
3. **Closure is an edge.** Position 13 needs its own properties; two candidates are named and
   neither is shown.
4. **12 is the structural default. 13 is conditional. 14 is refuted** by the double count.
5. **Thirteen is not structurally necessary on this evidence.** It is a defensible design
   choice that would become necessary only if transition properties are established.
6. **The methodological loop is seven stages, not thirteen**, and must never be padded to fit.
