# P. Phase Four independent audit

| Field | Value |
| --- | --- |
| Deliverable | Independent review of the Phase Four record |
| Auditor | Read-only auditor agent, 14 December 2026; author's independent reproduction |
| Scope | Protocol, crystal, polymer, bone, coarse-graining, bundles, renormalisation, citations, classifications |
| Code | `lab/phase4_audit.py` |
| Data | `data/phase4-audit-results.csv`, `data/phase4-audit.csv` |
| Status | AUDIT COMPLETE — corrections applied |
| Limit | The audit is independent of the author, but it is not external scientific peer review |

## 1. What was audited, and how

The auditor read `N-phase-four.md`, `O-mapping-protocol.md`, the four Phase Four data tables, the Phase Four lab and its results, and the earlier `K`, `M`, `README`, `G` and concept register. It ran the Phase Four lab and the checker, and it challenged the protocol, the three cases, the coarse-graining comparison, the bundle and renormalisation models, the citations and the classifications.

The author then re-implemented the five checks from their definitions in `lab/phase4_audit.py`. That file does not import `phase4_lab.py`, so a shared bug in the Phase Four lab cannot hide. The random-partition distribution uses a fixed seed sequence.

The audit did not run a physical experiment. It did not read every primary source in full. It checked that each cited source supports the exact claim attached to it, at the level of the abstract or the stated result.

## 2. Verdict

The core counts reproduce. One headline inference does not.

| Result | Verdict |
| --- | --- |
| Crystal covering, vacancy | Confirmed: 0 ideal failures, 2 at a vacancy, 3 sheets |
| Polymer chain end | Confirmed: 126 of 126 non-empty chains, one terminal failure each |
| Polymer joins | Confirmed: 16,129 of 16,129 end joins; 1,260 of 15,624 interior joins |
| Lumpability | Confirmed: 13,228 of 70,000 pairs, fraction 0.188971 |
| Ising decimation | Confirmed: 16 preimages, inverse 0.828727, tangent identity to 1.1e-16 |
| Flat bundle, n = 100 | Confirmed: 0.2525 |
| Bundle neutrality | **Withdrawn.** Consecutive blocks equal the flat bundle; random partitions do not |
| Bone domain limitation | **Narrowed.** A representation limitation under the single-refinement protocol; a multi-operation model is untested |
| Protocol multi-operation support | **Missing.** Added as `F6a` and `F6b` |
| Five outcomes | **Undefined.** Defined in §7 and in `O` §4.1 |
| Lab statuses | **Corrected.** Definitions and derived identities are no longer labelled `TESTED` |
| Crystal correspondence | **Narrowed.** It is a correspondence of the incidence graph, not of the full crystal |
| Polymer `O`/`G` | **Corrected.** The generation rule is the composition law with a fixed monomer, not the same operation |
| Coarse-graining comparison | **Qualified.** Only lumpability is enumerated; the eight operations are not compared on equivalent domains |
| Toughness citation | **Corrected.** Jäger–Fratzl supports modulus and fracture stress; toughness is cited from Reznikov et al. |

The Phase Four record is audit-clean after the fixes, with the qualifications stated in §4 and §6. The audit found 10 major and 8 minor findings. All are fixed or explicitly dispositioned.

## 3. What survives independent reconstruction

| Check | Independent result | Status |
| --- | --- | --- |
| Crystal, ideal | 0 covering failures; 12 fine nodes, 4 coarse nodes, 3 sheets | Confirmed |
| Crystal, one vacancy | 2 failures on 2 incident coarse edges, in the 1D model | Confirmed |
| Polymer, terminal | 127 chains; 126 non-empty; 126 terminal failures | Confirmed |
| Polymer, end join | 16,129 of 16,129 pairs commute | Confirmed |
| Polymer, interior join | 1,260 of 15,624 pairs commute (8.1%) | Confirmed |
| Lumpability | 10,000 chains, 7 partitions, 70,000 pairs, 13,228 exact, 0.188971 | Confirmed |
| Bundle, flat n = 100 | 0.2525; mean fibre strength 0.5; gap 0.2475 | Confirmed |
| Bundle, consecutive 10 × 10 | 0.2525, equal to flat | Confirmed |
| Bundle, random 10 × 10 | 1,000 partitions: mean 0.218386, min 0.16695, max 0.2725; seed 42 = 0.2415 | **New** |
| Ising, preimages | 16 per coarse configuration for 8 spins | Confirmed |
| Ising, inverse | `K = 0.828727` maps to `K' = 0.5` | Confirmed |
| Ising, tangent map | `tanh(R(R(K))) = tanh(K)^4`; max error 1.110e-16 | Confirmed |
| Ising, flow | 3,001 distinct images; injective on `K ≥ 0`; one finite fixed point at 0 | Confirmed |

