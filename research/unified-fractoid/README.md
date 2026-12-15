# Unified Fractoid programme: research record

| Field | Value |
| --- | --- |
| Kind | Research directory. **Not** a chapter, **not** a framework definition, **not** an approved architecture. |
| Directive | Owner's research directive of 13 December 2026 ("Encyclopedia of Existence — Unified Fractoid, Recursive Mathematics, and Transcendent Architecture"). |
| Decisions | Owner's resolution of `Q-01`, `Q-03` and `Q-05`, and scope ruling `S-01`, 13 December 2026. Log in `data/decisions.csv`. |
| Branch | `freebuff/85ebc9324b1bade1c808de38`. No commit was made. |
| Base commit | `3cd708d9c5ab23bc96b736ae58b6b4f2f376e147` (13 December 2026). |
| Source changes | **None.** No committed file was edited. This directory is new and isolated. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Every claim carries a class. |

## 1. What this directory is

The owner asked for research and construction, not another plan. This directory holds the artifacts listed in §4: research records, machine-readable registers, one canonical 42-cell field, one diagram, twenty-two labs, one blind evaluation package and a checker.

It does **not** define any owner term. Where the owner's definition is absent, the record says `NONE` and stops. Where this programme proposes a formalization, it is labelled `PROPOSAL` and it is separated from the owner's words. Phase Four adds a correspondence layer: a mapping protocol, three physical case records, a coarse-graining comparison and a failure taxonomy. Phase Five adds a six-slot architecture record: existence, relation, formation, operation, transformation and emergence. The layer is a method and a set of observations, not a new framework. The Phase Four audit is in `P`. Phase Eight adds the adversarial audit of the typed architecture in `V`: five kinds survive, representation is a schema, and the kind count is a range of five to seven.

**Scope, fixed by the owner on 13 December 2026.** The Encyclopedia is an explanatory framework, not a repository of all human knowledge. A library stores information about things; the Encyclopedia explains the systems and principles that make those things work. The goal is the most coherent, accurate and comprehensive model, not the largest collection of facts. The model does not assume that a mechanism invented here is how nature works: nature and established science remain the tests. Recorded as `S-01`, `C-72` and `C-73`.

## 2. The nine labels

The directive fixes six labels. Three more are added because the record needs them and the project already uses equivalent classes.

| Label | Meaning | Project class it maps to |
| --- | --- | --- |
| `ESTABLISHED` | Accepted mathematics, science, or documented history. A citation exists. | `ESTABLISHED EXTERNAL`, `MATHEMATICAL` |
| `USER CONCEPT` | Supplied by Shane Marshall. Quoted, never strengthened. | `ORIGINATED` |
| `USER CONCEPT / SYNTHESIS` | Supplied by Shane Marshall as an explicit synthesis of established parts. The parts stay separate. | `ORIGINATED` |
| `INFERENCE` | A reasoned connection made here. May be wrong. | `INFERRED` |
| `PROPOSAL` | A candidate definition or formalization that needs review. | `WORKING HYPOTHESIS` |
| `HYPOTHESIS` | A claim that needs testing or evidence. | `WORKING HYPOTHESIS` |
| `QUESTION` | Unresolved. No answer is offered. | `OPEN` |
| `CONFLICT` | Two owner-supplied sources disagree, or a record contradicts the directive. | new |
| `UNKNOWN` | The source is absent from the repository. | `UNRESOLVED SOURCE` |

`ESTABLISHED` is never used for a connection to the Encyclopedia. A physics fact and an architectural use of it are two different claims, and the register keeps them apart.

## 3. Headline findings

