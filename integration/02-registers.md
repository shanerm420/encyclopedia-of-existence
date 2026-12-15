# 02. The registers: six, seven, thirteen, and the polarity

**Depends on:** `01-unified-model.md` §3–§7; `src/framework/architecture-working-map.md`;
`src/framework/integrated-architecture.md` §2.3; `registry/principalities.json`.
**Feeds:** `04-matrix-42.md`, `05-knowledge-architecture.md`.

---

## 1. The six processes

### 1.1 What the search established

`RECOVERED`: there is no process name in the project. The search covered:

- all files in all nine commits (`git rev-list --all`, then `git grep` on each commit);
- the duplicate corpora: `corpus/`, `verified-corpus/`, `github/`, `baseline-42.md`, `m2.md`, `m2r2.md`;
- `recovery/00`–`09`;
- every `src/framework/*` record;
- every `research/**` record;
- `out/**` working papers;
- `audit/**` statements about the six.

The only occurrences of `FP-01`…`FP-06` are declarations that the identifiers are reserved and unnamed
(`registry.md`; `conceptual-integration-register.md`; `integrated-architecture.md` §2.1). The owner's own
statement is recorded at `architecture-working-map.md` §7 and is about *verified recovered definitions*.

This is a searched absence, not an assumption.

### 1.2 The slots

The directive requires eight fields for each process. For an unnamed process, seven of the eight can be given
as a **requirement** and one cannot be given at all.

| Field | `FP-01` | `FP-02` | `FP-03` | `FP-04` | `FP-05` | `FP-06` |
| --- | --- | --- | --- | --- | --- | --- |
| Original name | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` |
| Original explanation | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` |
| Intended function (required) | separate a unit into usable parts | produce a new configuration | test a configuration | join tested parts | decide the whole meets its purpose | reopen the whole |
| Basis of the requirement | field must produce inputs | field must produce candidates | record's verification requirement | owner's governing chain | owner's completion requirement | owner's regeneration requirement |
| Relations | feeds `FP-02` | feeds `FP-03` | gates `FP-04` | feeds `FP-05` | gates `FP-06` | returns to `FP-01` |
| Owner example | none recovered | none recovered | none recovered | none recovered | none recovered | none recovered |
| Source location | `registry.md` (identifier only) | same | same | same | same | same |
| Evidence class | `CANDIDATE` function | `CANDIDATE` | `CANDIDATE` | `CANDIDATE` | `CANDIDATE` | `CANDIDATE` |
| Unresolved | name, statement, range, unit of work | same | same | same | same | same |

The functions are not arbitrary. They are the six terms of the owner's own six-step method, stated in this
cycle's instruction: **DECOMPOSITION → GENERATION → VERIFICATION → INTEGRATION → COMPLETION →
REGENERATION** (`OWNER-INSTRUCTION`). The assignment is `CANDIDATE H-01`, not a recovered definition.

### 1.3 Candidate H-01, examined

| Test | Result |
| --- | --- |
| Is it six? | yes |
| Is it the owner's vocabulary? | yes, stated by him as the governing cycle |
| Is it cyclic? | yes, regeneration returns to decomposition |
| Does it connect to the numerical layer? | yes: its first three terms are `GA-01`, the owner's generative arithmetic |
| Does every member read as an operation? | **no** — Integration and Completion read as states as much as operations |
| Does it pair? | **no** — no pairing is visible, which puts prediction P-1 at risk |

**Verdict:** `CANDIDATE`, held. It is the best-supported six-item owner cycle in the record, and it is not
confirmed. The matrix uses the slot id, so a rejection costs one column and no questions.

### 1.4 What would settle it

One list of six names and six one-line statements from the owner. Nothing else in this package needs to
change: `04-matrix-42.csv` has a `process_slot` column and a `candidate_label` column, and the second can be
replaced without touching the first.

## 2. The seven dimensions

### 2.1 Recovered names

`ORIGINATED`, supplied 12 December 2026, marked `WORKING SCAFFOLD` by the owner, recorded in the order he
wrote them (`integrated-architecture.md` §2.3). The `FD-01`…`FD-07` numbers are a proposed filing order, not
an assignment by him.

