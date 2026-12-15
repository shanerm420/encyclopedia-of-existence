# N. Phase Four: physical correspondence and structural mapping

| Field | Value |
| --- | --- |
| Deliverable | Physical-to-mathematical protocol, three case studies, coarse-graining comparison, three-invariance assessment, counterexamples, architecture update |
| Protocol | `O-mapping-protocol.md` |
| Code | `lab/phase4_lab.py` (experiments 14 to 18) |
| Data | `data/phase4-cases.csv`, `data/phase4-invariances.csv`, `data/phase4-coarsegraining.csv`, `data/phase4-counterexamples.csv`, `data/phase4-results.csv` |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Limit | Every verdict about a physical or biological system is an interpretation. No experiment on nature was run. |

## 1. What Phase Four asked, and how it was answered

Phase Three corrected the mathematics and audited the record. Phase Four asks a different question: do the framework's mathematical relationships describe real physical systems, and where do they stop?

The method has five steps.

1. **Fix the protocol.** `O-mapping-protocol.md` defines ten fields, five gates, and the separation of physical scale, mathematical scale and organisational level. A mapping that cannot fill the fields is not graded.
2. **Apply it to three cases with different mechanisms.** A crystal (solid-state order), a polymer (chain chemistry), and bone (a biological composite). Each case is written down before it is graded.
3. **Compare refinement and coarse-graining as a family.** Eight operations are distinguished. They are not collapsed into one.
4. **Assess the three invariances separately.** Every verdict names its transformation and its property. Forward invariance is used where preservation is claimed.
5. **Search for failures.** Twelve counterexamples are recorded, and seven failure types are distinguished.

**The one-sentence result.** The strong criteria describe exact, ideal structures: the ideal crystal is an exact covering, the polymer is exact in its interior and fails at its boundary, and bone has no single refinement at all, so the criteria do not apply to it. The framework's physical reach is a matter of exactness and domain, not of resemblance.

## 2. The protocol in one page

| Element | Content |
| --- | --- |
| Ten fields | System; constituents; organisation; process; mathematical objects; refinement; what persists; what changes; evidence; what the evidence cannot establish |
| Five gates | Literal constituents; named operation; named property and transformation; evidence with a limit; a stated falsifier |
| Three scales | Physical scale (a dimension); mathematical scale (a parameter of a description); organisational level (a rank in a whole–part or control hierarchy) |
| Multiple operations | If a system has several refinement operations, list each with its domain and fibres (`F6a`) and their interaction (`F6b`). Record a verdict per operation |

Three rules follow, and they decide most of the verdicts in this record.

1. **A refinement is a mathematical operation, not automatically a physical process.** A supercell is a change of description of the same crystal. A cell lineage is a physical process with no spatial scale parameter.
2. **A level is not a scale.** A tissue is not a larger cell. A lamella is both a physical scale and an organisational level, and that coincidence must be shown, not assumed.
3. **A power law is not a refinement invariance.** `R_g ∝ N^ν` is a scaling relation. It is not a lifting property, and it is not counted as `S*`.

## 3. Case A: crystal formation and lattice structure

### 3.1 The mapping

| Field | Answer |
| --- | --- |
| Physical system | A monatomic crystal, for example copper, face-centred cubic, at fixed temperature and pressure |
| Constituents | Atoms: ions plus valence electrons. The lattice is not a constituent |
| Organisation | A Bravais lattice with a basis; 14 Bravais lattices in three dimensions; 230 space groups; the translation group is free abelian of rank 3 |
| Process | Nucleation and growth from a melt or solution. The ideal lattice is the equilibrium structure, not the growth path |
| Mathematical objects | The lattice `L ≅ Z^3`, the unit cell, the space group, the reciprocal lattice, the quotient `L/L'` for a supercell |
| Refinement | A supercell is a sublattice `L'` of finite index. It is a change of description, not a physical process |
| What persists | Translation symmetry; bond geometry; diffraction up to supercell reflections; space-group relations |
| What changes | The Brillouin zone folds; the band description changes; the surface and the defects are not described by the bulk lattice |
| Evidence | Crystallography (`ESTABLISHED`); the covering property is a theorem for a free abelian action (`ESTABLISHED`) |
| What the evidence cannot establish | That formation is a refinement; that a real crystal is perfect; that the sample's space group is the ideal one |

### 3.2 The three invariances

| Invariance | Transformation | Property | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| Structural `S*` | Supercell quotient `q: L' → L` | Every coarse edge lifts uniquely from every fine source; every fine target has one preimage | **pass** | Lab experiment 14: 12 fine nodes, 4 coarse nodes, 3 sheets, 0 covering failures |
| Operational `O` | Quotient composed with translation addition | Adding translations commutes with the quotient | **pass** | The translation group is abelian and the quotient is a homomorphism |
| Generative `G` | One translation step; the physical formation rule is nucleation and growth | The rule generates the next shell of the lattice | **partial** | The bulk generation passes; the growth front is not generated by translation |

