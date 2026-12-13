# 10. Model investigations

**Depends on:** `09-architectural-evidence-audit.md`; `01-unified-model.md`; `02-registers.md`;
`src/framework/architecture-working-map.md`; `registry/principalities.json`.
**Feeds:** `11-mathematics-and-boundaries.md`; `13-unified-architecture.html`; `14-unresolved-register.md`.

---

## 1. The four counts, and what thirteen actually does

### 1.1 The arithmetic is not in question

`6 + 7 = 13` and `6 × 7 = 42` are true. What they do not do is say what thirteen or forty-two **are**. This
section tests the candidate functions against a requirement: a function must explain something the arithmetic
alone does not, and it must not need a fact that is not in the record.

### 1.2 Thirteen is, first, the size of the base vocabulary

An operation is not an aspect. So the two axes have no member in common, and the union of their members has
`6 + 7 = 13` elements.

```text
|O| = 6      the operations
|A| = 7      the aspects
O ∩ A = ∅    by inspection: no name in either list appears in the other
|O ∪ A| = 13
```

`MATHEMATICAL`, given the two lists. This is a stronger statement than the sum alone, because a sum of two
numbers is always available, while the union of two disjoint named sets is a fact about *these* lists.

It gives thirteen a precise function: **thirteen is the count of the architecture's basic terms.** Every other
count in the system is built from these terms. That also explains why the owner can say thirteen is the
culmination of the six and the seven: the thirteen are literally what you have when you put the two axes in one
register.

What it does not explain is why the thirteenth gets a special role. A union has no privileged member.

### 1.3 The culmination claim

`OWNER-DEFINED`: thirteen is the culmination and integration of the six and the seven (S-02).

Three readings are compatible with that sentence:

| Reading | What thirteen is | Strength | Weakness |
| --- | --- | --- | --- |
| **U** union | the set of the two axes' members | needs only disjointness; `MATHEMATICAL` | no privileged member, so no explanation of `P-13` |
| **C** culmination | a derived position after the two axes are traversed | direct reading of the owner's sentence | "culmination" is a value, not a mechanism |
| **M** medium | the field in which both axes are stated and their record kept | explains `P-13`'s cross-cutting function | needs a medium the record never names |

U, C and M are not rivals. U is a fact about the lists. C is the owner's sentence. M is a proposed mechanism
for C. A reader can hold all three without contradiction, provided M is not presented as the reason for U.

### 1.4 Medium or integrator: two survivors

The previous package chose the medium. Applying the directive's test — do not assume the medium because it
makes a neat model — there are two candidates:

| Candidate | `P-13` is | Fits the owner's verbs (integration, recognition, evaluation, verification, correction)? | Fits "not the last of thirteen equals" (S-16)? |
| --- | --- | --- | --- |
| **M-i medium** | the carrier in which the twelve are stated, and which holds their record | partly: a medium holds, but it does not evaluate | yes |
| **M-ii integrator** | a thirteenth function that operates on the twelve and on their consequences | **yes**: every verb is an operation | yes |

M-ii fits the owner's wording better. "Recognition, evaluation, verification, recursive correction" are things
an operator does. A medium that holds a record does not evaluate it.

So this package **downgrades the medium reading to a co-candidate** and stops calling `P-13` the medium as if it
were settled. The consequence is small for the field and real for the cycle: M-ii makes position 13 an
operation on the preceding twelve, which is easier to test, because an operation can be applied to a case.

What survives from the medium reading is the useful part: whatever `P-13` is, it is the only member of the
thirteen that is not one of the two axes' elements, so it is the only candidate for the unpaired role. That is
structural, and it does not depend on the word "medium".

### 1.5 What the relationships accomplish

