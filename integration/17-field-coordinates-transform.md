# 17. The field, the event, and the transformation framework

**Depends on:** `16-recovery-and-ordinal.md`; `04-matrix-42.md`; `10-model-investigations.md`;
`11-mathematics-and-boundaries.md`; `06-time-perspective-control.md`.
**Feeds:** `19-owner-recovery-package.md`; `20-completion.md`.

---

## 1. The forty-two intersections: what can be said now

### 1.1 The form is complete, the content is not

`6 × 7 = 42`. Every cell holds a question, two dependencies and a failure mode. None holds an answer. That has
not changed and this cycle did not change it.

### 1.2 What a cell needs, in order

A cell `MX-42[FP-0n|FD-0m]` can be described only when three things exist:

| Need | State | What it blocks |
| --- | --- | --- |
| the operation's name and function | no name; a `CANDIDATE` function from `H-01` | every row label |
| the aspect's definition | no definition for any of the seven | every column label |
| a rule for what a cell records (`D-02`) | the owner's rule **"A cell is a location, not a law."** It forbids filling a cell with an asserted relation | what a filled cell would say |

So the binding constraint is **both axes**, and the first one is the six names: a row cannot be labelled at all,
while a column can at least show the owner's scaffold name.

### 1.3 What each aspect definition must supply, and what it would unblock

| Aspect | What a definition must supply | Cells it would let a reader describe |
| --- | --- | --- |
| `FD-01` Subjectivity | what makes a description the description of an experience, and whose | 6 |
| `FD-02` Objectivity | whether it means measurement or agreement between observers | 6 |
| `FD-03` Inside | whether the boundary is spatial, relational or informational | 6 |
| `FD-04` Outside | whether it is the complement of Inside, or an independent term | 6 |
| `FD-05` Potentiality | whether the gloss "under changed conditions" is the definition | 6 |
| `FD-06` Actuality | whether actuality is a state or a limit case of potentiality | 6 |
| `FD-07` Time | whether it is physical time, experienced time, or order | 6 |

Each definition unblocks six cells, and no more, because a column is one aspect across six operations.

### 1.4 Which cells can be described from existing evidence

**None can be answered**, and the owner's rule now forbids answering one by assertion: a cell is a location,
not a law. Three are partially instantiated in the built software. Those are instances of an
operation on an aspect, not statements about the architecture:

| Cell | Operation × aspect | What the software already does | What it does not establish |
| --- | --- | --- | --- |
| `MX-42[FP-03|FD-02]` | verification × objectivity | the mechanical checks treat the answer as measurable text: counts, overlap, run length, length gates | that the check measures the physics |
| `MX-42[FP-01|FD-05]` | decomposition × potentiality | the diagnostic step separates the failed assumption from the capacity that survived | that the decomposition is the architecture's decomposition |
| `MX-42[FP-05|FD-01]` | completion × subjectivity | the screen refuses to declare the learner complete | that completion at a subjective aspect is decidable at all |

### 1.5 The answer for the owner package

The field needs, in this order: the six names; then the seven definitions or a confirmation of the scaffold;
then one sentence on what a cell records. No other input unblocks a cell. `19` asks for exactly those three.

## 2. The event: a situation, relations, and a record

### 2.1 The limitation, restated

The four coordinates `(t, p, a, o)` fill the seven aspects exactly. They also fail four of seven test cases
(`10` §7.2), and all four failures have the same shape: **a relation to another unit is missing.** The cell's
lineage, the addressee, the specification, and the second-order observer are not in the tuple.

### 2.2 The refinement: two layers, no new coordinate

Add nothing to the tuple. Put two labelled layers around it:

```text
E = ( u , s , R , N )
u : the unit the event happens to
s : the situation      s = (t, p, a, o)
R : the relation set   other units, and the type of relation
N : the record         who holds it, in what form, with what interpretation
```

`INFERRED`, and it is a description layer, not a structural change. The seven aspects are untouched. The 42
cells are untouched. Nothing in the count changes, which is why this refinement is safe where a fifth
coordinate would not be (`10` §7.5).

### 2.3 What each layer carries

| Layer | Answers | Example: a cell divides |
| --- | --- | --- |
| `u` | what the event happens to | this cell |
| `s` | when, where, in what mode, for whom | 14:02, in the medium, capacity → division, for the observer |
| `R` | to what other units, and how | parent cell (lineage); the medium (support) |
| `N` | who records it, and what they take it to mean | a microscope image; "growth", not "repair" |

### 2.4 The seven cases, re-run

| Case | `s` closes the gap? | `R` closes it? | `N` closes it? | What is still missing |
| --- | --- | --- | --- | --- |
| a stone falls | yes | not needed | not needed | the law or cause |
| a cell divides | partly | **yes**: lineage | yes | the mechanism |
| a spoken sentence | partly | **yes**: addressee | **yes**: what was understood | the content as meaning |
| `2 + 2 = 4` | no: `t` and `p` degenerate | not needed | not needed | **necessity**: it could not be otherwise |
| a build of software | partly | **yes**: the user | yes | the specification, until `N` records it |
| a human decision | partly | **yes**: the decider is a unit among others | **yes**: the second-order view | the norm the decision is judged by |
| a change of view | yes | not needed | **yes**: the evidence that moved it | nothing structural |

`R` closes three of the four original failures. `N` closes the fourth, and adds the distinction between what
happened and what was recorded.

### 2.5 What the layers do not fix, and should not pretend to

