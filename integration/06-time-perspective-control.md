# 06. Time, place, now; perspective; and the control proposition

**Depends on:** `01-unified-model.md` §3; `02-registers.md` §2; `03-transformations-mathematics.md` §1;
`recovery/04-present-time-place.md`; `recovery/05-satan-as-control.md`.
**Feeds:** `05-knowledge-architecture.md` (the perspective lesson is a concept record); `08-completion.md`.

---

## 1. The event as a point in the field

Cycle 1 proposed four coordinates for a present event (`recovery/04` §4, `PROPOSED`):

```text
E = (t, p, a, o)
t : measured time
p : place
a : the action or expression that actualizes it
o : the observer for whom it is present
```

Put beside the seven aspects, the four coordinates fill them exactly:

| Coordinate | Aspect(s) | Count |
| --- | --- | --- |
| `t` measured time | `FD-07` Time | 1 |
| `p` place | `FD-03` Inside / `FD-04` Outside | 2 |
| `a` the actualizing act | `FD-05` Potentiality → `FD-06` Actuality | 2 |
| `o` the observer | `FD-01` Subjectivity / `FD-02` Objectivity | 2 |
| | **total** | **7** |

`DERIVED` by matching the two lists, then `INFERRED` as a claim about the architecture: **an event is one
point in the seven-aspect field.** The seven are not a list beside the event model; they are its coordinates.

Three consequences follow, and each is testable:

1. **Time is unpaired in both models.** It is the only single coordinate in `E` and the only unpaired aspect.
   That is a consistency check on `01` §3. It is not independent evidence, because both models were built by
   the same agent in successive cycles. It is a consistency result and is labelled as one.
2. **Place is a pair, not a point.** A place is where the boundary is; to state it is to state what is
   inside and what is outside. A theory of place that names only a coordinate has named the boundary and not
   the content.
3. **"Now" is the act, not the timestamp.** In the model, now is the point at which `FD-05 → FD-06` occurs
   for an observer. That is exactly the owner's proposition: "the present is the point at which potential
   becomes actual" (`OWNER-STATED`, cycle 1). The timestamp `t` is a coordinate of the event; it is not the
   event's presentness.

### 1.1 The five senses stay apart

`RECOVERED` from `recovery/04` §2, and unchanged: physical time, experienced duration, the present (observer-
relative simultaneity), place, and now (the act of actualization). The first four are established; the fifth
is the owner's philosophical claim. The model does not reduce one to another, and it does not present the
fifth as physics.

### 1.2 What would refute §1

- an event that cannot be located by one of the four coordinates;
- an aspect that plays no role in any event;
- a demonstration that "now" is fully described by `t` and `o`, with no act.

None of these has been shown. None has been excluded either.

## 2. How an idea becomes a communication, and then an action

The chain below is the model applied to expression. Each arrow is a step, and the step type is named.

```text
  idea                      potential, FD-05, held by a subject (FD-01)
   |  T1 Transformance: the capacity becomes an expression
  utterance or text         actual (FD-06), observable (FD-02), bounded (FD-03/04)
   |  writing detaches it from the speaker's t and p
  record                    a thing that outlives its present
   |  a reader, in a different now (FD-07), with their own FD-01
  understanding             the record becomes a capacity in the reader (FD-05)
   |  T1 again
  action                    a new event, with its own E
```

`INFERRED`, and it uses the four transformations correctly: only T1 appears twice, because only T1 converts a
capacity into an expression. Understanding is not a Transformation of the text; it is the text becoming a
capacity in a reader. That distinction is what stops "the message transferred" from being said when what
happened is "the reader built something".

### 2.1 The reconstruction screen is a case of this chain

| Chain element | In the screen |
| --- | --- |
| idea | the learner's explanation of the engine's limit |
| T1 | the answer is typed and committed; `state.committedAt` is recorded |
| record | the reconstruction record, with a content hash and UTC timestamps |
| detached from the speaker | the record is copied out; the tab can close |
| a reader in a different now | the marker, later, reading the copied text |
| understanding | the marker's reading, which is not the learner's meaning by default |
| action | a score, a revision request, or a corrected teaching step |

This is why the record must carry its uncertainty. If the record drops what the learner was unsure about, the
reader cannot reconstruct the speaker's `now`, and the record becomes a claim the learner did not make. That
is the architectural reason for the required `uncertainty` field in `05` §1.

## 3. The perspective module

### 3.1 What it demonstrates

`prototype/perspective.html` shows one sheet of writing under controlled changes of view. It is a simulation,
not a recording of a physical demonstration.

| Event | What happens | What changes | Is it shown? |
| --- | --- | --- | --- |
| Retinal inversion | the lens forms an inverted image; the brain accounts for it | the image on the retina | no — needs an eye and a diagram |
| Mirror reversal | one axis is reflected | the image, relative to the viewer | yes — "Mirror the footage" |
| Camera orientation | a recording is made from a position | the viewpoint | yes — "Look from the back" |
| Digital flip | pixels are remapped | the file | yes — the CSS transform |

The page keeps four statements apart: established optics, a construction (the transform), a symbolic reading,
and a philosophical proposal. It does not claim that reality depends on an observer.

### 3.2 Validation, 2026-12-13

Measured in the cloud browser at two viewports, with the transition settled (700 ms) before each reading.