The profile is `1 1 p`. The structural pass is measured in the one-dimensional model and follows in three dimensions because the lattice is a product of cycles and a product of coverings is a covering. The class of the model result is `TESTED`; the class of the physical mapping is `OBSERVATION`.

### 3.3 What the case shows

1. **The full profile belongs to the description, not to the formation.** The supercell is a relabelling. The same physical crystal is described with a larger cell. The lab records `supercell_is_relabelling = True`, marked as a definition. The physical process is nucleation and growth, and that process is not the translation rule. A reader who takes the `111` of the earlier matrix as "crystal formation is a fractoid" has taken a description-level pass for a process-level one.
2. **The strong pass is exact for the incidence graph, because the group action is free and abelian.** This is the only physics-domain case in the record with a clean `S*`. The graph represents atoms and bonds. It does not represent geometry, forces, the Burgers vector, the strain field or electronic structure. The pass is a correspondence of connectivity, not of the full crystal.
3. **Defects are classified failures.** In the one-dimensional model, a vacancy breaks the covering on exactly two coarse edges; the lab measures two failures on two incident edges, and the failure is local. A dislocation is a topological defect with a Burgers vector; the lattice cannot be continued across the core. The graph model records the connectivity failure, not the Burgers vector or the strain field. A grain boundary is a surface with two mismatched edges in the one-dimensional model. The failure is not noise. It is a structured boundary of the invariant's domain.
4. **The surface and the growth front are not described by the bulk lattice.** A finite crystal has a surface with its own reconstruction, relaxation and electronic states. The bulk quotient does not apply there. This is a boundary failure of the same kind as the polymer chain end.

### 3.4 What the case cannot show

- That a real crystal is perfect, or that the sample's space group is the ideal one. Real samples have defects, surfaces and finite size.
- That formation is a refinement. The growth rule is kinetic and has a barrier.
- That the crystal is a "fractoid" in any sense. The mapping is to a lattice and a covering. It is not a mapping to the Unified Fractoid.
- That the pass is evidence for the framework as a physical mechanism. It is evidence that one mathematical structure (the covering) fits one ideal structure (the lattice).

## 4. Case B: polymerization and molecular chain formation

### 4.1 The mapping

| Field | Answer |
| --- | --- |
| Physical system | Linear chain-growth polymerisation, for example radical styrene, idealised |
| Constituents | Monomer, initiator, active centre, solvent. The chain is a composition, not a constituent |
| Organisation | A linear chain with a repeat unit, degree of polymerisation `N`, molecular-weight distribution, tacticity, and two ends |
| Process | Initiation, propagation, termination, chain transfer. Step-growth is a different mechanism |
| Mathematical objects | A word over the monomer alphabet; the free monoid; the degree of polymerisation; the Flory–Schulz distribution; the radius of gyration `R_g ∝ N^ν` |
| Refinement | One propagation step: add a monomer at the active end |
| What persists | The repeat unit; the active-end chemistry; the linear topology; the propagation law |
| What changes | The degree of polymerisation; the end group; the molecular-weight distribution; the viscosity; the entanglement regime |
| Evidence | Polymer chemistry (`ESTABLISHED`); the chain-end obstruction in the word model (`TESTED`) |
| What the evidence cannot establish | That a real polymerisation is a refinement; that the distribution is ideal; that the melt is a chain |

### 4.2 The three invariances

| Invariance | Transformation | Property | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| Structural `S*` | Quotient that drops the terminal monomer | Every coarse edge lifts uniquely from every fine source | **partial** | Lab experiment 15: 126 of 126 non-empty chains have exactly one terminal failure |
| Operational `O` | Propagation at the active end composed with a join | The refined law commutes with the join | **pass** | 16,129 of 16,129 end-join pairs commute; 1,260 of 15,624 interior-join pairs commute |
| Generative `G` | One propagation step | One application of the rule is one refinement | **pass** | The generation rule is the composition law with the monomer `A` fixed; the verdict is true by definition for the propagation step |

The profile is `p 1 1`. There is a methodological qualification that matters more than the profile: `O` and `G` are not independent for this row. The generation rule is the composition law with the monomer `A` fixed: `R(w) = join(w, 'A')`. The two tests share the propagation step, so they are not independent evidence.

### 4.3 What the case shows