The independent reproduction writes 41 rows to `data/phase4-audit-results.csv`.

## 4. Major findings and dispositions

### 4.1 M1: the bundle neutrality claim is false in general

**Location.** `N` §5.4; `README` finding 42; `lab/phase4_lab.py`; `data/concepts.csv` C-92.

**Problem.** The Phase Four lab grouped the 100 fibres into consecutive blocks of ten. That architecture gives a two-level strength of 0.2525, equal to the flat bundle. The record generalised this to "hierarchy alone is neutral under equal load sharing", and the lab recorded `hierarchy_is_automatically_emergent = False`. A random partition of the same 100 fibres does not give 0.2525. Over 1,000 random partitions, the mean is 0.2184 and the range is 0.1670 to 0.2725. The equality is a property of the consecutive architecture, not of hierarchy as such.

**Disposition.** The universal claim is withdrawn. The corrected claim is: "Under equal load sharing, the two-level strength depends on the inner architecture. Consecutive blocks give 0.2525, equal to the flat bundle; random partitions give a mean of 0.2184 and a range of 0.1670 to 0.2725. Hierarchy can lower the strength or leave it unchanged; it does not automatically produce a higher strength." The main lab now records `consecutive_hierarchy_equals_flat` and no universal negative. The audit lab records the random distribution. New concept `C-98`. Checker guards added.

**Class.** `TESTED` in the model.

### 4.2 M2: bone is a representation limitation, not a proven domain limitation

**Location.** `N` §5.3–§5.4, §8.1, §8.3, §10.1; `README` finding 39; `data/phase4-cases.csv` P4-C; `data/phase4-invariances.csv` I4-C1/C2; `data/phase4-counterexamples.csv` X-12.

**Problem.** The record says bone is "outside the domain" of the three criteria. That is true for the chosen single-refinement representation. It is not established that bone has no refinement under any representation. The protocol listed one refinement map, so a system with self-assembly, mineralisation, lamellar apposition and osteonal remodelling could not be entered. The record did not test a multi-operation model.

**Disposition.** The wording is narrowed: "Under the single-refinement protocol, the three criteria are not applicable to the chosen bone representation. A multi-operation model is untested. This is a representation limitation and an open question, not a proven property of bone." The cases and invariance tables carry the qualification. `Q-47` and `UF-H24` record the open test. New concept `C-99`.

**Class.** `OBSERVATION` for the current representation; `OPEN QUESTION` for the multi-operation model.

### 4.3 M3: the protocol cannot record several refinement operations

**Location.** `O` §3 `F6`, §4 `G2`.

**Problem.** `F6` asks for "a map" with one direction and one set of fibres. A system with several interacting operations cannot be entered. The bone case is the direct casualty: it has four mechanisms and no single map, so the protocol has no way to record them except as absent.

**Disposition.** `F6` is expanded to `F6a` (a family of maps, each with its domain and fibres) and `F6b` (their interaction: commutation, composition or incompatibility). A gate `G2b` requires the interaction to be stated when there is more than one operation. A verdict is recorded per operation. New concept `C-96`. `O` §3.1 and §4 are updated.

**Class.** `PROPOSAL`.

### 4.4 M4: four lab rows are assertions, not measurements

**Location.** `lab/phase4_lab.py`; `data/phase4-results.csv`.

**Problem.** Every row carried `status = TESTED`, including rows that were definitions (`same_physical_crystal`, `composition_equals_generation`) or a hard-coded negative (`hierarchy_is_automatically_emergent`, `two_blocks_equal_one_double_block`). A definition cannot be tested, and a hard-coded boolean is not evidence.

**Disposition.** The `record` function takes a status. `same_physical_crystal` is renamed `supercell_is_relabelling` and marked `DEFINITION`. `composition_equals_generation` is renamed `generation_is_join_with_monomer` and marked `DEFINITION`. `hierarchy_is_automatically_emergent` is removed. `two_blocks_equal_one_double_block` is replaced by the derived identity `tanh(R(R(K))) = tanh(K)^4`, marked `DERIVED`, with a maximum error of 1.110e-16. The checker asserts the statuses.

**Class.** `OBSERVATION` about the record; the identities are `ESTABLISHED` mathematics or definitions.

### 4.5 M5: the seven failure types are not mutually exclusive