| Relationship | What it accomplishes | Class |
| --- | --- | --- |
| `6 + 7 = 13` | names the size of the basic vocabulary; gives the cycle its length | `MATHEMATICAL` given S-36 and disjointness |
| `6 × 7 = 42` | gives the field its size, one cell per operation-aspect pair | `MATHEMATICAL` |
| thirteen as culmination | gives the cycle a terminal position that is not one of the axes | `OWNER-DEFINED` |
| thirteen as `P-13` | gives the system a place to hold and correct consequences | `OWNER-DEFINED` requirement; mechanism `UNRESOLVED` |
| `42 / 13` not integral | shows the field and the cycle cannot be partitioned into one another | `MATHEMATICAL` |

The last row is a **negative** result and it is worth stating: it rules out the most tempting diagram, in which
each cycle position owns a block of cells. The cycle must traverse the field by activity, not by ownership, or
it must be unrelated to the field.

## 2. The two axes: six processes and seven aspects

### 2.1 The six

`RECOVERED`: no name exists (S-24). The six are therefore six **slots**, each with a required function (`02`
§1.2). `H-01` assigns the owner's six-term method. It is a `CANDIDATE` and the package uses the slot id, not
the verb, wherever a cell is named.

The honest position is narrower than it looks. It is not "the six processes are unknown". It is: **the count is
given, six functions are required by the architecture, and no owner name exists for any of them.** A later
reader can use the field without knowing the names, because a cell asks what a slot does to an aspect.

### 2.2 The seven: the nine questions

The directive asks nine questions. Each is answered, with the class of the answer.

| # | Question | Answer | Class |
| --- | --- | --- | --- |
| 1 | What do the three pairs represent? | three different questions: **who** registers the unit (subjectivity/objectivity), **where** its boundary lies (inside/outside), and **in what mode** it exists (potentiality/actuality) | `INFERRED` |
| 2 | Why are they paired? | each pair is one axis of description with two poles; a claim that names one pole only is incomplete, not false. The owner wrote the names adjacent, and the record already flags two of the pairs | `INFERRED`; the adjacency is `RECOVERED` (S-26) |
| 3 | What distinguishes each pair? | the *kind* of question is different. The pairs are not three copies of one question, because an answer to "who" is not an answer to "where" and neither answers "whether" | `INFERRED`, testable by substitution |
| 4 | What does the medium represent? | the ordering in which the three pairs are stated. Time is not a fourth question; it is the condition under which the first three can be asked at all | `INFERRED` |
| 5 | Is the medium shared by all three pairs? | yes on test: experience occurs (`FD-01`), boundaries move (`FD-03`/`FD-04`), and potentiality is defined as "under changed conditions", which presupposes change (`FD-05`) | `INFERRED`; the gloss is `ORIGINATED` |
| 6 | Does the structure appear elsewhere? | yes, weakly: the four transformations are three changes plus one coordination, which is the same 3 + 1 shape. See §2.4 for why this is weak evidence | `INFERRED` |
| 7 | Does it explain the thirteen-part cycle? | no, not fully. It explains positions 1–13 if the six also pair. It cannot explain 0 or ∞, which are not aspects | `INFERRED`; the limit is `DERIVED` |
| 8 | Does it explain the 42 intersections? | it changes their dependency graph, not their number. Under pairing, the 42 become 21 mirrored cell-pairs (§6.3) | `DERIVED` |
| 9 | Does it produce contradictions? | yes, two. Time is both a member of the list and the medium of the list. And an acentric operation axis next to a centred aspect axis reproduces the polarity, which is either the model's best result or its most suspicious coincidence | `INFERRED`, see §4.3 |

### 2.3 The Time problem, stated plainly

If Time is `FD-07`, it is one of the seven. If it is the medium, it is the frame of the seven. A member cannot
normally be the frame of its own list.

There are two ways out, and neither is established:

| Escape | Statement | Cost |
| --- | --- | --- |
| **T-a** Time is a member that happens to be unpaired | the list has six paired members and one unpaired member, and "medium" is only a nickname for unpaired | loses the claim that time is the condition of the pairs |
| **T-b** Time is the medium and is listed with the aspects because that is where it acts | the list is ordered by time, so its unpaired member is also its frame | needs a reason why an ordered list may contain its own ordering principle |