| Id | Name | Function (reading) | Pairs with | Example of use in the project | Unresolved |
| --- | --- | --- | --- | --- | --- |
| `FD-01` | Subjectivity | whose experience registers the unit | `FD-02` | the learner's own prediction, `reconstruction.html` step `s1` | definition; whether it admits degree |
| `FD-02` | Objectivity | what is measurable from outside | `FD-01` | the recorded temperature in the engine scenario | definition; whether it is intersubjective agreement or measurement |
| `FD-03` | Inside | what the boundary contains | `FD-04` | the screen's own state: `state.why0`, `state.route` | whether spatial or relational |
| `FD-04` | Outside | what the boundary excludes or admits | `FD-03` | the evidence panel, which is shown and not authored by the learner | whether it is the complement of `FD-03` |
| `FD-05` | Potentiality | what may become possible under changed conditions | `FD-06` | the learner's capacity before the revision step | whether the gloss is a definition (record decision D-25) |
| `FD-06` | Actuality | what the unit is | `FD-05` | the committed explanation at step `s1` | definition |
| `FD-07` | Time | when, how long, in what order | none | `state.committedAt`, `state.finishedAt`, UTC | definition; relation to physical time |

The example column is `INFERRED USE`: it shows that each name already has a working instance in the built
software. It is not an owner example and it does not define the dimension.

### 2.2 The structure

`INFERRED` (`01-unified-model.md` §3): three pairs and one medium.

```text
FD-01 <-> FD-02   whose
FD-03 <-> FD-04   where
FD-05 <-> FD-06   whether
FD-07             when
```

The record's own caution is kept: the pairs are *written* as pairs, and complementarity is not established
(`integrated-architecture.md` §2.3). So the pairing is used as a **hypothesis with a test**, not as a fact.
The test is P-1/P-2 in `01-unified-model.md` §9.

### 2.3 Why no definition is written here

A definition would have to say what makes something subjective rather than objective. The record does not
say, and the owner has not ruled. Writing one would fill the most load-bearing gap in the architecture with
an agent's philosophy. The register keeps `UNKNOWN` and gives the function the definition must perform.

## 3. The thirteen principalities

### 3.1 `P-13`, recovered

| Field | Content | Class |
| --- | --- | --- |
| Name | Thirteenth Principality | `ORIGINATED` |
| Statement | "accounts for the integration, recognition, evaluation, verification and recursive correction of the consequences that arise throughout the system" | `ORIGINATED` |
| Nine-step chain | intended, specified, understood, executed, happened, happened indirectly, emerged unexpectedly, discovered afterward, must be corrected or reconstructed | `ORIGINATED` |
| Ten cases | intended/anticipated/unanticipated × occur/not-occur, plus condition-changing, recursive, unrealised, late-significant | `ORIGINATED` |
| Levels | (1) unintentional consequences as a cross-cutting property; (2) the Thirteenth as the machinery that owns them | `ORIGINATED` |
| Distinction | it is not the principle of unintended consequences | `ORIGINATED` |
| Structural role | relates 6 and 7, connects the thirteen, operates across 42, participates in the four, relates the cycle back to itself | `ORIGINATED` requirement; mechanism `INFERRED` |
| Status | `PROVISIONAL` | record |

The model's addition is only the mechanism: `01-unified-model.md` §7.1 reads it as the **medium**, the
analogue of Time among the aspects. That is `INFERRED` and is prediction P-3.

### 3.2 `P-01`–`P-12`, unrecovered