| Check | 1440 × 900 | 390 × 844 |
| --- | --- | --- |
| Page title | "Perspective: one sheet, three views" | same |
| `main` width | 860 px | 375 px |
| Sheet width | 520 px | 277 px |
| `documentElement.scrollWidth` vs `innerWidth` | 1425 ≤ 1440, no horizontal overflow | 375 ≤ 390, no horizontal overflow |
| Table rows | 4 | 4 |
| Console errors | 0 | 0 |

Transform states, read from `getComputedStyle`:

| State | Computed transform | Reading |
| --- | --- | --- |
| default | `none` | as written |
| mirror only | `matrix(-1, 0, 0, 1, 0, 0)` | x reflected |
| back only | `matrix3d(-1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1)` | x and z reversed |
| both | `matrix3d(1, 0, 0, 0, 0, 1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1)` | x preserved, z reversed → readable |
| reset | `none` | as written |

### 3.3 A defect found by this validation, and fixed

With both controls on, the page's caption said the writing was readable again, but the CSS did not do it. Both
`.stage.flip .sheet` and `.stage.turn .sheet` set `transform`, and the later rule won, so only the 180° turn
was applied and the text stayed mirrored. The computed transform at that state was a rotation, not the
composition the caption described.

Fix: one additional rule, `.stage.flip.turn .sheet { transform: scaleX(-1) rotateY(180deg); }`. The measured
result is the fourth row above: x preserved, z reversed. The 1440 screenshot shows `TIME, PLACE, NOW`
readable with both buttons pressed.

This is a caption-versus-behaviour defect, not a physics error. It is recorded because a page that claims a
composition must perform it.

### 3.4 Limits

- The module is a simulation. A real lesson needs a clear sheet, a marker, a camera, and one reversed clip.
- Retinal inversion is stated, not shown.
- One browser was used. There is no second browser and no screen reader. The accessibility check is the
  semantic structure and the `aria-pressed` state, not a real assistive-technology test.
- The page has no narration and no assessment. It is a demonstration, not a lesson with an outcome.

### 3.5 Its place in the educational architecture

The lesson teaches one idea: **the object is fixed; the path to the viewer is not.** In the model that is the
`FD-01`/`FD-02` pair — one object, a subject's view and an objective description — and the operation that
brings two views into agreement is **Transalignment**, not Transformation. The sheet is not edited. The
records are reconciled. That connection is what makes this page part of the Encyclopedia rather than a
standalone toy.

## 4. The control proposition

### 4.1 The proposition, preserved

> "Satan was the control in the experiment."

`OWNER-STATED METAPHYSICAL PROPOSITION`. It is not established, not tested, and not a project finding.
Nothing in the repository supports an experiment. The nearest related text is an analogy about a separated
counterpart remaining connected to its source (`research/unity-differentiation-reintegration.md:169`), which
is not a design.

Preserving it means: not discarded, not upgraded, and not silently given a meaning the owner did not state.

### 4.2 What a control is

| Sense | What it requires |
| --- | --- |
| negative control | a treatment expected to produce the effect, and a condition expected to produce none |
| positive control | a validated effect |
| comparison condition | one variable changed, the rest held |
| held-constant condition | the factor named and fixed |
| baseline | a measured starting value |

A control is meaningless without **what it controls for**. So the proposition implies a treatment, an
outcome, and a comparison. It names none of them.

### 4.3 Three readings, not chosen

| Reading | What "control" would mean | What it would need |
| --- | --- | --- |
| (a) opposition as negative control | the condition that shows what happens without the good | a system, an outcome, two conditions, and everything else held |
| (b) contrast as comparison condition | the contrasting case that makes the other visible | a shared measure both conditions can be scored on |
| (c) moral agency as the tested variable | the availability of a real alternative | a population, a choice, an outcome |

They are not equivalent: (a) is an experiment in the ordinary sense, (b) is a semantic claim, (c) is a claim
about agency. Choosing one would change the owner's meaning. None is chosen.

### 4.4 What the architecture adds, and what it forbids

The model does three things to this proposition, all of them constraints rather than answers.

1. **It forbids identifying the figure with the negative axis.** The record says 6 is associated with
   negative and 7 with positive. It does **not** say that any agent is the negative pole. Equating Satan with
   6 is an inference nobody made, and this package does not make it.
2. **It forbids moral labelling of cells or axes.** `02` §4 C-2 to C-4: the field is a product of two axes,
   so every cell is mixed; polarity belongs to the axes; and a statement that a person or group is on the
   negative pole has no basis in the architecture.
3. **It locates the missing structure precisely.** In the field model a control is a **contrast between two
   outcomes at two locations**. The proposition therefore needs two cells named and one outcome measured —
   which is exactly the set of definitions that is missing.

### 4.5 The five operational definitions that are missing

1. The outcome: what is measured, or what would count as a result.
2. The treatment: what is tested against the control.
3. The unit: a person, a system, a world, a narrative.
4. The constants: what is held fixed while the control varies.
5. The comparison: what result counts for the proposition, and what against it.

Without 1–5, "control" is a metaphor. A metaphor can be true in its own register. It cannot be tested.

### 4.6 Status

| Field | Value |
| --- | --- |
| Class | `OWNER-STATED` metaphysical proposition |
| Evidence in the repository | none for the experiment; one analogy, marked |
| Testable as written | no |
| Operational definitions needed | 5, listed above |
| Attribution | the owner |
| Disposition | preserved, unresolved, not discarded |
| What would move it | the outcome and the two conditions, from the owner |

No experiment was designed. Designing one and attributing it to the owner is the exact failure this section
exists to prevent.