1. **The chain end is the exact obstruction.** The quotient drops the terminal monomer. The terminal node has no outgoing edge, so the last coarse edge has no lift from it. The lab counts exactly one failure per chain, for all 126 non-empty chains up to length 6. The failure is one edge, at the terminus, not a global failure. It is a boundary condition, and boundary conditions are where the invariant stops.
2. **The port/interior distinction is measured.** An end join commutes with propagation when the refined factor owns the port: 16,129 of 16,129 pairs. An interior join fails: only 1,260 of 15,624 pairs commute (8.1%), and the exceptions are exactly the chains whose interior tail is a run of `A`s. The cross-linked network is the matched control: an interior connection loses `O`.
3. **`O` and `G` share the propagation step.** The generation rule is the composition law with the monomer `A` fixed, so the two tests are not independent evidence. This is a correction to the interpretation of the Phase Three row, not to its data. The historical profile `011` is correct as a record, but only `S*` is an independent test. A future matrix should carry a flag `generation_is_join_with_monomer`. The Phase Three table is not changed.
4. **The scaling law is not a refinement invariance.** `R_g ∝ N^ν` with `ν = 1/2` for an ideal chain and `ν ≈ 3/5` in a good solvent is a power law relating size to chain length. It is a different kind of regularity from `S*`. The framework must not count it as structural invariance. The word "scale" hides the difference.

### 4.4 What the case cannot show

- That a real polymerisation is a refinement. Real chains terminate, transfer and branch.
- That the distribution is ideal. The Flory–Schulz distribution is a model.
- That the melt is a chain. Above the entanglement threshold the dynamics is reptation, a different regime with a different effective law.
- That the chain-end failure is a failure of the framework. The invariant holds in the interior; the end is its boundary.

## 5. Case C: bone, a biological system with multiple levels

### 5.1 The mapping

| Field | Answer |
| --- | --- |
| Physical system | Cortical bone, a hierarchical biological composite |
| Constituents | Collagen type I triple helices; hydroxyapatite platelets; water; non-collagenous proteins; osteocytes |
| Organisation | Up to 7 levels (Weiner and Wagner 1998), or up to 12 in a finer inventory (Reznikov et al. 2018): triple helix 1.5 nm × 300 nm; microfibril with a 67 nm period; fibril about 100 nm; fibre about 1 µm; lamella 3–7 µm; osteon 200–300 µm; tissue; bone |
| Process | Biomineralisation: collagen self-assembly, mineral deposition in the gap zones and on fibril surfaces, cell-mediated remodelling |
| Mathematical objects | A nested composite; the platelet aspect ratio; the shear-lag model; the fibre-bundle model; the stiffness tensor at each level |
| Refinement | **None single.** Self-assembly, mineralisation, lamellar apposition and osteonal remodelling are different mechanisms. Their interaction is not stated. Under the single-refinement protocol, the criteria do not apply |
| What persists | The collagen–mineral interface; the staggered arrangement; the anisotropy; the hierarchical porosity |
| What changes | The effective modulus; the toughness; the failure mode; the continuity of the mineral phase |
| Evidence | Materials science (`ESTABLISHED`); the hierarchical models (`ESTABLISHED` / `TESTED`) |
| What the evidence cannot establish | That the levels are a refinement; that one rule generates the hierarchy; that toughness is preserved rather than new |

### 5.2 The levels are contested, and that is a fact about the system

The literature does not agree on the number of levels: Weiner and Wagner describe up to seven, and Reznikov and others describe about twelve. The disagreement is not a defect of the mapping. It shows that the level inventory is a modelling choice, not a unique decomposition of the object.

This is the clearest case in the record where a physical scale and an organisational level coincide but are not identical. A lamella is 3–7 µm (a physical scale) and a rank in the material hierarchy (an organisational level). A triple helix is 1.5 nm × 300 nm (a physical scale) and a constituent (not a level). The coincidence has to be shown; it cannot be assumed.

### 5.3 The three invariances

| Invariance | Transformation | Property | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| Structural `S*` | Level change from nanoscale to microscale | A quotient of the coarse structure recovers the fine structure | **not applicable** | There is no single refinement map: mineralisation, lamellar apposition and osteonal remodelling are different mechanisms |
| Operational `O` | Level change composed with the interface law | The same composition law holds at both levels | **not applicable** | The laws differ: shear transfer at the interface, lamellar sliding, osteonal crack deflection |
| Generative `G` | Biomineralisation rule applied at one level | The rule generates the next level | **partial** | Mineralisation generates the mineralised fibril; the lamella and osteon need cell regulation and mechanical loading |

The profile is `n n p`, where `n` means not applicable. This is not a failure of the framework. It is a case outside the criteria's domain **under the single-refinement protocol**. The protocol's second rule says what to do with it: document the appropriate mathematical description instead of forcing a covering or a fibration. A multi-operation model is untested. The limitation is in the chosen representation as much as in the system.

### 5.4 What the case shows