1. **The repository had no definition of Fractoid or Fulcrumoid.** Both records hold a name, one naming sentence, six recorded absences and five questions each. `src/framework/fractoid.md`; `src/framework/fulcrumoid.md`. Class: `UNKNOWN`.
2. **Three established relatives exist, and only one is a fractal in Mandelbrot's sense.** Mandelbrot's fractal has Hausdorff dimension greater than topological dimension. Shkuratov's fractoid is defined by the *equality* of the two. Brey's fractoid is an algebraic structure with no geometry at all. Class: `ESTABLISHED`.
3. **Shkuratov's fractoid is a published, applied concept.** Yu. G. Shkuratov, "Fractoids and photometry of solid surfaces of celestial bodies", *Solar System Research* 29(6), 421–432 (1995), Bibcode `1995SoSyR..29..421S`, no DOI. It is the infinite-level limit of a prefractal surface model. Class: `ESTABLISHED`.
4. **Brey's fractoid is an unpublished master's dissertation, not a peer-reviewed construction.** Khadija Brey, "Fractoids", M.Sc., University of Cape Town, 11 February 2022, supervisor George Janelidze. Crossref and OpenAlex return no journal version. Class: `ESTABLISHED` bibliographic fact.
5. **No physical particle called a fractoid exists in the literature.** The near word is *fracton*, a quasiparticle in fracton topological order. Class: `ESTABLISHED` negative finding.
6. **The directive's cosmic six-plus-seven was not in the repository.** Now confirmed as canonical by decision `Q-03`, and recorded from the directive. Class: `USER CONCEPT`, `CONFIRMED`.
7. **The committed 42-cell matrix uses different axes.** `integration/04-matrix-42.csv` is six process slots × `FD-01…FD-07` (Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time). Decision `Q-03` preserves it as historical and makes `data/field-42.csv` canonical. Class: `HISTORICAL`.
8. **The four transformations do have owner one-line definitions in the repository.** `src/framework/architecture-working-map.md` §2 records all four, quoted. The earlier gap was in recovery, not in the record. Class: `USER CONCEPT`.
9. **"Transcendent algebra" has no mathematical meaning.** It collides with Jakob Linzbach's 1921 constructed writing system, *Transzendent algebra* (Reval, 1921). No variety, operad, or higher structure carries the name. Class: `ESTABLISHED`.
10. **Every rule-changing system that has been formalized is stratified.** A functor cannot rewrite its own source category, because functoriality presupposes it. The nearest real mechanisms are second-order algebra, 2-categories, reflective towers, and interpretations between theories. Each has an explicit ceiling. Class: `INFERENCE` from `ESTABLISHED` results.
11. **There are two canonical thirteen-item frameworks, not one.** Framework A is the Cosmic Cycle (six foundations plus seven processes). Framework B is the Thirteen Principles. The numeric register is a third list and is not canonical. Decisions `Q-03` and `Q-05`. Class: `USER CONCEPT`.
12. **`13 = 6 + 7` does not double-count Time under the directive.** The old objection was that the seven "foundations" were six plus Time. The directive's seven are processes, and all thirteen names are distinct. Class: `INFERENCE`.
13. **The committed matrix is a hybrid: owner column names, agent row labels.** The aspects entered at the audit baseline `8cadd70` on 12 December. The matrix was added at `1e4b441` on 13 December. The six row labels were `H-01`, agent-derived. That is why it was never canonical. Evidence: `H-source-reconciliation.md`.
14. **`D = D_T` is attainable, and it is the critical boundary case.** The measured dimension falls from 1.72 to 1.09 as the roughness exponent H rises from 0.2 to 1.0. The exact value 1 at the critical ratio `r = 1/2` is the Takagi function (Mauldin and Williams 1986). `B` §3.4 was corrected: the earlier "statistical only" inference was wrong. Class: `ESTABLISHED` for the mathematics, `INFERENCE` for Shkuratov.
15. **The three invariances are not equivalent, and the model separates them.** Generative and operational invariances are independent. Generative does not imply structural. No case was found with operational invariance and no weak structural invariance; five cases pass `O` and do not pass `S*` (`K` §3). `I` §2.
16. **Case C's operational failure was an artifact of the test.** With the matching refined law, identification commutes with refinement. The operational failure is the interior connector, not identification. `J` §1.
17. **All eight invariance profiles are realizable in one record.** The projection `(S, O, G)` is surjective, so no component is a function of the other two. `J` §2.
18. **Composition is closed under port-level laws only.** Disjoint union, port connection and identification keep all three. The interior connector loses operational invariance. `J` §3.
19. **One-shot verification is sound iff the property is forward invariant under the carry-forward map** (`P(x)` implies `P(Tx)`). The reverse implication is not needed. Otherwise the check must run again on the transformed state. `J` §4.
20. **A measure change inherits its certificate iff it refines the old order.** Conservative changes need no new level; radical ones do. `J` §5.
21. **Weak structural invariance passes 12 of 12 transitions, so it does not discriminate.** The strong test (`S*`) passes 1 of 12 (`K` §4). In Phase Two, the all-three set is stable at 2 under a change of the operational criterion. `J` §6.
22. **The programme's scope is explanatory, not encyclopaedic.** The owner fixed it on 13 December 2026: explain the mechanisms that make things work, do not store facts about things. The model is not nature; nature and established science are the tests. Class: `USER CONCEPT`, `CONFIRMED` (`S-01`, `C-72`, `C-73`).
23. **Weak structural invariance is nearly vacuous.** It passes 18 of 20 external examples and 19 of 20 transitions. Strong structural invariance (`S*`, unique lifting) passes 4 of 20 examples and 3 of 20 transitions. `K` §3–§4.
24. **Four external examples have the full profile under `S*`, `O` and `G`.** Crystal, lossless database decomposition, modular program, covering space. All four have a literal composition law. No analogical mapping passes all three. `K` §3.
25. **The twelve Phase Two transitions do not survive the strong criterion.** One of twelve passes `S*`. Polymerisation is `011` with partial `S*`, not `111`. `K` §4.
26. **Composition is closed under boundary gluing, not interior gluing.** This is now a proposition schema: `O` holds when the gluing is along the boundary and the refinement preserves it. `K` §5; `L` §6.
27. **One-shot verification is sound iff the property is forward invariant under the carry-forward map.** Proved for deterministic maps; the partial and nondeterministic cases follow by the same induction. 4,096 exhaustive pairs confirm the implementation, not the theorem. `K` §6; `L` §2.
28. **Conservative certificate transfer is a theorem.** 540 of 540 pairs transfer. It is sufficient, not necessary: 1,498 of 5,940 radical pairs transfer for the fixed rule set. The Phase Two `iff` needs this qualification. `K` §7; `L` §4.
29. **Self-certification is conditional, not impossible.** Finite systems can check their own rule changes; expressive consistent theories cannot prove their own consistency. `K` §7; `L` §5.
30. **The definition audit found 20 distinctions and revised 6.** Invariance must name its refinement and law; level is not scale; composition is not aggregation; verification is not certification. `K` §8.
31. **The model-nature boundary held.** No external result is evidence that a physical mechanism is a fractoid. `K` §9–§10; `S-01`.
32. **The independent audit corrected the record without changing the core.** Two tallies, one composition verdict and six scope claims were fixed; the forward/full invariance distinction is explicit; all three data tables carry the required class label. `M`.
33. **A physical mapping is an argument with ten premises.** The protocol separates the system, its constituents, its organisation, its process, the mathematics, the refinement, what persists, what changes, the evidence and its limit. A mapping that cannot fill the fields is not graded. `O`. Class: `PROPOSAL`.
34. **The ideal crystal is the only physics-domain case with a clean `S*`.** The translation group is free abelian, the supercell quotient is a covering, and the lab measures zero failures on 12 fine nodes. But the covering is a claim about the incidence graph, not the full crystal, and the supercell is a change of description, not a formation process: the `111` belongs to the description, not to nucleation and growth. Class: `OBSERVATION`.
35. **Crystal defects are classified failures.** In the one-dimensional model, a vacancy breaks the covering on exactly two coarse edges; a dislocation is a topological defect with a Burgers vector; a grain boundary is a surface. The failure is local and structured. Class: `TESTED` in the model, `ESTABLISHED` for the defect theory.
36. **The polymer chain end is the exact obstruction.** One failed lift per chain, at the terminus: 126 of 126 non-empty chains up to length 6. The failure is a boundary condition, not a global defect. Class: `TESTED` in the model.
37. **The polymer row's `O` and `G` share the propagation step.** The generation rule is the composition law with the monomer fixed, so only `S*` is an independent test. The historical `011` stands as a record, with the qualification added. Class: `OBSERVATION`.
38. **A scaling exponent is not a refinement invariance.** `R_g ∝ N^ν` is a power law, not a lifting property. The framework must not count it as `S*`. Class: `INFERENCE`.
39. **Bone has no single refinement or composition law in the chosen representation.** Self-assembly, mineralisation, lamellar apposition and osteonal remodelling are different mechanisms. The three criteria are not applicable under the single-refinement protocol, not failed; a multi-operation model is untested. The appropriate mathematics is a nested composite. Class: `OBSERVATION`.
40. **Levels of organisation are not scales.** Bone has both, and they coincide without being identical; the level inventory is contested (seven or about twelve). The crystal's supercell is a mathematical scale; the cell lineage is an organisational level with no spatial scale. Class: `INFERENCE`.
41. **Emergence is real, and it is not a fourth invariance.** The fibre-bundle model gives a bundle strength of 0.2525 against a mean fibre strength of 0.5 at `n = 100`, a gap of 0.2475. Toughness in bone is a property of the hierarchy and the interfaces (Reznikov et al. 2018), not of the constituents. Class: `TESTED` in the model, `ESTABLISHED` for the material science, `OBSERVATION` for the mapping.
42. **The two-level bundle strength is architecture-dependent.** Consecutive 10-fibre blocks give the same strength as a flat 100-fibre bundle (0.2525). But 1,000 random partitions of the same 100 fibres give a mean of 0.2184 and a range of 0.1670 to 0.2725. Hierarchy can lower the strength or leave it unchanged; it is not proof of emergence. Class: `TESTED` in the model.
43. **Coarse-graining is a family of at least eight distinguished operations, not one.** Quotient, lumpability, renormalisation, homogenisation, coarse-grained molecular dynamics, fibration, effective field theory matching and emergent law differ in exactness, invertibility and what they preserve. The operations are not compared on equivalent domains. Exact lumpability is rare: 13,228 of 70,000 enumerated pairs (18.9%), an exact-lumpability fraction for this enumeration, not a probability about nature. Class: `INFERENCE` from `ESTABLISHED` mathematics, with a `TESTED` count.
44. **The renormalisation blocking is many-to-one, but the 1D coupling flow is invertible on `K ≥ 0`.** For eight spins, every coarse configuration has 16 preimages; the coupling map has 3,001 distinct images and an inverse at `K' = 0.5` of 0.828727. The tangent identity `tanh(R(R(K))) = tanh(K)^4` is derived with a maximum error of 1.1e-16. The semigroup statement belongs to the blocking, not to every coupling flow. Class: `ESTABLISHED`, `TESTED` in the model.
45. **The Phase Four audit withdrew one universal claim and corrected or narrowed six others.** The bundle neutrality claim is architecture-specific; bone is a representation limitation; the crystal pass is about the incidence graph; the polymer `O`/`G` tests share the propagation step. All counts reproduced independently. `P`.
46. **The protocol now supports multiple operations and five outcomes.** `F6a` lists the maps, `F6b` states their interaction, and a verdict is recorded per operation. Pass, fail, partial, not applicable and unknown are defined and kept separate. `O` §3.1, §4.1; `P` §7.
47. **The general architecture is a six-slot record, not one mathematical pattern.** Existence, relation, formation, operation, transformation and emergence. A slot may hold a different mathematical object in a different system. `Q` §2. Class: `PROPOSAL`.
48. **The record uses a representation declaration and a per-slot outcome.** A slot is single, a family (`F6a`), an interaction (`F6b`) or unknown. Each slot gets pass, fail, partial, not applicable or unknown. There is no global verdict. `Q` §3. Class: `PROPOSAL`.
49. **Composition topology is a required entry.** With the same six fibre strengths and the same equal-load-sharing law, the 203 partitions give strengths from 0.166667 to 0.5; 74 are below the flat bundle, 93 above, and 36 equal. The direction is not fixed. `Q` §4. Class: `TESTED` in the model.
50. **The four-map bone model needs all four maps.** No single map reaches the stated final state; under the stated order and three rounds, the full set is the only subset that does. A monotone order is preserved by every map (2,000 pairs, 0 violations). `Q` §5. Class: `TESTED` in the model.
51. **The multi-operation model reduces the bone representation limit but does not remove it.** `S*` and `O` are still not applicable; `G` is partial. One property-preservation test is available, not all three. `Q` §5. Class: `OBSERVATION`.
52. **The crosswalk fills 42 cells for seven systems.** 27 pass, 1 fail, 12 partial, 2 not applicable, 0 unknown; four systems use a single representation and three use a multi representation. The architecture is complete as a form, not as a physical theory. `Q` §6. Class: `TESTED` as a data check; `OBSERVATION` for the readings.
53. **The audit found the representation was per system, not per slot.** The Phase Five table had one label for the whole system; a system with one single slot and three interaction slots could not be shown. The audit added a six-token profile. Bone is `s f i i i s`; 29 single, 8 family, 3 interaction, 0 unknown, 2 not applicable. `R` M1. Class: `TESTED` as a data check.
54. **Every crosswalk cell now has its own evidence.** 42 cells, each with a source, a six-class label and a confidence: 12 `ESTABLISHED`, 21 `TESTED`, 4 `OBSERVATION`, 3 `INFERENCE`, 2 `HYPOTHESIS`; 32 high, 5 medium, 5 low. The table is traceable; it is not a measurement. `R` M2. Class: `TESTED` as a data check.
55. **The six slots drop regulation, observation and verification.** The ten categories of `N` §9.1 have no slot for those three. The audit added a record header (boundary, observer, verification) without a seventh slot. The six slots are an explanatory core, not a complete ontology. `R` M4-M5. Class: `OBSERVATION`.
56. **The all-four-maps claim survives every order.** The audit tested 64 sequences and 384 runs: 24 hits, all four maps at three rounds; no smaller subset works. The monotone order is `DERIVED`, not a measurement. `R` M6-M7. Class: `TESTED` in the model.
57. **Composition topology matters beyond block size.** The audit grouped the 203 partitions by block-size multiset: 11 groups, 9 vary; the widest `(1,1,4)` ranges 0.166667 to 0.5. `R` M8. Class: `TESTED` in the model.
58. **The six slots have no one-to-one map to Frameworks A or B.** Framework A has one direct match and one gap (Emergence); Framework B has one direct match. The frameworks stay separate. `R` §7. Class: `INFERENCE`.
59. **Eleven established relation inventories formalize at most five primitives.** RO, BFO, ground mereology, RCC-8, category theory, causal inference, grounding, symmetry, hierarchy theory, process theory and identity/constitution reduce to distinction, parthood, connection, dependence and determination. None needs a sixth. `S` §2. Class: `ESTABLISHED` for the formal cores; `INFERENCE` for the convergence.
60. **The owner's thirteen relation pairs are five primitive-level and eight derived.** Identity, part and whole, connection, dependence and transformation are primitive-level. Containment, composition, cause, input and output, symmetry, scale, potential and emergence are composites of two or three primitives. `S` §4. Class: `INFERENCE`.
61. **Five primitives generate twenty-one relation types and each primitive is necessary.** Every type is either a primitive or a composite of two or three. Each primitive is the whole basis of at least one type, so removing it loses a type. `S` §4. Class: `TESTED` as a table check; strong minimality is untested.
62. **The owner list omits eight relation types, and the gap is epistemic and functional.** Location, constitution and instantiation are structural. Regulation, measurement, precedence, function and similarity are epistemic or functional. All eight are used by the seven systems. `S` §5. Class: `OBSERVATION`.
63. **The twenty-one types are pairwise separable except for thirty-seven declared entailments.** Twenty-one types give 420 ordered pairs. Thirty-seven are entailed; all 383 required pairs have a witness. Zero uncovered and zero entailment violations. The five primitives separate in 16 of 16 required pairs. `S` §8. Class: `TESTED` over the witness family.
64. **Only parthood and determination are closed under composition.** Parthood is transitive by axiom. Composition of maps is associative and closed: zero violations on 65,536 pairs. Distinction, connection and dependence are not: 2, 3 and 1 counterexamples on the recorded structures. `S` §7. Class: `ESTABLISHED` for the first two; `TESTED` for connection and distinction; `DEFINITION` for dependence.
65. **The seven systems use all twenty-one relation types.** 147 cells: 92 hold, 6 partial, 1 fails, 48 absent, 0 unknown. Five types are held by all seven: identity, parthood, composition, dependence and measurement. No type is held by none. `S` §9. Class: `OBSERVATION`.
66. **The eight additions carry 35 of the 147 cells.** The owner's thirteen types carry 64. The additions are not decoration: every one is used, and bone holds 18 of the 21 types outright and 2 more partially. `S` §9. Class: `OBSERVATION`.
67. **The record header is grounded in relations, and regulation is one of them.** Boundary maps to containment and connection; observer to measurement; verification to preservation and measurement. Three of three fields are grounded in four relations. Regulation is `R17`. The slots stay at six. `S` §10. Class: `PROPOSAL`.
68. **The relation architecture does not merge the frameworks.** Framework A matches Containment, Regulation and Observation; Framework B matches Emergence and partially Verification. Integration and Interaction have no exact relation. The 42-cell field is unchanged and no new process is added. `S` §11. Class: `INFERENCE`.
69. **The Phase Six reconciliation had no falsifier.** It asks which of five fixed columns each inventory covers, so every inventory covers a subset. The audit supplies the falsifier: a source relation that cannot be stated with the five. Four types fail it. `T` §2, §4. Class: `INFERENCE`.
70. **Sixteen "derived" types had no derivation.** Section 4 assigned primitive sets; it did not show a definition. All twenty-one are re-derived: 5 primitive-level, 5 derived, 7 conditional and 4 partial. Of the owner's eight derived pairs, two are clean. `T` §3. Class: `OBSERVATION`.
71. **The relational base is four, plus a precondition.** `P1` distinction is a condition on relata, not a relation: its holding case is the absence of a distinguishing relation. Counting it as a relational primitive inflates the base by one. `T` §3-§4. Class: `INFERENCE`.
72. **Five is not the supported count.** Two four-base reductions exist and two six-base extensions are idle, so the evidence supports **four to six**. The number depends on whether distinction counts and whether representation is primitive. `T` §4.1. Class: `INFERENCE`.
73. **Three RO primitives became derived types.** RO 2005 lists `instance_of`, `located_in` and `earlier` as primitive. The reconciliation turns them into `R16`, `R14` and `R19` without a derivation. `T` §2. Class: `ESTABLISHED` for the source; `INFERENCE` for the loss.
74. **Measurement's irreducible element is representation, not the observer.** The observer and the instrument can be objects in a map. A symbol standing for a state cannot. `T` §5. Class: `INFERENCE`.
75. **Similarity cannot be derived from a compositional primitive.** Determination composes and similarity does not, so `R21` needs a measure or a per-pair map class. `T` §5, §7. Class: `ESTABLISHED` for non-transitivity; `INFERENCE` for the consequence.
76. **The witness family survives structural re-evaluation.** Every witness was re-encoded as a finite structure. 23 of 23 labels agree, 0 entailment violations, and 383 of 383 separations are covered under a generous and a strict reading. `T` §6. Class: `TESTED`.
77. **The Phase Six separation test was a label check.** `phase6_lab.py` reads the `held` column and checks set coverage. It never evaluates a structure, so the 383/383 result had no method behind it until now. `T` §6. Class: `OBSERVATION`.
78. **Three entailments are domain-limited.** Probes break `X05`, `X17` and `X23`: a mere sum is not a composition, a bare membership needs no map, and set containment implies no connection. `T` §6. Class: `TESTED`.
79. **The entailment graph is mostly bookkeeping.** Of 25 edges, 8 are tautologies, 10 are definitional and 7 are substantive. Twenty of the 37 exclusions are free, so the substantive separation requirement is 403. `T` §6.1. Class: `INFERENCE`.
80. **Closure is reading-dependent.** Connection closes under the component reading and not under adjacency; dependence closes under strict and not generic. Two relations close under every reading. `T` §7. Class: `TESTED`.
81. **Eleven profile cells change; six types are held by all seven, four substantively.** `R09` joins the universal list and the single `f` cell becomes partial. The token counts are 84 y, 16 p, 0 f and 47 n. `T` §8. Class: `OBSERVATION`.
82. **None of observation, measurement, verification and regulation fits one category.** Measurement fits four. The header is a record of several roles per item, not one relation. `T` §9. Class: `INFERENCE`.
83. **Six kinds separate the 21 types; five do not.** Entity, property, relation, operation, constraint and representation. A five-kind vocabulary covers 20 of 21 and leaves measurement partial; only six cover all without loss. `U` §9. Class: `TESTED`.
84. **The kinds are roles, not boxes.** All 21 types carry a primary kind and a second kind. A word alone does not fix its kind. `U` §5. Class: `OBSERVATION`.
85. **Eleven of twenty-one types are relations.** Four are operations, four properties, one a constraint and one a representation. The relational reading was wrong for ten types. `U` §5. Class: `INFERENCE`.
86. **No kind is losslessly reducible to another.** Thirty off-diagonal cells: 0 lossless, 22 partial and 8 impossible. `U` §4.2. Class: `TESTED`.
87. **The Phase Six error was relational absorption.** Operation, constraint and representation are the three kinds that a relational vocabulary can state only with loss. Phase Six absorbed exactly those three. `U` §4.2; `T` §10. Class: `INFERENCE`.
88. **Closure is not explanation.** Thirteen types compose; six preserve their meaning and seven weaken or lose it. Four composable types are not explanatorily reducible. `U` §8. Class: `TESTED`.
89. **The witness family is seventy-one percent non-relational.** The 30 models hold 85 type instances: 60 are not relations. Twenty-nine of 30 models mix kinds. `U` §10. Class: `TESTED`.
90. **The system profile is forty-four percent non-relational.** Of 84 held cells, 47 are relations and 37 are operations, properties, constraints or representations. `U` §11. Class: `OBSERVATION`.
91. **Measurement is the only four-place type.** Source, instrument, observer and record. Phase Six hid three of the four relata. `U` §7. Class: `INFERENCE`.
92. **Verification needs a normative kind.** A check is against a standard, and a standard is not a fact. Norm is a candidate kind, not adopted. `U` §6. Class: `QUESTION`.
93. **The primitive count is tabled, not answered.** `K1` entity is the only primitive kind. No minimal set of primitive relations is declared. `U` §12. Class: `PROPOSAL`.
94. **Six kinds are sufficient but not necessary.** Five kinds cover the twenty-one types under the loose rule, seven under the strict rule, and six only under one combination of rule and assignment. The supported range is **five to seven**. `V` §7. Class: `INFERENCE`.
95. **The six-kind vocabulary fails its own strict rule.** `R12` potential carries State as its second kind, and State is not one of the six. Phase Seven counted primary coverage and did not see it. `V` §7. Class: `INFERENCE`.
96. **Representation is a schema, not a kind.** A vehicle is an entity, standing-for is a relation, a convention is a constraint, and interpreting is an operation. `K6` is rejected as a kind. `V` §3. Class: `PROPOSAL`.
97. **Measurement is a twelve-role schema.** The four-place model omits eight roles, including the measurand, quantity kind, method, procedure, standard, environment, result and uncertainty. It also makes the observer structural, and the observer is optional. `V` §5. Class: `ESTABLISHED` for the metrology, `INFERENCE` for the schema.
98. **Verification needs no normative kind.** Verification is conformance to a stipulated requirement (ISO 9000:2015, 3.8.12). Validation needs a purpose, and a normative judgment needs authority. They are three schemas, not one kind. `V` §6. Class: `ESTABLISHED` for the distinction, `INFERENCE` for the consequence.
99. **Deontic and teleological status are modes, not counting kinds.** Obligation is a mode of constraint; purpose is a mode of property and constraint. Neither is needed for the twenty-one types. `V` §11. Class: `PROPOSAL`.
100. **The eight "impossible" reduction cells are base-dependent.** Each becomes conditional under a stated ontology: tropes, process, relators, dispositionalism or a use theory of signs. The matrix measures the base as much as the kinds. `V` §8. Class: `INFERENCE`.
101. **Formal expressibility is universal; explanatory equivalence is empty.** Thirty cells: 30 formally expressible, 0 lossless, 2 functional, 0 explanatory and 30 conditional. One token per cell could not state both. `V` §8. Class: `TESTED`.
102. **`R05` is a relation and `R18` is an operation.** Every system scores composition for a static whole, and measurement is a procedure that yields a record. Four assignments are revised. `V` §4. Class: `OBSERVATION` for the systems, `INFERENCE` for the revision.
103. **The six kinds preserve 31 of 42 system elements; the audit reading preserves 37.** Forty-two elements in seven domains. The five residues are teleology, cover dependence and authority. `V` §9. Class: `OBSERVATION`.
104. **Cell-level kinds change the profile.** Three of twenty-one probed cells change. `S1`'s non-relational content falls from 6 to 5; `S6` does not change. `V` §10. Class: `TESTED`.
105. **The two layers are real, and they are not two sets of kinds.** Descriptive and evaluative differ by mode (descriptive, deontic, teleological) and by provenance (discovered or stipulated). The kind count is a range; the primitive count stays tabled. `V` §11. Class: `PROPOSAL`.
106. **The five kinds are not equivalent categories.** Four are categories: particular, attribute, relation and occurrent. One is a role: constraint. The flat list was four categories and one role. `W` §4. Class: `INFERENCE`.
107. **Constraint is a role, not a category.** It is the governor role, carried by a rule, a disposition, a relation or a condition. Eight frameworks, zero top-level constraint categories. `W` §4, §9. Class: `INFERENCE` for the register, `ESTABLISHED` for the frameworks.
108. **State is a configuration, not a kind.** It is a complex of particulars, attributes and relations. A possible state is a representation; a transition is an occurrent; potentiality is a disposition. `W` §7. Class: `PROPOSAL`.
109. **Representation is a seven-role schema.** Vehicle, content, referent, convention, interpreter and context, plus the standing-for relation. Genetic information needs the context role. `W` §8. Class: `PROPOSAL`.
110. **The Phase Eight range collapses to five.** State and representation no longer count as kinds, so the strict rule needs four categories plus the governor role. `W` §13. Class: `INFERENCE`.
111. **The architecture needs six dimensions, not one list.** Ontological category, explanatory role, dynamic status and representational role are primary; mode and provenance cross-cut them. Thirty-four values. `W` §3. Class: `PROPOSAL`.
112. **Every reduction changes a role.** Thirty cells: 10 role-only, 20 category and role, 0 category-only. The five grades are unchanged. `W` §10. Class: `TESTED`.
113. **No framework has constraint or relation as a top-level category.** BFO, DOLCE, UFO, process, mereology, event and state, dispositionalism and semiotics cover 27 of 48 dimension-cells. `W` §9. Class: `ESTABLISHED` for the definitions, `INFERENCE` for the coverage.
114. **The six descriptive questions hold in all eight domains; emergence does not.** Fifty-two of 56 cells are preserved. The six descriptive questions are 48 of 48; emergence is 4 of 8. `W` §11. Class: `OBSERVATION`.
115. **Six evaluative distinctions need no new kind.** Actual, true, valid, conforming, functional and intended are modes and provenance, not categories. `W` §12. Class: `PROPOSAL`.
116. **The five questions map to five dimensions.** What exists, what happens, what relates, what governs and how it is represented are answered on different dimensions, not by one list. `W` §1, §3. Class: `INFERENCE`.
117. **The count is model-dependent, and the dependence is now specific.** It was the treatment of state and representation as kinds. They are a configuration and a schema. `W` §13. Class: `INFERENCE`.
118. **The framework comparison needed four senses.** Zero of eight frameworks has relation as a top-level entity category; eight treat relations as foundational; one reifies some as relators; eight use relational expressions. `X` §3. Class: `INFERENCE` for the correction, `ESTABLISHED` for the definitions.
119. **Operation is a species of process, not the occurrent category.** Occurrent also includes events and temporal regions. `X` §4. Class: `ESTABLISHED` for the hierarchy, `PROPOSAL` for the terms.
120. **A real possible state is not a representation.** It is a possible configuration of the system; a state-space model is a separate item. `X` §6. Class: `PROPOSAL`.
121. **Potentiality is five readings, not one.** Disposition is one; capacity, physical possibility, mathematical possibility and metaphysical possibility are others. `X` §6. Class: `PROPOSAL`.
122. **The six dimensions are not six equivalent axes.** Four are core, one is a schema, one is a family of four semantics; level is a candidate and evidence is meta. `X` §5. Class: `INFERENCE`.
123. **The word occurrent collides across two dimensions.** It is a D1 category and a D3 value; rename the dynamic value to unfolding. `X` §5. Class: `INFERENCE`.
124. **Mode is four semantics, not one dimension.** Alethic, deontic, teleological and intentional; truth and validity are not object modes. `X` §5. Class: `INFERENCE`.
125. **DNA is information-bearing before it is a representation.** The code and the ribosome make the sequence representational; the sequence alone covaries. `X` §7. Class: `ESTABLISHED` for the biology, `PROPOSAL` for the distinction.
126. **The representation schema holds in seven domains.** Five preserved, two weakened; the mode of bearing separates causal, conventional and mixed. `X` §7. Class: `PROPOSAL`.
127. **Less than half the translations are exact.** Forty mappings: 19 exact, 13 partial, 6 conditional, 2 analogical; exact share 0.475. `X` §8. Class: `INFERENCE`.
128. **The crosswalk has 38 high, 15 medium and 3 low confidence cells.** The four missing explanations are all emergence. `X` §9. Class: `OBSERVATION` for the elements, `INFERENCE` for the confidence.
129. **The audit corrects ten Phase Nine claims: eight major, two minor.** The architecture survives; the framework claim narrows. `X` §2. Class: `INFERENCE`.
130. **Level is six senses, not one dimension.** Scale, mereological depth, organization, hierarchy, abstraction and emergence. Three are already covered, two add a value, one adds a claim. `Y` §3. Class: `INFERENCE`.
131. **All fifteen pairs of senses separate.** Fourteen witnesses; every sense takes at least three values; the sharpest pair is the sand heap and the crystal at one composition depth. `Y` §4. Class: `TESTED`.
132. **Composition depth and organization are different orderings.** 67 comparable pairs, 5 discordant, 62 concordant. They are correlated, not identical. `Y` §4. Class: `TESTED`.
133. **A single level field mismatches in 11 of 14 cases.** Where one rank must stand for both, it loses the other. `Y` §4. Class: `OBSERVATION`.
134. **The nine domains form five chains and four starts.** Physical, biological, planetary, stellar and computational. Only five systems form one continuous composition series. `Y` §7. Class: `OBSERVATION`.
135. **Composition is continuous; organization is not.** The series runs from hadrons to ecosystems, and a cell is not a large molecule. `Y` §7. Class: `INFERENCE`.
136. **None of the eight scale transformations changes the level.** Scale, description and theory change; the organizational level does not. `Y` §9. Class: `INFERENCE`.
137. **One level spans 12.82 orders of Reynolds number.** A bacterium at 3e-5 and a whale at 2e8, at one organizational level. `Y` §9. Class: `TESTED` as arithmetic.
138. **The cross-level reading is adequate in 4 of 4 systems.** Neither single-level reading is adequate in 0 of 8. `Y` §10. Class: `INFERENCE`.
139. **Prediction is wider than explanation.** 8 of 12 cells predict, 4 are partial, and only 4 are adequate. `Y` §10. Class: `OBSERVATION`.
140. **Operation is two readings.** Three abstract, two occurrent, one mixed; the depth-three claim holds for two of six. `Y` §11.1. Class: `INFERENCE`.
141. **DNA has five layers.** Representation needs the coding convention and the interpreter; the sequence alone is information-bearing. `Y` §11.2. Class: `ESTABLISHED` for the biology.
142. **Emergence is a relation plus a claim, not a category.** 0 of 10 candidates is an entity category; 4 are mechanisms. `Y` §5. Class: `INFERENCE`.
143. **The architecture is frozen for Phase Twelve.** 8 components, 0 changed, 8 guard phrases present. `Z` §2. Class: `TESTED`.
144. **Six systems are reconstructed on thirteen headings.** 78 cells: 63 filled, 14 partial, 1 not applicable. `Z` §9. Class: `OBSERVATION`.
145. **The level field is reproducible for 21 of 24 entries by rule.** Three need a stated convention; with them, 24 of 24. `Z` §5.3. Class: `TESTED`.
146. **The organization score is a count of five checks, not a measure.** The six scores run from 3 to 5, mean 4.17. `Z` §5.2. Class: `PROPOSAL`.
147. **Parthood is used by none of the six benchmarks.** Composition is constitution, aggregation, implementation or a sequence. `Z` §5.2. Class: `OBSERVATION`.
148. **The integrated explanation wins 3 of 6.** Two are clear, one contested, and three are ties lost on parsimony. `Z` §6.3. Class: `INFERENCE`.
149. **A single level wins half the benchmarks.** The constituent reading wins the hydrogen atom and RSA; the system reading wins the Sun. `Z` §6.3. Class: `INFERENCE`.
150. **Four of six verdicts flip with one score change.** The comparison is a judgement, not a measurement. `Z` §7. Class: `TESTED`.
151. **Eight reconstruction tests: 3 exact, 3 pass, 2 order-of-magnitude, 0 fail.** `Z` §8. Class: `MATHEMATICAL`.
152. **Four of eight tests are independent.** Three are internal consistency checks and one is partly independent. `Z` §8. Class: `INFERENCE`.
153. **The exact results are where the science is exact.** Lyman-alpha to 1.2e-5, the RSA round trip, the glycolytic stoichiometry. `Z` §8. Class: `TESTED`.
154. **The order-of-magnitude results are where the science is a model.** The virial temperature is low by 2.04 and the phase lag high by 1.18. `Z` §8. Class: `INFERENCE`.
155. **Seven missing capabilities: 4 new fields, 1 new relationship, 1 schema extension, 1 no-change, 0 new dimensions.** `Z` §10. Class: `INFERENCE`.
156. **The scale part of the level field is empty for a computational system.** A resource scale replaces it. `Z` §10. Class: `OBSERVATION`.
157. **Phase Twelve narrows Phase Eleven's 4/4 cross-level claim to 3 of 6, one contested.** `Z` §13. Class: `INFERENCE`.
158. **A second pass by the same author agrees on 74 of 78 coverage cells.** A self-audit, not a second rater. `AA` §4. Class: `TESTED`.
159. **All four coverage disagreements sit in emergence and cross-level.** 4 of 12 cells in those two headings changed. `AA` §4. Class: `TESTED`.
160. **The revised coverage is 66 filled, 11 partial, 1 not applicable.** `AA` §4; `V1`. Class: `INFERENCE`.
161. **The level field is determined by rule for 21 of 24 entries, and 23 of 24 with conventions.** One convention is underspecified. `AA` §5; `V2`. Class: `TESTED`.
162. **The re-score changes 4 of 126 cells and flips one winner.** Water goes to the system reading. `AA` §6; `V4`. Class: `TESTED`.
163. **In 3 of 6 systems the top two readings have identical scores.** The rubric cannot separate them. `AA` §6. Class: `OBSERVATION`.
164. **Seven weighting scenarios change no winner.** Identical vectors, not robustness, explain it. `AA` §7. Class: `TESTED`.
165. **Causal and predictive correlate at 0.86.** The rubric double-counts them. `AA` §8. Class: `TESTED`.
166. **Six of eight numerical tests have a second route, and all six agree.** T7 and T8 do not. `AA` §9. Class: `TESTED`.
167. **Six counterexamples of six kinds; none needs a new dimension.** Two need a rule change. `AA` §10. Class: `INFERENCE`.
168. **The final question is not yet answered.** The procedure replicates; inter-evaluator reliability is not demonstrated. `AA` §12. Class: `INFERENCE`.
169. **The rubric is rebuilt on four functions: coverage, mechanism, prediction and reconstruction.** Seven criteria become four, and three are retired. `AB` §3. Class: `PROPOSAL`.
170. **A gain in coverage alone is a tie.** Coverage is a gate, not a reward. `AB` §1; case A2. Class: `PROPOSAL`.
171. **Causal and predictive were perfectly correlated at 1.00.** After the repair, mechanism and prediction correlate at 0.09. `AB` §5. Class: `TESTED`.
172. **The integrated reading wins 2 of 6, both minimal; 3 are ties and 1 is indeterminate.** `AB` §6. Class: `INFERENCE`.
173. **No system shows a clear integrated advantage.** Phase Twelve's two clear wins do not survive. `AB` §11. Class: `INFERENCE`.
174. **Glycolysis falls from a clear win to a tie.** Its net yield was a retrospective derivation. `AB` §6. Class: `INFERENCE`.
175. **The Sun is indeterminate.** The rate-to-T_c link cannot be checked without the model. `AB` §6. Class: `INFERENCE`.
176. **The complexity treatment changes the verdict.** Report or constraint gives 2 wins; penalty or weighting gives 0. `AB` §7. Class: `TESTED`.
177. **The level field is 23 rule-determined, 1 documented convention, 0 underspecified.** "None" is now a composition value. `AB` §9. Class: `TESTED`.
178. **T7 fails its second route.** The profile family reaches 1.15e7 K, below 1.57e7; T8 has no route. `AB` §10. Class: `TESTED`.
179. **A mechanical second channel agrees on 5 of 6 verdicts and 69 of 72 cells.** It is a procedural simulation, not a person. `AC` §2. Class: `TESTED`.
180. **The one disagreement is water.** A calculation counts as a mechanism at 2 or at 1, and the water win depends on it. `AC` §2. Class: `TESTED`.
181. **Only 3 of 8 registered predictions are prospective, and they sit in 2 of 6 systems.** `AC` §3. Class: `TESTED`.
182. **The surviving integrated win is hare-lynx, on reconstruction.** One point on one function. `AC` §4. Class: `INFERENCE`.
183. **T7's gap is the energy balance, not the density profile.** The family spans 1.20x; the gap to the reference is 1.37x. No parameter was tuned. `AC` §5. Class: `INFERENCE`.
184. **T8's 3.6 per cent is not an independent check.** The reference is a round 10 Gyr from the same estimate, not a measurement. `AC` §6. Class: `TESTED`.
185. **The integrated wins exist only at the one-point threshold.** Two points or a capability rule gives zero. `AC` §7. Class: `TESTED`.
186. **The framework can conclude that a simpler explanation is better.** It does so in 4 of 6 systems and is indeterminate in one. `AC` §8. Class: `TESTED`.
187. **Independent explanatory gain is not yet demonstrated.** The independence is procedural, and the predictive evidence is thin. `AC` §8. Class: `INFERENCE`.
188. **The next limit is human, not architectural.** No counterexample in five phases needed a new dimension. `AC` §9. Class: `INFERENCE`.
189. **A blind package exists and excludes the author's judgements.** Seven files, thirteen items: seven included and six excluded, with **0 verdict tokens and 0 score tokens** in the data files. `AD` §3. Class: `TESTED`.
190. **The water disagreement was about the record, not the rule.** Seven terms divide into four activities, two explanatory structures and one evidence type. A calculation scores 2 only when it names physical intermediate quantities. `AD` §4-§5. Class: `INFERENCE`.
191. **The revised prediction register has six kinds and eleven fields.** 3 prospective, 2 out of sample, 2 retrospective, 1 theoretical, 1 unsuccessful, 1 with no validation evidence. Prospective evidence still sits in 2 of 6 systems. `AD` §6. Class: `TESTED`.
192. **Four framework-level predictions are registered with a cutoff of 2026-12-14.** All are untested, and they test the framework, not nature. `AD` §7. Class: `PROPOSAL`.
193. **The solar-neutrino episode is a prediction failure, not a success.** The electron flux failed at 0.34 of the predicted value; the total flux agreed at 1.008 thirty-three years later. `AD` §8. Class: `TESTED`.
194. **T7's gap is the structure factor, not energy balance.** The family reaches 0.47 and the reference implies 1.14. Adding energy balance leaves the shortfall at 13.5 times. `AD` §9. Class: `TESTED` for the arithmetic, `INFERENCE` for the reading.
195. **No density profile in the family can supply the solar luminosity.** The reference burning integral is 0.104, and the best member produces 7.4 per cent of the luminosity. `AD` §9. Class: `TESTED`.
196. **T8's right comparison is a factor of 2.27, not 3.6 per cent.** The measured meteoritic age is 4.567 Gyr, and the model lifetime is 10.36 Gyr. `AD` §10. Class: `TESTED`.
197. **Explanatory gain is not demonstrated without a threshold either.** Two positive cells of fifteen and none negative give an exact sign test of p = 0.25; the win count runs from 0 to 3 across seven rule variants. `AD` §11. Class: `TESTED`.
198. **The framework can lose its own claims, and that is a capability, not a proof.** Four claims have been narrowed or withdrawn since Phase Twelve. `AD` §12. Class: `OBSERVATION`.
199. **The research capability map has 22 entries, three availability tiers and two exercised.** Sixteen belong to the owner through ChatGPT, three to this machine, three need a key or an install. Only the Crossref lookup and local computation produced an artifact. `AE` §3-§4. Class: `TESTED`.
200. **One of ten citation lookups returned a different paper.** The 1995 Shkuratov citation resolved to a 1994 Icarus paper at a match score of 39.3 against a median of 98.9. The title and the score are the only signal. `AE` §10. Class: `TESTED`.
201. **Seven of twelve research areas can reach class C or better, three reach D or E, and two cannot exceed a project claim.** The ceiling is set by the form of the claim, not by the tool. `AE` §5. Class: `INFERENCE`.
202. **No area reaches class F or class G.** There is no laboratory and no independent evaluator, and no integration supplies either. `AE` §5. Class: `INFERENCE`.
203. **Twelve evidence substitutions are forbidden, and nine are named.** A computational result may not become an experimental one; a project synthesis may not become an established result. `AE` §6. Class: `TESTED` as a table check.
204. **The provenance schema has twenty fields, sixteen of them required.** The passage and the effect on the explanation are both required. `AE` §7. Class: `TESTED`.
205. **The Phase Sixteen solar table fills 0.188 of the required schema.** The schema is a forward standard; old records need a mapping pass, not a rewrite. `AE` §7. Class: `TESTED`.
206. **A 95 per cent interval on 2 of 15 excludes one half, and that reading is wrong.** The 13 zeros are ties, not losses. A number without its null is not a finding. `AE` §11. Class: `TESTED` for the arithmetic; `INFERENCE` for the reading.
207. **Five wins with no losses are needed for p below 0.05, and the programme has two.** The gap is three positive cells with no negatives, and that is a research target, not a hope. `AE` §11. Class: `TESTED`.
208. **Twelve of twenty benchmarks are priority 1, and none can reach class F.** The physical and mathematical benchmarks are ready; the biological ones stop at a published measurement. `AE` §9. Class: `TESTED` as a count.
209. **This machine has Python and Crossref, and no proof assistant, GPU or laboratory.** Fourteen probes, recorded with their method. `AE` §3. Class: `TESTED`.
210. **Phase Seventeen adds no concept and no dimension.** The register stays at 272. Infrastructure records are not Encyclopedia concepts. `AE` §14. Class: `OBSERVATION`.
211. **The Phase Seventeen gap of three was one-sided; the two-sided gap is four.** Five wins with no losses give 0.031 one-sided and 0.0625 two-sided; six wins are needed. `AF` §8. Class: `TESTED` for the arithmetic, `INFERENCE` for the correction.
212. **Twelve of twelve DOI rows resolve to the cited work.** The transcription is clean wherever an identifier exists. `AF` §3. Class: `TESTED`.
213. **Eight of the eleven rows without a DOI do not stand.** Fifteen of twenty-three sources survive adjudication. `AF` §3. Class: `TESTED` for the count, `INFERENCE` for the decisions.
214. **Five of the nine disagreements returned a different kind of object.** Three were book reviews and two were journal records, not the cited work. `AF` §4. Class: `TESTED`.
215. **The match score caught none of the five wrong objects.** All five scored normally; the type and the title caught all five. `AF` §6. Class: `TESTED`.
216. **The Phase Twelve register has no title field, so title agreement cannot be tested on any of its 23 rows.** The schema requires a field the register does not have. `AF` §5. Class: `TESTED`.
217. **A significant two-sided result needs all six systems to win with no ties.** Five wins and one tie give 0.063; six wins give 0.031. `AF` §8. Class: `TESTED` as arithmetic.
218. **The README said twenty-two sources; the register holds twenty-three.** The ids run S01 to S23 and S23 sits out of order. `AF` §2. Class: `TESTED`.
219. **One failure in ten was never an error rate.** The rate depends on the register: one in ten among recent papers, eight in twenty-three here. `AF` §7. Class: `INFERENCE`.
220. **The register needs an identifier per row before it needs another framework.** Seven of the eleven unidentified rows point at a different object or edition. `AF` §11. Class: `INFERENCE`.
221. **Ten of the eleven DOI-less rows can carry an identifier, and one cannot.** Four DOI, four ISBN, one OpenAlex work and one Open Library edition; Volterra 1926 has none. `AG` §3. Class: `TESTED`.
222. **Seven of the eight Phase Eighteen failures were lookup failures, not source failures.** With an identifier, `S04`, `S09`, `S10`, `S12`, `S14`, `S17` and `S23` now stand. `AG` §5. Class: `TESTED` for the count, `INFERENCE` for the reading.
223. **The repaired register identifies 22 of 23 rows.** Nineteen confirmed, three discrepant and one unresolved. `AG` §5. Class: `TESTED`.
224. **Identification and metadata agreement come apart on two rows.** `S22` is a related object with two conflicts; `S23` is the same object with a one-year offset. `AG` §6. Class: `TESTED`.
225. **The 2015 second edition of Strogatz has its own ISBN, and the Phase Eighteen DOI belongs to the 2018 reissue.** The edition was repaired, not replaced. `AG` §4. Class: `TESTED`.
226. **No ISBN record states its edition number.** Four ISBNs, zero edition fields. Edition identity is an author reading, recorded as such. `AG` §4. Class: `TESTED`.
227. **Five layers, four forbidden implications, one witness each.** Transport, identification, metadata agreement, adjudication and statistical inference are never collapsed. `AG` §7. Class: `TESTED` as a table check, `INFERENCE` as a rule.
228. **The identifier route produces no match score, so the score cannot fail there.** Twenty-two identified rows, zero scores, zero wrong objects. `AG` §8. Class: `TESTED`.
229. **Twenty-two sources standing is not a statistical result.** The phase adds zero p-values and zero claims; the Phase Eighteen statistics stand unchanged. `AG` §7, §10. Class: `OBSERVATION`.
230. **The repair changed the packet, not the judgements.** Phase Sixteen's eleven guards hold, the register stays at 272 concepts, zero dimensions, and `Q-173` is still open. `AG` §10. Class: `TESTED`.
231. **The last unidentified row now has an index record.** OpenAlex `W7248120058` names Volterra's memoir with volume 2 and pages 31-113; the year is 1927 against the cited 1926. `AH` §3. Class: `TESTED`.
232. **Twenty-three of twenty-three rows stand, and nineteen are mechanically confirmed.** Twenty carry a standards-based identifier and three a database key. `AH` §3. Class: `TESTED` for the counts.
233. **Edition-level verification succeeds where the ISBN record failed.** Four of four editions are confirmed by library or publisher records; the ISBN record itself states none. `AH` §4. Class: `TESTED`.
234. **The Alberts year is catalogue-dependent.** Blackwell's gives 2014, UW-Madison gives 2015. The register keeps 2014 and the difference stays visible. `AH` §4. Class: `TESTED`.
235. **The Phase Twelve verdicts do not depend on the citation register.** All six reproduce from the same scores, with zero flips. `AH` §5. Class: `TESTED` as a reproduction, not an independent re-score.
236. **The three accepted differences remain provisional.** Three review items are prepared, none is reviewed, and `Q-173` is open. `AH` §6. Class: `OBSERVATION`.
237. **A mechanical second route agrees with all three decisions.** The same author wrote the rules, so the agreement is an upper bound. `AH` §6. Class: `TESTED`.
238. **The repair adds no statistical claim.** Zero new p-values. The layers now read transport 23, identification 23, metadata agreement 19, adjudication 4, inference 0. `AH` §7. Class: `OBSERVATION`.
239. **The mechanical citation audit is closed at Phase Twenty.** Seven boundary rows fix what is closed, what passes to human verification, and the rule that a missing answer is not evidence of absence. `AH` §11. Class: `OBSERVATION`.