This package uses **T-a** wherever a structural claim is made, because it needs no extra premise. It uses
"medium" only as a description of the unpaired role. `14` keeps the question open.

### 2.4 Why the 3 + 1 echo is weak evidence

Finding the same shape twice in one package is not two observations. The four transformations were read as
three changes plus one coordination **by this package**, in the same cycle that read the seven as three pairs
plus a medium. An agent that has just built a 3 + 1 pattern will find 3 + 1 elsewhere.

The echo is recorded because a later reader should know it exists. It is not counted as support for the pairing
model, and `09` does not give it a row of its own.

## 3. The twelve principalities

### 3.1 The finding that must be preserved

`RECOVERED`: no definition of `P-01`–`P-12` is in the record, and the owner states that none is recovered
(S-15). The twelve labels are his (S-17). Two labels are written as alternative phrases, which is itself
evidence that they are prompts, not settled names.

What the last cycle said about them — that they are "profiles, not cells, because 42 is not divisible by 12" —
does not follow. Divisibility is not a requirement for a structural relation. A structure can relate to another
without dividing it: seven colours can classify an arbitrary number of objects, and a profile can cover any
number of cells.

So the constraint is withdrawn (S-82, S-83) and the six candidate types are tested below.

### 3.2 The six candidate types

Tests: **T1** fits the count twelve without inventing sizes; **T2** fits the 42 field without contradiction;
**T3** fits `P-13` not being a peer; **T4** fits the owner's twelve labels; **T5** needs no invented data;
**T6** can be settled by one cheap question.

| Model | What a principality is | T1 | T2 | T3 | T4 | T5 | T6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M1 partition | a disjoint set of cells | fail: 42/12 is not integral | pass | pass | fail | fail: no sizes exist | pass |
| M2 profile | an activation pattern over all 42 cells | pass | pass | pass | fail | fail: no metric, no threshold | unclear |
| M3 domain | a subject area the field is used to describe | pass | unclear | pass | partial | pass | unclear |
| M4 transformational function | a kind of change | pass | pass | pass | fail | fail: collides with the four | pass |
| M5 relationship | a relation between elements | pass | pass | pass | partial: only `P-06` says RELATIONSHIP | fail | unclear |
| M6 ordinal character | the character of one count, one to twelve | pass | pass | pass | **strong** | pass | pass |

### 3.3 Why M6 is the leading candidate

Read the twelve labels against their positions:

| Position | Owner label | Does the label belong to this count? |
| --- | --- | --- |
| 1 | UNITY | one thing, undivided — yes, and it fits at no other position |
| 2 | DUALITY | two — yes, and nowhere else |
| 3 | TRIAD | three — yes, and nowhere else |
| 4 | STRUCTURE | four as the first stable structure (tetrad, tetrahedron) — plausible, weak |
| 5 | HUMAN SCALE / UNRESOLVED ROLE | five as the human count (hand, senses) — plausible, weak; the label itself says the role is unresolved |
| 6 | RELATIONSHIP / PERFECT NUMBER | 6 = 1 + 2 + 3, the first perfect number — **names its number** |
| 7 | FOUNDATIONAL DIMENSIONS | there are seven dimensions — **names its count** |
| 8 | RECURRENCE / BALANCE | eight as return and equilibrium (the octave, 2³) — plausible |
| 9 | THREEFOLD COMPLETION | 9 = 3 × 3 — **names its arithmetic** |
| 10 | DECAD / DECIMAL COMPLETION | the decad — **names its number** |
| 11 | BEYOND TEN | eleven is the first count past ten — **names its position** |
| 12 | ORDERED MULTIPLICITY | twelve as the highly composite, orderable count — plausible |

Nine of the twelve labels are specific to their position. Five of them name a number or a count that matches.
A label list written in an arbitrary order would not do this. The simplest explanation is that the labels
describe the character of each count.