1. **The most important negative result is a representation result.** A genuinely hierarchical biological system has no single refinement and no single composition law in the chosen representation. The three criteria are not refuted; they do not apply under that representation. A multi-operation model with four maps is untested. The appropriate mathematics is a nested composite with a sequence of mechanisms, not a single refinement system. This answers `Q-35` for this case: levels of organisation are not a single refinement in general.
2. **Emergence is real, and it is not a fourth invariance.** Toughness is not the toughness of collagen or of hydroxyapatite. It comes from the hierarchy and the interfaces (Reznikov et al. 2018). The fibre-bundle model (Daniels 1945) gives a quantitative emergence gap: at `n = 100`, the bundle strength is 0.2525 against a mean fibre strength of 0.5, a gap of 0.2475. The collective strength is about half the mean constituent strength. The property appears at the coarse level; it is not preserved from the fine level.
3. **The two-level strength is architecture-dependent.** Consecutive 10-fibre blocks give the same strength as a flat 100-fibre bundle (0.2525). But 1,000 random partitions of the same 100-fibre sample give a mean of 0.2184 and a range of 0.1670 to 0.2725. So hierarchy can lower the strength or leave it unchanged under the same load-sharing rule; it does not automatically produce a higher strength. The earlier claim that hierarchy alone is neutral is withdrawn. The corrected result is a control against treating hierarchy as proof of emergence, not a universal negative. In bone, the toughness comes from interface sliding, crack deflection and the different failure criteria at each level, not from the number of levels.
4. **Bone is the intersection of Cases A and B, and it inherits neither invariance.** It is a crystal (hydroxyapatite) and a polymer (collagen). The crystal's translation symmetry is broken by the collagen template: the mineral is nanocrystalline and its orientation is controlled by the matrix. The polymer's chain law is broken by the mineral: the collagen is not a free chain, and the mineral carries compression. The composite is not the sum of the two cases. This is a concrete reason not to treat the cases as independent confirmations.

### 5.5 What the case cannot show

- That bone has exactly seven or twelve levels, or that the inventory is unique.
- That the toughness is fully explained by the hierarchy. The model is a fibre bundle, not bone.
- That the mapping is the only one. Another reviewer could choose a different level inventory or a different effective model.
- That the framework fails. The case shows the framework's domain, not its falsity.

## 6. Refinement and coarse-graining are not one operation

### 6.1 At least eight distinguished operations

| Operation | Mathematical object | Exact? | Invertible? | What persists | What is lost | Physical instance |
| --- | --- | --- | --- | --- | --- | --- |
| Quotient | Quotient set or algebra | Yes | No | Algebraic laws, when the relation is a congruence | Labels and all distinctions inside a class | Symmetry identification; database projection |
| Strong lumpability | Partition of a Markov state space | Yes, iff Kemeny–Snell | No | The Markov property and the block law | Within-block dynamics and residence times | Aggregated chemical or population states |
| Renormalisation group | Blocking map; flow on couplings | Only at a fixed point or an exact model | No | Universality class and critical exponents | Short-distance degrees of freedom | Block-spin decimation; Wilson flow |
| Homogenisation | Limit of a periodic microstructure | Yes, in the limit | No | The effective tensor and the limit energy | The micro-field and the correctors | Periodic composites; porous media |
| Coarse-grained molecular dynamics | Fitted effective potential | Approximate | No | Selected structural or thermodynamic targets | Atomistic detail and some thermodynamic properties | Lipid bilayers; polymer melts |
| Graph fibration or covering | Graph map with unique lifting | Yes, by definition | Yes, when it is a covering | The local edge structure and the lifting property | Global information not carried by the base | Ideal crystal; covering space |
| Effective field theory matching | Integrate out heavy fields | Approximate at finite order | No | Low-energy observables up to higher-dimension operators | Heavy-field content; scheme-independent precision | Weak interactions below the W mass |
| Emergent effective law | New law at the coarse level | Model-dependent | Not applicable | The coarse-level regularities | Any claim that the fine law is preserved | Thermodynamics; elasticity; toughness of bone |

The eight operations are not compared on equivalent domains. Only lumpability is enumerated. The others are a theorem, a limit, a model, a fit, a truncation or an inference. The `basis` column in `data/phase4-coarsegraining.csv` records which.

### 6.2 Four differences that matter

1. **Exactness.** A quotient and a covering are exact. Homogenisation is exact only in the limit. Coarse-grained molecular dynamics and effective field theory are approximations with a stated error. Renormalisation is exact only at a fixed point or in an exactly solvable model.
2. **Invertibility.** A covering has a local section, so the coarse structure can be lifted. A quotient has no inverse in general. A blocking map is many-to-one. A limit is not a map back.
3. **What is preserved.** The operations preserve different things: algebra, the Markov property, universality, an effective tensor, selected targets, local structure, low-energy observables, or a new coarse regularity. There is no single "structure" that all of them preserve.
4. **What kind of object the coarse description is.** It can be a quotient, a partition, a semigroup, a limit, a fit, a covering base, a truncation, or a new law. These are different mathematical objects, not different words for the same thing.

