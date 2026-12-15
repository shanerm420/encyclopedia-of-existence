# 04. The forty-two-intersection matrix

**Depends on:** `01-unified-model.md` §5; `02-registers.md` §1–§2; `03-transformations-mathematics.md` §1.
**Feeds:** `05-knowledge-architecture.md` (concept coordinates); `08-completion.md`.

The machine-readable matrix is `04-matrix-42.csv`, rebuilt by `integration/tools/make_matrix.py`.

---

## 1. What a cell is

The owner's rule is the whole specification:

> A cell is not automatically a law, a principle or a scientific discovery. It is a location where two
> elements interact. (`architecture-working-map.md` §3, `ORIGINATED`)

So the matrix is a **map of questions with locations**, not a table of findings. Filling a cell with a
conclusion before both axes are named would be the exact error the record was built to prevent.

## 2. The form

| Property | Value |
| --- | --- |
| Rows | 6 process slots, `FP-01`…`FP-06` |
| Columns | 7 aspects, `FD-01`…`FD-07` |
| Cells | 42, each with a unique id `MX-42[FP-0n|FD-0m]` |
| Fields per cell | id, slot, candidate label, **label origin**, dimension id and name, question, dependencies, failure when absent, status |
| Status values | `QUESTION`, `PROVISIONAL`, `TESTED`, `FILLED`, `CONTRADICTED` |
| Current content | 42 of 42 questions; **0 of 42 answers** |

The row labels carry the candidate H-01 verb in a separate column. Nothing in the question text depends on
that verb being right: the question is "what does *this operation* do to *this aspect*", and the operation is
identified by its slot.

### 2.1 The origin column

Every row carries `label_origin`: *"H-01 agent-derived from the recorded six terms; NOT owner-named"*. It is
the same string in all 42 rows, and the checker requires it.

Why a column and not a footnote: a candidate label is the easiest thing in this package to misread later as a
recovered name. The project has already made that error once (`anti-loop-protocol.md`). A field that travels
with the data cannot be lost when the document is quoted.

Two candidate sets exist, and they differ. The other one, proposed in conversation, is *interaction, boundary,
exchange, organization, feedback, transformation*. It is recorded in `21` `R-01` and appears in no cell.

## 3. The eight questions the directive asks of every cell

The directive asks eight things of each intersection. Six of them are columns; two are rules.

| Directive question | Where it is answered |
| --- | --- |
| What happens at this intersection? | the `question` column — this is what is not yet known |
| What function does it perform? | the required function of the slot (§1 of `02`) applied to the aspect |
| What other intersections does it depend on? | the `depends_on` column, by a fixed rule (§3.1) |
| What does it enable? | the next slot's cell in the same column, by the dependency rule |
| What does it transform? | the aspect named by the column: a cell changes its own aspect, not another |
| What information does it receive or produce? | the `if_absent` column states the loss when it does not operate |
| What happens when it is absent or malfunctioning? | the `if_absent` column |
| How does it participate in the whole? | the `depends_on` graph: every cell has exactly two parents |

### 3.1 Why every cell has exactly two parents

`depends_on` is fixed by construction, not chosen per cell:

