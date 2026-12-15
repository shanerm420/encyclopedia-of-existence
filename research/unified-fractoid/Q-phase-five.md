# Q. Phase Five: the general architecture

| Field | Value |
| --- | --- |
| Deliverable | Phase Five: a general architecture record, with executable tests |
| Question | Can a general model describe what exists, how its constituents relate, how structures form, how they operate, how they transform, and how new levels of organisation emerge, without forcing every system into one mathematical pattern? |
| Answer | **Yes as a record form. No as one mathematical structure.** The form has six slots. A slot may hold a different mathematical object in a different system. Each slot gets its own outcome. |
| Data | `data/phase5-slots.csv` (6 rows), `data/phase5-systems.csv` (7 rows), `data/phase5-results.csv` (55 rows) |
| Audit | `R-phase-five-audit.md`; 15 findings, 10 major and 5 minor |
| Code | `lab/phase5_lab.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Every claim carries a class. |
| Date | 14 December 2026 |

## 1. The problem after the Phase Four audit

Phase Four found that the framework's tests stop being applicable in specific places. The audit narrowed the claims. Phase Five must not undo that work by forcing the cases into one pattern.

Four results fix the design:

1. **Hierarchy is not inherently neutral.** Consecutive blocks equal the flat bundle, but random partitions do not. The architecture must record the topology of composition, not only the constituents and the local law.
2. **Bone is a representation limit.** Under one refinement the three criteria are not applicable. A multi-operation model is untested. The architecture must allow several operations and must not grade an absent prerequisite as a failure.
3. **The crystal pass is about the incidence graph.** The architecture must record what a mathematical object represents, not only that it applies.
4. **The polymer's `O` and `G` share a step.** The architecture must not count one operation twice as two independent tests.

The common lesson: a single global verdict hides the structure of the result. The architecture replaces the global verdict with a **profile**, one outcome per slot.

## 2. The six slots

| Id | Slot | Question | What a record must state |
| --- | --- | --- | --- |
| `A1` | Existence | What exists, and what are its constituents? | The constituent types, their kinds, and the count or scope |
| `A2` | Relation | How do the constituents relate? | The relations, the composition law, and the topology of the composition |
| `A3` | Formation | How does the structure form? | The refinement or formation map, or the family of maps and their interaction |
| `A4` | Operation | How does it operate? | The process or transition law, and the state space it acts on |
| `A5` | Transformation | How does it transform? | The transformation law, and what it preserves |
| `A6` | Emergence | How do new levels of organisation emerge? | The coarse property, the emergence criterion, and its dependence on architecture |

**The slots are questions, not the owner's six foundations.** They are not Space, Time, Matter, Energy, Information and Waves. No mapping between the six slots and Framework A is claimed. The N §9.2 crosswalk of ten categories to Framework A is unchanged. The 42-cell field is unchanged.

**Why these six.** They follow the central question in order. A record that cannot answer a slot writes `unknown` with a reason. It does not skip the slot, and it does not invent an answer.

**The audit's finding.** The six slots are analytically distinct: each asks a different question. They are not independent variables. `A1`/`A2`, `A3`/`A5`, `A4`/`A5` and `A6`/`A2`,`A3` overlap in at least one recorded system. The overlap table is in `R` §6.2. Empirical independence is `UF-H25`.

**The data table.** `data/phase5-slots.csv` records each slot's mathematical object, the allowed plurality, the outcome axis and the failure mode. The class of the schema is `PROPOSAL`.

## 3. The representation rule

A slot is not filled by "the mathematics". It is filled by a **declared representation**. There are four forms:

| Form | Meaning | Example |
| --- | --- | --- |
| Single | One map or one law on a stated domain | The ideal crystal's translation rule |
| Family (`F6a`) | Several maps, each with its own domain | Bone's four mechanisms |
| Interaction (`F6b`) | A stated relation between the maps: commutation, composition, or incompatibility | The bone schedule |
| Unknown | No representation is available | A slot with insufficient evidence |

The rule has five parts:

1. **Declare before testing.** Name the representation and its domain before any invariance verdict.
2. **One outcome per slot.** Use `pass`, `fail`, `partial`, `not applicable` or `unknown`. Do not collapse them.
3. **No global verdict.** A profile of six outcomes is the result. A single "the framework applies" or "the framework fails" is not recorded.
4. **Absent prerequisites are `not applicable`.** A criterion whose mathematical object is absent is not a failed test.
5. **A shared step is one test.** If two criteria use the same operation, record the overlap. Do not count it twice.

### 3.1 Descriptive and testable slots

| Slot | Kind | What `pass` means |
| --- | --- | --- |
| `A1` Existence | Descriptive | The slot is filled with a sourced description |
| `A2` Relation | Descriptive | The relation and its topology are sourced |
| `A3` Formation | Testable | A formation test passes |
| `A4` Operation | Descriptive | The operation law is sourced |
| `A5` Transformation | Testable | A transformation test passes |
| `A6` Emergence | Testable | An emergence test passes |

For a descriptive slot, `fail` means the description is contradicted, `partial` means part of it is missing, `not applicable` means the question has no object, and `unknown` means there is no source. For a testable slot, the five outcomes keep their original meaning. The tokens are the same; the kind of claim is not.

### 3.2 The record header

Before the six slots, state three context fields:

| Field | Question |
| --- | --- |
| Boundary | Where does the system end? |
| Observer | How is it measured? |
| Verification | How is the claim checked? |

These are not slots. They restore the three categories that the six slots drop from the ten-category list: regulation, observation and verification. A boundary is required because three of the Phase Four failures are boundary phenomena.

### 3.3 Per-slot representation

The representation is a property of each slot, not of the whole system. The profile has six tokens:

| Token | Meaning |
| --- | --- |
| `s` | A single map or law |
| `f` | A family of maps (`F6a`) |
| `i` | An interaction between maps (`F6b`) |
| `u` | Unknown |
| `-` | Not applicable |

The summary `single` or `multi` is derived from the profile. Bone is `s f i i i s`; the rewrite system is `s f f f s -`; the bundle is `s f f f f s`. The audit checks 42 tokens: 29 single, 8 family, 3 interaction, 0 unknown, 2 not applicable.

This rule is the direct answer to "without forcing every system into one mathematical pattern". The **record** is general. The mathematics inside it is not required to be.

## 4. Composition topology is a required entry

The Phase Four audit showed that the two-level bundle strength depends on the partition. Phase Five makes this a general entry in `A2` and `A3`, and tests it exhaustively on a small case.

**The experiment.** Six fibres have the strengths of the midpoints of six equal quantiles of the uniform distribution. The local law is equal load sharing. A partition groups the six fibres into inner bundles. The outer bundle acts on the six inner strengths. The constituents and the local law are the same for every partition. Only the topology changes.

**The result.** All 203 set partitions of six fibres were enumerated.

| Measure | Value |
| --- | --- |
| Partitions | 203 |
| Flat bundle strength (one block of six) | 0.291667 |
| Minimum | 0.166667 (`0|1|2,3,4,5`) |
| Maximum | 0.5 (`0,1,2,3|4|5`) |
| Mean | 0.295975 |
| Partitions equal to flat (to 1e-12) | 36 |
| Partitions below flat | 74 |
| Partitions above flat | 93 |

**What this establishes.** The map from (constituents, local law) to the whole-system strength is **not well defined**. The topology is needed. Two records with the same `A1` and the same `A2` law can have different `A6` values if their `A2` topology differs.

**What this does not establish.** The direction is not fixed. Hierarchy can raise or lower the strength in this model. The Phase Four audit's 100-fibre random sample had a lower mean than the flat bundle; that is a sample result, not a universal direction. The 203 partitions include very unequal blocks, while the Phase Four sample used ten equal blocks. The difference in the partition family explains the different mean, and it is another reason to record the topology. The result is `TESTED` in a finite model. It is not a measurement of a real material.

**The audit's stronger test.** The audit grouped the 203 partitions by block-size multiset. There are 11 groups, and 9 of them vary within the group. The widest is `(1,1,4)`, from 0.166667 to 0.5, a range of 0.333333. The `(3,3)` group ranges from 0.25 to 0.305556. The grouping matters beyond the block sizes.

**The class.** `TESTED` for the enumeration. `INFERENCE` for the general requirement that a record must state its topology.

## 5. The multi-operation bone model

The Phase Four audit called bone a representation limitation, not a proven domain limitation. Phase Five builds the smallest model that tests that distinction.

**The state.** `(mineral fraction, collagen alignment, porosity, lamellae)`, in integer percent and levels. The initial state is `(0, 0, 60, 1)`.

**The four maps.**

| Map | Action |
| --- | --- |
| Self-assembly | Raises alignment by 50 points |
| Mineralisation | Raises mineral by 25 points; lowers porosity by 10 |
| Apposition | Adds one lamella; lowers porosity by 10 |
| Remodelling | Raises mineral by 5 and alignment by 10; lowers porosity by 20 |

The schedule applies all four maps, three times. The final state is `(90, 100, 0, 4)`.

**The results.**

| Check | Result |
| --- | --- |
| Single maps tested | 4 |
| Single maps that reach the final state | 0 |
| Non-empty subsets tested | 15 |
| Subsets that reach the final state | 1 (the full four-map set, under the stated order) |
| Minimal subset size | 4 |
| States in the order check | 500 |
| Order pairs checked | 2,000 |
| Order violations | 0 |

**The audit's stronger test.** Phase Five tested subsets in the stated canonical order. The audit tested every order of every non-empty subset, one to six rounds: 64 sequences and 384 runs. There are 24 hits, all with four maps at exactly three rounds. No subset of fewer than four maps reaches the final state in any order up to six rounds. The all-four claim is stronger than the Phase Five text stated. No single map can reach the final state under any number of rounds, because each map leaves at least one required coordinate unchanged: self-assembly leaves mineral and lamellae, mineralisation leaves alignment and lamellae, apposition leaves mineral and alignment, and remodelling leaves lamellae.

**The invariant.** Every map is inflationary in the order `(mineral up, alignment up, porosity down, lamellae up)`. The initial state is below the final state in that order. Every composition preserves the order. This is a **monotone order invariant**, but it is `DERIVED`: the maps were chosen to be monotone, so the 2,000-pair check cannot fail. It shows that the four operations share one order. It does not show that bone forces that order.

**The outcomes.** `S*` is `not applicable`: there is no graph covering. `O` is `not applicable`: there is no composition law on a category. `G` is `partial`: the schedule is a generator and the order is preserved, but the coarse property is not a refinement invariance. The three original tests do not all become applicable.

**What this establishes.** A multi-operation representation can remove the "no single map" obstruction. It makes **one** property-preservation test applicable. It does not make all three invariance tests applicable. The representation limitation is **reduced, not removed**.

**What this does not establish.** The four maps are toy maps. They are not measured bone mechanisms. The schedule is a choice. `Q-47` and `UF-H24` are partially answered, not closed.

## 6. The seven-system crosswalk

`data/phase5-systems.csv` applies the six slots to the systems already in the record. The profile uses `1` = pass, `0` = fail, `p` = partial, `n` = not applicable, `?` = unknown.

| Id | System | Profile | Representation | Class |
| --- | --- | --- | --- | --- |
| `S1` | Ideal crystal | `1 1 1 1 1 n` | Single | `OBSERVATION` |
| `S2` | Crystal with one vacancy | `1 p p 1 0 p` | Single | `OBSERVATION` |
| `S3` | Polymer chain | `1 1 1 1 p p` | Single | `OBSERVATION` |
| `S4` | Bone | `1 1 p p p p` | Multi | `OBSERVATION` |
| `S5` | Two-scale graph | `1 1 1 1 1 p` | Single | `TESTED` |
| `S6` | Rewrite system | `1 1 1 1 p n` | Multi | `TESTED` |
| `S7` | Fibre bundle | `1 1 1 1 p 1` | Multi | `TESTED` |

**The counts.** 42 cells are filled. 27 are pass, 1 is fail, 12 are partial, 2 are not applicable, and 0 are unknown. Four systems use a single representation and three use a multi representation.

**Per-slot representation.** The profile shows what the old one-column summary hid. Bone is `s f i i i s`, the rewrite system is `s f f f s -`, and the bundle is `s f f f f s`. The audit checks 42 tokens: 29 single, 8 family, 3 interaction, 0 unknown, 2 not applicable.

**Cell evidence.** Every cell has a source, a class and a confidence in `data/phase5-cell-evidence.csv`: 12 `ESTABLISHED`, 21 `TESTED`, 4 `OBSERVATION`, 3 `INFERENCE` and 2 `HYPOTHESIS`. Confidence is 32 high, 5 medium and 5 low. The low cells are `S1 A4`, `S1 A6`, `S2 A4`, `S4 A3` and `S4 A4`.

**The header.** Every row states a boundary, an observer and a verification. These are not slots. They restore the three categories that the six slots drop.

**The one fail.** `S2` at `A5`: the supercell relabelling is defined, but the covering property fails at the vacancy. The criterion applies and is violated. This is a genuine `fail`, not a `not applicable`.

**The two not-applicable cells.** `S1` at `A6`: the ideal crystal has no new level of organisation in this record. `S6` at `A6`: the toy rewrite system has no self-certification, so there is no emergent level to grade. In both cases the mathematical object is absent.

**The zero unknown cells.** The five outcomes are all allowed. No row in this selected sample needed `unknown`. That is a property of the sample, not a claim that no slot can be unknown.

**What the table shows.** The same six questions receive different mathematical answers in different rows. The crystal's `A5` is a quotient. The bone's `A3` is a four-map family. The bundle's `A6` is a computed strength. The record does not force one pattern.

**What the table does not show.** The profiles are judgments with classes, not measurements. A second reviewer could grade a slot differently. The seven systems are a selected sample, not a census.

## 7. What the architecture explains, and what it does not

**It explains why the boundaries are part of the model.** A defect is a local `fail` in `A5`, not a global failure of the framework. A chain end is a boundary `partial`, not a defect in the whole chain. A representation limit is a `not applicable` in `A3`, not a failed domain. A topology-dependent property is a missing `A2` entry, not an emergent mystery.

**It explains why one pattern is not enough.** The crystal's relation is a translation group. The polymer's formation is a propagation. The bone's formation is a schedule of four mechanisms. The bundle's emergence depends on a partition. These are different mathematical objects in the same six slots.

**It does not explain the contents of the slots.** The architecture is a grammar for records. It does not supply the physics, the chemistry or the biology. It does not predict a new material property. It does not prove that the six slots are complete.

**It does not replace the mapping protocol.** `O` gives the ten fields and five gates for a single physical-to-mathematical mapping. `Q` gives the six-slot record for a system with several mappings. The two are compatible: a slot can be filled by a mapping that passes `O`.

## 8. Relation to Frameworks A and B

**No merge.** The six slots are not the six foundations. The slots are questions about a system. The foundations are owner-supplied categories. The names overlap in ordinary language, not in the record.

**The item-by-item comparison.**

| Slot | Framework A | Status | Framework B | Status |
| --- | --- | --- | --- | --- |
| `A1` Existence | Matter, Energy, Information, Waves | Partial, many-to-one | Potential, Activation | Partial |
| `A2` Relation | Integration; Exchange | Partial | Interaction | Partial |
| `A3` Formation | Generation | Direct | Expression, Reconstruction | Partial |
| `A4` Operation | Regulation; Exchange | Partial | Interaction | Partial |
| `A5` Transformation | Exchange; Energy | Partial | Differentiation, Integration | Partial |
| `A6` Emergence | No dedicated process | None | Emergence | Direct |

Framework A has one direct match, four partial and one gap. Framework B has one direct match, five partial and no gap. A one-to-one map does not exist. The comparison is an `INFERENCE`; it changes no process, foundation or cell.

**No new process, no new cell, no new foundation.** `data/field-42.csv` is unchanged. The historical matrix is unchanged. The 42 cells still carry their classes. Framework A and Framework B are still separate and both canonical.

**The two gaps remain.** The N §9.2 crosswalk found that Framework A has no dedicated process for Emergence and no dedicated process for Verification. Framework B has principles for both. That is a reason to keep the frameworks separate. Phase Five does not close the gaps by adding processes.

**What Phase Five adds.** A record form with six slots, a representation rule, a topology entry and a per-slot outcome. It is a method. It is not a new framework.

## 9. What Phase Five establishes, and what it does not

**Establishes.**

- The six-slot form is usable on seven systems with different mathematics in the slots. `OBSERVATION` for the crosswalk; `TESTED` for the model rows.
- Composition topology is a required entry: the same constituents and the same local law give strengths from 0.166667 to 0.5 in the 203-partition model. `TESTED` in the model; `INFERENCE` for the requirement.
- A four-map model of bone needs all four maps in every order tested, up to six rounds, and it makes one monotone order invariant testable. `TESTED` for the all-four result; `DERIVED` for the order.
- The multi-operation representation reduces the bone representation limitation but does not make all three invariance tests applicable. `OBSERVATION` for the interpretation.
- The crosswalk uses four of the five outcomes and both representations. `TESTED` as a data check.
- The audit's 384 bone runs produce 24 hits, all four maps at three rounds. No smaller subset works.
- The topology effect survives block-size grouping: 9 of 11 groups vary.
- Every one of the 42 cells has a source, a class and a confidence. `TESTED` as a data check.
- The six slots are analytically distinct but not empirically independent. `OBSERVATION`.
- The header restores regulation, observation and verification. `PROPOSAL`.

**Does not establish.**

- That the six slots are complete for every system.
- That the four bone maps are the real mechanisms.
- That real materials follow the 203-partition result.
- That the slots are empirically independent.
- That the six slots cover regulation, observation and verification; those are in the header, not the slots.
- That the cell confidence judgments are reproducible by a second reviewer.
- That the architecture is true of nature.
- That any physical system is a fractoid.

## 10. Open questions and hypotheses

**Questions.**

| Id | Question | Why it matters | Route |
| --- | --- | --- | --- |
| `Q-50` | Is the six-slot schema complete for systems outside the seven? | A schema that misses a slot is not general | Apply it to an ecosystem, a neural system or a social system; record an `INCOMPLETE` verdict if a slot has no place |
| `Q-51` | Does the composition topology determine the whole-system property, or only bound it? | The 203-partition result shows variation; it does not give a formula | Find two partitions with the same strength, or prove a bound |
| `Q-52` | Can the four-map bone model be parameterized with measured data? | A toy schedule is not a bone model | Replace the steps with measured mineralisation, apposition and remodelling rates |
| `Q-53` | Is there a system where all six slots are single maps? | The ideal crystal is the candidate; `A4` and `A6` are the weak slots | Check the crystal's operation and emergence against a single map |
| `Q-54` | Does the six-slot schema add a process to Framework A? | The slots are questions, but a reader may read them as processes | Prove the slots are not processes, or state the exact correspondence |
| `Q-55` | Does the record header close the gap left by regulation, observation and verification? | The six slots drop three of the ten categories | Apply the header to a new case; check whether it carries the missing explanations |
| `Q-56` | Is the per-slot representation profile stable across reviewers? | The profile is a judgment about each slot | Give two reviewers the same system and compare the six tokens |
| `Q-57` | Does the topology effect survive a measured strength distribution with local load sharing? | The 203 partitions use equal load sharing and uniform quantiles | Repeat the grouping test on a measured distribution and a local rule |

**Hypotheses.**

| Id | Hypothesis | Class | Killed by |
| --- | --- | --- | --- |
| `UF-H25` | The six slots are empirically independent: no slot is a function of the other five | `HYPOTHESIS` | A pair of systems that differ in one slot only if another slot also differs |
| `UF-H26` | Composition topology is necessary: constituents plus the local law do not determine the whole-system property | `HYPOTHESIS`, supported by the 203-partition model | A theorem that derives the property from the constituents and the local law alone |
| `UF-H27` | A four-map bone model makes one property-preservation test applicable, but not all three invariances | `HYPOTHESIS`, supported by the toy model | A four-map model that makes `S*`, `O` and `G` all applicable |
| `UF-H28` | No single mathematical pattern covers all seven recorded systems without losing a slot | `HYPOTHESIS` | One pattern that fills all six slots for all seven systems |
| `UF-H29` | The six slots are analytically distinct but not empirically independent | `HYPOTHESIS` | Two systems that vary one slot while all five others are fixed |
| `UF-H30` | Composition topology matters beyond block sizes | `HYPOTHESIS`, supported by 9 of 11 block-size groups | A theorem that derives the strength from the block-size multiset alone |
| `UF-H31` | A per-slot representation profile is necessary for systems with mixed representations | `HYPOTHESIS`, supported by bone's `s f i i i s` | A system whose mixed representation is fully captured by one label |

## 11. Limits

1. **Seven systems are a selected sample.** They were chosen for different mechanisms, not for coverage.
2. **The profiles are judgments.** The reasons are in the CSV and in this record. Another reviewer could grade a slot differently.
3. **The bone model is a toy.** The four maps are chosen to be monotone, not measured. The result is about the representation, not about bone.
4. **The topology model is a toy.** Six fibres with uniform quantile strengths. The 203 partitions are exact for that model. Real bundles have different strength distributions and local load sharing.
5. **No physical experiment was run.** The science is cited; the architecture is ours.
6. **The architecture is not a theory of nature.** It is a record form. Nature and established science remain the tests.
7. **This is an internal record.** It is not external peer review. The audit shares the author's assumptions; it found the per-slot and per-cell gaps because it rebuilt the table, not because it is independent in the scientific sense.

## 12. How to use the record

1. Name the system and the question.
2. Fill the six slots. Declare the representation for each slot.
3. Give each slot one of the five outcomes.
4. State the evidence and the limit.
5. Do not compute a global verdict.
6. If a slot has no object, write `unknown` with a reason. Do not guess.
7. If two slots share an operation, record the overlap. Do not count it twice.

The record is complete when all six slots have a representation and an outcome. It is not complete when a slot is blank.