## 4. Index

| File | Deliverable | Contents |
| --- | --- | --- |
| `A-concept-register.md` | A | How to read `data/concepts.csv`; the two canonical frameworks; the remaining absences. |
| `data/concepts.csv` | A | 272 concepts with class, definition, source and status. |
| `data/decisions.csv` | decision log | `Q-01`, `Q-03`, `Q-05` and `S-01`, resolved, with the owner's wording. |
| `B-fractoid-comparative-analysis.md` | B | Fractal geometry, Shkuratov, Brey, and the three-layer reading of the working definition. |
| `C-recursive-mathematics.md` | C | Algebra, algorithm, recursive algebra, recursive algorithm, Generative Arithmetic. |
| `D-transcendent-mathematics.md` | D | Candidate architectures, the stratification ceiling, verification and termination. |
| `E-existence-reconstruction.md` | E | Decomposition and reconstruction of existence, with scales and sources. |
| `diagram-fractoid-in-existence.md` | E, item 4 | One diagram of the fractoid's proposed place. |
| `F-master-relationship-graph.md` | F | The frameworks as typed objects; the canonical field; 169 and 546; compatibility. |
| `data/field-42.csv` | F | The canonical 42 cells: six foundations × seven processes. |
| `H-source-reconciliation.md` | history | The commit trail for both matrices, and the overlap measured exactly. |
| `I-two-scale-model.md` | measured results | The two-scale model, the dimension test, the process loop, the meta step, and the existence assessment. |
| `J-phase-two.md` | measured results | Unification, composition, generation, transcendence, existence, and the corrections they forced. |
| `lab/uff_lab.py` | code | Nine experiments. Deterministic, standard library only. |
| `data/lab-results.csv` | data | 162 measured rows, written by the lab. |
| `G-open-questions.md` | G | Resolved decisions, open questions, hypotheses, research agenda. |
| `K-phase-three.md` | measured results | External validation, transitions, composition, generation, certification, audit. |
| `L-formal-proofs.md` | formal appendix | Theorems 1 to 4, Proposition 5, counterexamples, sources. |
| `M-phase-three-audit.md` | audit | The independent Phase Three audit, 12 major and 7 minor findings, dispositions. |
| `data/validation-matrix.csv` | data | 20 external examples, 5 domains, matched controls. |
| `data/transitions-v2.csv` | data | 20 transitions, the 12 original and 8 new. |
| `data/definition-audit.csv` | data | 20 distinctions, 6 revised. |
| `lab/phase3_lab.py` | code | Experiments 10 to 13. Deterministic, standard library only. |
| `data/phase3-results.csv` | data | 64 measured rows, written by the Phase Three lab. |
| `N-phase-four.md` | measured results | Physical correspondence: protocol, three cases, coarse-graining, failures, architecture. |
| `O-mapping-protocol.md` | protocol | Ten fields, five gates and the three scales. |
| `data/phase4-cases.csv` | data | Three cases, ten fields each. |
| `data/phase4-invariances.csv` | data | Nine verdicts, with transformation and property. |
| `data/phase4-coarsegraining.csv` | data | Eight operations and what each preserves. |
| `data/phase4-counterexamples.csv` | data | Twelve failures and seven types. |
| `lab/phase4_lab.py` | code | Experiments 14 to 18. Deterministic, standard library only. |
| `data/phase4-results.csv` | data | 73 measured rows, written by the Phase Four lab. |
| `P-phase-four-audit.md` | audit | The independent Phase Four audit, 10 major and 8 minor findings, with corrections. |
| `data/phase4-audit.csv` | data | 18 audit findings, with dispositions. |
| `lab/phase4_audit.py` | code | Independent reconstruction, checks A1 to A5. Deterministic, standard library only. |
| `data/phase4-audit-results.csv` | data | 41 reproduced rows. |
| `Q-phase-five.md` | measured results | Six-slot architecture, composition topology, multi-operation bone, seven-system crosswalk. |
| `data/phase5-slots.csv` | data | Six slots with question, object, plurality and failure mode. |
| `data/phase5-systems.csv` | data | Seven systems with six-slot descriptions and outcome profiles. |
| `lab/phase5_lab.py` | code | Experiments 19 to 21. Deterministic, standard library only. |
| `data/phase5-results.csv` | data | 55 measured rows, written by the Phase Five lab. |
| `R-phase-five-audit.md` | audit | The independent Phase Five audit, 10 major and 5 minor findings, with corrections. |
| `data/phase5-audit.csv` | data | 15 audit findings, with dispositions. |
| `data/phase5-cell-evidence.csv` | data | 42 crosswalk cells, each with a source, a class and a confidence. |
| `lab/phase5_audit.py` | code | Independent reconstruction, checks A6 to A9. Deterministic, standard library only. |
| `data/phase5-audit-results.csv` | data | 49 reproduced rows. |
| `S-phase-six.md` | measured results | The relation architecture: eleven inventories reconciled, five primitives, twenty-one types, separation and composition. |
| `data/phase6-primitives.csv` | data | Five primitives with definition, formal core, axioms and source. |
| `data/phase6-relations.csv` | data | Twenty-one relation types with primitives, depth and status. |
| `data/phase6-established.csv` | data | Eleven established inventories and what each one adds. |
| `data/phase6-entailments.csv` | data | Twenty-five entailments, each with its basis. |
| `data/phase6-witnesses.csv` | data | Twenty-three witness structures and what each separates. |
| `data/phase6-systems.csv` | data | Seven systems scored against twenty-one relation types. |
| `lab/phase6_lab.py` | code | Experiments 22 to 26. Deterministic, standard library only. |
| `data/phase6-results.csv` | data | 199 measured rows, written by the Phase Six lab. |
| `T-phase-six-audit.md` | audit | The independent Phase Six audit: sources, derivations, bases, witnesses, closure, profile and header. |
| `data/phase6-audit.csv` | data | 17 audit findings, 12 major and 5 minor. |
| `data/phase6-audit-inventories.csv` | data | Eleven inventories, their primitive relations and what the translation lost. |
| `data/phase6-audit-derivations.csv` | data | Twenty-one re-derived types with verdict, primitives, depth and information lost. |
| `data/phase6-audit-bases.csv` | data | Seven candidate primitive bases. |
| `data/phase6-audit-models.json` | data | Thirty structural models: 23 witnesses and 7 probes. |
| `data/phase6-audit-witnesses.csv` | data | Thirty models evaluated from their structure, under two readings. |
| `data/phase6-audit-profile.csv` | data | 147 re-scored cells with a reason for each change. |
| `data/phase6-audit-results.csv` | data | The audit's reproduced counts. |
| `lab/phase6_audit.py` | code | Audit steps A1 to A7. Deterministic, standard library only. |
| `U-phase-seven.md` | record | The typed ontology: six kinds, relation semantics, compatibility, vocabularies, kind profiles. |
| `data/phase7-types.csv` | data | Six adopted kinds and two candidates, with definition, instances, derivation and assumptions. |
| `data/phase7-semantics.csv` | data | Twenty-one types with arity, direction, composition, meaning and reduction. |
| `data/phase7-compatibility.csv` | data | The 6x6 matrix: 36 cells, 0 lossless, 22 partial, 8 impossible. |
| `data/phase7-vocabularies.csv` | data | Six candidate kind vocabularies. |
| `data/phase7-witnesses.csv` | data | Thirty Phase Six models re-read by kind. |
| `data/phase7-systems.csv` | data | Seven systems, 21 tokens and the kind totals. |
| `data/phase7-results.csv` | data | 172 rows, written by the Phase Seven lab. |
| `lab/phase7_lab.py` | code | Experiments 27 to 32. Deterministic, standard library only. |
| `V-phase-eight.md` | audit | The adversarial audit: five kinds, the count range, measurement and verification schemas, five grades. |
| `data/phase8-kinds.csv` | data | Nine kinds reconstructed: five survive, one rejected, three candidates. |
| `data/phase8-assignments.csv` | data | Twenty-one types reassessed: 11 agree, 6 contested and 4 revised. |
| `data/phase8-definitions.csv` | data | Twenty-one revised or retained type definitions. |
| `data/phase8-measurement.csv` | data | Twelve measurement roles across three theories. |
| `data/phase8-verification.csv` | data | Seven verification roles and the norm question. |
| `data/phase8-compatibility.csv` | data | Thirty cells under five grades, with the base for each. |
| `data/phase8-vocabularies.csv` | data | Ten candidate vocabularies, from two to eight kinds. |
| `data/phase8-systems.csv` | data | Forty-two elements in seven domains, under both readings. |
| `data/phase8-disagreements.csv` | data | Twelve findings against Phase Seven, 10 major and 2 minor. |
| `data/phase8-profile.csv` | data | Twenty-one cells re-scored by kind, with 3 changes. |
| `data/phase8-results.csv` | data | 285 rows, written by the Phase Eight lab. |
| `lab/phase8_lab.py` | code | Experiments 33 to 42. Deterministic, standard library only. |
| `W-phase-nine.md` | record | Ontological levels and explanatory roles: six dimensions, four categories, constraint as a role. |
| `data/phase9-dimensions.csv` | data | Six dimensions and their 34 values. |
| `data/phase9-categories.csv` | data | Six categories: five simple and one derived. |
| `data/phase9-roles.csv` | data | Eight explanatory roles: four single-category and four cross-categorical. |
| `data/phase9-dynamic.csv` | data | Five dynamic statuses. |
| `data/phase9-kinds.csv` | data | The five Phase Eight kinds re-read across the dimensions. |
| `data/phase9-state.csv` | data | Actual state, possible state, transition and potentiality. |
| `data/phase9-representation.csv` | data | Six representation domains and seven roles. |
| `data/phase9-frameworks.csv` | data | Eight established frameworks and what each covers. |
| `data/phase9-compatibility.csv` | data | Thirty cells, split into category change and role change. |
| `data/phase9-systems.csv` | data | Fifty-six cells in eight domains and seven questions. |
| `data/phase9-modes.csv` | data | Six descriptive and evaluative distinctions. |
| `data/phase9-results.csv` | data | 102 rows, written by the Phase Nine lab. |
| `lab/phase9_lab.py` | code | Experiments 43 to 52. Deterministic, standard library only. |
| `X-phase-ten.md` | audit | Ontological architecture validation: four relation senses, dimension audit, translation matrix, revised crosswalk. |
| `data/phase10-frameworks.csv` | data | Eight frameworks and the four senses of relation. |
| `data/phase10-dimensions.csv` | data | Six dimensions, one candidate and one meta-dimension. |
| `data/phase10-occurrence.csv` | data | Six species of occurrent; operation at depth three. |
| `data/phase10-state.csv` | data | Five state readings and five potentiality readings. |
| `data/phase10-representation.csv` | data | Seven representation domains and the mode of bearing. |
| `data/phase10-crosswalk.csv` | data | Fifty-six cells with role, category, dimensions, confidence and missing explanation. |
| `data/phase10-translation.csv` | data | Forty cross-framework mappings, typed exact to analogical. |
| `data/phase10-disagreements.csv` | data | Ten corrections to Phase Nine, 8 major and 2 minor. |
| `data/phase10-results.csv` | data | 74 rows, written by the Phase Ten lab. |
| `lab/phase10_lab.py` | code | Experiments 53 to 61. Deterministic, standard library only. |
| `Y-phase-eleven.md` | record | Levels, scales and emergent organization: six senses, the witness test, five chains, the four-part field. |
| `data/phase11-levels.csv` | data | Six senses of level with relata, scale type, derivation and verdict. |
| `data/phase11-emergence.csv` | data | Ten emergence candidates with slot, test and verdict. |
| `data/phase11-crosslevel.csv` | data | Eleven cross-level candidates with direction and condition. |
| `data/phase11-systems.csv` | data | Nine domains, five chains, four chain starts. |
| `data/phase11-scaling.csv` | data | Eight scale transformations and what each changes. |
| `data/phase11-dimension.csv` | data | Eight candidates against four tests; one rejected, one adopted. |
| `data/phase11-explanatory.csv` | data | Four systems and three readings, 12 cells. |
| `data/phase11-operations.csv` | data | Six operation readings: rule, execution and mixed. |
| `data/phase11-dna.csv` | data | Five DNA layers from sequence to function. |
| `data/phase11-witnesses.csv` | data | Fourteen cases scored on the six senses. |
| `data/phase11-results.csv` | data | 135 rows, written by the Phase Eleven lab. |
| `lab/phase11_lab.py` | code | Experiments 62 to 72. Deterministic, standard library only. |
| `Z-phase-twelve.md` | record | Six reconstructions, the operational level field, the explanatory comparison and the boundaries. |
| `data/phase12-freeze.csv` | data | Eight frozen components with guard phrases. |
| `data/phase12-systems.csv` | data | Six systems on thirteen headings. |
| `data/phase12-coverage.csv` | data | Six systems against thirteen headings: 78 cells. |
| `data/phase12-levelfield.csv` | data | Six level-field assignments with the rules. |
| `data/phase12-reproducibility.csv` | data | Twenty-four entries and their admissible answers. |
| `data/phase12-explanations.csv` | data | Eighteen explanation rows and seven criteria. |
| `data/phase12-reconstruction.csv` | data | Eight numerical tests and their references. |
| `data/phase12-gaps.csv` | data | Seven missing capabilities and the smallest fix. |
| `data/phase12-sources.csv` | data | Twenty-three scientific sources. |
| `data/phase12-results.csv` | data | 159 rows, written by the Phase Twelve lab. |
| `lab/phase12_lab.py` | code | Experiments 73 to 82. Deterministic, standard library only. |
| `AA-phase-thirteen.md` | Phase Thirteen | Independent replication: freeze, second reconstruction, coverage audit, scoring reliability, second routes, counterexamples. |
| `data/phase13-freeze.csv` | data | Six frozen components and their guard phrases. |
| `data/phase13-reconstruction.csv` | data | Six systems on thirteen headings, written from the sources. |
| `data/phase13-coverage.csv` | data | Seventy-eight independent statuses. |
| `data/phase13-coverage-diff.csv` | data | Four disagreements and their disposition. |
| `data/phase13-levelfield.csv` | data | Twenty-four entries and their convention verdicts. |
| `data/phase13-scoring.csv` | data | Eighteen re-scored rows and four changes. |
| `data/phase13-weights.csv` | data | Seven weighting scenarios and their winners. |
| `data/phase13-verification.csv` | data | Eight tests and their second routes. |
| `data/phase13-counterexamples.csv` | data | Six counterexamples of six kinds. |
| `data/phase13-revisions.csv` | data | Four revised classifications. |
| `data/phase13-results.csv` | data | 151 rows, written by the Phase Thirteen lab. |
| `lab/phase13_lab.py` | code | Experiments 83 to 92. Deterministic, standard library only. |
| `AB-phase-fourteen.md` | Phase Fourteen | Scoring repair: four functions, the gain rule, complexity, adversarial cases, level-field repairs. |
| `data/phase14-freeze.csv` | data | Eight preserved items and their guards. |
| `data/phase14-criteria.csv` | data | Four functions and three retired criteria. |
| `data/phase14-scores.csv` | data | Eighteen rows on four functions. |
| `data/phase14-gain.csv` | data | Six gain comparisons and the verdicts. |
| `data/phase14-complexity.csv` | data | Six cost vectors. |
| `data/phase14-treatment.csv` | data | Four complexity treatments against six systems. |
| `data/phase14-adversarial.csv` | data | Six scoring cases. |
| `data/phase14-levelfield.csv` | data | Twenty-four repaired entries. |
| `data/phase14-verification.csv` | data | T7 and T8 with their second routes. |
| `data/phase14-comparison.csv` | data | Three verdicts per system. |
| `data/phase14-results.csv` | data | 116 rows, written by the Phase Fourteen lab. |
| `lab/phase14_lab.py` | code | Experiments 93 to 102. Deterministic, standard library only. |
| `AC-phase-fifteen.md` | Phase Fifteen | Independent evidence: a procedural second channel, prediction provenance, T7 and T8, the threshold study. |
| `data/phase15-freeze.csv` | data | Seven frozen rules and their guards. |
| `data/phase15-evidence.csv` | data | Eighteen evidence records. |
| `data/phase15-simulation.csv` | data | The mechanical second-channel scores. |
| `data/phase15-predictions.csv` | data | Eight predictions by kind and cutoff. |
| `data/phase15-assessment.csv` | data | Six systems and their stability. |
| `data/phase15-t7.csv` | data | Four profiles and the reference. |
| `data/phase15-t8.csv` | data | Six sources of uncertainty. |
| `data/phase15-threshold.csv` | data | Three thresholds and the win counts. |
| `data/phase15-results.csv` | data | 94 rows, written by the Phase Fifteen lab. |
| `lab/phase15_lab.py` | code | Experiments 103 to 112. Deterministic, standard library only. |
| `AD-phase-sixteen.md` | Phase Sixteen | Independent adjudication: the freeze, the blind package, the term classification, the water resolution, the prospective protocol, the solar-neutrino record, T7 and T8, gain robustness. |
| `data/phase16-freeze.csv` | data | Eleven preserved items and their guards. |
| `data/phase16-package.csv` | data | Thirteen package items: seven included, six excluded. |
| `data/phase16-classification.csv` | data | Seven terms on three axes. |
| `data/phase16-water.csv` | data | Six records of the water case and their verdicts. |
| `data/phase16-predictions.csv` | data | Ten predictions, eleven fields, six kinds. |
| `data/phase16-new-predictions.csv` | data | Four registered claims with a cutoff and no outcome. |
| `data/phase16-solar.csv` | data | Ten rows of the solar-neutrino episode. |
| `data/phase16-t7.csv` | data | Four profiles, the structure factor and the luminosity shortfall. |
| `data/phase16-t8.csv` | data | Eight uncertainty and provenance rows. |
| `data/phase16-robustness.csv` | data | Seven rule variants against six systems. |
| `data/phase16-results.csv` | data | 122 rows, written by the Phase Sixteen lab. |
| `lab/phase16_lab.py` | code | Experiments 113 to 124. Includes a Lane-Emden integrator. Deterministic, standard library only. |
| `AE-phase-seventeen.md` | Phase Seventeen | Research infrastructure: capability map, crosswalk, evidence classes, provenance schema, sequence, priorities, limitations, continuity. |
| `data/phase17-capabilities.csv` | data | 22 capabilities, three availability tiers, an output class and an evidence ceiling. |
| `data/phase17-crosswalk.csv` | data | 12 areas with disciplines, method, capabilities, evidence and ceiling. |
| `data/phase17-classes.csv` | data | Ten evidence classes A to J with the forbidden substitutions. |
| `data/phase17-schema.csv` | data | Twenty provenance fields, sixteen required. |
| `data/phase17-sequence.csv` | data | Ten research steps, each with a gate and a failure. |
| `data/phase17-priorities.csv` | data | Twenty benchmarks, three routes, a best class and a blocker. |
| `data/phase17-limitations.csv` | data | Thirteen limitations and their mitigation. |
| `data/phase17-continuity.csv` | data | Nine Phase Sixteen items and the status of `Q-173`. |
| `data/phase17-citations.csv` | data | Ten seed citations. |
| `data/phase17-doi.csv` | data | Ten Crossref snapshots; one false match. |
| `data/phase17-env.csv` | data | Fourteen environment probes. |
| `data/phase17-results.csv` | data | 115 rows, written by the Phase Seventeen lab. |
| `lab/phase17_lab.py` | code | Experiments 125 to 135. Deterministic, standard library only. |
| `tools/verify_doi.py` | tool | Crossref metadata lookup. Uses the network; not in the deterministic suite. |
| `tools/probe_research_env.py` | tool | Environment probe. Uses the network; not in the deterministic suite. |
| `AF-phase-eighteen.md` | Phase Eighteen | The source audit: 23 sources, three outcomes, five failure types, and the two-sided correction. |
| `data/phase18-audit.csv` | data | 23 sources with the original citation and the returned metadata side by side. |
| `data/phase18-statistics.csv` | data | The one-sided and two-sided table at the cell and system level. |
| `data/phase18-results.csv` | data | 104 rows, written by the Phase Eighteen lab. |
| `lab/phase18_lab.py` | code | Experiments 136 to 145. Deterministic, standard library only. |
| `tools/audit_citations.py` | tool | The register audit. Read-only on `phase12-sources.csv`; uses the network. |
| `AG-phase-nineteen.md` | Phase Nineteen | Identifier and title remediation: 11 rows repaired, 22 of 23 stand, and the five layers as a rule. |
| `data/phase19-remediation.csv` | data | 11 rows, the original citation and the corrected title and identifier side by side. |
| `data/phase19-rerun.csv` | data | The same audit over the corrected records: 23 rows, five layer columns. |
| `data/phase19-layers.csv` | data | Five layers, four forbidden implications and a witness for each. |
| `data/phase19-results.csv` | data | 113 rows, written by the Phase Nineteen lab. |
| `lab/phase19_lab.py` | code | Experiments 146 to 156. Deterministic, standard library only. |
| `tools/remediate_citations.py` | tool | The repair and re-run. Read-only on both baselines; uses the network. |
| `AH-phase-twenty.md` | Phase Twenty | Verification and reconciliation: the last row identified, four editions confirmed, six verdicts reproduced, three review items open. |
| `data/phase20-archives.csv` | data | Eight archive and index sources for `S15`, with what each establishes. |
| `data/phase20-editions.csv` | data | Four ISBN editions and the library or publisher record that states each one. |
| `data/phase20-review.csv` | data | Three accepted differences, a second route, and two blank fields for a reviewer. |
| `data/phase20-reconcile.csv` | data | Six systems, all 23 sources and the reproduced Phase Fourteen verdicts. |
| `data/phase20-results.csv` | data | 107 rows, written by the Phase Twenty lab. |
| `data/phase20-closure.csv` | data | The closure boundary: seven rows, what is closed and what passes to human verification. |
| `lab/phase20_lab.py` | code | Experiments 157 to 166. Deterministic, standard library only. |
| `package/README.md` | package | The blind instructions and the order of work. |
| `package/rules.md` | package | The four functions, the gain rule and the mechanism rule. |
| `package/benchmarks.csv` | package | Six systems, three readings each, two sources each. |
| `package/evidence.csv` | package | Eighteen rows of what each reading names. No judgement. |
| `package/provenance.csv` | package | Ten predictions with cutoff, expected value and observation. No kind. |
| `package/inputs.csv` | package | Sixteen constants, formulas and tolerances. |
| `package/form.csv` | package | Eighteen rows, four blank cells each. |
| `tools/check_unified_fractoid.py` | rule 16 | Reproducible checks on the register, the field, the decisions, all twenty-two labs, all six audits and the arithmetic. |

