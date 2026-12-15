# F. Master relationship graph

| Field | Value |
| --- | --- |
| Deliverable | F |
| Data | `data/field-42.csv` (42 rows). This file holds the structure and the analysis, not the rows. |
| Status | `RESEARCH RECORD — NOT APPROVED` |

## 1. Five frameworks, as typed objects

A framework is not a set of numbers. It is an indexed structure. Writing each one as a product makes the relations between them exact and stops a shared count from becoming a false identity.

| Id | Framework | Type | Size | Source |
| --- | --- | --- | --- | --- |
| `FR-1` | Cosmic cycle | `F × P` where `F` = six foundations, `P` = seven processes | 6, 7, 6+7 = 13 | Directive §6. `USER CONCEPT`, absent from the repository |
| `FR-2` | Thirteen principles | A set `R`, ordered | 13 | Directive §7. `USER CONCEPT`, names only |
| `FR-3` | Numeric register | A set `N` of labels | 13 | `registry/principities.json`. `USER CONCEPT`, 0 defined |
| `FR-4` | Forty-two field | `Φ = F × P` | 42 | `data/field-42.csv`. `PROPOSAL` axes, `INFERENCE` content |
| `FR-5` | Transformation set | Four names, no order assigned | 4 | `architecture-working-map.md` §2. `USER CONCEPT` |
| `FR-6` | Generative Arithmetic | Three stages | 3 | Registry. `USER CONCEPT` |

Two derived objects are named in the directive and must also be typed:

| Id | Object | Type | Size |
| --- | --- | --- | --- |
| `FR-7` | Principality pair grid | `N × N` | 169 |
| `FR-8` | Layered field | `R × F × P` | 546 |

**`FR-4` is the field. `FR-7` and `FR-8` are not the field.** They are products that include the thirteen, and they inherit nothing from `FR-4` without a stated map.

## 2. Why the six are the rows

The directive fixes six rows and seven columns but does not say which axis is which. The choice is forced by the directive's own constraints, and the argument is short enough to check.

1. There are exactly six foundations and exactly seven processes.
2. Time is one of the six foundations.
3. "Time must not be inserted as an ordinary additional column."
4. If the foundations were the columns, Time would be an ordinary column. That contradicts (3).
5. So the foundations are the rows, and the processes are the columns.

**Class: `USER CONCEPT`, owner-confirmed 13 December 2026 (decision `Q-03`).** The argument was an inference before the decision; the decision now fixes it. Its one assumption was that both axes use all of their members. If the owner later intends otherwise, the transpose is the only alternative, and it fails constraint (3).

### 2.1 Time: a row and a parameter

Time has two roles, and they do not conflict once they are separated.

| Role | Formal statement | Consequence |
| --- | --- | --- |
| A member of `F` | Time is row `TM` of `Φ` | Seven cells record what each process does to time |
| A parameter over `Φ` | For each `t`, an activity map `a_t : Φ → {0, 1}` | The field can be traversed; at each moment some cells are active |

So Time is **inside the field as a row** and **outside it as an index**. That is what "cross-cutting" can mean without changing the geometry. The seven `TM` cells are not "the time column"; they are the seven relations between Time and each process.

**What the directive forbids, and why it is specific.** A seventh column labelled Time would make Time an eighth process. The committed matrix did exactly that: `FD-07` is Time, and it is the seventh column (`integration/04-matrix-42.md` §2, `integration/04-matrix-42.csv`). The prohibition reads as a correction of that arrangement.

### 2.2 The owner's sentence

> "X is the time. Time is X."

`X` is a placeholder. The sentence is in no committed file. Four readings are on record and none is chosen: `X` is the integrating principle; `X` is the observer; `X` is the cycle parameter; `X` is a variable still to be named. See `G-open-questions.md` `Q-07`.

The field does not depend on the answer. That is deliberate: a placeholder must not become load-bearing.

## 3. The field: 42 locations

### 3.1 Counts

| Measure | Value |
| --- | --- |
| Rows | 6 |
| Columns | 7 |
| Interior cells | 42 |
| `INFERENCE` | 36 |
| `QUESTION` | 6 |
| `OBSERVATION` | 0 |
| `TESTED` | 0 |
| Owner-defined | 0 |