**Location.** `N` §8.1; `data/phase4-counterexamples.csv`.

**Problem.** X-1 and X-3 are defects and also boundary failures. X-7 is emergence and also a representation issue. X-10 is a domain failure and also a representation failure. The table forces one type per row and does not say that the types overlap.

**Disposition.** A `secondary_type` column is added. The rule is stated: a row records its primary type; overlaps are expected; the types are distinguishable, not exclusive. The seven types remain.

**Class.** `PROPOSAL`.

### 4.6 M6: the five outcomes are undefined

**Location.** `N` §7.1, §8; `O` §4; the Phase Four tables.

**Problem.** The tables use `pass`, `partial` and `not_applicable`. `fail` is used only in Phase Three. `unknown` is unused. The record does not define the five outcomes, and it does not separate the outcome axis from the failure-type axis. The profile `n n p` has no legend.

**Disposition.** The five outcomes are defined in §7 and in `O` §4.1: pass, fail, partial, not applicable, unknown. The outcome is the verdict; the failure type is the reason. The profile legend is added: `1` pass, `0` fail, `p` partial, `n` not applicable, `?` unknown. No Phase Four row needs `unknown`; the protocol's `INCOMPLETE` gate covers an ungradable mapping. New concept `C-97`.

**Class.** `PROPOSAL`.

### 4.7 M7: the crystal covering is a claim about the incidence graph

**Location.** `N` §3.3; `README` finding 34; `data/phase4-cases.csv` P4-A; `data/phase4-counterexamples.csv` X-1, X-2.

**Problem.** The record says the ideal lattice "supports a strong mathematical correspondence" and that the strong pass is "exact". The graph model represents atoms and bonds. It does not represent geometry, forces, the Burgers vector, the strain field or electronic structure. The claim is true for the incidence graph, not for the full crystal. X-1 also says "two coarse edges" without the 1D qualifier.

**Disposition.** The text says: "The incidence graph of the ideal lattice is a covering of the coarse incidence graph. The pass is a correspondence of connectivity, not of the full crystal. The dislocation's Burgers vector and strain field are outside the graph model." X-1's scope says "in the one-dimensional model". New concept `C-100`.

**Class.** `OBSERVATION` for the mapping; `ESTABLISHED` for the crystallography.

### 4.8 M8: the polymer `O`/`G` claim is imprecise

**Location.** `N` §4.2, §4.3, §7.3; `README` finding 37; `lab/phase4_lab.py`.

**Problem.** The record says the composition law and the generation rule are "the same operation". The composition law is binary (`join(w, v) = w + v`); the generation rule is unary (`R(w) = w + "A"`). They are not the same operation. The generation rule is the composition law with the monomer `A` fixed.

**Disposition.** The corrected claim: "The generation rule is the composition law with the monomer `A` fixed, so the `O` and `G` tests are not independent for the propagation step." The historical `011` stands as a record; the qualification is explicit. The lab metric is renamed and marked `DEFINITION`.

**Class.** `OBSERVATION`.

### 4.9 M9: the coarse-graining operations are not compared on equivalent domains

**Location.** `N` §6.1–§6.3; `data/phase4-coarsegraining.csv`; `README` finding 43.

**Problem.** The table lists eight operations, but only lumpability is enumerated. The others are a theorem, a limit, a model, a fit, a truncation or an inference. The 18.9% is an exact-lumpability fraction for this finite enumeration. It is not a probability about nature, and it is not a like-for-like comparison of the eight operations.

**Disposition.** A `basis` column is added: `theorem`, `enumerated`, `model`, `limit`, `fit`, `truncation`, `inference`. The text states both limits. The finding is "at least eight distinguished operations", not "eight operations of equal status".

**Class.** `INFERENCE` from `ESTABLISHED` mathematics; the lumpability count is `TESTED`.

### 4.10 M10: the toughness citation is misplaced

**Location.** `N` §5.4; `data/concepts.csv` C-90/C-91; `README` finding 41.

**Problem.** Jäger and Fratzl 2000 supports an increase in elastic modulus and fracture stress with mineral content. It does not directly measure toughness. The toughness claim needs a source that addresses toughness.

**Disposition.** The text cites Reznikov et al. 2018 for the hierarchical assembly and toughness, and cites Jäger–Fratzl for the staggered modulus and fracture-stress model. C-90 and C-91 are updated. The bundle model remains a control, not a model of bone.

**Class.** `ESTABLISHED` for the material science; `OBSERVATION` for the mapping.

## 5. Minor findings and dispositions

