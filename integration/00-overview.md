# The Encyclopedia of Existence — integrated architectural package

**Cycle:** 2. **Date:** 2026-12-13. **Started:** 04:01:33Z.

**State at start, verified:** HEAD `244bc25`; 370 tracked files; no remote; nothing pushed; two tags
(`audit-baseline-2026-12-12`, `closure-start-2026-12-12`); one deleted `__pycache__` file in the working tree,
which is build output and not content.

**Baseline checks, reproduced before any edit:**

| Check | Command | Result |
| --- | --- | --- |
| Screen tests | `node prototype/screen-tests.js` | PASS 53 of 53 |
| Contract invariants | `python3 audit/2026-12-12/closure/tools/check_v3.py` | 36 invariants, 1 failed (R13 ethics basis absent — intended) |
| Mutation tests | `python3 audit/2026-12-12/closure/tools/mutate_v3.py` | 20 of 20 caught |
| Hash sweep | `python3 audit/2026-12-12/closure/tools/hash_sweep.py` | 283 of 283 match, coverage explained |

The repository is preserved. Nothing in the previous cycle is deleted or overwritten. This package is additive.

---

## 1. What this package is

One system, written as one set of linked documents. It is not twenty-two reports. The directive's twenty-two
deliverables are **sections** of seven documents, and each section names the deliverables it carries.

The question this package answers is not "what does the record say?" — cycle 1 answered that in `recovery/`.
The question is: **how do the recovered parts work as one architecture, and what is still missing to make that
architecture operate?**

Three things are kept apart on every line, as the project requires:

- what the owner stated,
- what arithmetic proves,
- what this package reasons out and could be wrong about.

## 2. The class system used on every claim

| Class | Meaning | Who can overturn it |
| --- | --- | --- |
| `ORIGINATED` | Stated by the owner as his own principle. Cited to the record or to his instruction. | Only the owner |
| `MATHEMATICAL` | Arithmetic that has been computed and checked here. | Nobody; it is arithmetic |
| `RECOVERED` | A fact about the record itself, e.g. "no such name exists in any of the nine commits". | A new record |
| `DERIVED` | Follows from `ORIGINATED` and `MATHEMATICAL` statements by steps written out in full. No new content is added. | A step found to be invalid |
| `INFERRED` | A structural reading that this package constructs. It may be wrong. Reasoning is given. | Evidence, or the owner |
| `CANDIDATE` | A proposed assignment of owner vocabulary to an owner slot. Awaiting a ruling. | The owner |
| `WORKING HYPOTHESIS` | The record's own term for a provisional assignment. Same force as `CANDIDATE`; the record's word is kept where the record uses it. | The owner |
| `UNKNOWN` | No definition has been recovered. Nothing is guessed in its place. | A recovered definition |

A `DERIVED` statement is not stronger than its premises. If the owner withdraws a premise, the derivation falls.

## 3. The twenty-two deliverables, and where each one lives

| # | Deliverable | Section | Document |
| --- | --- | --- | --- |
| 1 | Complete architecture overview | §1–§3, whole | `00-overview.md`; `01-unified-model.md` |
| 2 | Six-process definitions | §4 | `02-registers.md` |
| 3 | Seven-dimension definitions | §2 | `02-registers.md` |
| 4 | Forty-two-intersection matrix | whole | `04-matrix-42.md`; `04-matrix-42.csv` |
| 5 | Thirteen-principality register | §3 | `02-registers.md` |
| 6 | Five-level structural model | §5 | `01-unified-model.md` |
| 7 | Polarity model | §6 | `02-registers.md` |
| 8 | Transformance, Transformation, Transcendence, Transalignment | §1 | `03-transformations-mathematics.md` |
| 9 | V1–V8 definitions | §2 | `03-transformations-mathematics.md` |
| 10 | Mathematical and geometric relationship register | §2–§5 | `03-transformations-mathematics.md` |
| 11 | Zero-through-thirteen regenerative cycle | §7 | `01-unified-model.md` |
| 12 | Form/function development methodology | §8 | `01-unified-model.md` |
| 13 | Time/place/now model | §1–§2 | `06-time-perspective-control.md` |
| 14 | Perspective educational module | §3 | `06-time-perspective-control.md` |
| 15 | Satan-as-control conceptual investigation | §4 | `06-time-perspective-control.md` |
| 16 | Unified Encyclopedia knowledge architecture | §1–§4 | `05-knowledge-architecture.md` |
| 17 | Story/Game integration specification | §5–§6 | `05-knowledge-architecture.md` |
| 18 | Technical regression and performance report | §1–§2 | `07-verification-and-release.md` |
| 19 | Source verification register | §3 | `07-verification-and-release.md` |
| 20 | Independent technical-review package | §4 | `07-verification-and-release.md` |
| 21 | Ethics and research-release status | §5 | `07-verification-and-release.md` |
| 22 | Final completion and next-cycle assessment | whole | `08-completion.md` |