The six open cells are `SP-P6` (expansion as generation), `TM-P7` (period as unit), `MT-P6` (matter-antimatter asymmetry), `IN-P1` (information bound), `IN-P6` (new information), `IN-P7` (model consistency).

### 3.2 The grid

`I` = `INFERENCE`; `Q` = `QUESTION`. The relation statements are in the CSV; this grid is a view.

| | P1 Containment | P2 Exchange | P3 Regulation | P4 Observation | P5 Decomposition | P6 Generation | P7 Integration |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SP Space** | I | I | I | I | I | **Q** | I |
| **TM Time** | I | I | I | I | I | I | **Q** |
| **MT Matter** | I | I | I | I | I | **Q** | I |
| **EN Energy** | I | I | I | I | I | I | I |
| **IN Information** | **Q** | I | I | I | I | **Q** | **Q** |
| **WV Waves** | I | I | I | I | I | I | I |

### 3.3 What a cell is, and is not

The owner's rule governs: "A cell is not automatically a law, a principle or a scientific discovery. It is a location where two elements interact" (`architecture-working-map.md` §3).

So each row above is a **location with a proposed reading**, not a finding. `INFERENCE` means "this follows from an established law plus the plain reading of the process". It does not mean "the architecture asserts this". `QUESTION` means "the plain reading runs out before the law does".

### 3.4 The column pattern is the useful result

Look at the columns, not the rows. `EN` (Energy) and `WV` (Waves) are fully inferable. `IN` (Information) has three open cells. That is not an accident of the author's effort: information is the foundation whose physical status is least settled at the level the framework needs.

**This is the kind of consequence the field is for.** A framework that makes the information column visibly weaker than the energy column has told its reader something true about the current state of knowledge.

## 4. The two larger architectures

### 4.1 169 is a different product

`FR-7 = N × N`, with `|N| = 13`, gives 169 ordered pairs: 13 diagonal and 156 off-diagonal. The audit recorded "156 pair cells: 13 self, 144 unknown, 12 proposed, 0 supported" (`audit/2026-12-13/forensic/forensic-report.md`, framework summary).

| Claim | Status |
| --- | --- |
| `|N × N| = 169` | `MATHEMATICAL` |
| The 169 positions are relationships between principalities | `PROPOSAL`. It requires that each ordered pair be a location, which the audit did not establish |
| The 169 contain the 42 field | **False.** Different axes. `N × N` has no `F` or `P` index |
| The 13 diagonal cells are self-relations | `QUESTION`. The audit found the self-relation of `P-13` undefined |

### 4.2 546 is a product, not thirteen copies

`FR-8 = R × F × P`, so `|FR-8| = 13 × 6 × 7 = 546`. Equivalently `13 × 42 = 546`.

The arithmetic is also `lcm(42, 91) = 546`, because `42 = 6·7` and `91 = 7·13`, so `lcm = 6·7·13`. That is the same fact written twice, not a second confirmation.

| Claim | Status |
| --- | --- |
| `13 × 42 = 546` | `MATHEMATICAL` |
| 546 is thirteen copies of the field | **Only with a map.** A copy needs an identification `R × Φ → Φ`. No such map is defined |
| 546 is `lcm(42, 91)` | `MATHEMATICAL`, and it is the same identity |
| 546 cells have been enumerated | **No.** 0 of 546 |

**The distinction that matters.** 546 is the size of a product set. "Thirteen sets of 42 relationships" is a claim that each principle *acts on* each field cell in a distinct way. That is a much stronger claim, it has no evidence, and it must not be inferred from the multiplication.

For the same reason, `13 × 13 = 169` is not "the field applied to itself". It is the numeric register paired with itself, on a different axis.

## 5. Compatibility with the repository's six and seven

This is the conflict the next reader will hit first, so it is stated in full.