Under M6 the architecture becomes self-describing: **two of the twelve are the two generators.** `P-06` is 6,
the number of operations; `P-07` is 7, the number of aspects. So `42 = P-06 × P-07`, conditionally on M6. And
`P-13` is the thirteenth character, which is also `6 + 7`.

### 3.4 What this does to the field

Under M6 the principalities are **not** structures of the 42-cell field. They are characters of counts. The
field is still `6 × 7`; the principalities are a separate register that includes 6 and 7 as characters.

That is a real change of type, and it has three consequences:

1. The earlier "profile" model is **downgraded to third**. It was chosen because partition failed; that is not
   a reason to choose profile.
2. The divisibility argument disappears entirely. It was answering a question M6 does not ask.
3. `P-13` can be both the thirteenth character and the integrator, with no conflict: character and function are
   different properties of the same position.

### 3.5 What would refute M6

- one owner definition of a principality that is not a count character;
- a label that fails at its own position (a stronger candidate for `P-04`, `P-05` or `P-08` than the one given
  here);
- a demonstration that the label order was chosen for another reason, e.g. alphabetical or by theme.

The last is the real risk. Two labels are alternative phrases, which suggests the owner was still deciding. M6
is therefore `INFERRED — CANDIDATE`, and `14` lists the single sentence that settles it.

### 3.6 The constraints, rebuilt

The old K-1 to K-7 are replaced. A definition must satisfy these, whatever type it turns out to be:

| # | Constraint | Basis |
| --- | --- | --- |
| K-1′ | it must state a **function**: what it does that no other principality does | the project's own rule that a name is not a definition |
| K-2′ | it must state its relation to the two axes, or say explicitly that it has none | the axes are the only named structure |
| K-3′ | it must not be a synonym of one of the four transformations | otherwise the count double-counts operators |
| K-4′ | it must be applicable to one concrete case and one counter-case | a definition without a case cannot be tested |
| K-5′ | it may share a name with an axis, provided it is marked as a count character | forced by the owner's own `P-07` label |

K-5′ replaces the old K-5, which the owner's label contradicted. A constraint that forbids the owner's own data
is a constraint on the wrong object.

## 4. The polarity

### 4.1 The owner's words, unchanged

S-04: six is associated with negative / bad; seven with positive / good. S-28: the earlier record had no
polarity, so this is an addition.

### 4.2 What arithmetic does and does not give

Arithmetic gives **no sign**. `6 = 13 − 7` and `7 = 13 − 6` are symmetric. Neither number is negative in the
arithmetic sense, and neither is larger in any way that would make it "better". So the polarity is not a
mathematical result. It is the owner's symbolism, and this section asks what structure, if any, it expresses.

### 4.3 The structural reading: acentric and centred

Two premises:

1. The seven aspects are three pairs plus one unpaired member (`INFERRED`, S-50).
2. A set of odd size has a fixed point under a reversal involution; a set of even size need not (S-46).

Then:

```text
7 aspects  = 3 pairs + 1 fixed point   ->  centred
6 operators = 3 pairs + 0 fixed points ->  acentric
```

`DERIVED`. "Negative" and "positive" become **acentric** and **centred**. The negative pole is the structure
with no distinguished element; the positive pole is the structure with one.

Three checks on this reading:

| Check | Result |
| --- | --- |
| Does it use only the owner's numbers and names? | yes |
| Does it explain why he said six was negative before he had a mechanism? | it explains what the difference is; it cannot explain his history |
| Is "negative" really "defective"? | **no**. Six is fully partitioned into pairs; it is complete under pairing. It lacks a fixed point, not a member |

The last row matters. The reading does not say six is worse. It says six has no centre. A three-pair structure
with no centre is a perfectly good structure; it is the structure of an opposition with nothing holding it.

And this is the point where the reading connects to the directive's instruction. A moral reading would need
"acentric" to mean "bad". Nothing in the architecture supplies that step. The structural reading stops one step
short, on purpose.

### 4.4 The nine domains, and what each one actually supports

