# The seven foundations — review, boundary analysis, and a ten-case test

**Status of the subject.** The seven foundations are a **PROPOSED FRAMEWORK**, user-originated:
Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time.

**Relationship to `seven-foundations.md`.** That file reached four conclusions; this file
finds one of them unsound as stated. It does not replace that file. Where the two disagree,
the disagreement is named.

Classification used throughout: **PROPOSED FRAMEWORK**, **DEFINITION**, **ARGUMENT**,
**INFERENCE**, **OPEN**.

---

## 0. What this review changes

| Prior conclusion | Status after review |
| --- | --- |
| Time is entailed by realization, therefore not a peer | **Unsound as stated** — presupposition mistaken for reducibility (§2.3) |
| Time is medium | **Best supported as a role**, and it does not settle peer status (§2.4) |
| Inside/Outside needs a boundary term | **Holds**, but "boundary" was left undefined (§3) |

**One correction to a premise.** "The boundary of a boundary is empty" is **not a theorem of
general topology** (§3.2). It is true for the manifold boundary operator, false for the ambient
topological one. The two operators answer different questions.

---

## 1. Operational definitions

A definition is operational if a reader can apply it to an unseen case and another reader,
working alone, would reach the same verdict. Each ends with the case that makes it hardest
to apply. **None are final** — they are the instruments §5 will try to break.

### 1.1 Subjectivity

A case is **subjective** when its defining property is a way things are *for* something,
and no third-party procedure reaches that property without relying on the subject's report
or on a model of the subject.

*Boundary case:* phantom limb pain, measurable in cortex and reported by the patient. The
report and the measurement are different objects: the pain is subjective, the signature is not.

### 1.2 Objectivity

A case is **objective** when a stated procedure, applied by any competent observer, yields
the same verdict independently of that observer's state.

*Boundary case:* a measurement whose procedure is agreed but whose instrument is disputed.
Objectivity attaches to the *procedure*, not to agreement about the instrument.

### 1.3 Inside

A case is **inside** when the description draws a boundary, the case lies within it, and its
behaviour is constrained by that boundary.

*Boundary case:* a cell membrane — neither inside nor outside, and what makes both terms
applicable. **This case defeats the definition as written** (§4).

### 1.4 Outside

A case is **outside** when it lies beyond that same boundary and affects the inside only
across it.

*Boundary case:* a virus adsorbed to a receptor but not entered. Outside by position, inside
by effect.

### 1.5 Potentiality

A case is **potential** when a capacity is present, the outcome has not occurred, and no
stated condition permanently prevents it.

*Boundary case:* a viable seed in vacuum. Capacity present, outcome impossible. The third
clause excludes this case and is doing real work.

### 1.6 Actuality

A case is **actual** when the capacity has been realized, in whole or in part.

*Boundary case:* a process running now and incomplete. Every real case is a mixture, so
"actual" is a matter of degree and the definition should say so.

### 1.7 Time

**Not defined here.** Its definition is the question in §2. Defining it first would decide
the question by stipulation.

### 1.8 Boundary (candidate, not yet a foundation)

A case is a **boundary** when it is that by which a distinction between included and excluded
is maintained, and it has properties of its own that neither side has.

*Boundary case:* a definitional threshold — the number of grains at which a pile becomes a
heap. Nothing spatial changes; the boundary is a rule.

The third clause is the substance: without it, a boundary is only a location between two things.

---

## 2. Time: peer, medium, or modifier

### 2.1 Position (a): Time is a seventh peer

**Strongest case.** Time is a coordinate of physical description, not derived from any other
coordinate. Two events can differ in time and in nothing else. **Refuted by:** showing every
use of "Time" in the framework reduces without loss to a statement about realization.

### 2.2 Position (b): Time is the medium

**Strongest case.** Every other foundation is exercised *in* time. A capacity becomes actual
over time. A boundary is maintained across time. A subject remembers and anticipates. **Refuted
by:** a foundation whose exercise requires no duration at all.

### 2.3 The prior argument, and why it fails

`seven-foundations.md` §3.3 argued: actuality is the realization of a capacity; realization
is a transition; a transition requires an ordering; the ordering is time; therefore Time is
entailed by realization, and a term entailed by another is not its peer.

**This does not follow.** The inference confuses two relations:

| Relation | Meaning | Consequence for rank |
| --- | --- | --- |
| **Presupposition** | realization cannot occur without time | time is *more* basic, not less |
| **Reducibility** | time just is realization, or is definable from it | time is derived, and demoted |

The argument establishes only the first. It is also **false that time is reducible to
realization**: a system at equilibrium undergoes no transition, and time still passes. Time
without realization is at least conceivable and is standardly assumed in physics.

**Therefore the demotion was not earned.** Time is presumed by realization; it is not
produced by it. A presupposed condition ranks at or above what presupposes it.

**The one qualification that keeps the question open:** if Potentiality/Actuality is read as
**logical** modality — what could be true versus what is true, with no change implied — then
realization needs no ordering and Time is independent of the pair outright. If it is read as
**dynamic** modality, Time is presupposed. The framework does not say which it means.