## 5. What changed, and what did not

**New files only.** 233 files in `research/unified-fractoid/`. Nothing else in the tree was edited.

**Not done, on purpose:** no commit, no push, no branch change, no edit to `integration/`, no edit to `src/framework/`, no edit to `audit/2026-12-13/`, no new framework identifier, no filled cell presented as an answer.

**The frozen study is untouched.** No participant contact, no human-subject work, no change to the audit baseline or its tags.

## 6. How to run the checks

```text
python3 research/unified-fractoid/lab/uff_lab.py
python3 research/unified-fractoid/lab/phase3_lab.py
python3 research/unified-fractoid/lab/phase4_lab.py
python3 research/unified-fractoid/lab/phase4_audit.py
python3 research/unified-fractoid/lab/phase5_lab.py
python3 research/unified-fractoid/lab/phase5_audit.py
python3 research/unified-fractoid/lab/phase6_lab.py
python3 research/unified-fractoid/lab/phase6_audit.py
python3 research/unified-fractoid/lab/phase7_lab.py
python3 research/unified-fractoid/lab/phase8_lab.py
python3 research/unified-fractoid/lab/phase9_lab.py
python3 research/unified-fractoid/lab/phase10_lab.py
python3 research/unified-fractoid/lab/phase11_lab.py
python3 research/unified-fractoid/lab/phase12_lab.py
python3 research/unified-fractoid/lab/phase13_lab.py
python3 research/unified-fractoid/lab/phase14_lab.py
python3 research/unified-fractoid/lab/phase15_lab.py
python3 research/unified-fractoid/lab/phase16_lab.py
python3 research/unified-fractoid/lab/phase17_lab.py
python3 research/unified-fractoid/lab/phase18_lab.py
python3 research/unified-fractoid/lab/phase19_lab.py
python3 research/unified-fractoid/lab/phase20_lab.py
python3 research/unified-fractoid/tools/check_unified_fractoid.py
```