| Domain | Structural statement | Symbolic expression | Moral application | Class |
| --- | --- | --- | --- | --- |
| Mathematics | odd sets can be centred, even sets need not be | none needed | none | `MATHEMATICAL` (S-46) |
| Geometry | a fixed point under reversal is a centre; six points have none | the centre as origin | none | `MATHEMATICAL` |
| Physical systems | **caution**: periodic crystals allow 2-, 3-, 4- and 6-fold symmetry and exclude 7-fold (S-47) | — | — | external; it points the *other* way |
| Biological systems | no structural polarity established; bilateral and radial forms occur at many counts | six- and seven-fold forms both exist | none | `UNRESOLVED` |
| Information | an even message needs one check symbol to carry a check on itself (S-48) | the check bit as witness | none | analogy only |
| Perception | one object, two descriptions; the perspective page demonstrates it | the view from a position | none | software-verified, architecture `UNRESOLVED` |
| Philosophy | opposition with and without a mediating term | the mediator | none | `INFERRED` |
| Symbolism | the owner's negative/bad and positive/good | the two poles | **the owner's**, not derived | `OWNER-DEFINED` |
| Moral reasoning | none: a moral predicate needs an agent, a norm and a consequence; the architecture supplies none | — | not licensed | `CONTRADICTED` as a derivation |

The physics row is the one that keeps this honest. Six-fold symmetry is the highest rotational symmetry a
periodic crystal can have. Seven-fold is the one nature forbids in a periodic lattice. If a reader takes
"positive" to mean "the way nature works", the physical evidence points the other way. The structural reading
survives that; a "seven is better" reading does not.

### 4.5 The information analogy, and its limit

A message of even length can be split into pairs with nothing left over. To check it, a system adds one
symbol. That symbol is the unpaired element, and its whole job is to carry a record of the others.

This is the closest external analogue found for "the unpaired member is the one that keeps the record". It is an
**analogy**, and its limit is sharp: a single parity symbol detects an odd number of errors and corrects none.
Correction needs several check symbols. So the analogy supports "the unpaired element carries a check", and it
does **not** support "the unpaired element repairs the system". `P-13`'s correction function is wider than
anything a parity bit does.

### 4.6 The moral test

Before any moral use of the polarity, three things must be named:

1. the **agent** the predicate applies to;
2. the **norm** that makes one pole better;
3. the **consequence** that follows from being on one pole.

If any is missing, the use is unsupported. The architecture supplies none of the three. It also cannot: the
polarity is a property of two counts, and a count is not an agent.

This is why `02` §4 C-4 stands unchanged: a statement that a person or group is on the negative pole has no
basis in the architecture.

## 5. The five levels

### 5.1 Each level's function

| Level | Count | Function | Could another level do this job? |
| --- | --- | --- | --- |
| generator A | 6 | the operation axis: what is done | no; an axis is not a sum or a product |
| generator B | 7 | the aspect axis: what is acted on | no |
| sum | 13 | the union of the axes; the cycle's length | no; a union is not an axis |
| product | 42 | the field: one cell per operation-aspect pair | no |
| operators | 4 | the kinds of change that move a unit | no; an operator set is not a count of elements |

`DERIVED`. The five roles are distinct in kind, not only in number, and no two can be swapped.

### 5.2 Duplicated functions, found and tested

Three overlaps exist between levels. Each is real, and each is resolved by a distinction that can be tested.

| Overlap | The two statements | Test | Result |
| --- | --- | --- | --- |
| `FP-02` vs Transformation | "produce a new configuration" vs "existing configurations changing" | can a procedure produce a change of a different type? | yes: generation can produce a new kind (`T3`), not only a reconfiguration (`T2`) |
| `FP-04` vs Transalignment | "join tested parts" vs "coordination, verification, integration, reconnection" | can one outcome be produced by several procedures? | yes: coordination can follow integration or completion |
| `FP-05` vs `P-13` | "decide the whole meets its purpose" vs "recognition, evaluation, verification" | when is each applied? | `FP-05` decides **at the time**; `P-13` evaluates **after the fact** and holds the record |