### 2.4 Verdict

**Peer status is not refuted. Medium status is a role, not a rank.**

The two answers are not rivals, because they answer different questions:

| Question | Answer |
| --- | --- |
| Is Time a category of the taxonomy? | **Probably yes** — it is not definable from the other six |
| What role does Time play? | **Medium** — the others are exercised within it |
| Does Time change the meaning of the pairs? | **Yes, where the pairs are read dynamically** |

A thing can be a member of a taxonomy and also the condition under which the others operate;
space is both a category and the medium of location. **Treating the two as exclusive was the error.**

**Verdict: Time is a peer whose role is medium.** The prior file's demotion is withdrawn.

**What would change this:** a use of "Time" that reduces without loss to realization. Failing
that, peer status stands.

---

## 3. Boundary, examined on its own terms

### 3.1 Why it needs its own section

The prior file inferred that Inside/Outside needs a third term because a membrane is neither.
That inference is sound, but it treated "boundary" as obvious. It is not: it behaves
differently in mathematics, physical systems and logic.

### 3.2 Mathematics

Take a set $S$ in a space $X$. The topological boundary is

$$\partial S = \overline{S} \cap \overline{X \setminus S}$$

**Facts, checked:**

| Claim | Truth |
| --- | --- |
| $\partial S$ is always closed | true |
| $\partial(\partial S) \subseteq \partial S$ | true, because $\partial S$ is closed |
| **$\partial(\partial S) = \varnothing$** | **FALSE in general** |

**Counterexample.** Let $S$ be the unit circle in the plane. Its interior is empty and it is
closed, so $\partial S = S$. Applying the operator again gives $\partial(\partial S) = S$, not
the empty set. The same holds for the boundary of a closed disk.

**Where the empty claim comes from.** In differential topology and homology, a manifold with
boundary $M$ has a boundary $\partial M$ that is itself a manifold *without* boundary, and the
boundary operator on chains satisfies $\partial^2 = 0$. That is a different operator on a
different structure.

**The correct general statement is idempotence, not annihilation:** applying the boundary
operator twice gives the same set, for every closed set with dense complement.

**Why this matters for the framework.** A boundary is **a structure that persists under
repetition**, not a transition that consumes itself. That is a strong argument that a boundary
is a thing in its own right, not a relation between two things.

**Second point.** The whole space and the empty set have empty boundary. A framework making
boundary foundational must say what it does with a case that has none.

### 3.3 Physical systems

A membrane is not a passive divider. It has thickness, selective permeability, saturation,
failure modes, and a maintenance cost. Two consequences:

1. The membrane's properties **determine** what counts as inside. A cell's interior is defined
   by what the membrane admits.
2. The membrane can be **the object of interest** in its own right — a transport protein is
   studied as a structure, not as a location.

**This is the strongest evidence that Boundary is not merely a sub-case of Inside/Outside.**
The thing that maintains the distinction has properties the distinction does not predict.

### 3.4 Logic

A boundary in logic is the **condition under which a predicate applies**. The sorites case is
exact: no grain count is the heap threshold, and yet "heap" is used successfully. Three
consequences:

1. A logical boundary can be **vague and still function**.
2. It can be **conventional** — set by a rule, not found in nature (the legal drinking age).
3. It can be **revisable** without any change in the underlying objects.

**No spatial inside or outside is required.** A definitional threshold has no interior.

### 3.5 The three options, tested

| Option | Argument for | Argument against | Verdict |
| --- | --- | --- | --- |
| **Independent foundation** | Membranes have irreducible properties; thresholds exist with no inside/outside | It does not classify cases; it is what classifications rest on. A foundation should be a category, not an operator | **Rejected for now** |
| **Structural condition under Inside/Outside** | It is exactly what makes the pair applicable | Too narrow: logical thresholds and definitional boundaries involve no spatial inside/outside at all (§3.4) | **Rejected as merely this** |
| **Relation across all foundations** | Access has a boundary (what is reportable); realization has a threshold (when potential becomes actual); boundary has its own repeatable structure (§3.2) | If it applies to everything, "foundation" is the wrong word — but so is "sub-condition" | **Best supported** |

**Recommendation: Boundary is a structural condition, not an eighth foundation — yet.** It is
broader than Inside/Outside, so it cannot be filed under it; it does not classify cases, so it
is not a peer. **Name it a principle, not a member.**

**The test that would settle it:** find a case that has a boundary but no distinction (a
threshold with nothing on either side), or a case with a distinction but no boundary. If
either exists, Boundary is independent. If neither exists, it is structural.

### 3.6 The refusal this must answer

`miniature-01.md:258` refuses a link to "The Thirteenth Principality": *"No evidence for or
against it. Refused. No link invented."* Any thirteen-part architecture inherits that refusal.
It must supply evidence or mark the thirteenth part as **adopted on architectural grounds**.

---

## 4. What the definitions cannot yet do