The first command runs the nine Phase Two experiments and rewrites `data/lab-results.csv`. The second runs the four Phase Three experiments and rewrites `data/phase3-results.csv`. The third runs the five Phase Four experiments and rewrites `data/phase4-results.csv`. The fourth runs the independent Phase Four audit reconstructions and rewrites `data/phase4-audit-results.csv`. The fifth runs the three Phase Five experiments and rewrites `data/phase5-results.csv`. The sixth runs the independent Phase Five audit and rewrites `data/phase5-audit-results.csv` and `data/phase5-cell-evidence.csv`. The seventh runs the five Phase Six experiments and rewrites `data/phase6-results.csv`. The eighth runs the independent Phase Six audit and rewrites `data/phase6-audit-results.csv`, `data/phase6-audit-witnesses.csv` and `data/phase6-audit-profile.csv`. The ninth runs the six Phase Seven experiments and rewrites `data/phase7-results.csv`, `data/phase7-witnesses.csv` and `data/phase7-systems.csv`. The tenth runs the ten Phase Eight experiments and rewrites `data/phase8-results.csv`. The eleventh runs the ten Phase Nine experiments and rewrites `data/phase9-results.csv`. The twelfth runs the nine Phase Ten experiments and rewrites `data/phase10-results.csv` and `data/phase10-crosswalk.csv`. The thirteenth runs the eleven Phase Eleven experiments and rewrites `data/phase11-results.csv`. The fourteenth runs the ten Phase Twelve experiments and rewrites `data/phase12-results.csv`. The fifteenth checks the register, the decisions, the field, the arithmetic, all twenty lab result files, the external matrix, the transition table, all six audits, the Phase Four to Phase Sixteen tables, the cell evidence, the blind package, and that no source file changed. Run them in that order. The Phase Sixteen lab runs experiments 113 to 124, writes `data/phase16-t7.csv`, `data/phase16-robustness.csv` and `data/phase16-results.csv`, and integrates the Lane-Emden equation for n = 1, 2 and 3. The Phase Seventeen lab runs experiments 125 to 135 and rewrites `data/phase17-results.csv`. The two tools in `tools/` use the network and are not part of this order: `verify_doi.py` resolves citations through Crossref, and `probe_research_env.py` records what this machine can do.