### 5.3 Procedures and outcomes

`INFERRED`, and it is the resolution of the first two overlaps:

> the six are **procedures**; the four are **outcomes**. The mapping is many-to-many.

| Case | Procedure | Outcome |
| --- | --- | --- |
| a text is split into claims | decomposition (`FP-01`) | reconfiguration (`T2`) |
| a split reveals a category the analysis did not have | decomposition (`FP-01`) | expansion (`T3`) |
| two people agree a shared definition | verification (`FP-03`) or completion (`FP-05`) | coordination (`T4`) |
| a capacity is expressed for the first time | generation (`FP-02`) | actualisation (`T1`) |

The many-to-many relation is what proves the levels are different. If the mapping were one-to-one, the four
would be a renaming of four of the six, and the five levels would have four.

### 5.4 Circularity, checked

There is a circle on the surface: thirteen is `6 + 7`; six and seven are identified by their roles; the roles
are identified by the numbers. `13` is "the processes and the dimensions" and the processes are "the six".

The circle is broken by the record. The owner asserts the counts independently: six processes, seven
dimensions, thirteen principalities, four transformations, forty-two intersections (S-01, S-65, S-66). The
numbers label lists that were asserted before the labels. So the definitions are not circular; they are
**underdetermined**. The counts are given, the contents are not.

That distinction matters for the stop rule: an underdetermined system is not broken, and more prose will not fix
it.

### 5.5 Necessary and sufficient?

**Necessary:** yes, for the five counts the owner named. Each does a job no other does.

**Sufficient:** no. The five levels are not a partition of the architecture's structural features. Two features
sit outside them:

- the **polarity**, which is a relation between two of the levels, not a sixth level;
- the **cycle** `0 → 13 → ∞ → 0`, which is a traversal of the levels, not a level.

So "five structural levels" is exactly true as a statement about the owner's five numbers, and false if read as
"the architecture has five kinds of structure". `13` shows both.

## 6. The forty-two field

### 6.1 The form

| Property | Value | Class |
| --- | --- | --- |
| Size | 42 = 6 × 7 | `MATHEMATICAL` |
| Rows, columns | 6 slots × 7 aspects | `CANDIDATE` (the axes), `RECOVERED` (the names of the seven) |
| Cells with a question | 42 | `DERIVED` |
| Cells with an answer | 0 | `RECOVERED` |
| Dependency edges | 84, two per cell | `DERIVED` from the two-parent rule |
| Cells instantiated in software | 3, partial | `RECOVERED` |

### 6.2 What a cell relates

A cell relates one operation to one aspect. It does not relate two principalities: the audit's 13 × 13 grid did
that, and it is a different object (S-31). Both can exist; merging them would be a category error.

### 6.3 Twenty-one mirrored pairs

`DERIVED`, conditional on `P-1`: if the six operations are three pairs, then for each of the seven aspects the
field contains three operation-pairs. So:

```text
3 pairs × 7 aspects = 21 cell-pairs
21 × 2 = 42 cells
```

This is a sharp prediction. It says the 42 cells are not 42 independent questions; they are 21 questions each
asked twice, once from each pole of an operation pair. A six-name list that does not pair, or a pairing that
does not hold across all seven aspects, refutes it.

It also gives a cheap test for the owner: name one operation pair, and say whether its two members act on the
same aspect in opposite ways. One answer settles a third of the field.

### 6.4 What would refute the field model

- a cell that cannot be stated as a question;
- a dependency that points at a cell which does not exist;
- a filled cell whose row or column is unnamed;
- a demonstration that a cell relates three or more elements at once.

The first three are gated by `check_package.py`. The fourth has not been tested.

## 7. The event coordinates

### 7.1 The proposal

`E = (t, p, a, o)`: measured time, place, the actualising act, the observer. The map to the seven aspects is in
`06` §1: `t` → `FD-07`, `p` → `FD-03`/`FD-04`, `a` → `FD-05`/`FD-06`, `o` → `FD-01`/`FD-02`.