## 4. Reading order and dependencies

```text
00 overview (this file)
  |
  v
01 unified model  -------------------------+
  |                                       |
  +--> 02 registers (axes, levels, P)     |
  |       |                               |
  |       v                               |
  |    04 matrix 42  <--------------------+
  |       |
  +--> 03 transformations and mathematics
  |       |
  +--> 05 knowledge architecture (Encyclopedia / Story / Game)
  |       |
  +--> 06 time, perspective, control
  |       |
  v       v
07 verification and release
  |
  v
08 completion and next cycle
```

Every document has a header that names what it **depends on** and what it **feeds**. No document claims a
result that its upstream does not supply. `integration/tools/check_package.py` tests that the dependency
headers point at files that exist, that the six, seven, four, five, thirteen and forty-two counts all appear
where they should, and that every relation in `integration/relations.json` carries a class and an evidence
field.

## 5. The one model in one paragraph

The architecture describes **units of existence**. A unit is described by **seven aspects** (three polar
pairs and one medium: Subjectivity/Objectivity, Inside/Outside, Potentiality/Actuality, and Time). A unit is
acted on by **six operations**. The forty-two intersections are where an operation meets an aspect. The
thirteen **principalities** are the twelve regions plus one integrator; thirteen is also the sum of the two
axes, so the integrator is the medium in which the regions occur. The **four transformations** are the
operator set: actualize, reconfigure, expand, reconcile. The **five structural levels** are not a stack; they
are two generators (6, 7), two derived structures (sum = 13, product = 42) and one operator set (4). The
**cycle** `0 → 1 … 13 → ∞ → 0` is a spiral, not a circle: it returns to 0 carrying a record, and the integrator
owns the record.

That paragraph is `INFERRED` as a whole. Each of its clauses has its own class in `01-unified-model.md`, and
each one can be attacked separately.

## 6. What this package does not do

- It does not name the six processes. No name exists in any of the nine commits, and none is invented.
- It does not define `P-01`–`P-12`. It states the constraints a definition must satisfy.
- It does not fill the forty-two cells with conclusions. It fills them with the question each cell asks, the
  cell's dependencies, and the failure it produces when absent. A cell becomes `FILLED` only when an owner
  definition and an evidence record exist.
- It does not run a study, contact a participant, or claim ethics approval. The freeze holds.
- It does not claim independent validation. Every test here is the implementing agent's own test.

## 7. The change manifest

| Path | Change | Why |
| --- | --- | --- |
| `integration/00-overview.md` | added | this map |
| `integration/01-unified-model.md` | added | the integrated model, levels, cycle, methodology |
| `integration/02-registers.md` | added | six, seven, thirteen, polarity, count-collision register |
| `integration/03-transformations-mathematics.md` | added | four transformations, V1–V8, new readings, geometry status |
| `integration/04-matrix-42.md` | added | cell semantics and worked cells |
| `integration/04-matrix-42.csv` | added | the forty-two rows, machine-readable |
| `integration/05-knowledge-architecture.md` | added | concept model, domains, Story/Game spec, vertical slice |
| `integration/06-time-perspective-control.md` | added | time/place/now, perspective validation, Satan-as-control |
| `integration/07-verification-and-release.md` | added | reproduced tests, new tests, sources, review, ethics |
| `integration/08-completion.md` | added | completion decision, stop rule, next cycle, time |
| `integration/relations.json` | added | the relationship register, machine-readable |
| `integration/tools/check_package.py` | added | the gate for this package |
| `prototype/perspective.html` | edited | fourth event in the table; frame note; no behaviour change |
| `prototype/screen-tests.js` | edited | N10 boundary tests, N9 storage-failure tests |

No existing recovery, audit, registry or source file is modified. The audit record and the recovery record
stand as written.

## 8. Provenance

Owner material is cited to a path and a line where the record holds it, and to `OWNER-INSTRUCTION` where it
comes from the master directive for this cycle. Where the record does not hold it, the text says so.
Agent-generated structure is marked `INFERRED` or `CANDIDATE` at the point of use, not only in a preface.

The time record is in `08-completion.md` §6. It is taken from tool output, not estimated.