The checker fails if: a register row has an unknown class or status; the field does not contain exactly 42 rows; any foundation-process pair is missing or duplicated; a cell names an owner definition that does not exist; a resolved decision is missing; the arithmetic identities fail; a Phase Five slot is missing; a profile is malformed; a crosswalk cell has no evidence; or the committed `integration/04-matrix-42.csv` has changed from its recorded shape. The Phase Six audit guards add: a witness label that disagrees with its structure, a derivation whose depth does not match its primitive set, a profile row without a reason, or an audit record that states five, not four to six, as the supported primitive count. The Phase Seven guards add: a type without a kind, a kind vocabulary that mixes kinds, a matrix cell that is lossless, or a record that declares a minimal primitive set. The Phase Eight guards add: a kind count outside five to seven, a six-kind claim that ignores the State second kind, a representation treated as a kind, a measurement model with four roles and no remainder, a verification that needs a norm, or a compatibility matrix without the ontological base. The Phase Nine guards add: a five-kind claim with no category and role split, constraint treated as a top-level category, state treated as a simple kind, a representation schema with fewer than seven roles, a reduction that changes only a category, or a dimension collapsed into one list. The Phase Ten guards add: relation called a top-level entity category without qualification, operation equated with occurrent, a possible state treated as a representation, potentiality reduced to disposition alone, a translation matrix without a mapping type, or a dimension declared to be a category in disguise. The Phase Eleven guards add: level treated as one dimension, a single level field with no base or composition relation, a witness pair that does not separate, emergence treated as an entity category, a cross-level register that includes instantiation, operation given one reading only, DNA called a representation before the code and the interpreter, or a scaling transformation called a level transformation. The Phase Twelve guards add: a frozen component that changed, a level-field entry with no rule, a missing DNA-style layer, a coverage cell with no status, an explanation with no decision rule, a reconstruction test with no independent reference, a gap that adds a dimension, or a benchmark set that excludes the cases where a single level wins.

