# H. Source reconciliation: the two 42-cell matrices

| Field | Value |
| --- | --- |
| Deliverable | Source reconciliation, requested 13 December 2026 |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Scope | Read-only investigation of committed history. No source file changed. |

## 1. The two artefacts

| | Canonical matrix | Committed matrix |
| --- | --- | --- |
| File | `research/unified-fractoid/data/field-42.csv` | `integration/04-matrix-42.csv` |
| Axes | six foundations × seven processes | six process slots × seven aspects |
| Status | Canonical per decision `Q-03` | Historical and alternative per decision `Q-03` |
| Cells | 42 | 42 |
| Content | 36 `INFERENCE`, 6 `QUESTION`, 0 `TESTED` | 4 `TESTED` (tool tests), 38 `QUESTION`, 0 answers |
| Origin | Directive of 13 December 2026 | Commits `1e4b441` and `4770b81`, 13 December 2026 |

Both files exist. Neither overwrites the other. That is the arrangement the owner directed.

## 2. The commit trail

Verified with `git log` and `git show -s` on the chat branch.

| Commit | Date | Message | What it shows |
| --- | --- | --- | --- |
| `8cadd70` | 2026-12-12 | Fix the audit baseline in version control | The seven aspect names enter `src/framework/integrated-architecture.md`. Tag `audit-baseline-2026-12-12` |
| `1e4b441` | 2026-12-13 | Integrate the architecture into one model and gate the package | `integration/04-matrix-42.csv` is added, with the aspects as columns |
| `4770b81` | 2026-12-13 | Carry the provenance of every row label in the matrix data | A `label_origin` column is added to every row |
| `3cd708d` | 2026-12-13 | State the timing spread exactly, not as a round ten times | HEAD at the start of this research |

**What is not in any commit.** A search of every commit for `Containment, Exchange, Regulation`, for `Unified Fractoid`, and for the six foundation names returns nothing. The cosmic six and seven entered the project on 13 December 2026, in the directive, and not through version control.

## 3. What the trail establishes

1. **The aspects came first.** They were in the tree at the audit baseline, on 12 December.
2. **The matrix was built later, on those aspects.** The CSV was added on 13 December, after the baseline. Its columns are not an accident of the CSV; they inherit the baseline scaffold.
3. **The matrix row labels were never owner names.** The `label_origin` column added at `4770b81` says so in every row: "H-01 agent-derived from the recorded six terms; NOT owner-named".
4. **The cosmic names are newer than the matrix.** They are not a recovery of a lost axis. They are a specification made after the matrix existed.

## 4. The artefact is a hybrid, and that is the finding

| Part | Author | Status |
| --- | --- | --- |
| Seven column names | Owner, 12 December 2026, marked `WORKING SCAFFOLD` | Real owner vocabulary, superseded as axes |
| Six row labels | Agent, `H-01` | Candidate only, never adopted |
| Cell contents | Agent | Questions, plus four tool tests |

**So the committed matrix is not a corrupted copy of the canonical one.** It is a different construction with one owner-supplied axis and one agent-supplied axis. That is exactly why it cannot be the canonical Cosmic Cycle matrix, and exactly why it should be kept: it records what the project actually built at that stage.

## 5. The overlap, measured

A shared count is not a connection. The overlap is small enough to state exactly.

| Comparison | Shared names | Detail |
| --- | --- | --- |
| Six foundations against seven aspects | **1**: `Time` | The only shared axis name |
| Seven processes against `H-01` row labels | **3**: `Decomposition`, `Generation`, `Integration` | The `H-01` labels are agent-derived, not owner names |
| Canonical field against committed field (as ordered pairs) | **0** | No cell has the same pair of axes |

**The one shared axis name is the one the decision moves.** `Time` is the only word that appears on both axes, and it is the word whose placement the directive changes: from column 7 in the committed matrix to row 2 plus a cross-cutting parameter in the canonical one. That is not a coincidence to build on. It is the precise point of the correction.

## 6. Reconciliation rules, now in force

| Rule | Reason |
| --- | --- |
| Preserve `integration/04-matrix-42.csv` unchanged | It is evidence of the 13 December state, and the owner directed preservation |
| Do not relabel its rows or columns | A relabel would destroy the evidence that the axes were different |
| Do not claim it is the canonical matrix | Decision `Q-03` says otherwise |
| Do not transfer its four `TESTED` rows | They are software tests (gate wording, timing, content identifier, rebuild identity), not architecture tests |
| Keep one canonical matrix | `data/field-42.csv`, six foundations by seven processes |
| Record the discrepancy in the register | `C-67` holds it, with `C-25` for the aspects |

## 7. What would close the history question

One item is still open, and it is `Q-04` in `G-open-questions.md`: **were the seven aspects intended as a second framework, or only as matrix columns?**

The evidence points one way and does not settle it:

- The aspects were supplied on 12 December as an owner `WORKING SCAFFOLD`, in the same instruction that supplied the four transformations.
- They were used as columns, never as a framework with its own relations.
- The 13 December directive removes them as axes and does not say whether the framework survives.

**Not blocking.** The canonical work does not depend on the answer. If the aspects are a second framework, they join Framework A, Framework B and the numeric register as a fourth list, and nothing already built changes.

## 8. What this reconciliation adds

1. A dated commit trail for both axes.
2. The finding that the committed matrix is a **hybrid** — owner columns, agent rows — and therefore was never canonical.
3. An exact overlap count: 1 shared axis name, 3 shared process words, 0 shared cells.
4. Six rules that keep both artefacts intact.
5. One residual history question, with its evidence, that does not block the research.
