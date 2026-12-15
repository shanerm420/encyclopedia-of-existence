# R. Phase Five independent architectural audit

| Field | Value |
| --- | --- |
| Scope | The six-slot architecture, the 42-cell crosswalk, the 203-partition topology result, the four-map bone model and the comparison with the canonical frameworks |
| Method | Independent reconstruction, not a re-read of the Phase Five conclusions |
| Data | `data/phase5-audit.csv` (15 findings), `data/phase5-cell-evidence.csv` (42 cells), `data/phase5-audit-results.csv` (49 rows) |
| Code | `lab/phase5_audit.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Internal audit, not peer review. |
| Date | 14 December 2026 |

## 1. Scope and method

The audit asks whether the six-slot architecture is internally coherent and useful. It does not ask whether the architecture is true of nature. The Phase Four audit set the method: rebuild the counts, test the claims that could fail, and separate a definition from a measurement.

The audit did four things:

1. **Rebuilt the 42 cells** and gave each cell a source, a six-class label and a confidence.
2. **Rebuilt the 203 partitions** and grouped them by block-size multiset, to separate the effect of block size from the effect of grouping.
3. **Rebuilt the bone model** and tested every order of every subset, one to six rounds. The Phase Five record tested only the stated order.
4. **Compared the six slots** with the ten categories of `N` §9.1 and with Frameworks A and B.

No physical experiment was run. The audit is internal.

## 2. Findings

### 2.1 Major findings

**M1. Representation was recorded per system, not per slot.**

*Problem.* `Q` §3 says each slot declares its representation. `data/phase5-systems.csv` had one `representation` column for the whole system. A system with a single relation law and a family of formation maps could not be shown. That contradicts the central plurality claim.

*Disposition.* Added `rep_profile` with six tokens: `s` single, `f` family, `i` interaction, `u` unknown, `-` not applicable. The summary `representation` is derived from the profile. Bone is now `s f i i i s`, the rewrite system `s f f f s -`, the bundle `s f f f f s`. The audit lab checks 42 tokens: 29 single, 8 family, 3 interaction, 0 unknown, 2 not applicable.

*Class.* `TESTED` as a data check. *Status.* Fixed.

**M2. The 42 cells had no per-cell evidence or class.**

*Problem.* The row class applied to the whole system. A cell that cites established chemistry and a cell that is a toy-model judgment carried the same label. The table was not traceable cell by cell.

*Disposition.* Added `data/phase5-cell-evidence.csv` with one row for each of the 42 cells: entry, source, class and confidence. The audit finds 42 of 42 cells sourced: 12 `ESTABLISHED`, 21 `TESTED`, 4 `OBSERVATION`, 3 `INFERENCE`, 2 `HYPOTHESIS`. Confidence is 32 high, 5 medium and 5 low. The low cells are `S1 A4`, `S1 A6`, `S2 A4`, `S4 A3` and `S4 A4`.

*Class.* `TESTED` as a data check. *Status.* Fixed.

**M3. Descriptive slots used test outcomes without a definition.**

*Problem.* `A1` asks "what exists". A `1` in that cell says the description is adequate, not that a test passed. The five outcomes were defined for criteria, and the record applied them to descriptions without saying so.

*Disposition.* Added `outcome_kind` to the slot table: `A1`, `A2` and `A4` are descriptive; `A3`, `A5` and `A6` are testable. Defined the outcomes for a descriptive slot: `pass` = the slot is filled with a sourced description; `fail` = the description is contradicted; `partial` = part of the description is missing; `not applicable` = the question has no object; `unknown` = no source. The tokens do not change. The meaning is now explicit.

*Class.* `PROPOSAL`. *Status.* Fixed by definition.

**M4. The six slots drop regulation, observation and verification.**

*Problem.* `N` §9.1 has ten categories. The six slots merge composition, organisation and interaction into `A2`, and generation into `A3`. They have no slot for regulation, observation or verification. The claim that the six slots preserve the distinction between constituents, processes, relationships and emergent properties is therefore **partly true**: the four named distinctions are present, but three of the ten categories are absent.

*Disposition.* Added a record header to every system: `boundary`, `observer` and `verification`. These are context fields, not slots. The six slots remain the explanatory core. The crosswalk in §8 records what is dropped.

*Class.* `OBSERVATION`. *Status.* Fixed by the header, not by a seventh slot.

**M5. The crosswalk had no system boundary.**

*Problem.* The slots ask about "a system", but the table did not say where the system ends. Three of the Phase Four failures are boundary phenomena: the crystal surface, the polymer chain end and the bone interface. Without a boundary, `A1` and `A2` are ambiguous.

*Disposition.* Added `boundary` to every row: the periodic cell, the chain end, the osteon and tissue, the four-cycle graph, the rule set and the 100-fibre bundle.

*Class.* `OBSERVATION`. *Status.* Fixed.

**M6. The "all four maps" claim was tested only in the stated order.**

*Problem.* Phase Five recorded that no single map reaches the final state and that the full set is the only subset under the stated order. That is weaker than the headline. A smaller subset in another order might reach the final state.

*Disposition.* The audit tests 64 sequences: every order of every non-empty subset. Each sequence runs for one to six rounds, for 384 runs. The result is 24 hits, all with four maps at exactly three rounds. No subset of fewer than four maps reaches the final state in any order up to six rounds. The claim is **stronger** than Phase Five stated: all four maps are required for this schedule and this target, not only in the stated order.

*Class.* `TESTED` in the model. *Status.* Confirmed and strengthened.

**M7. The monotone order check is definitional.**

*Problem.* The four maps were chosen to be inflationary in the order `(mineral up, alignment up, porosity down, lamellae up)`. The 2,000-pair check cannot fail. It is a consistency check, not a nontrivial invariant. The Phase Five lab recorded it as `TESTED`.

*Disposition.* The audit records the order row as `DERIVED`. `Q` §5 says the maps were chosen monotone. The check is still useful: it shows the four operations share one order. It is not evidence that the order is forced by bone.

*Class.* `DERIVED`. *Status.* Corrected.

**M8. The 203-partition result mixed block size and grouping.**

*Problem.* The partitions differ in both the number of blocks and the block sizes. The range from 0.166667 to 0.5 could be caused by block size alone, not by the assignment of fibres to blocks. The Phase Five record called the variable "topology" without separating the two.

*Disposition.* The audit groups the 203 partitions by block-size multiset. There are 11 groups. Nine of the 11 have within-group variation. The widest is `(1,1,4)`, from 0.166667 to 0.5, a range of 0.333333. The `(3,3)` group ranges from 0.25 to 0.305556. So the grouping matters **beyond** the block sizes. The claim is stronger and more precise.

*Class.* `TESTED` in the model. *Status.* Confirmed and strengthened.

**M9. Phase Five had no item-by-item comparison with the canonical frameworks.**

*Problem.* `Q` §8 asserted that the slots are not the foundations and that no merge is proposed. It did not compare the six slots with Framework A or Framework B item by item. A reader could not see where the overlaps are.

*Disposition.* Added the comparison in §7. No one-to-one map exists. `A3` Formation maps directly to Framework A's Generation. `A6` Emergence has no dedicated process in A; that is the known gap. `A1` maps to several foundations. Framework B has principles for Emergence and Verification that A lacks. The frameworks stay separate.

*Class.* `INFERENCE`. *Status.* Added.

**M10. The 42-cell table is complete for the sample, not for existence.**

*Problem.* A completed 42-cell table can look like a complete explanation. It is seven systems under six chosen questions.

*Disposition.* Added a coverage statement to `Q` §6 and this audit: 7 systems, 6 slots, 42 cells, 5 low-confidence cells, 0 unknown. The counts are descriptive, not statistical. No confidence interval is claimed. The table is a selected sample.

*Class.* `OBSERVATION`. *Status.* Confirmed as a limit.

### 2.2 Minor findings

**m1. Three protocol rows were labelled `TESTED` but are assigned judgments.** `multi_G = partial`, `all_three_applicable = False` and `representation_limit_reduced = True` are interpretations of the model, not measurements. They are now `DEFINITION` in the Phase Five lab.

**m2. The `minimal_subset` metric sorted names alphabetically.** It did not record the applied order. The audit's A8 covers every order, so the metric is no longer load-bearing. The Phase Five lab now records the canonical order, not a sorted list.

**m3. The `0 unknown` cells are a property of the sample.** The record says so. The audit does not force an unknown cell. The five low-confidence cells are the honest signal.

**m4. The row class was not a cell class.** Covered by M2.

**m5. The `mean 0.295975` is above the flat 0.291667.** The Phase Five record already says the direction is not fixed. The audit confirms the arithmetic: 36 equal, 74 below, 93 above.

## 3. Independently reproduced results

| Check | Result |
| --- | --- |
| Cells in the crosswalk | 42 |
| Cells with a source | 42 |
| Cell classes | 12 `ESTABLISHED`, 21 `TESTED`, 4 `OBSERVATION`, 3 `INFERENCE`, 2 `HYPOTHESIS` |
| Cell confidence | 32 high, 5 medium, 5 low |
| Partitions of six fibres | 203 |
| Flat strength | 0.291667 |
| Partitions equal to flat | 36 |
| Partitions below flat | 74 |
| Partitions above flat | 93 |
| Block-size groups | 11 |
| Groups with within-group variation | 9 |
| Widest group | `(1,1,4)`, 0.166667 to 0.5 |
| Bone sequences tested | 64 |
| Bone runs (six round counts) | 384 |
| Bone hits | 24, all four maps at three rounds |
| Bone hits with fewer than four maps | 0 |
| Per-slot representation tokens | 42: 29 single, 8 family, 3 interaction, 0 unknown, 2 not applicable |

## 4. Confirmed results

- The six slots are usable as questions. Seven systems receive different mathematical answers in the same six slots.
- The crosswalk has 42 cells: 27 pass, 1 fail, 12 partial, 2 not applicable, 0 unknown.
- Four systems use a single representation and three use a multi representation. The per-slot profile shows the mix that the old summary hid.
- The 203-partition count, the flat strength and the 36/74/93 split are exact.
- Composition topology matters beyond block size: 9 of 11 block-size groups vary.
- The four-map bone model requires all four maps in every order tested, up to six rounds.
- The two `not applicable` cells are genuine: the required mathematical object is absent.

## 5. Corrected or narrowed claims

| Claim in Phase Five | Corrected reading |
| --- | --- |
| "The six slots are distinct." | They are **analytically** distinct questions. Empirical independence is not tested. |
| "The full set is the only subset under the stated order." | No subset of fewer than four maps works in any order up to six rounds. Stronger. |
| "The monotone order is a tested invariant." | It is `DERIVED` from the maps being chosen monotone. A consistency check. |
| "The topology changes the strength." | It does, and it does so within a fixed block-size multiset. 9 of 11 groups vary. |
| "The 42-cell table is complete." | Complete for seven systems under six questions. Not a census. |
| "Representation is a property of the system." | Representation is a property of each slot. The system summary is derived. |

## 6. The six slots: distinctness, overlap and inapplicability

### 6.1 Conceptual distinctness

Each slot asks a different question:

| Slot | Question | Cannot be answered by |
| --- | --- | --- |
| `A1` | What exists? | A list of relations or a formation rule |
| `A2` | How do the constituents relate? | A constituent count |
| `A3` | How does the structure form? | A description of its present operation |
| `A4` | How does it operate? | A history of its formation |
| `A5` | How does it transform? | A static relation |
| `A6` | What new property appears? | A constituent property alone |

This is **analytical** distinctness. It is not a measured factorization. The slots can be distinguished by their questions; the record does not show that they vary independently across systems.

### 6.2 Overlaps and dependencies

| Pair | Overlap | Example | Consequence |
| --- | --- | --- | --- |
| `A1` / `A2` | A constituent can be defined by its relations | A monomer is defined by its bonds | The constituent count is not independent of the relation |
| `A3` / `A5` | Formation is a transformation | Apposition adds a lamella | The same event can fill both slots |
| `A4` / `A5` | Operation changes the state | Remodelling; load redistribution | The same event can fill both slots |
| `A6` / `A2`, `A3` | Emergence depends on topology and schedule | Bundle strength; bone toughness | `A6` is not independent of `A2` and `A3` |

The audit's conclusion: the six slots are **not independent variables**. They are six questions with overlap. `UF-H25` is the test that would settle empirical independence. No such test exists yet.

### 6.3 Multiple representations in one slot

Yes. The per-slot profile shows it:

| System | Profile | What it shows |
| --- | --- | --- |
| Bone | `s f i i i s` | One single slot, one family, three interactions |
| Rewrite system | `s f f f s -` | Three family slots |
| Fibre bundle | `s f f f f s` | Four family slots |

The old one-column summary could not show this. The schema supports it; the table now records it.

### 6.4 Genuine inapplicability

| Cell | Why it is `not applicable` | Is the object absent? |
| --- | --- | --- |
| `S1 A6` | No coarse-graining map is defined in the record | Yes. The crystal's collective modes are not a new level in the chosen description |
| `S6 A6` | No self-certification map exists in the toy system | Yes. The system has no meta-level |

Both cells are genuine. The reason is **record-relative**: the object is absent from the chosen description, not proved absent from the system. That is the correct reading of `not applicable` in this architecture.

## 7. Comparison with Frameworks A and B

The comparison is an `INFERENCE`. It does not add a process, a foundation or a cell to either framework.

| Slot | Framework A | Status | Framework B | Status |
| --- | --- | --- | --- | --- |
| `A1` Existence | Matter, Energy, Information, Waves | Partial, many-to-one | Potential, Activation | Partial |
| `A2` Relation | Integration; Exchange | Partial | Interaction | Partial |
| `A3` Formation | Generation | Direct | Expression, Reconstruction | Partial |
| `A4` Operation | Regulation; Exchange | Partial | Interaction | Partial |
| `A5` Transformation | Exchange; Energy | Partial | Differentiation, Integration | Partial |
| `A6` Emergence | No dedicated process | **None** | Emergence | Direct |

**Framework A:** one direct match (`A3`), four partial matches and one gap (`A6`). **Framework B:** one direct match (`A6`), five partial matches and no gap. The two frameworks are not merged. Framework B covers the Emergence and Verification gaps in A, which is a reason to keep them separate.

**What the comparison shows.** The six slots are not a re-labelling of Framework A or B. They are a different kind of object: questions about a system, not categories of a cosmic cycle or principles of a framework. A one-to-one map does not exist, and none is proposed.

## 8. The ten categories and the six slots

`N` §9.1 has ten categories. The six slots are coarser.

| Ten category | Six-slot place | Status |
| --- | --- | --- |
| Constituents | `A1` | Direct |
| Composition | `A2`, `A3` | Merged |
| Organisation | `A2` (topology) | Partial |
| Interaction | `A2`, `A4` | Merged |
| Transformation | `A5` | Direct |
| Generation | `A3` | Direct |
| Emergence | `A6` | Direct |
| Regulation | Header only | **Dropped from the slots** |
| Observation and measurement | Header (`observer`) | **Dropped from the slots** |
| Verification | Header (`verification`) | **Dropped from the slots** |

The header restores the three dropped categories as context. It does not make them explanatory slots. A reader who needs a regulation or verification explanation must use the header and the cited sources, not the six-slot profile.

This is the main limit of the architecture: it is a **common explanatory language for six questions**, not a complete ontology of every category in the record.

## 9. Unresolved issues

| Issue | Why it remains open | Route |
| --- | --- | --- |
| Empirical independence of the six slots | The audit shows overlap by example; it does not test variation across systems | `Q-55`; `UF-H29` |
| Reproducibility of the cell confidence judgments | The 5 low-confidence cells are one reviewer's judgment | A second reviewer; `Q-56` |
| Physical topology test | The 203 partitions are a toy model | `Q-57`; `UF-H30` |
| Measured bone parameters | The four maps are a toy schedule | `Q-52` |
| A system with no hierarchy | The seven systems all have some nested structure | `Q-50` |
| Regulation, observation and verification | The header carries them; the slots do not explain them | `Q-55` |

## 10. Register changes

Six concepts are added, for a total of 113.

| Id | Term | Class | Status |
| --- | --- | --- | --- |
| `C-108` | Slot outcome definition | `PROPOSAL` | `PROPOSED` |
| `C-109` | Per-slot representation profile | `PROPOSAL` | `PROPOSED` |
| `C-110` | Cell-level evidence | `PROPOSAL` | `TESTED` |
| `C-111` | Record header | `PROPOSAL` | `PROPOSED` |
| `C-112` | Architecture coverage | `PROPOSAL` | `PROPOSED` |
| `C-113` | Framework comparison | `PROPOSAL` | `PROPOSED` |

The historical rows `C-101` to `C-107` are unchanged. `C-103` and `C-106` are strengthened by the block-size grouping, not rewritten.

## 11. Internal audit, not peer review

This audit was done inside the programme, by the same agent that built Phase Five. It found errors because it rebuilt the counts and tested the weak claims. It cannot find errors that come from a shared assumption.

It is not external peer review. It is not independent scientific replication. The physical readings remain `OBSERVATION` or `INFERENCE`. The model results remain `TESTED` in a finite model.

## 12. Checker guards

The checker now enforces:

1. The register has 113 rows, `C-01` to `C-113`.
2. `R-phase-five-audit.md` exists and states the six corrections.
3. `phase5-audit.csv` has 15 findings: 10 major and 5 minor.
4. `phase5-audit-results.csv` has 49 rows with the key counts.
5. `phase5-cell-evidence.csv` has 42 rows, one for each cell, each with a source, a six-class label and a confidence.
6. Every system has a boundary, a six-token representation profile, an observer and a verification field.
7. The 203 partitions, the 36/74/93 split, the 11 groups and the 9 varying groups are reproduced.
8. The 384 bone runs and the 24 four-map hits are reproduced; no smaller subset hits.
9. The framework comparison uses only `direct`, `partial` or `none`, and no slot is claimed to merge the frameworks.

The guards check the record, not the world.