## 7. The one sentence to carry forward

The architecture is complete as a **form** — six slots, five outcomes, per-slot representations and per-cell evidence — and incomplete as a **content**. The research below supplies form, comparison and candidate structure. It supplies no invented owner definition.

Phase Six adds the **vocabulary of relations** that fills the slots: five primitives, twenty-one relation types, and a stated derivation for each. The vocabulary is complete enough to score seven systems and incomplete as a census of relations in nature.

The Phase Six audit adds the limit. The five are a working **vocabulary**, not a proved foundation: the supported count is four to six, `P1` is a precondition, four types need a relatum the five cannot supply, and the 383/383 separation result is reproduced by method for the first time. The words survive. The claim of minimality does not.

Phase Seven adds the **types**. Six kinds separate the 21 types: entity, property, relation, operation, constraint and representation. Eleven types are relations; ten are not, and that is why the count moved. The kinds are roles, not boxes, and no minimal primitive set is declared.

Phase Eight adds the **challenge**. Five kinds survive: entity, property, relation, operation and constraint. Representation is a schema, not a kind. The smallest adequate vocabulary is five under the loose rule and seven under the strict rule, so the count is a range from five to seven, not a number. Measurement is a twelve-role schema, and verification needs a stipulated specification, not a normative kind. The two layers are real, and they differ by mode and provenance, not by a sixth kind.