### 7.2 Seven cases

| Case | `t` | `p` | `a` | `o` | What the four coordinates miss |
| --- | --- | --- | --- | --- | --- |
| a stone falls | yes | yes | potential motion → actual motion | the observer, not the stone | the law or cause that makes it fall |
| a cell divides | yes | yes | capacity → division | the observer | the parent–daughter lineage: a relation between units |
| a spoken sentence | yes | yes, inside/outside the conversation | what could be said → what was said | speaker and hearer are both `FD-01` | the **content**, and the addressee as a second subject |
| `2 + 2 = 4` | degenerate: atemporal | degenerate | the operation is actual; the result was potential | not applicable | **necessity**: it could not have been otherwise |
| a build of software | yes | yes | design → artefact | the builder and the user | the **specification**: what it was supposed to do |
| a human decision | yes | yes | options → choice | **collapses**: decider and observer are the same unit | a second-order view: who observes the decider |
| a change of view | yes | constant | the capacity to see otherwise → the new view | the coordinate that changes | the **reason** for the change: the evidence that moved it |

### 7.3 What each coordinate contributes

| Coordinate | Contributes | Cannot supply |
| --- | --- | --- |
| `t` | order, duration, before/after; it is what makes `P-13`'s nine-step chain a history | necessity; an atemporal object has no `t` |
| `p` | the boundary that makes inside and outside meaningful | scale, or which boundary matters |
| `a` | the mode: what was possible and is now actual | whether the actualisation was intended |
| `o` | whose present it is; the subject/object split | a second subject, when the observer is the unit itself |

### 7.4 Event, observer, context, or all three?

The four coordinates describe a **situation**, not an event. `o` is observer-relative, `p` is context, `t` is
context, and only `a` describes what happened to the unit. So the set mixes three kinds of thing:

```text
a  -> the event
t  -> its context in time
p  -> its context in space
o  -> the observer for whom it is present
```

That is a defensible frame, and it is not an ontology of events. Stated as a frame, the model is consistent
with `06` §1. Stated as an ontology, it is false, because two events with the same four coordinates can differ
in cause, meaning and consequence.

### 7.5 A fifth coordinate?

The seven cases point at one missing property: **relations between units**. Four of the seven cases miss it
(the cell's lineage, the addressee, the specification, the second-order observer).

A candidate fifth coordinate is `R`, for the participants or relations an event involves. It is **not adopted**,
for a concrete reason: adding a coordinate changes the aspect count from seven to eight, which changes the
field from 42 to 48, the sum from 13 to 14, and every count in the package. That is not a refinement; it is a
different architecture, and it is the owner's to decide.

So the package keeps `(t, p, a, o)`, records the gap, and states the test: find an event that two observers
describe identically in all four coordinates but disagree about in cause or meaning. The seven cases above
suggest several exist.

## 8. What the investigation changed

| Change | Was | Now | Reason |
| --- | --- | --- | --- |
| thirteen's primary function | six pairs plus a medium | the size of the union of the two axes | the union needs no unproven pairing |
| `P-13` | the medium | one of two candidates; the integrator fits the owner's verbs better | the owner's verbs are operations |
| the twelve | profiles over the field | a candidate ordinal-character model leads; profile is third | the labels are ordinal-specific |
| the polarity | symbolic or moral, unresolved | structural: acentric versus centred, with the moral step explicitly not taken | premise S-46 plus the pairing model |
| the four transformations | mutually exclusive | exclusive as descriptions, co-occurring in events | metamorphosis and borrowed capability both overlap |
| the five levels | five roles | five roles, plus two features outside them | polarity and the cycle are not levels |
| the event coordinates | fills the seven aspects | describes a situation, not an event ontology | four of seven cases miss relations |
| V1 | the strongest result | a theorem that carries no design information | holds for every n |

None of these changes required a new definition. Each one narrowed a claim to what the evidence supports.