1. **The previous slot, same aspect.** The six operations form a cycle (the owner's six-term method), so
   operation *n* receives what operation *n−1* produced. `FP-01` depends on `FP-06`.
2. **The paired aspect, same operation.** The aspects are three pairs plus a medium. A claim about a subject
   with no objective counterpart cannot be checked; a claim about what is inside with no statement of the
   outside has no boundary. So each cell depends on its pair's cell at the same slot. `FD-07` has no pair,
   so it depends on `FD-06`: a statement about time needs something actual to be the time of.

`INFERRED`, and it follows from the pairing hypothesis (`01` §3) and the cycle (`02` §1). If the pairing is
refuted, rule 2 becomes "no aspect dependency", and the matrix loses fourteen edges.

This rule is the reason the matrix is more than a list: it is a directed graph with 42 nodes and 84 edges,
and the checker verifies that every edge points at a cell that exists.

## 4. Three instances in the built software

These are **not** answers to cells. They are places where the existing screens already perform an operation
on an aspect, which shows the field is not empty in practice. Class `INSTANCE`.

| Cell | Operation × aspect | What the software already does | Limit |
| --- | --- | --- | --- |
| `MX-42[FP-03|FD-02]` | verification × objectivity | the mechanical checks treat the answer as measurable text: word counts, `jaccard` overlap, `longestRun`, length gates | it measures the text, not the physics |
| `MX-42[FP-01|FD-05]` | decomposition × potentiality | the diagnostic step separates the assumption that failed from the capacity that survived | it decomposes the learner's account, not the world |
| `MX-42[FP-05|FD-01]` | completion × subjectivity | the screen refuses to declare the learner complete; it hands the judgement to the learner and the marker | completion at the subjective aspect is deliberately not automated |

The third row is an architectural reason for a software behaviour, not a comment on it. The screen does not
score the model because completion at `FD-01` cannot be decided by the screen. That is the kind of
consequence the matrix is supposed to produce.

**Correction, cycle 5.** The second and third rows above were checked against the tree and no file supports
them. They were written from memory of an earlier design. They are withdrawn as observations, and both
locations are `QUESTION` in `05-field-observations.csv`. Only the first row is supported, by
`prototype/score-core.js`. See `22` §4.

## 5. Promotion rule

A cell moves from `QUESTION` to `FILLED` only through this ladder. Each step names the artefact that must
exist. No step can be skipped.

| Step | Required artefact | Who can supply it |
| --- | --- | --- |
| `QUESTION` → `PROVISIONAL` | a one-sentence proposed answer, class `INFERRED`, with its reasoning | the agent, labelled |
| `PROVISIONAL` → `TESTED` | a check that could fail: a case, a measurement, or a worked example with a stated outcome | the agent or a reviewer |
| `TESTED` → `FILLED` | the owner's ruling that the sentence states the intended relation, **or** an independent replication | the owner or an independent reviewer |
| any → `CONTRADICTED` | a case where the sentence fails | anyone, with the case |

`FILLED` does not mean "true". It means "this is the architecture's stated relation, and it survived its
test". That distinction is the same one the defect register uses.

### 5.1 What each step requires as evidence

| Step | Evidence required | What it may claim |
| --- | --- | --- |
| `QUESTION` | the location and its question | that something is worth investigating |
| `OBSERVATION` | an occurrence that happened, a source that can be opened, a method another person can repeat | that this happened here, once, under these conditions |
| `TESTED` | a defined examination, its result, and a stated limitation | that this was examined, with this outcome, up to this limit |

Two rules follow. A test of the software is not a test of the location. A result is not a law. The register
built from these rules is `05-field-observations.csv`, and its analysis is `22`.

## 6. Regeneration under new names

If the owner supplies six process names:

1. edit `CANDIDATE` in `tools/make_matrix.py`;
2. run it;
3. run `tools/check_package.py`.

The 42 questions change wording where they name the operation. The ids, the columns, the dependencies and
the failure modes do not change. That is the form surviving a change of label — the test of §8 step 8 in
`01-unified-model.md`.

If the owner also rules that the six are not three pairs, rule 2 of §3.1 is removed, and the matrix keeps one
parent per cell. The matrix still works; it is thinner.

## 7. Coverage, stated plainly

| Measure | Value |
| --- | --- |
| Cells with a question | 42 / 42 |
| Cells with a proposed answer | 0 / 42 |
| Cells with a test | 0 / 42 |
| Cells ruled by the owner | 0 / 42 |
| Cells instantiated in software | 3 / 42 (partial, `INSTANCE` only) |

A matrix of forty-two questions is a real deliverable. A matrix of forty-two answers would be a fabrication.
The difference is the whole reason this document exists.