### 6.3 Two measured distinctions

**Lumpability is a strong condition.** The lab enumerates 10,000 four-state chains with entries in `{0, 1/2, 1}` and all seven partitions into two blocks: 70,000 pairs. 13,228 pairs are exactly lumpable (18.9%). 8,032 of the 10,000 chains have at least one exact two-block partition, so a typical chain has 1.32 exact partitions out of seven. Exact coarse-graining is not a default. Most coarse-grainings lose the Markov property. The 18.9% is an exact-lumpability fraction for this finite enumeration. It is not a probability about nature, and it is not a like-for-like comparison of the eight operations.

**The renormalisation blocking is many-to-one, but the coupling flow need not be.** For eight Ising spins, decimation keeps four. The 256 fine configurations map to 16 coarse configurations, so every coarse configuration has 16 preimages. The blocking is not invertible. The induced coupling flow `K' = (1/2) ln cosh(2K)` is, however, strictly increasing on the physical domain `K ≥ 0`: the lab finds 3,001 distinct images on a 3,001-point grid, and the inverse of `K' = 0.5` is `K = 0.828727`. So the loose statement "the renormalisation group is a semigroup" is a statement about the blocking, not about this coupling flow. The 1D Ising has one finite fixed point, `K = 0`; the critical point is at infinity; the derivative at `K = 3` is 0.999988, approaching the marginal exponent of the one-dimensional model.

### 6.4 What this means for the framework

`S*` is not a universal coarse-graining criterion. It is a criterion for exact local structure. Most physical coarse-grainings are not `S*`, and that is not a defect of the coarse-graining. The right question is not "is this coarse-graining a fibration?" but "which of the eight operations is this, and what does it preserve?" This is the answer to `Q-33` for the three cases: no physics-domain coarse-graining in the record is a fibration, except the ideal crystal, and that case is a description.

## 7. The three invariances, independently assessed

### 7.1 The nine verdicts

| Case | `S*` | `O` | `G` | Profile | What the profile means |
| --- | --- | --- | --- | --- | --- |
| Crystal, ideal bulk | pass | pass | partial | `1 1 p` | Exact description; formation is a different process |
| Polymer, ideal linear chain | partial | pass | pass | `p 1 1` | Exact in the interior; the chain end is the boundary; `O` and `G` are the same test |
| Bone, hierarchical composite | not applicable | not applicable | partial | `n n p` | No single refinement or composition law in the chosen representation; a multi-operation model is untested |

**Profile legend.** `1` = pass, `0` = fail, `p` = partial, `n` = not applicable, `?` = unknown. The profile is a compact record of the three verdicts, not a score. The five outcomes are defined in `O` §4.1 and `P` §7: pass, fail, partial, not applicable and unknown.

### 7.2 The pattern

The pattern is not a complexity ladder. It is an exactness ladder.

- **The crystal is exact.** A free abelian group action has a quotient with unique lifting. The pass is a theorem about the description, not a measurement of formation.
- **The polymer is exact in the interior and fails at the boundary.** The quotient is a fibration on every edge except the last. One failure per chain, at the terminus. The interior is as exact as the crystal; the end is not.
- **Bone has no single operation to test in the chosen representation.** The levels are different mechanisms. The criteria do not apply under the single-refinement protocol. A multi-operation model is untested, so this is a representation limitation, not a proven property of bone.

`G` is partial in all three cases, for three different reasons: formation (crystal), termination (polymer), level change (bone). `G` is the most permissive criterion in the graph model and the least independent in these cases.

`O` passes only where the composition law is a port law: translation addition for the crystal, the end join for the polymer. It is not applicable where the law changes, as in bone.

### 7.3 The polymer correction, stated exactly

The historical profile `011` is correct as a record of the Phase Three verdicts. Phase Four adds a qualification that the earlier record did not state: the generation rule is the composition law with the monomer fixed for the polymer row, so `O` and `G` share the propagation step and are not independent tests. The informative verdict is `S*` partial, at the chain end. The Phase Three matrix is unchanged. The corrected reading is recorded in `data/phase4-invariances.csv` and in the `generation_is_join_with_monomer` row of the Phase Four lab.

### 7.4 Forward invariance

Every preservation claim in this phase names a property and a transformation, and uses forward invariance: `P(x)` implies `P(Tx)`. The crystal's translation symmetry is preserved by translation. The polymer's repeat unit is preserved by propagation. The bone interface is not preserved by the level change, because there is no single property and no single transformation. No case uses full invariance, and no case needs it. The theorem in `L` §2 is used only where a property and a transformation exist.