- **Causation.** No layer names a cause. A law is not a unit and not a relation between units.
- **Necessity.** `2 + 2 = 4` is true without a time or a place. The model describes contingent events; a
  necessary truth is not one.
- **Scale.** `R` says *which* other units, not at what level.
- **The norm.** A decision is judged against a standard the model does not contain.

So the honest claim is: `(u, s, R, N)` describes **a situated event and its record**. It does not describe
causes, norms or necessary truths.

### 2.6 The distinctions the directive asked for

| Distinction | How the model draws it |
| --- | --- |
| event vs situation | the event is `u` plus what changed in `s`; the situation is `s` alone. Two events can share a situation and differ in `u` |
| event vs its representation | `N`. The event is not the record, and a record can be wrong about the event |
| observer vs observed | `N` names the holder of the record; `u` is what is observed. A unit can hold a record of itself, which is the case that collapsed `o` |
| interactions over time | a series of `E` values, with `R` carrying the same units across the series. This is a sequence of records, not a new coordinate |

`INFERRED` throughout. Nothing here changes the seven aspects or the field.

### 2.7 The test that would refute the refinement

If every case that needs `R` can be described by naming a second unit inside `p`, then `R` is redundant with
place. The cell-lineage case is the counter-example: the parent is not a place, and the relation (lineage) is not
a location. Until that counter-example is answered, the layer stays.

## 3. The four transformations: a decision framework

### 3.1 The four aspects of an event that can change

| Term | What changes | Question that identifies it |
| --- | --- | --- |
| Transformance | a **capability**: possible → expressed | was there a capacity before, and is it expressed now? |
| Transformation | a **form**: arrangement of the same parts | can the after be described in the before's vocabulary? |
| Transcendence | a **space**: what can be described at all | does the after need vocabulary the before did not have? |
| Transalignment | an **alignment**: the agreement between records | do two records agree afterwards, with neither erased? |

This is the framework the directive asked for. It classifies **what changed**, not the whole event.

### 3.2 The decision procedure

Apply in this order; the first that passes is the primary type.

```text
1. Is the change between two records, with neither erased?        -> Transalignment
2. Does the after need vocabulary the before did not have?        -> Transcendence
3. Is a capacity expressed that existed before?                   -> Transformance
4. Can the after be described in the before's vocabulary?         -> Transformation
5. None of these?                                                 -> not a transformation
```

Order matters. T4 first, because it is about a relation, not the unit. T3 before T1, because expansion is the
stronger claim. T1 before T2, because a mode change is not a rearrangement.

### 3.3 When more than one applies

| Rule | Statement |
| --- | --- |
| R1 | Name every aspect that changed. Do not force one. |
| R2 | The **primary** type is the change that altered what the unit could do next. |
| R3 | A secondary type is recorded only if it is separately observable. |
| R4 | If two types fit and neither alters what the unit could do next, the event is **undecidable** in this framework, and that is recorded rather than resolved by preference. |

### 3.4 Seven domains, one case each

| Domain | Case | Primary | Secondary | Why the primary wins |
| --- | --- | --- | --- | --- |
| physical | water freezes | Transformation | — | same substance, new arrangement |
| biological | caterpillar → butterfly | Transformation | Transcendence | the plan was already there; new capabilities appear |
| information | a message is re-encoded without loss | Transformation | — | same content, new form |
| technological | a telescope makes a new question askable | Transcendence | — | the space of askable questions expanded |
| social | two departments adopt one definition | Transalignment | — | two records agree, neither erased |
| mathematical | a proof is found for a known conjecture | Transcendence | — | a new space of derivations opens; the statement was already true |
| perceptual | the perspective page, both controls | Transalignment | — | two descriptions are reconciled; the sheet never changes |

### 3.5 Boundary rules: when a term does **not** apply

| Do not use | When |
| --- | --- |
| Transformance | there was no prior capacity. Then it is a description of an act, not an actualisation |
| Transformation | the after cannot be described in the before's vocabulary. Then it is expansion, or a different unit |
| Transcendence | the apparent new vocabulary is a renaming. Test: does any new question become answerable? |
| Transalignment | one record is erased or overwritten. That is replacement, not coordination |
| any of the four | nothing changed, or the change is a change of observer only |

### 3.6 The borrowed-capability case, in the framework

| Aspect | Changed? | Type |
| --- | --- | --- |
| capability of the user | expressed, but only while the support is present | Transformance |
| form | no | — |
| space of the user's descriptions | no: nothing becomes sayable that was not | not Transcendence |
| alignment between the helper's record and the user's | yes | Transalignment (secondary) |

So the event is `Transformance (primary) + Transalignment (secondary)`, and the term "Transcendence" does not
apply to the user. This is the same answer as `11` §4.6, now derived from the framework rather than asserted.

### 3.7 What the framework is not

- It is not a sequence. The order in §3.2 is a test order, not a chronology.
- It is not a ranking. Transcendence is not higher than Transformance.
- It is not a measurement. Nothing here produces a number.
- It is not the owner's definition of the four. It is a decision procedure built on his four statements, and it
  is `INFERRED`.

## 4. Verdict for this document

The field stays at 42 questions and 0 answers, and the reason is now exact: both axes are needed, and the
operation axis is the first blocker. The event model gains two layers that close three of its four failures
without changing any count. The four transformations gain a decision procedure, a multi-term rule, seven domain
cases and five boundary rules, so a classification can now be checked by a second person rather than argued.