| Id | Location | Problem | Disposition |
| --- | --- | --- | --- |
| m1 | `N` §5, `P4-C` | "about 12" levels | Changed to "up to 12" |
| m2 | `X-1` | "two coarse edges" without the 1D qualifier | Added "in the one-dimensional model" |
| m3 | `N` §7.1, `P4-C` | `n n p` has no legend | Legend added: `1` pass, `0` fail, `p` partial, `n` not applicable, `?` unknown |
| m4 | `README` finding 43 | "eight operations"; `N` says "at least eight" | Aligned on "at least eight distinguished operations" |
| m5 | checker | It asserts values but not statuses | Status checks added for `DEFINITION` and `DERIVED` |
| m6 | `data/phase4-counterexamples.csv` | Six rows are classed `ESTABLISHED` although the mapping verdict is an observation | Added a `science` column; the verdict class is `OBSERVATION` for all rows |
| m7 | `N` §3.3 | "the strong pass is exact" without the graph qualifier | Narrowed to the incidence graph |
| m8 | checker | It does not guard the random-partition counterexample, the multi-operation gap, the five outcomes or the bone qualification | Guards added in §12 |

## 6. Corrected, narrowed and withdrawn claims

| Claim | From | To | Class |
| --- | --- | --- | --- |
| Hierarchy is neutral | "Hierarchy alone is neutral under equal load sharing" | "The two-level strength depends on the inner architecture: consecutive blocks give 0.2525, random partitions give a mean of 0.2184 and a range of 0.1670 to 0.2725" | `TESTED` |
| Bone domain | "Bone is outside the domain of the three criteria" | "Bone is outside the single-refinement protocol; a multi-operation model is untested; this is a representation limitation" | `OBSERVATION` |
| Crystal correspondence | "The ideal lattice supports a strong mathematical correspondence" | "The incidence graph of the ideal lattice is a covering of the coarse incidence graph; the full crystal is not represented" | `OBSERVATION` |
| Polymer `O`/`G` | "The composition law and the generation rule are the same operation" | "The generation rule is the composition law with the monomer fixed; the two tests are not independent" | `OBSERVATION` |
| Coarse-graining | "Eight operations" | "At least eight distinguished operations, not compared on equivalent domains" | `INFERENCE` |
| Toughness | Jäger–Fratzl as the toughness source | Reznikov et al. for toughness; Jäger–Fratzl for modulus and fracture stress | `ESTABLISHED` |
| Levels | "about 12" | "up to 12" | `ESTABLISHED` |

**Withdrawn.** The general claim "hierarchy alone is neutral under equal load sharing" and the general negative "hierarchy is not automatically emergent". They are replaced by the architecture-dependent result. The corrected result still supports the owner's point: hierarchy is not proof of emergence. It does not support a universal negative.

## 7. The five outcomes

The outcome is the verdict of a test. The failure type is the reason a test fails or is not applicable. The two axes are separate.

| Outcome | Definition | Phase Four use |
| --- | --- | --- |
| **Pass** | The criterion is satisfied | Crystal bulk `S*` and `O`; polymer end join; crystal translation |
| **Fail** | The criterion applies and is violated | Not used in Phase Four; used in Phase Three |
| **Partial** | Only some conditions are satisfied | Crystal `G`; polymer `S*`; bone `G` |
| **Not applicable** | The required mathematical structure is absent | Bone `S*` and `O` under the single-refinement representation |
| **Unknown** | The evidence is insufficient to decide | Not used; the protocol's `INCOMPLETE` gate covers an ungradable mapping |

The five outcomes must not be collapsed. A `fail` is evidence against a criterion. A `not applicable` is a statement that the criterion has no domain here. An `unknown` is a statement about the evidence. The Phase Four tables use `pass`, `partial` and `not_applicable`; the Phase Three tables use `pass`, `partial` and `fail`; neither needs `unknown` for the rows it contains.

## 8. Citation verification