## 8. Failures and counterexamples

### 8.1 Seven failure types

| Type | What fails | Example | What it means for the framework |
| --- | --- | --- | --- |
| Boundary | The invariant holds in the interior and fails at the boundary | Chain end; crystal surface; finite assembly | The invariant has a domain; the boundary is part of the description |
| Defect | The ideal structure is interrupted by a topological defect | Vacancy; dislocation; grain boundary; branch point | The failure is local and classified; the defect has its own mathematics |
| Interface | The composition law acts on an interface that the refinement does not preserve | Cross-linked polymer; interior C–H activation | The law must read only the boundary that the refinement preserves |
| Regime | The effective law changes at a threshold | Dilute/semidilute polymer; entanglement; fracture | The fine model is not wrong; it is out of domain |
| Emergence | The coarse level has a property with no fine counterpart | Toughness of bone | Emergence is a different question from preservation |
| Representation | The coarse model is not unique or not exact | Coarse-grained molecular dynamics; homogenisation | The coarse model is a fit or a limit, not a quotient |
| Domain | There is no single refinement or composition law in the chosen representation | Bone | The criteria do not apply under that representation; a multi-operation model is untested |

The types are distinguishable, not exclusive. A row records its primary type; overlaps are expected. X-1 is a defect and a boundary failure. X-7 is emergence and a representation issue. X-10 is a domain and a representation failure.

The taxonomy is a `PROPOSAL`. It is tested on the twelve rows in `data/phase4-counterexamples.csv`, not on a census.

### 8.2 The twelve rows

| Id | System | Type | What breaks |
| --- | --- | --- | --- |
| X-1 | Crystal with a vacancy | defect | Two coarse edges lose a lift; the covering fails at the vacancy |
| X-2 | Crystal with a dislocation | defect | The Burgers circuit does not close; the lattice cannot be continued across the core |
| X-3 | Crystal with a grain boundary | defect | The orientation changes; two edges are mismatched in the 1D model |
| X-4 | Linear polymer chain end | boundary | The terminal node has no outgoing edge; one coarse edge has no lift |
| X-5 | Cross-linked polymer network | interface | The cross-link joins interiors; refinement and composition do not commute |
| X-6 | Semidilute polymer solution | regime | Above the overlap concentration the chains entangle; the dilute law no longer applies |
| X-7 | Bone at fracture | emergence | Toughness is not the toughness of the constituents; it comes from the hierarchy and the interfaces |
| X-8 | Coarse-grained molecular model | representation | The effective potential is not unique and cannot match all properties at once |
| X-9 | Homogenised composite | representation | The effective tensor is a limit, not a quotient of one microstructure |
| X-10 | Quasicrystal | domain | No translational quotient; the diffraction symmetry is non-crystallographic |
| X-11 | Crystal nucleation | regime | The growth rule is kinetic and has a barrier; it is not the translation rule |
| X-12 | Bone hierarchy | domain | No single refinement or composition law exists, so `S*` and `O` are not defined |

### 8.3 What a failure means

A failure that is classified is a condition, not a refutation. A failure that is unclassified is a gap in the framework.

The representation failure is the most important one. It says the framework does not apply under the chosen representation, not that it is false. The bone case is the clearest instance: a hierarchical biological system is real, and its levels are not a single refinement. A multi-operation model is untested. A framework that insisted on one refinement here would be forcing the mathematics onto the system. The record states the limit, and the open question, instead.

The owner's completion standard for Phase Four is met only if the failures are stated with their conditions. This record states seven types and twelve instances, and it names the condition for each one.

## 9. The explanatory architecture update

### 9.1 Ten categories, kept distinct

| Category | What it covers | Where it appears in the cases |
| --- | --- | --- |
| Constituents | What the system is made of | Atoms; monomers; collagen and mineral |
| Composition | How parts are joined, with a law and an interface | Translation addition; chain propagation; interfaces |
| Organisation | How parts are arranged and ranked | Lattice; chain; lamellar hierarchy |
| Interaction | What acts on what | Bonding; propagation; shear transfer |
| Transformation | How a configuration changes | Growth; termination; remodelling |
| Generation | How new structures are produced | Translation rule; propagation; biomineralisation |
| Emergence | What appears at a coarser level | Toughness; collective bundle strength |
| Regulation | What controls the process | Nucleation barrier; cell regulation |
| Observation and measurement | How the system is known | Diffraction; chromatography; microscopy |
| Verification | How a claim is checked | The lab; the cited sources; the checker |

### 9.2 Crosswalk to Framework A, without a merge