Phase Nine adds the **levels**. The five kinds are not five equivalent categories: four are categories (particular, attribute, relation, occurrent) and one is a role (constraint, the governor). State is a configuration, not a kind; representation is a seven-role schema. The architecture needs six coordinated dimensions, and the count collapses from seven to five dimension-values once state and representation stop counting as kinds. The flat list was a compression of dimensions.

Phase Ten adds the **audit of the architecture**. The framework claim narrows: no framework has relation as a top-level entity category, all eight treat relations as foundational, and one reifies some as relators. Operation is a species of process, not the occurrent category. A real possible state is a modal fact, not a representation, and potentiality has five readings. The six dimensions are a coordination system: four core, one schema, one family of four semantics, one candidate level and one meta-dimension for evidence. Less than half of forty cross-framework translations are exact.

Phase Eleven adds the **test of the level candidate**. Level is a family of six senses, not one dimension: physical scale, mereological depth, organization, hierarchy, abstraction and emergence. All fifteen pairs of senses separate on a fourteen-case witness family, and the two orderings are discordant on 5 of 67 comparable pairs. Three senses are already in the architecture, two add a value and one adds a claim. The nine domains form five chains and four starts, and composition is continuous where organization is not. None of the eight scale transformations changes the organizational level. The cross-level reading is adequate in 4 of 4 systems and the single-level readings in 0 of 8. Operation has two readings, rule and execution. DNA has five layers, and representation needs the code and the interpreter. The candidate is resolved: the Encyclopedia needs a four-part level field, not a seventh axis.

Phase Twelve adds the **test on real systems**. Six benchmarks are reconstructed on thirteen headings: 63 of 78 cells are filled, 14 are partial and 1 is not applicable. The level field is reproducible for 21 of 24 entries by rule, and 24 of 24 with three stated conventions. The integrated explanation wins 3 of 6 systems, two of them clearly; the constituent reading wins the hydrogen atom and RSA, and the system reading wins the Sun. Four of six verdicts flip with one score change. Eight reconstruction tests give 3 exact, 3 pass and 2 order-of-magnitude results, with no failure; four of the eight compare the model with an independent measurement. Seven missing capabilities are recorded, and none of them needs a new dimension: four are fields, one is a relationship, one is a schema extension and one needs no new part.

Phase Thirteen audits Phase Twelve. It freezes the baseline and reconstructs the six systems again from the sources. It is a **self-audit by the same author**, so every agreement rate is an upper bound and not a measure of independence. The procedure replicates; the judgements do not yet. Coverage moves to 66 filled, 11 partial and 1 not applicable. The level field is 23 of 24, not 24 of 24: the Sun base rule is underspecified. The re-score flips water to the system reading. In 3 of 6 systems the top two readings have identical scores, so the rubric cannot separate them, and seven weighting scenarios change no winner. Six of the eight tests have a second route, and all six agree. Six counterexamples of six kinds need no new dimension. The final question, whether independent evaluators can use the architecture, is **not yet demonstrated**.

Phase Fourteen repairs the scoring. Seven criteria become four functions: coverage, mechanism, prediction and reconstruction. Emergence, uncertainty and item count are retired as scores and reported as flags. A reading earns its extra level only through mechanism, prediction or reconstruction; **a gain in coverage alone is a tie**. The repair works on the double counting: causal and predictive correlated at 1.00, and mechanism and prediction now correlate at 0.09. On the six systems the integrated reading wins **2 of 6, both minimal**; 3 are ties and 1 is indeterminate. **No system shows a clear integrated advantage.** Glycolysis falls from a clear win to a tie because its yield was a retrospective derivation. The complexity treatment matters: report or constraint gives 2 wins, penalty or weighting gives 0. The level field is 23 rule-determined, 1 documented convention and 0 underspecified. T7 fails its second route and is recorded as a negative result.

Phase Fifteen applies the rules to independently sourced evidence. A mechanical second channel, clearly labelled a **procedural simulation**, agrees on 5 of 6 verdicts and 69 of 72 cells; the one disagreement is water, where a calculation counts as a mechanism at 1 or at 2. Only 3 of 8 registered predictions are prospective, and they sit in 2 of 6 systems. The surviving integrated win is hare–lynx, one point on reconstruction. T7's gap is the energy balance, not the density profile: the family spans 1.20x and the gap is 1.37x, and nothing was tuned. T8's 3.6 per cent is measured against a round 10 Gyr estimate, not a measurement, so it is not an independent check. The integrated wins exist only at the one-point threshold. The framework can now conclude that a simpler explanation is better, and it does so in 4 of 6 systems.

Phase Sixteen builds the test the programme needs. The historical architecture is frozen with eleven guards and nothing changed. A **blind evaluation package** exists: seven files, the six systems, three readings each, eighteen evidence rows written as plain statements, ten predictions with a cutoff and an observation, and a blank answer sheet. The author's scores, winners, comments and conclusion are excluded, and the lab verifies that the package data files carry **0 verdict tokens and 0 score tokens**. The water ambiguity is resolved: the seven terms split into four activities, two explanatory structures and one evidence type, and the rule that decides the cell is what the record **names**, not what kind of work produced it. Water's four verdicts in four phases are four records, not four readings of one. The provenance register now has six kinds and eleven fields: 3 prospective, 2 out of sample, 2 retrospective, 1 theoretical, 1 unsuccessful and 1 with no validation evidence. Four framework-level claims are registered with a cutoff of 2026-12-14 and no outcome. The solar-neutrino episode is recorded as a **prediction failure** at 0.34 that was resolved by oscillation, with the total flux agreeing at 1.008 thirty-three years later. T7's answer changes: the missing structure is the **structure factor**, not energy balance. The family reaches 0.47 where the reference implies 1.14, and adding the energy equation leaves the best member at 7.4 per cent of the solar luminosity. T8's right comparison is a factor of 2.27 against the meteoritic age, not 3.6 per cent against a round number. And explanatory gain is not demonstrated even without a threshold: two positive gain cells of fifteen, none negative, an exact sign test at p = 0.25, and a win count that runs from 0 to 3 across seven rule variants. **No independent evaluator has run the package.** That is the next milestone.

Phase Seventeen builds the **research infrastructure** and adds no finding about nature. The owner's ChatGPT capabilities are registered, not used: 22 entries, 16 belonging to him, 3 to this machine and 3 needing a key or an install, with **2 actually exercised**. The rule is machine checked: a capability may be marked exercised only when an artifact exists. The **crosswalk** maps all twelve existing areas to disciplines, a method and a ceiling. Seven can reach class C or better, three reach D or E, two cannot exceed a project claim, and **none reaches F or G**. Bold **ten evidence classes** replace ad hoc labels, with twelve forbidden substitutions; a computational result can never become an experimental one. The **provenance schema** has 20 fields and 16 are required, but the Phase Sixteen solar table fills only **0.188** of them, so old records get a mapping pass, not a rewrite. The citation exercise resolved ten sources and **one was a different paper**: the 1995 Shkuratov citation returned a 1994 Icarus article at a match score of 39.3 against a median of 98.9. And the statistics give the phase its one number: **five wins with no losses** are needed for p below 0.05, the programme has two, so the gap is **three positive cells**. Phase Sixteen is preserved with eleven guards, `Q-173` stays outstanding, and **zero concepts and zero dimensions** were added.

Phase Eighteen audits the Phase Twelve source register, with the original citation kept **beside** the returned metadata. All 23 rows were measured. Fourteen agree mechanically and nine disagree; after manual adjudication **15 stand and 8 do not**. The split is the finding: **12 of 12 DOI rows resolve to the cited work**, and **8 of the 11 rows without a DOI do not**, because three lookups returned a book review and two returned a journal record rather than the cited work. The match score caught **none** of those five; the type and the title caught all five; and the register has no title field, so title agreement cannot be tested on any of its rows. `R7` remains the permanent negative test. The phase also corrects its own measurement: the Phase Seventeen "gap of three" was one-sided, five wins give 0.063 two-sided, and **six wins** are needed. At the system level the design can reach 0.031 only if **all six systems win and none ties**.

Phase Nineteen repairs the Phase Twelve register **in a new table**, with the original citation kept beside the corrected title and the identifier. Ten of the eleven rows without a DOI now carry an identifier: four DOI, four ISBN, one OpenAlex work and one Open Library edition. Volterra's 1926 memoir returned no record and gets **no invented title**. The same audit was run again: **19 rows confirmed, 3 discrepant, 1 unresolved**, and after adjudication **22 of 23 rows stand**, against 15 before. **Seven of the eight Phase Eighteen failures were lookup failures, not source failures.** The edition guard holds: the 2015 second edition of Strogatz is identified by its own ISBN, and the DOI that Phase Eighteen returned belongs to the 2018 reissue, so **no edition was replaced**. No ISBN record states its edition number, so edition identity is recorded as an author reading. The durable result is the **five layers** — transport, identification, metadata agreement, adjudication and statistical inference — with four forbidden implications and a witness for each. The identifier route produces **0 match scores**, so the score cannot fail there. The phase adds **0 p-values and 0 concepts**, and `Q-173` stays outstanding.

Phase Twenty closes the last open row and tests the safeguards against the record. `S15` is identified from OpenAlex `W7248120058` and the zbMATH record behind it: Volterra, the exact title, volume 2 and pages 31-113, with **1927 against the cited 1926**. The Accademia dei Lincei inventory places the manuscript in **Busta 108, item 513**; the printed 1926 memoir still has no catalogue record, so the row stands as an **author decision with a documented year offset**. Four of four ISBN editions are confirmed by library or publisher records, and the Alberts year turns out to be **catalogue-dependent**: 2014 at Blackwell's, 2015 at UW-Madison. The six Phase Twelve verdicts **reproduce from the same scores with zero flips**; that is a reproduction, not an independent re-score, because no score input reads a citation. The register now identifies **23 of 23 rows, 19 mechanically and 4 by adjudication**, with 20 standards-based identifiers and 3 database keys. Three review items have **six blank fields and no reviewer**, so the three differences remain provisional and `Q-173` stays open. The phase adds **0 p-values and 0 concepts**. Phase Twenty is also the **formal closure boundary** for the mechanical audit: seven rows in `data/phase20-closure.csv` fix what is closed, what remains open, and the rule that a missing answer is not evidence of absence. **No Phase Twenty-One is opened.**