| Source | Claim attached | Verdict |
| --- | --- | --- |
| Weiner and Wagner, Annu. Rev. Mater. Sci. 28 (1998) 271–298 | Bone has up to 7 hierarchical levels | Confirmed |
| Reznikov et al., Science 360 (2018) eaao2189 | Up to 12 levels; hierarchical assembly and toughness | Confirmed at abstract level |
| Jäger and Fratzl, Biophys. J. 79 (2000) 1737–1746 | Staggered platelet model; modulus and fracture stress increase with mineral | Confirmed; does not directly measure toughness |
| Daniels, Proc. R. Soc. A 183 (1945) 405 | Equal-load-sharing fibre bundle strength | Confirmed |
| Kemeny and Snell, Finite Markov Chains (1960), Theorem 6.3.2 | Exact lumpability condition | Confirmed |
| Johnson, Head-Gordon and Louis, J. Chem. Phys. 126 (2007) 144509 | Representability problem for coarse-grained potentials | Confirmed |
| Bensoussan, Lions and Papanicolaou, Asymptotic Analysis for Periodic Structures (1978) | Homogenisation limit | Confirmed |
| International Tables for Crystallography, Vol. A (2016) | 14 Bravais lattices; 230 space groups | Established; cited in `V-06` |
| Goldenfeld, Lectures on Phase Transitions and the Renormalization Group (1992) | 1D Ising decimation recursion | Standard; recommended for `N` §6.3 |

No citation was found to support a claim it does not make. The toughness claim needed a second source, which is now supplied.

## 9. Unresolved issues

| Id | Question | Why it matters |
| --- | --- | --- |
| `Q-47` | Can a multi-operation model make bone testable? | The bone verdict is a representation limitation; this is the test that would settle it |
| `Q-48` | How does the bundle strength change under local load sharing? | The random-partition result is for equal load sharing; local load sharing is the next control |
| `Q-49` | Does the graph covering represent any physical property beyond connectivity? | The crystal pass is a connectivity result; a physical property would make it stronger |

| Id | Hypothesis | Killed by |
| --- | --- | --- |
| `UF-H24` | A multi-operation model with four maps (self-assembly, mineralisation, apposition, remodelling) makes at least one invariance testable on bone | The model has no invariant under any composition of the four maps |

## 10. Register changes

Five concepts are added, for a total of 100.

| Id | Term | Class | Status |
| --- | --- | --- | --- |
| `C-96` | Multi-operation refinement | `PROPOSAL` | `PROPOSED` |
| `C-97` | Outcome classification (five outcomes) | `PROPOSAL` | `PROPOSED` |
| `C-98` | Architecture-dependent bundle strength | `PROPOSAL` | `TESTED` |
| `C-99` | Representation limitation | `PROPOSAL` | `PROPOSED` |
| `C-100` | Incidence-graph correspondence | `PROPOSAL` | `PROPOSED` |

`C-88` (failure taxonomy), `C-90` (bone hierarchy), `C-91` (staggered platelet model) and `C-92` (fibre bundle model) are revised. No concept is deleted.

## 11. What the audit does not establish

1. **It is an internal audit.** The auditor is independent of the author, and the author reproduced the counts in a separate script. It is not external scientific peer review.
2. **No physical experiment was run.** The material science is cited; the mappings are ours.
3. **The random-partition distribution is a model result.** It shows that the equality is architecture-specific. It does not measure a real material.
4. **The multi-operation bone model is untested.** The narrowed wording is a statement about the current representation, not a solution.
5. **The citations were checked at the abstract or stated-result level.** A full primary-literature review is still open.
6. **The audit does not settle whether the graph covering represents a physical property.** That is `Q-49`.

## 12. Guards added to the checker

- The register has 100 rows, `C-01` to `C-100`, and `C-96` to `C-100` carry their expected statuses.
- The Phase Four lab records `DEFINITION` for `supercell_is_relabelling` and `generation_is_join_with_monomer`, and `DERIVED` for the tangent identity.
- The universal negative `hierarchy_is_automatically_emergent` is absent.
- The audit lab reproduces the 70,000 pairs, 13,228 exact, the flat 0.2525, the consecutive 0.2525 and the random distribution (mean 0.218386, min 0.16695, max 0.2725).
- The Phase Four record contains "incidence graph", "representation limitation", "architecture-dependent", "multi-operation" and "five outcomes".
- The protocol contains `F6a`, `F6b` and the five outcomes.
- The cases table has a `limitation` column; the counterexample table has `secondary_type` and `science`; the coarse-graining table has `basis`.
- The open-questions file contains `Q-47` to `Q-49` and `UF-H24`.

## 13. Reproduction

```text
python3 research/unified-fractoid/lab/phase4_audit.py
python3 research/unified-fractoid/lab/phase4_lab.py
python3 research/unified-fractoid/tools/check_unified_fractoid.py
```

The audit lab writes 41 rows to `data/phase4-audit-results.csv`. The Phase Four lab writes 73 rows to `data/phase4-results.csv`. The checker asserts both.

## 14. The one sentence to carry forward

The audit confirmed the Phase Four counts, withdrew one universal claim, corrected or narrowed six others, and turned the strongest negative result into a testable question about representation.