| Ten-category item | Framework A foundation or process | Status |
| --- | --- | --- |
| Constituents | Matter | Direct |
| Composition | Integration; Decomposition is its inverse | Direct, but the pair is not separated in A |
| Organisation | Containment | Partial: containment is not arrangement |
| Interaction | Exchange | Direct |
| Transformation | Exchange and Energy | Partial: two foundations cover one category |
| Generation | Generation | Direct |
| Emergence | No dedicated process | **Gap** |
| Regulation | Regulation | Direct |
| Observation and measurement | Observation | Partial: measurement is not separated from observation |
| Verification | No dedicated process | **Gap** |

The crosswalk is an `INFERENCE` and a `PROPOSAL`. It does not add a process to Framework A, a cell to the canonical field, or a foundation to the six. The 42-cell field is unchanged. The historical matrix is unchanged.

### 9.3 Framework B stays separate

Framework B has a principle for Emergence (the tenth) and a principle for Verification (the twelfth). The two gaps in Framework A are covered in Framework B. That is a reason to keep the frameworks separate, not a reason to merge them: each has content the other lacks. Decision `Q-05` is preserved. No crosswalk between A and B is proposed.

### 9.4 What is added, and what is not

**Added.** A correspondence layer: the protocol, the three case records, the eight coarse-graining operations, the seven failure types, and the nine invariance verdicts. The layer is a method and a set of observations. It is not a new framework.

**Not added.** No new process, no new foundation, no new cell, no merged framework, no change to the canonical field, no change to the historical matrix, no change to the committed matrix. The 42 cells still carry their classes; the earlier labs still produce their rows.

Phase Five builds the six-slot record in `Q`. It does not change this crosswalk, the ten categories or Frameworks A and B.

## 10. What Phase Four establishes, and what it does not

### 10.1 Established, with classes

| Finding | Class |
| --- | --- |
| The mapping protocol is usable and was applied to three cases | `PROPOSAL`, tested as a method |
| The ideal crystal bulk is an exact covering; the supercell is a description | `TESTED` in the model; `OBSERVATION` for the crystal |
| The polymer chain end is the exact obstruction; one failure per chain | `TESTED` in the model |
| The polymer row's `O` and `G` are the same operation | `OBSERVATION`; a correction to the interpretation |
| Bone is outside the single-refinement protocol; a multi-operation model is untested | `OBSERVATION` |
| Coarse-graining is a family of at least eight operations | `INFERENCE` from `ESTABLISHED` mathematics |
| Exact coarse-graining is rare: 18.9% of the enumerated pairs | `TESTED` in the model |
| The renormalisation blocking is many-to-one; the 1D coupling flow is invertible on `K ≥ 0` | `ESTABLISHED`; `TESTED` in the model |
| The fibre bundle has an emergence gap of 0.2475 at `n = 100` | `TESTED` in the model |
| The two-level bundle strength is architecture-dependent: consecutive blocks equal the flat bundle, random partitions do not | `TESTED` in the model |
| The Phase Four audit withdrew one universal claim, corrected or narrowed six others, and relabelled four lab rows | `OBSERVATION` |
| Emergence is not a fourth invariance | `INFERENCE` |

### 10.2 Not established

- That the framework is true of nature.
- That any physical process is a fibration beyond the ideal crystal.
- That levels of organisation are refinements.
- That the three cases are a census.
- That the bone toughness is fully explained by the hierarchy.
- That the mapping verdicts are the only possible ones.

### 10.3 Limits

1. **Three cases are a selected sample.** They were chosen for different mechanisms, not for coverage.
2. **The verdicts are judgments.** The reasons are recorded, and another reviewer could grade a mapping differently.
3. **No physical experiment was run.** The science is cited; the mapping is ours.
4. **The lab is a finite model.** The theorems and the counts are about the model, not about fields, cells or bones.
5. **The bone inventory is contested.** Seven levels and twelve levels are both in the literature. The choice is a modelling choice.
6. **The review is internal.** It is not human peer review, and it is not independent scientific replication.

## 11. Open questions and hypotheses

### 11.1 Questions