| | Repository (committed) | Directive (13 Dec 2026) |
| --- | --- | --- |
| Six | Unnamed process slots `FP-01`…`FP-06`. Candidate `H-01`: decomposition, generation, verification, integration, completion, regeneration. All agent-labelled | `Space, Time, Matter, Energy, Information, Waves` |
| Seven | `Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time` | `Containment, Exchange, Regulation, Observation, Decomposition, Generation, Integration` |
| Field | 6 processes × 7 aspects | 6 foundations × 7 processes |
| Time | Column 7 (`FD-07`) | Row 2, and a cross-cutting parameter |
| Status of the axes | `WORKING SCAFFOLD`, owner-supplied 12 Dec 2026 | Stated as the established architecture |

**Verdict: resolved on 13 December 2026 by decision `Q-03`.** The canonical field is `data/field-42.csv`. The repository's field is not overwritten. It stays at `integration/04-matrix-42.csv` with its 42 questions, preserved as a historical construction and recorded as `C-67`. The conflict is closed; the historical record remains.

Three consequences follow, and none of them is optional:

1. **No cell transfers.** The repository's 42 questions are about operations on aspects. The new field is about processes on foundations. The axes do not match, so no answer moves.
2. **The four `TESTED` rows do not transfer.** They are tool and container tests: gate wording, timing spread, content identifier, rebuild identity (`integration/05-field-observations.csv` lines 17, 22, 29, 40). They test software, not the architecture. They were never architecture tests, and they are not tests of the new field.
3. **A shared count is not a connection.** 6 and 7 appear twice with different members. The project's own rule applies (`research/architecture/thirteen-part-architecture.md` §2–§3).

**What resolved it.** Decision `Q-03` on 13 December 2026. Both records still stand, labelled, and unmerged: one canonical, one historical. The evidence for the split is in `H-source-reconciliation.md`.

## 6. Two canonical frameworks and one register

`FR-1` (6+7) and `FR-2` are both 13. `FR-3` is also 13. By decision `Q-05`, `FR-1` and `FR-2` are **both canonical in their own frameworks**, and `FR-3` is not one of them.

| Pair | Shared names | Relation |
| --- | --- | --- |
| `FR-1` and `FR-2` | `Integration` (position 7 of 7, and position 9 of 13); `Decomposition`/`Deconstruction` are different words | None established; both canonical |
| `FR-2` and `FR-3` | `Universal Reconnection`, both at 13 | One match, at the last position |
| `FR-1` and `FR-3` | None | None |

The one exact match is between Framework B and the numeric register, not between the two canonical frameworks. It is also exactly the kind of match that invites a false mapping: position 13 to position 13. The audit's own rule is that a shared position is not a shared meaning (`audit/2026-12-13/forensic/forensic-report.md`, Deliverable J).

**What the decision changes.** Framework A and Framework B are no longer competing candidates for one spine. They are two frameworks, each canonical where it is used, and the register is a record of a third: a vocabulary, not a framework.

## 7. What may and may not be claimed

| Claim | Status |
| --- | --- |
| The cosmic cycle has six foundations and seven processes | `USER CONCEPT`, owner-confirmed (`Q-03`) |
| `6 + 7 = 13` and `6 × 7 = 42` | `MATHEMATICAL` |
| The field has 42 locations | `MATHEMATICAL` for the product; `PROPOSAL` for the reading |
| 36 cells have an inferable reading | `INFERENCE` |
| 6 cells are open | `QUESTION` |
| The field is complete as a form | `ESTABLISHED` for the file; 42 of 42 rows exist |
| The field is complete as content | **False.** 0 tested, 0 owner-ruled |
| `13 × 42 = 546` and `13² = 169` | `MATHEMATICAL` |
| 546 is thirteen verified copies of the field | **No evidence** |
| The repository's field and this field are the same | **False.** Different axes; settled by `Q-03` |
| The committed matrix is preserved | `HISTORICAL` (`C-67`); 0 cells transfer |
| Any cell is a law | **False** by the owner's rule |

## 8. Reading order for the next agent

1. `FR-1` and `FR-2` are `USER CONCEPT` with no definitions. Do not use them as definitions.
2. `FR-4` is a proposal with 36 inferences. Do not treat an inference as an owner statement.
3. `FR-7` and `FR-8` are products. Do not treat a product as evidence.
4. The older field is a different field. Do not merge the two.
5. The one shared name, `Universal Reconnection`, is a coincidence of vocabulary until the owner rules.

That is the whole graph: six sets, two products, one field, and five separations.