| Id | Owner label | Repository name | Definition | Status |
| --- | --- | --- | --- | --- |
| `P-01` | UNITY | none | none | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` |
| `P-02` | DUALITY | none | none | same |
| `P-03` | TRIAD | none | none | same |
| `P-04` | STRUCTURE | none | none | same |
| `P-05` | HUMAN SCALE / UNRESOLVED ROLE | none | none | same |
| `P-06` | RELATIONSHIP / PERFECT NUMBER | none | none | same |
| `P-07` | FOUNDATIONAL DIMENSIONS | none | none | same |
| `P-08` | RECURRENCE / BALANCE | none | none | same |
| `P-09` | THREEFOLD COMPLETION | none | none | same |
| `P-10` | DECAD / DECIMAL COMPLETION | none | none | same |
| `P-11` | BEYOND TEN | none | none | same |
| `P-12` | ORDERED MULTIPLICITY | none | none | same |

`RECOVERED`: the labels come from the owner's instruction, not from the repository
(`registry/principalities.json`; `audit/2026-12-12/closure/G-principality-definitions.md`). Two of them are
phrased as pairs of alternatives ("HUMAN SCALE / UNRESOLVED ROLE"), which is itself evidence that the labels
are prompts for a decision, not names of settled elements.

### 3.3 Constraints any definition must satisfy

The architecture now constrains what a principality can be. A definition that fails one of these tests is
not a principality of this architecture, whatever else it may be.

| # | Constraint | Basis |
| --- | --- | --- |
| K-1′ | It must state a **function**: what it does that no other principality does | the project's rule that a name is not a definition |
| K-2′ | It must state its relation to the two axes, or say explicitly that it has none | the axes are the only named structure |
| K-3′ | It must not be a synonym of one of the four transformations | otherwise the count double-counts operators |
| K-4′ | It must apply to one concrete case and one counter-case | a definition without a case cannot be tested |
| K-5′ | It may share a name with an axis, provided it is marked as a count character | forced by the owner's own `P-07` label |

**Two constraints were withdrawn in cycle 3.**

| Withdrawn | Why |
| --- | --- |
| K-1, "a region or profile of the field, not a cell" | it rested on `42 / 12 = 3.5`, and divisibility is not a requirement for a structural relation. A structure need not divide another to relate to it (S-83) |
| K-5, "must not be a synonym of an aspect" | the owner's own label `P-07` is `FOUNDATIONAL DIMENSIONS`, which is the name of the aspect axis. A constraint that forbids the owner's own data constrains the wrong object (S-82) |

K-5′ replaces K-5. The label `FOUNDATIONAL DIMENSIONS` is evidence that the twelve are **count characters**, not
that they are regions. `10` §3 tests that reading against five alternatives and keeps it as a candidate.

### 3.4 What this register does not do

It does not assign a candidate meaning to any of the twelve. The directive permits labelled inference; it
does not make inference cheap. An inferred meaning here would immediately become a cell content, then a
lesson, then a claim, and the chain from owner to learner would be broken at its first link. The register
stops at the constraint, which is the most that evidence supports.

## 4. The polarity model

### 4.1 The owner's statement

> 6 is associated with negative / bad. 7 is associated with positive / good.
> (`architecture-working-map.md` §1, `ORIGINATED`)

The record adds that the earlier `foundational-numbers.md` had recorded 6 and 7 as complementary symbolic
groupings with **no polarity**, and that the polarity is an addition, not a correction.

### 4.2 What the polarity is not

- It is **not** a finding. It is the owner's symbolism, stated as his principle.
- It is **not** a moral classification of cells. The field is a product of the two axes; if the axes carry
  opposite valences, every cell is mixed by construction. A cell cannot inherit "good" or "bad" from one
  axis without misreading the product.
- It is **not** a licence to classify people, groups or principalities as evil. Nothing in the record
  attaches the polarity to an agent.

### 4.3 The structural reading

`INFERRED`: the negative pole is the axis of **opposition without a medium**, and the positive pole is the
axis of **opposition held inside a medium**.

```text
6 operations = three pairs, no medium   -> each pair is an unresolved opposition
7 aspects    = three pairs + Time       -> each pair is held in a medium
```

Under this reading "negative" and "positive" describe **structural completeness**, not value: six is the
count you get when the containing term is removed. That is exactly `6 = 7 − 1`.

This reading has three virtues. It uses only the owner's numbers and names. It explains why he said six is
negative before he had a mechanism. And it makes a prediction: a six-item list that includes a medium-like
member would not be negative in this sense.

It has one serious weakness, and it must be stated: **the owner's words are "negative / bad" and "positive /
good", and this reading softens "bad" into "incomplete".** The record does not authorise that softening. It is
offered as a structural interpretation for his ruling, and the register keeps his wording unchanged beside it.

### 4.4 Derived consequences

| # | Consequence | Class |
| --- | --- | --- |
| C-1 | The Thirteenth integrates a negative-class and a positive-class number, so it cannot carry either valence alone | `DERIVED` from 13 = 6 + 7 and R-11 |
| C-2 | Every cell of the field is a product of one negative-class and one positive-class axis, so no cell is pure | `DERIVED` |
| C-3 | Polarity belongs to the axes, not to individual operations or aspects; an operation is not "evil" | `DERIVED` from C-2 |
| C-4 | A statement that a person or group is on the negative pole has no basis in the architecture | `DERIVED` from C-3 |

C-1 is a real constraint on `P-13`: any definition that makes the Thirteenth purely good contradicts the
arithmetic of its own number. C-4 matters for the Satan-as-control concept (`06-time-perspective-control.md`
§4) and for any future use of the polarity in teaching.

### 4.5 The test

The polarity model is settled the moment the owner says which he means:

The working interpretation for cycle 3 is **structural first**, as the directive instructs:

```text
six  = acentric  = three pairs, no fixed point
seven = centred    = three pairs + one fixed point
```

That is a `DERIVED` reading, conditional on the six pairing (`10` §4.3). It explains the owner's polarity without
giving it moral content, and it stops one step short of any moral claim.

| Option | What follows | Status |
| --- | --- | --- |
| (a) symbolic only | the valences stay the owner's symbolism and derive nothing | still open |
| (b) structural | C-1 to C-4 stand, and "negative" means "acentric" in teaching | **the working interpretation**, not a ruling |
| (c) moral | C-1 to C-4 are withdrawn, and the matrix needs a warning on every cell | not licensed by the record |

The ruling is still the owner's. The package proceeds on (b), says so wherever it uses the polarity, and does
not present (b) as his decision.

## 5. The count-collision register

Six structures in this project share a count with another structure. A shared count is not a connection
(`research/architecture/thirteen-part-architecture.md` §2–§3). This table exists so that no later reader
merges two of them by accident.

| Count | Structure A | Structure B | Same object? | Rule |
| --- | --- | --- | --- | --- |
| 6 | the process axis (unnamed) | the six-term method (decomposition … regeneration) | **no** — one is an axis, one is a method | H-01 is a candidate *assignment*, not an identity |
| 7 | the aspect axis (named scaffold) | the `miniature-01` checklist (relation as unit, continuity, …) | **no** — a taxonomy and a checklist | never substitute one for the other |
| 7 | the aspect axis | the learner-test quality rubric `D1`–`D7` | **no** — an assessment instrument | the rubric scores a transcript, not an aspect of existence |
| 5 | the five structural levels (6, 7, 13, 4, 42) | the access levels `L1`–`L5` | **no** — element classes vs presentation depth | `L5` in a lesson is not "the fifth structural level" |
| 5 | the five structural levels | the five senses of present/time in `recovery/04` | **no** | see `06` §1 |
| 13 | the principalities | the cycle positions 0–13 | **partly** — 1–12 and 13 are the same numbering | the cycle is the traversal; the principalities are the regions |
| 13 | the principalities | the 13 × 13 audit grid | **no** — the grid is an audit construct | the native matrix is 6 × 7 |
| 42 | the intersections | the number of months in 3.5 years, etc. | **no** | arithmetic coincidence has no standing |
| 4 | the transformations | the four seasons, the four humours | **no** | no evidence of a link |

The last two rows are in the table because they are the first comparisons a reader makes. Putting them here,
in the "no" column, is cheaper than arguing about them later.

## 6. Summary of what is defined and what is not

| Element | Named | Defined | Count fixed |
| --- | --- | --- | --- |
| Process axis | no | no | 6 (`CANDIDATE`) |
| Aspect axis | yes (scaffold) | no | 7 (`CANDIDATE`) |
| Principalities | 13 labels (owner), 1 name (`P-13`) | `P-13` only | 13 (`ORIGINATED`) |
| Transformations | yes | one-line statements, not conditions | 4 (`ORIGINATED`) |
| Intersections | by id only | no cell | 42 (`MATHEMATICAL`) |

The architecture is complete as a **form** and incomplete as a **content**. That sentence is the shortest
true summary of the six and the seven, and it is the reason `08-completion.md` separates form completion
from content completion.