| Id | Question | Why it matters | Route |
| --- | --- | --- | --- |
| `Q-39` | Is the ideal crystal the only physical system whose refinement is a covering, and is that a fact about crystals or about descriptions? | The one clean physical pass may be a description-level artifact | Test a second free group action: a perfect quasicrystal in a higher-dimensional lattice, or a translationally ordered monolayer |
| `Q-40` | Does any physical coarse-graining satisfy lumpability exactly, or is every coarse-graining an approximation? | If none is exact, the quotient model is not the right model for physical coarse-graining | Search for a measured lumpable partition in a real Markov model, or prove that measurement noise forbids exactness |
| `Q-41` | Is bone's hierarchy a refinement at all, or a sequence of different mechanisms? | This decides whether the framework applies to biological hierarchies | Compare a single-mechanism hierarchy (a crystal polytype) with bone |
| `Q-42` | Is the seven-type failure taxonomy exhaustive? | A framework that cannot state its failure modes is incomplete | Test the taxonomy on a case outside the three, for example a neural or ecological hierarchy |
| `Q-43` | Does the framework need a separate emergence criterion, and what would falsify it? | Emergence is real in bone, and it is not a preservation property | Define a criterion: a property is emergent if it is not derivable from the constituents plus the stated composition law alone |
| `Q-44` | Are the chain end and the crystal surface the same boundary obstruction? | If they are, the boundary failure is one mechanism, not two | Compare the one-dimensional models: a missing outgoing edge in both |
| `Q-45` | What is the physical counterpart of the graph fibre, if any? | The fibre is the object that the covering lifts; if it has no physical meaning, the covering is only a description | Test the crystal's fibre against a physical quantity: the basis, the unit cell, or the orbit |
| `Q-46` | Can the ten categories be mapped to Framework A without adding a process? | The crosswalk has two gaps: emergence and verification | A ruling, or a proof that the gaps are structural |
| `Q-47` | Can a multi-operation model make bone testable? | The bone verdict is a representation limitation; this is the test that would settle it | Build `F6a`/`F6b` for self-assembly, mineralisation, apposition and remodelling, and test each map |
| `Q-48` | How does the bundle strength change under local load sharing? | The random-partition result is for equal load sharing; local load sharing is the next control | Implement local load sharing on a ring and compare flat and two-level bundles |
| `Q-49` | Does the graph covering represent any physical property beyond connectivity? | The crystal pass is a connectivity result; a physical property would make it stronger | Test the covering against a measured property, such as a phonon mode or a diffraction selection rule |

### 11.2 Hypotheses

| Id | Hypothesis | Class | Killed by |
| --- | --- | --- | --- |
| `UF-H19` | Every physical refinement that passes `S*` is a description of a free group action, not a physical process | `HYPOTHESIS` | A physical process that is a non-trivial fibration |
| `UF-H20` | Coarse-graining is exact only when it is a lumpable partition or a homogenisation limit; no other physical coarse-graining is exact | `HYPOTHESIS` | An exact coarse-graining outside those two classes |
| `UF-H21` | Bone's hierarchy is not a refinement; it is a sequence of mechanisms at different scales | `HYPOTHESIS` | A single refinement map that generates the hierarchy |
| `UF-H22` | Emergence is not preservable invariance; it is a new effective law | `HYPOTHESIS` | An emergent property that is also forward invariant under the refinement |
| `UF-H23` | The chain end and the crystal surface are the same boundary obstruction | `HYPOTHESIS` | A structural difference between the two boundary failures |
| `UF-H24` | A multi-operation model with four maps (self-assembly, mineralisation, apposition, remodelling) makes at least one invariance testable on bone | `HYPOTHESIS` | The model has no invariant under any composition of the four maps |

## 12. Files and reproduction

New in Phase Four:

| File | Contents |
| --- | --- |
| `N-phase-four.md` | This record |
| `O-mapping-protocol.md` | The ten fields, five gates and three scales |
| `data/phase4-cases.csv` | Three cases, ten fields each |
| `data/phase4-invariances.csv` | Nine verdicts, with transformation and property |
| `data/phase4-coarsegraining.csv` | Eight operations and what each preserves |
| `data/phase4-counterexamples.csv` | Twelve failures and seven types |
| `lab/phase4_lab.py` | Experiments 14 to 18 |
| `data/phase4-results.csv` | 73 measured rows |
| `P-phase-four-audit.md` | Audit record, findings and corrections |
| `data/phase4-audit.csv` | 18 audit findings, 10 major and 8 minor |
| `lab/phase4_audit.py` | Independent reconstruction, checks A1 to A5 |
| `data/phase4-audit-results.csv` | 41 reproduced rows |

Run from the repository root:

```text
python3 research/unified-fractoid/lab/phase4_lab.py
python3 research/unified-fractoid/lab/phase4_audit.py
python3 research/unified-fractoid/tools/check_unified_fractoid.py
```

The first command rewrites `data/phase4-results.csv` and prints the row count for each experiment. The second rewrites `data/phase4-audit-results.csv` with the independent reproductions and the random-partition distribution. The third checks the register, all four labs, the Phase Three tables, the Phase Four tables, the audit and both new documents. Both Phase Four labs are deterministic and use only the standard library.

## 13. The one sentence to carry forward

The framework's mathematics describes an exact ideal structure well, describes a real chain only in its interior, and does not apply under the single-refinement protocol to a hierarchy built from different mechanisms; whether a multi-operation model applies is open, and that boundary, stated with its conditions, is the Phase Four result.
