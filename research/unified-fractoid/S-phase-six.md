# S. Phase Six: the universal relationship architecture

| Field | Value |
| --- | --- |
| Deliverable | Phase Six: a relation architecture, with the established inventories reconciled before it is built |
| Question | How do the relations that the owner names connect? Which are fundamental, which are derived, and how do they interact? |
| Answer | **Five primitives generate twenty-one relation types.** Five of the owner's thirteen pairs are primitive-level; eight are composites. The owner's list has a gap: it omits the epistemic and functional relations. Regulation, observation and verification are relations, not missing slots. |
| Method | Discover the established inventories first, reconcile them, state the gap, then formalize. |
| Data | `data/phase6-primitives.csv` (5), `data/phase6-relations.csv` (21), `data/phase6-established.csv` (11), `data/phase6-entailments.csv` (25), `data/phase6-witnesses.csv` (23), `data/phase6-systems.csv` (7), `data/phase6-results.csv` (199) |
| Code | `lab/phase6_lab.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Every claim carries a class. |
| Date | 14 December 2026 |

## 1. The question, and the order of work

The owner asked for a formal architecture of relationships, and fixed the order: research and reconcile the established relation types first, identify what is missing, and only then formalize. This record follows that order. Sections 2 to 4 are discovery. Section 5 is the gap. Sections 6 to 8 are the architecture and its tests.

The owner's thirteen pairs:

| # | Pair | # | Pair |
| --- | --- | --- | --- |
| 1 | Identity and distinction | 8 | Input and output |
| 2 | Part and whole | 9 | Transformation and preservation |
| 3 | Containment and boundary | 10 | Symmetry and asymmetry |
| 4 | Connection and separation | 11 | Scale and level |
| 5 | Composition and decomposition | 12 | Potential and actuality |
| 6 | Dependency and independence | 13 | Emergence and reduction |
| 7 | Cause and effect | | |

The thirteen pairs are `USER CONCEPT`. The architecture built on them is `PROPOSAL`. The established inventories are `ESTABLISHED`.

## 2. What already exists

Eleven established inventories were read. They are not rival theories: they are different traditions that each formalize part of the same ground.

| Id | Inventory | What it formalizes | Source |
| --- | --- | --- | --- |
| `E1` | OBO Relation Ontology | Part, containment, connection, location, dependence, transformation, precedence, participation, regulation, measurement, function, similarity | Smith et al., *Genome Biology* 6:R46 (2005); release 2026-09-04 |
| `E2` | Basic Formal Ontology | Continuant and occurrent; independent, specifically dependent and generically dependent continuant; quality, disposition, function, role | Arp, Smith and Spear (2015); BFO 2020 |
| `E3` | Ground mereology | Parthood as a partial order, with supplementation | Casati and Varzi (1999) §2; Simons (1987); SEP *Mereology* |
| `E4` | Mereotopology and RCC-8 | Eight base relations: DC, EC, PO, EQ, TPP, NTPP and two inverses | Randell, Cui and Cohn (1992) |
| `E5` | Category theory | Morphism, composition, identity, functor, natural transformation, universal property | Eilenberg and Mac Lane (1945); Mac Lane (1998) |
| `E6` | Causal inference | Structural causal models, the do-calculus, intervention | Pearl (2009); Woodward (2003) |
| `E7` | Dependence and grounding | Existential dependence, grounding, supervenience | Fine (2001); Schaffer (2009); Kim (1993) |
| `E8` | Symmetry and conservation | Group action, automorphism, Noether's theorem | Noether (1918) |
| `E9` | Hierarchy and levels | Levels of organization, coarse-graining, weak emergence | Oppenheim and Putnam (1958); Anderson (1972); Bedau (1997) |
| `E10` | Process and system theory | Occurrent, open system, boundary | Whitehead (1929); Bertalanffy (1968) |
| `E11` | Identity and constitution | Leibniz's law, sortal identity, material constitution | Leibniz (1686); Wiggins (1980); Baker (2000) |

### 2.1 The reconciliation

The inventories were compared by asking one question of each: **which primitive relation does it formalize?** The answer is in the table. Five primitives cover all eleven.

| Inventory | `P1` Distinction | `P2` Parthood | `P3` Connection | `P4` Dependence | `P5` Determination |
| --- | --- | --- | --- | --- | --- |
| `E1` RO | yes | yes | yes | yes | yes |
| `E2` BFO | yes | yes | — | yes | — |
| `E3` Mereology | — | yes | — | — | — |
| `E4` RCC-8 | — | yes | yes | — | — |
| `E5` Category theory | yes | — | — | — | yes |
| `E6` Causal inference | — | — | — | yes | yes |
| `E7` Grounding | — | — | — | yes | — |
| `E8` Symmetry | — | — | — | — | yes |
| `E9` Hierarchy | — | — | — | — | yes |
| `E10` Process | — | — | yes | — | yes |
| `E11` Identity and constitution | yes | yes | — | — | yes |

**The result.** No inventory needs a sixth primitive. The five are not invented here: each one is the formal core of at least one published tradition. Distinction is Leibniz's law. Parthood is ground mereology. Connection is RCC. Dependence is ontological dependence. Determination is the morphism.

**The class.** `ESTABLISHED` for each formal core. `INFERENCE` for the claim that the five are a sufficient base. The reconciliation is a reading of eleven documents by one author; it is not a theorem.

**What the reconciliation does not show.** It does not show that the five are the only possible primitives. A process-first ontology could take becoming as primitive and derive parthood from it. `E10` shows that the process tradition exists; it does not show that the object-first reading is wrong. That comparison is `Q-65`.

## 3. The five primitives

| Id | Primitive | Definition | Axioms | Fails without it |
| --- | --- | --- | --- | --- |
| `P1` | Distinction | x and y are not the same thing | Leibniz's law; identity is the limiting case | No relation can be stated |
| `P2` | Parthood | x is part of y | Reflexive, transitive, antisymmetric; proper part is asymmetric | No whole, composition, containment or decomposition |
| `P3` | Connection | x is connected to y | Symmetric; does not imply overlap | No boundary, separation, adjacency or crossing |
| `P4` | Dependence | x depends on y | Irreflexive and asymmetric for strict dependence; not transitive in general | No potential, function, cause or regulation |
| `P5` | Determination | a map from x to y that preserves a stated structure | Identity, composition, associativity, preservation | No transformation, symmetry, scale, emergence, observation or verification |

**Why these five, and not three or seven.** Each one is independent of the others in the witness family (§8): there is a structure in which it holds and the other four do not. That is separability, not a proof of irreducibility. Strong minimality is `Q-58`.

## 4. The relation types

Twenty-one types are recorded. Thirteen are the owner's. Eight are additions found in the reconciliation.

**Depths.** `depth` is the number of primitives a type needs. It is not a rank of importance.

| Id | Relation type | Primitives | Status | Depth |
| --- | --- | --- | --- | --- |
| `R01` | Identity and distinction | `P1` | primitive | 1 |
| `R02` | Part and whole | `P2` | primitive | 1 |
| `R03` | Containment and boundary | `P2 P3 P1` | derived | 3 |
| `R04` | Connection and separation | `P3` | primitive | 1 |
| `R05` | Composition and decomposition | `P2 P5 P1` | derived | 3 |
| `R06` | Dependency and independence | `P4` | primitive | 1 |
| `R07` | Cause and effect | `P5 P4 P1` | derived | 3 |
| `R08` | Input and output | `P5 P3` | derived | 2 |
| `R09` | Transformation and preservation | `P5` | primitive | 1 |
| `R10` | Symmetry and asymmetry | `P5 P1` | derived | 2 |
| `R11` | Scale and level | `P5 P2 P1` | derived | 3 |
| `R12` | Potential and actuality | `P4 P5` | derived | 2 |
| `R13` | Emergence and reduction | `P5 P2 P1` | derived | 3 |
| `R14` | Location | `P3 P2` | derived | 2 |
| `R15` | Constitution | `P1 P2 P5` | derived | 3 |
| `R16` | Instantiation | `P1 P5` | derived | 2 |
| `R17` | Regulation | `P5 P4 P1` | derived | 3 |
| `R18` | Measurement and observation | `P5 P3 P4` | derived | 3 |
| `R19` | Precedence and order | `P5 P1` | derived | 2 |
| `R20` | Function and role | `P4 P5` | derived | 2 |
| `R21` | Similarity | `P5 P1` | derived | 2 |

**The counts.** Five types are primitive-level. Sixteen are derived. Depth is 1 for five types, 2 for eight, and 3 for eight. The longest derivation is three primitives.

**The five primitive-level owner pairs.** Identity and distinction; part and whole; connection and separation; dependency and independence; transformation and preservation.

**The eight derived owner pairs.** Containment and boundary; composition and decomposition; cause and effect; input and output; symmetry and asymmetry; scale and level; potential and actuality; emergence and reduction.

**This is the central result.** The owner's thirteen pairs are not thirteen independent kinds. Five are primitive-level and eight are composites. The list is a useful inventory; it is not a flat list of fundamentals. Class: `INFERENCE` from the recorded derivations.

## 5. The gap: what the owner list omits

The eight additions were found by comparing the owner's list with `E1` to `E11`. They are not minor. They fall into two families.

**The structural additions.**

| Id | Type | Why the owner list does not have it |
| --- | --- | --- |
| `R14` | Location | Containment is not location. A book on a shelf is located, not contained as a part |
| `R15` | Constitution | The statue and the clay are neither identical nor part and whole |
| `R16` | Instantiation | The most general relation in ontology: x is an instance of type T |

**The epistemic and functional additions.**

| Id | Type | Why it matters |
| --- | --- | --- |
| `R17` | Regulation | The owner named it as a cosmic process; the six slots dropped it; here it is a relation |
| `R18` | Measurement and observation | Same: a cosmic process, dropped from the slots, present as a relation in `E1` |
| `R19` | Precedence and order | Cause is not the only order. Sequence is weaker |
| `R20` | Function and role | BFO has four kinds of realizable entity; the owner list has one pair for all of them |
| `R21` | Similarity | Analogy is not identity, not parthood and not determination |

**The pattern.** The owner's list is strong on **structure** and weak on **knowledge and function**. It covers what things are made of, how they are arranged and how they change. It has no relation for how a system is observed, measured, regulated or assigned a function. That is exactly the gap that Phase Five found in the slots.

**The count.** Eight of twenty-one types are additions. All eight are used by at least one of the seven systems in §9. Class: `OBSERVATION`.

**What this does not show.** It does not show that the eight are the only missing types. `E1` has several hundred properties; the eight are the ones that recur across the inventories and that the seven systems need. A full census of the RO is not a census of relations in nature. `Q-66` records the open end.

## 6. The entailment graph

A relation type `A` entails `B` when every structure that holds `A` holds `B`. Twenty-five entailments are recorded. Their transitive closure has thirty-seven pairs.

| From | To | Basis |
| --- | --- | --- |
| `R02` | `R01` | Parthood relates two relata |
| `R03` | `R02` | Containment is parthood |
| `R03` | `R04` | A contained region is connected to its container |
| `R04` | `R01` | Connection relates two relata |
| `R05` | `R02`, `R09` | Composition takes parts to a whole by a determination |
| `R06` | `R01` | Dependence relates two relata |
| `R07` | `R09` | Cause is a determination |
| `R08` | `R04`, `R09` | A crossing meets a boundary and is a determination |
| `R09` | `R01` | A determination relates a domain to a codomain |
| `R10` | `R09` | A symmetry is a determination |
| `R11` | `R09` | A coarse-graining is a determination |
| `R12` | `R06`, `R09` | A disposition is a dependence with a manifestation |
| `R13` | `R09`, `R11` | Emergence is defined against a level and a reducing map |
| `R14` | `R01` | Location relates a thing to a region |
| `R15` | `R01` | Constitution relates two relata |
| `R16` | `R09` | Instantiation is a determination |
| `R17` | `R09` | Regulation is a determination |
| `R18` | `R09` | Measurement is a determination |
| `R19` | `R01` | Precedence relates two events |
| `R20` | `R06` | A function depends on its bearer |
| `R21` | `R01` | Similarity relates two relata |

**Why `R01` is the weakest type.** Every relation says something about its relata, and its relata are either the same or distinct. `R01` records exactly that. It is near-trivial, and that is why it is at the bottom of the graph.

**The class.** `ESTABLISHED` for the local basis of each edge in the cited inventory. `INFERENCE` for the graph as a whole.

## 7. Composition: which relations survive it

A relation is closed under composition when `R(x,y)` and `R(y,z)` always imply `R(x,z)`. The lab tests five on finite structures.

| Relation | Closed | Counterexample | Class |
| --- | --- | --- | --- |
| Parthood | **yes** | None: transitivity is axiom `P.2` | `ESTABLISHED` |
| Determination | **yes** | None: maps compose and composition is associative. 0 violations on 65,536 pairs | `ESTABLISHED` |
| Distinction | **no** | 0 ≠ 1 and 1 ≠ 0, but 0 = 0. Two violations on `Z/2` | `TESTED` |
| Connection | **no** | 0–1–2 on a path: 0 is connected to 1, 1 to 2, 0 is not connected to 2. Three violations on a path of five | `TESTED` |
| Dependence | **no** | A function depends on its design, the design on its designer; the function does not depend on the designer now | `DEFINITION` |

**The result.** Two of five relations are closed under composition. Three are not.

**Why this matters.** It gives a precise meaning to "composition is not addition". If the parts are related, the relations do not automatically transmit to the whole. Connection and distinction both fail transitivity. This is the relation-level counterpart of the Phase Five topology result: the arrangement of the parts does something the parts alone do not.

**The limit.** The dependence counterexample is a reading, not a theorem. Generic dependence is not transitive in general; strict existential dependence may be. The record does not settle which reading the owner intends. That is `Q-59`.

## 8. Separation: the thirteen are distinct

For two relation types to be distinct, there must be a structure that holds one and not the other. Twenty-three witness structures are recorded.

| Witness | Structure | Holds |
| --- | --- | --- |
| `W01` | two distinct atoms, discrete topology | `R01` |
| `W02` | a three-element chain | `R01 R02` |
| `W03` | two touching closed intervals | `R01 R04` |
| `W04` | an interval and a subinterval | `R01 R02 R03 R04` |
| `W05` | a colour and the surface that bears it | `R01 R06` |
| `W06` | two sets with a bijection | `R01 R09` |
| `W07` | a set and its quotient | `R01 R09 R11` |
| `W08` | a group and its automorphism group | `R01 R09 R10` |
| `W09` | a statue and its clay | `R01 R15` |
| `W10` | an element and its set | `R01 R09 R16` |
| `W11` | a thermostat and a heater | `R01 R09 R17` |
| `W12` | a thermometer record and its source | `R01 R09 R18` |
| `W13` | two ordered events with no causal link | `R01 R19` |
| `W14` | a bone lamella under load | `R01 R06 R09 R12 R20` |
| `W15` | two crystals with the same lattice | `R01 R21` |
| `W16` | a switch and a lamp | `R01 R07 R09` |
| `W17` | a pipe with an inlet and an outlet | `R01 R04 R08 R09` |
| `W18` | a fibre bundle under equal load sharing | `R01 R02 R05 R09 R11 R13` |
| `W19` | a book on a shelf | `R01 R14` |
| `W20` | two blocks glued with no new property | `R01 R02 R05 R09` |
| `W21` | a reservoir with a potential and no function | `R01 R06 R09 R12` |
| `W22` | a spin system at its critical temperature | `R01 R09 R11 R13` |
| `W23` | a knife with a cutting function | `R01 R06 R20` |

**The matrix.** Twenty-one types give 420 ordered pairs. Thirty-seven are entailed and cannot be separated. The other 383 must have a witness. All 383 do. Uncovered: **0**. Entailment violations: **0**.

**The primitive pairs.** The five primitive-level types give 20 ordered pairs. Four are entailed (`R02`, `R04`, `R06` and `R09` each entail `R01`). The other 16 must be separated. All 16 are. Uncovered: **0**.

**The result.** Within the witness family, the twenty-one types are pairwise distinguishable except for the declared entailments. The five primitives are pairwise distinguishable in the same way.

**The limit.** The witnesses were designed. A witness family can be too kind to the architecture. The test shows consistency and coverage, not that no unknown entailment exists. A structural proof is `Q-58`.

## 9. The relation profile of the seven systems

`data/phase6-systems.csv` scores the seven Phase Five systems against the twenty-one types. The tokens are `y` holds, `p` partial, `f` fails, `n` absent, `?` unknown.

| Id | System | `y` | `p` | `f` | `n` | `?` |
| --- | --- | --- | --- | --- | --- | --- |
| `S1` | Ideal crystal | 13 | 0 | 0 | 8 | 0 |
| `S2` | Crystal with one vacancy | 13 | 0 | 1 | 7 | 0 |
| `S3` | Polymer chain | 11 | 2 | 0 | 8 | 0 |
| `S4` | Bone | 18 | 2 | 0 | 1 | 0 |
| `S5` | Two-scale graph | 12 | 1 | 0 | 8 | 0 |
| `S6` | Rewrite system | 11 | 0 | 0 | 10 | 0 |
| `S7` | Fibre bundle | 14 | 1 | 0 | 6 | 0 |

**The totals.** 147 cells: 92 `y`, 6 `p`, 1 `f`, 48 `n`, 0 `?`. Sixty-four cells are in the owner's thirteen types; thirty-five are in the eight additions.

**Held by all seven.** `R01` identity, `R02` part and whole, `R05` composition, `R06` dependence and `R18` measurement.

**Held by none.** No type. Every one of the twenty-one is used by at least one system. All eight additions are used.

**The measurement result.** `R18` is held by all seven systems. The observer is not outside the record: every one of the seven systems is described through a measurement relation. That is the concrete form of the owner's point that observation must stay accessible.

**The limit.** The profile is a judgment, not a measurement. A second reviewer could score a cell differently. The seven systems are a selected sample. Confidence and source are not recorded per cell here, unlike Phase Five; that is the next audit's job if one is requested.

## 10. Regulation, observation and verification

Phase Five moved three categories into a record header: boundary, observer and verification. The owner asked that they must not become a permanent exclusion. Phase Six gives the header a grounding in relations.

| Header field | Relations | What it now says |
| --- | --- | --- |
| Boundary | `R03` containment and boundary; `R04` connection and separation | Where the system ends is a relation, not a line drawn by the recorder |
| Observer | `R18` measurement and observation | How the system is measured is a relation from system to record |
| Verification | `R09` transformation and preservation; `R18` measurement | How the claim is checked is a determination that preserves a stated property |

**The result.** All three fields are grounded. Four distinct relations are used. Three of three fields have at least one relation.

**Regulation.** `R17` is the relation that the six slots and the header both lack. It is not a slot: it is a relation between a regulator and a target determination. The architecture now contains it without adding a seventh slot. Slots stay at six.

**What this fixes.** The owner's concern was that regulation, observation and verification could become permanently excluded. They are not excluded: they are relations in the architecture, and two of them are held by all seven systems. Class: `PROPOSAL` for the mapping; `OBSERVATION` for the profile counts.

## 11. Relation to the six slots and to the frameworks

**The six slots.** Phase Five asks six questions about a system. Phase Six asks what relates the constituents inside each answer. `A2` Relation is the slot that the architecture fills. The other five slots use the relations:

| Slot | Relation types it uses |
| --- | --- |
| `A1` Existence | `R01`, `R16` |
| `A2` Relation | All twenty-one |
| `A3` Formation | `R02`, `R05`, `R07`, `R11`, `R19` |
| `A4` Operation | `R07`, `R08`, `R17`, `R18` |
| `A5` Transformation | `R09`, `R10`, `R11` |
| `A6` Emergence | `R05`, `R11`, `R13` |

**No seventh slot.** The architecture is a vocabulary for the contents of `A2` and for the relations that cross the other slots. It does not add a question.

**Framework A.** Framework A has Containment, Exchange, Regulation, Observation, Decomposition, Generation and Integration. `R03` matches Containment. `R17` matches Regulation. `R18` matches Observation. `R08` and `R09` partially match Exchange. `R05` matches Decomposition and Generation. No relation matches Integration exactly. That is a partial match, not a merge.

**Framework B.** Framework B has Interaction, Differentiation, Integration, Emergence and Verification. `R09` partially matches Differentiation. `R13` matches Emergence. `R18` and `R09` together match Verification. No relation matches Interaction exactly. That is a partial match, not a merge.

**No new process, no new cell, no new foundation.** `data/field-42.csv` is unchanged. Frameworks A and B stay separate. The 42-cell field is not re-read through the twenty-one types in this record.

## 12. What Phase Six establishes, and what it does not

**Establishes.**

- Eleven established inventories formalize at most five primitive relations, and none needs a sixth. `ESTABLISHED` for each formal core; `INFERENCE` for the convergence.
- The owner's thirteen pairs split into five primitive-level and eight derived. `INFERENCE` from the derivation table.
- The derivations need at most three primitives. `TESTED` as a table check.
- Each of the five primitives is necessary: removing it loses at least one relation type. `TESTED` as a table check. Strong minimality is not shown.
- The eight additions are needed by the seven systems, and all eight are used. `OBSERVATION`.
- Parthood and determination are closed under composition; distinction, connection and dependence are not. `ESTABLISHED` for the first two; `TESTED` for connection and distinction; `DEFINITION` for dependence.
- The twenty-one types are pairwise separable except for thirty-seven declared entailments: 383 of 383 required pairs have a witness. `TESTED` over the witness family.
- Every one of the twenty-one types is used by at least one of the seven systems. `OBSERVATION`.
- Boundary, observer and verification are grounded in relations, so the header is not a separate ontology. `PROPOSAL`.
- Regulation is a relation (`R17`), not a missing slot. `PROPOSAL`.

**Does not establish.**

- That the five primitives are the only possible base, or that no smaller base exists.
- That the eight additions are all the missing relation types.
- That the witness family is complete, or that no undeclared entailment exists.
- That the relation profiles are measurements.
- That the twenty-one types are complete for systems outside the seven.
- That any of this is how nature is organised. The architecture is a vocabulary; nature and established science remain the tests (`S-01`, `C-73`).
- That Frameworks A or B are derived from the architecture. They are not merged and no mapping is claimed.

## 13. Open questions and hypotheses

**Questions.**

| Id | Question | Why it matters | Route |
| --- | --- | --- | --- |
| `Q-58` | Is the five-primitive base minimal in the strong sense: no smaller alternative base generates all twenty-one types? | Necessity is shown; minimality is not | Search for a four-primitive base, or prove that none exists |
| `Q-59` | Is determination reducible to dependence, or dependence to determination? | If one is reducible, the base is four | Try to define a map from a dependence relation, and a dependence from a map |
| `Q-60` | Does derivation depth have a physical meaning, or is it only a classification? | A depth-3 relation may be no less fundamental than a depth-1 relation | Find a system where depth predicts the difficulty of measurement |
| `Q-61` | Is connection derivable from parthood plus a topology? | `P3` is primitive in this record; a derived reading would shrink the base | Construct connection from a parthood relation on a topological space |
| `Q-62` | Can the relation profile be measured rather than judged? | The 147 cells are judgments | Define an observable test for one relation in one system |
| `Q-63` | Does the eight-relation gap change any Phase Five cell? | If it does, the 42-cell table needs a revision | Re-grade the five low-confidence cells with the new vocabulary |
| `Q-64` | Is regulation a kind of causation or a separate relation? | `R17` entails `R09` but not `R07` in this record | Find a case of regulation with no causal link, or a proof that regulation is a cause |
| `Q-65` | Does the architecture survive a process-first ontology? | A Whiteheadian base may derive parthood from becoming | Rebuild the base with process as primitive and compare |
| `Q-66` | Is there a relation type that a real system uses and none of the twenty-one covers? | The list is not a census | Apply the profile to an ecosystem, a neural system and a social system |

**Hypotheses.**

| Id | Hypothesis | Class | Killed by |
| --- | --- | --- | --- |
| `UF-H32` | Five primitives are necessary and sufficient for the twenty-one relation types | `HYPOTHESIS` | A twenty-second type that needs a sixth primitive, or a four-primitive base |
| `UF-H33` | The owner's thirteen pairs are five primitive-level and eight derived | `HYPOTHESIS`, supported by the derivation table | A derivation that reduces one of the five, or a proof that one of the eight is primitive |
| `UF-H34` | The relation gap is epistemic and functional, not structural | `HYPOTHESIS`, supported by the eight additions | A structural relation, such as location or constitution, that the owner list already covers |
| `UF-H35` | Only parthood and determination are closed under composition | `HYPOTHESIS`, supported by five tested relations | A sixth relation that is closed, or a proof that connection is closed under a stated restriction |
| `UF-H36` | Regulation, observation and verification are relations, so the header needs no seventh slot | `HYPOTHESIS`, supported by `R17`, `R18`, `R09` | A system whose regulation cannot be stated as a relation |
| `UF-H37` | The twenty-one types cover the seven systems with no unknown | `HYPOTHESIS`, supported by 0 unknown cells | A system with a relation that no type covers |

## 14. Limits

1. **Eleven inventories are a selection.** They were chosen for coverage of the owner's list, not by a systematic search. `E1` alone has several hundred properties.
2. **The reconciliation is one reading.** Another reader could assign a different primitive to an inventory.
3. **The base is necessity-tested, not proved minimal.** Five primitives each have a sole-basis relation. That does not exclude a smaller alternative base.
4. **The witness family is designed.** It shows that the types can be separated; it does not prove that they must be.
5. **The dependence counterexample is a reading.** The transitivity of strict existential dependence is not settled here.
6. **The profiles are judgments.** Seven systems, 147 cells, one author.
7. **The sources are ontologies and philosophy, not physics.** RO and BFO are engineering ontologies. Their relation names are not measurements.
8. **No physical experiment was run.** The science is cited; the architecture is ours.
9. **This is an internal record.** It is not peer review, and Phase Six has no independent audit yet.

## 15. How to use the architecture

1. Name the system and its boundary.
2. For each slot, name the relation types that the answer uses.
3. If a relation is used, name its primitives and its depth.
4. If a relation is absent, write `n` with the reason.
5. If two relations share a primitive, record the overlap. Do not count it as two independent facts.
6. If a relation fails to compose, say so. Do not assume that a relation of the parts is a relation of the whole.
7. Do not compute a single score for the system.

The architecture is complete as a **vocabulary** and incomplete as a **census**. It says which relations the owner named, which are fundamental, which are derived, and which were missing. It does not say that the list is finished.