The definitions in §1 fail on their own boundary cases, and the failures are informative:

| Failure | What it shows |
| --- | --- |
| Membrane is neither inside nor outside | the pair is incomplete without a third term |
| Virus is outside by position, inside by effect | position and effect are separate axes |
| Seed in vacuum is potential but unrealizable | potentiality needs an impossibility clause |
| Running process is partly actual | actuality is a degree, not a binary |
| Heap has no threshold | some boundaries are conventional and vague |

**Five of the eight definitions needed an extra clause to survive their own example.**

---

## 5. The ten-case test

### 5.1 Why it is the decisive test

If two careful readers, given only §1, sort ten unseen cases differently, the definitions are
not yet definitions. **No argument substitutes for this.**

### 5.2 Design

**Materials given to each reader:** §1 only. Not §2, §3, or this section. Each reader records, per
case: the **primary** foundation (exactly one, or NONE); which others also apply; whether a
**boundary** is present (YES / NO / UNCLEAR); and **one sentence of reasoning citing the clause
used**. Two readers, independent, no discussion before writing.

| Outcome | Meaning |
| --- | --- |
| All ten primary labels match, and both cite the same clause | definitions are usable |
| Labels match but clause citations differ | definitions agree by luck; revise the wording |
| One to three labels differ | disagreements name the weak clause |
| Four or more labels differ | the definitions do not discriminate; do not build on them |

**Rule: a disagreement is data about the definition, not an error by the reader.** The clearer
reasoning does not win. The clause that failed to decide is the finding.

### 5.3 The ten cases

Cases stress each definition. None is mentioned in §1.

| # | Case | What it stresses |
| --- | --- | --- |
| 1 | A cell membrane across which ions are pumped | boundary that is neither side |
| 2 | A surveyed property line between two farms | boundary that is conventional, not physical |
| 3 | A person asleep and dreaming | subjective with no report; actual or not |
| 4 | A viable seed in a vacuum | potential with no possible realization |
| 5 | Ice at 0 °C, half melted | potential and actual at once |
| 6 | The set of even numbers | formal case with empty boundary |
| 7 | A river bank that moves each year | boundary with no fixed inside |
| 8 | A sandpile exactly at the angle of repose | threshold, no spatial boundary |
| 9 | A software sandbox running an untrusted process | enforced boundary, inside is a process |
| 10 | A fossil in rock | actual, no capacity, outside any living system |

### 5.4 My own classification — PROVISIONAL, ONE CLASSIFIER ONLY

**This is not the test.** One classifier cannot produce agreement data. Its only use is to
show the sheet can be filled in, and to predict where readers will diverge.

| # | Primary | Also applies | Boundary? | Reason (one sentence) |
| --- | --- | --- | --- | --- |
| 1 | Boundary | Inside, Outside, Objectivity | YES | The membrane maintains the distinction and has properties neither side has |
| 2 | Boundary | Inside, Outside | YES | The line is conventional and enforced, not found |
| 3 | Subjectivity | Time | NO | The dream is a way things are for the sleeper, with no third-party route |
| 4 | Potentiality | — | NO | The capacity is present and the outcome is permanently prevented |
| 5 | Potentiality | Actuality, Time | **UNCLEAR** | Partly realized, so both apply; the ice-water interface may be a boundary |
| 6 | **NONE** | Objectivity | **NO** | A formal set with empty boundary fits no foundation |
| 7 | Boundary | Time, Inside | YES | The bank moves, so the boundary persists while its position does not |
| 8 | Boundary | Potentiality | **UNCLEAR** | A threshold with no interior — is a rule a boundary? |
| 9 | Boundary | Inside, Objectivity | YES | The sandbox is enforced by rules and defines what may cross |
| 10 | Actuality | Objectivity, Time | NO | A realized structure with no capacity left |

**Predicted divergence:** cases 5, 6 and 8. Case 6 is the most important — **if a case fits no
foundation, the taxonomy has a gap, and that is a finding about the framework, not the reader.**

### 5.5 What the test cannot show

It cannot show the framework is true, only that the categories are usable. It cannot show
completeness. And **a single classifier is a rehearsal, not a test.**

---

## 6. Summary

| Claim | Class | Standing |
| --- | --- | --- |
| Two careful readers can apply §1 identically | **OPEN** | untested — needs two readers |
| Time is derived from realization | — | **Refuted** (§2.3) |
| Time is a peer whose role is medium | INFERENCE | **Best supported** |
| Peer and medium are exclusive | — | **Rejected** — different questions |
| Boundary is an eighth foundation | — | **Rejected for now** — an operator, not a category |
| Boundary is cross-cutting, not a sub-case | INFERENCE | **Best supported** (§3.5) |
| The boundary of a boundary is empty | — | **False in general topology**; true for the manifold operator |
| The framework has a case it cannot classify | INFERENCE | **Likely** — case 6 |

**Nothing here says the framework is false.** Its Time argument was unsound, its boundary term
is real but misclassified, and its definitions need two readers first.
