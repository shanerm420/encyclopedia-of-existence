# Phase Twelve — Integrated Reconstruction and Explanatory Validation

**Status:** test of the architecture on six real systems, with an explicit decision rule and eight numerical reconstructions.
**Scope:** freeze the architecture, reconstruct six benchmarks, operationalise the level field, compare three explanations per system, run the reconstruction tests, and record the missing capabilities.
**Preserved:** Framework A, Framework B, the six slots, the four core dimensions, the representation schema, the mode family, the four-part level field, the four senses of relation, and every earlier record.
**No commit, no push.**

---

## 1. The question and the answer

Phase Eleven built the vocabulary. Phase Twelve asks whether it can reconstruct and explain real systems.

The answer has four parts.

1. **The architecture reconstructs all six systems, but it does not do so evenly.** Of 78 coverage cells, 63 are filled, 14 are partial and 1 is not applicable. No system needed a new category or a new dimension. The partial cells cluster in two headings: emergence (5 partial) and cross-level interaction (4 partial).
2. **The level field works with three stated conventions.** Of 24 entries, 21 are fixed by the rules alone. Three need a convention: the resource scale for a computational system, the aggregation relation for a population, and the plasma base for the Sun. With the conventions, 24 of 24 are determined.
3. **The integrated explanation is not automatically the best.** It wins in 3 of 6 systems, and only 2 of those wins are clear. In the other 3 the simplest complete explanation wins a tie: the constituent-level reading twice, the system-level reading once. Four of the six verdicts flip with one score change.
4. **The reconstructions succeed where the science is exact, and they are order-of-magnitude where the science is a model.** Eight tests: 3 exact, 3 pass, 2 order-of-magnitude, 0 fail. Four of the eight are independent checks; three are internal consistency checks.

So the architecture is **explanatory for reconstruction and contested for explanation**. That is the honest result, and it is more useful than a uniform pass.

**Class:** `INFERENCE` for the reading; `TESTED` for the counts; `MATHEMATICAL` for the computed numbers.

---

## 2. The frozen architecture

The freeze is `data/phase12-freeze.csv`. It has eight components.

| Id | Component | Guard | Changed |
|---|---|---|---|
| F1 | four core dimensions | `X` §5 | no |
| F2 | representation as a seven-role schema | `W` §8 | no |
| F3 | mode as four semantics | `X` §5 | no |
| F4 | provenance and the six evidence labels | `README` §2 | no |
| F5 | four-part level field | `Y` §8 | no |
| F6 | four senses of relation | `X` §3 | no |
| F7 | operation as rule and as execution | `Y` §11.1 | no |
| F8 | three owner frameworks kept separate | `README` §1 | no |

**0 of 8 changed. 8 of 8 guard phrases are present in their sources.** The lab checks the phrases, so a later edit that removes a frozen claim fails the check.

One distinction the freeze does not remove: a frozen component can be **narrowed**. §12 and §13 record two narrowings. They are stated as corrections, not made silently.

**Class:** `TESTED`.

---

## 3. The six benchmarks

The matrix is `data/phase12-systems.csv`.

| Id | System | Domain | Why it is a benchmark |
|---|---|---|---|
| P1 | hydrogen atom | quantum physics | two constituents and one interaction; an exact solution |
| P2 | water molecule | chemistry | a molecule with a measured geometry and dipole |
| P3 | glycolysis | biology | ten operations, a net yield and feedback |
| P4 | RSA | computing | exact correctness and a stated security assumption |
| P5 | hare and lynx | ecosystem | a measured 9.6-year cycle and a model |
| P6 | the Sun | astronomy | a quantitative structure model and helioseismology |

The set was chosen for the science, not for the fit. Each system has an established description and at least one numerical check. Two of the six, the hydrogen atom and RSA, are cases where a **single level may be enough**. They were included for that reason: a benchmark set that contains only cases where the integrated reading wins would decide the comparison before it starts.

Two choices need a note. The hydrogen atom is the elementary physical benchmark because it is the simplest bound system with an exact solution: two constituents, one interaction, no free parameters. The hare-lynx record is a two-species subsystem of a boreal ecosystem, not the whole ecosystem. It was chosen because it has a measured 206-year series and a model with an invariant.

**Class:** `ESTABLISHED` for the systems; `PROPOSAL` for the selection.

---

## 4. The reconstructions

Each system was reconstructed on the thirteen headings of the directive. The full matrix is `data/phase12-systems.csv`; the coverage is in §9.

What each benchmark shows:

- **P1 hydrogen atom.** The Coulomb model gives the spectrum exactly. The representation is the wavefunction and the energy-level diagram. The weak cells are emergence and cross-level: the spectrum is derived, not emergent, and the classical limit is a separate explanation. This is the case where the constituent reading is complete.
- **P2 water molecule.** The electronic structure fixes the geometry; the geometry fixes the moments of inertia and the dipole. The system-level rule (VSEPR) predicts the angle but does not explain it. This is the case where the bridge is the explanation.
- **P3 glycolysis.** Ten operations give a net yield of two ATP and a feedback loop. Neither the enzyme list nor the pathway diagram alone gives both the yield and the regulation. This is the clearest integrated case.
- **P4 RSA.** Euler's theorem gives correctness in full. The protocol layer describes the use but not the reason decryption works. This is the second case where the constituent reading is complete, and it is also the case where the scale part of the level field is empty.
- **P5 hare and lynx.** The individual rates produce a cycle; the interaction produces the phase lag. The fur record is a measurement, and the model is a model. This is the second clear integrated case.
- **P6 the Sun.** The structure model already takes the microphysics as input. The integrated reading states the bridge but adds no operational content, so the system-level reading wins the tie. This is the case that keeps the comparison honest.

**Class:** `OBSERVATION` for the elements; `INFERENCE` for the reading.

---

## 5. The four-part level field, operationalised

The field is `L = (B, C, S, O)`. Phase Twelve adds four rules and one score.

### 5.1 The rules

| Rule | Statement |
|---|---|
| R1 base | The base is the smallest constituents for which the source model states the composition law. |
| R2 composition | The composition relation is the one the source model uses, from the closed list: parthood, constitution, aggregation, implementation, excitation, operation sequence. |
| R3 scale | The scale is the length, time and energy of the whole, each to one significant figure as a power of ten, in SI units. When no physical scale exists, the record uses a resource scale and says so. |
| R4 organization | The organization is a count of five checks: a boundary, differentiated parts, interfaces, constraints, and a system-level capacity. The score runs from 0 to 5. |

### 5.2 The assignments

The assignments are `data/phase12-levelfield.csv`.

| System | Base | Composition | Scale | Organization |
|---|---|---|---|---|
| P1 hydrogen | proton and electron | constitution | 5.3e-11 m; 1.5e-16 s; 13.6 eV | 3 |
| P2 water | two H and one O | constitution | 9.6e-11 m; 1.0e-14 s; 5.1 eV | 4 |
| P3 glycolysis | glucose and ten enzymes | operation sequence | 1.0e-8 m; 1.0e-3 s; 2 ATP | 5 |
| P4 RSA | two primes and a message | implementation | resource: key size in bits | 4 |
| P5 hare and lynx | individual hares and lynx | aggregation | 1.0e3 m; 1.0 yr; trophic flow | 4 |
| P6 the Sun | protons, electrons, helium nuclei | aggregation | 7.0e8 m; 4.6e9 yr; 3.8e26 W | 5 |

The composition counts are: **constitution 2, aggregation 2, implementation 1, operation sequence 1.** Parthood is used by none of the six. That is a real finding: the ordinary part-whole relation is not the only composition relation, and in this set it is not the most common one.

The organization scores are 3, 4, 5, 4, 4 and 5, with a mean of **4.17**. Only the hydrogen atom scores 3, because it has no interfaces and no system-level capacity beyond its spectrum.

**Hierarchy, abstraction and emergence stay separately identifiable in 6 of 6 systems.** They are columns in the level-field table, not parts of the tuple. That is the owner's qualification, and the record keeps it.

### 5.3 The reproducibility test

The test is `data/phase12-reproducibility.csv`. It has 24 entries: four fields for each of six systems.

- **21 of 24 are fixed by the rules alone.** A second researcher who applies R1 to R4 must reach the same answer.
- **3 of 24 admit two answers** without a convention: the RSA scale, the hare–lynx composition, and the Sun base.
- **With the three conventions stated, 24 of 24 are determined.**

The three conventions are:

1. **Resource scale.** When a system has no physical scale, the scale part holds the resource that the model counts: key size in bits, time steps, or memory.
2. **Aggregation.** A population is aggregated from organisms, not composed of them as a body is composed of parts.
3. **Plasma base.** For a star, the base is the plasma species that the structure model takes as input, not the neutral atoms.

This is **rule determinism, not inter-rater reliability.** The lab checks that the tables follow the rules. It cannot check that two people would. The honest claim is: the rules leave one answer, and the three places where they did not are now named.

**Class:** `TESTED` for the counts; `PROPOSAL` for the rules.

---

## 6. The explanatory comparison and its decision rule

The comparison is `data/phase12-explanations.csv`: six systems, three readings, seven criteria.

### 6.1 The seven criteria

| Criterion | Score 2 | Score 1 | Score 0 |
|---|---|---|---|
| structural completeness | names all constituents and relations | names most | names few |
| mechanistic accuracy | states the actual mechanism | states a rule or a fit | states neither |
| causal coherence | a chain without gaps | one gap | no chain |
| predictive capability | yields a testable number | yields a direction | yields neither |
| emergent-property explanation | accounts for the whole-level property | names it | omits it |
| uncertainty treatment | states assumptions and error | states one | states none |
| reconstructability | the system can be rebuilt from the explanation | partly | not |

**The integrated reading gets no bonus.** The rule is stated before the scores, and the scores are in the table.

### 6.2 The decision rule

1. Total the seven criteria. The maximum is 14.
2. The winner is the highest total.
3. A tie is broken by **simplicity**: constituent, then system, then cross-level. An integrated explanation must earn its extra structure.
4. The **lead** is the winner's total minus the second total.
5. The **exclusive** count is the number of criteria where the winner is strictly above every other reading.
6. The **strength** is clear when the lead is at least 2 and exclusive is at least 1; contested when the lead is at least 1 but exclusive is 0; tie when the lead is 0.

### 6.3 The result

| System | Constituent | System | Cross-level | Winner | Lead | Exclusive | Strength |
|---|---|---|---|---|---|---|---|
| hydrogen atom | 13 | 10 | 13 | constituent | 0 | 0 | tie |
| water molecule | 9 | 12 | 13 | cross-level | 1 | 0 | contested |
| glycolysis | 10 | 11 | 13 | cross-level | 2 | 1 | clear |
| RSA | 13 | 10 | 13 | constituent | 0 | 0 | tie |
| hare and lynx | 9 | 10 | 13 | cross-level | 3 | 2 | clear |
| the Sun | 9 | 13 | 13 | system | 0 | 0 | tie |

The counts are:

- **Constituent wins 2, system wins 1, cross-level wins 3.**
- **Clear 2, contested 1, tie 3, marginal 0.**

The integrated reading wins **half** the systems. It wins clearly where a whole-level property depends on the interaction: the net ATP yield in glycolysis, and the cycle and phase lag in the predator-prey system. It wins contestably for water, because it leads the system reading by one point and does not beat the constituent reading on any single criterion. It does not win where one level is already complete: the hydrogen atom and RSA. And it does not win where the system-level model already contains the microphysics: the Sun.

That is a direct answer to the owner's challenge. **Phase Eleven's 4 of 4 does not survive a stricter rule and a harder benchmark set.**

**Class:** `INFERENCE` for the scores; `TESTED` for the arithmetic.

---

## 7. Sensitivity: how fragile the verdicts are

A verdict that flips with one score change is not a measurement. The lab tests every single-cell and every two-cell change of one point, and records the smallest number that changes the winner.

| System | Smallest change that flips the winner |
|---|---|
| hydrogen atom | 1 |
| water molecule | 1 |
| glycolysis | 2 |
| RSA | 1 |
| hare and lynx | 3, or more |
| the Sun | 1 |

**Four of six verdicts flip with one point.** The two that need more are glycolysis (2) and hare–lynx (more than 2). Those are the two clear integrated wins, so the strongest conclusions are also the most stable ones.

This is the main limit of the phase. The procedure is objective; the inputs are judgements. A different scorer could change the hydrogen verdict with a single mark. The record says so, and the next step is a second scorer, not a stronger claim.

**Class:** `TESTED` for the flip counts; `INFERENCE` for the reading.

---

## 8. Reconstruction and verification

The tests are `data/phase12-reconstruction.csv`. There are eight.

| Id | System | Test | Computed | Reference | Error | Verdict | Independent |
|---|---|---|---|---|---|---|---|
| T1 | hydrogen | Lyman-alpha from the Rydberg formula | 121.5684 nm | 121.56701 nm | 1.2e-5 | exact | yes |
| T2 | water | rotational constant C from the geometry | 9.516 cm-1 | 9.2876 cm-1 | 2.5% | pass | yes |
| T3 | glycolysis | carbon balance and net ATP | 6 C in, 6 C out; 2 ATP | 2 ATP | 0 | exact | no |
| T4 | RSA | encrypt and decrypt one block | 65 to 2790 to 65 | 65 | 0 | exact | no |
| T5 | hare and lynx | conservation of the Lotka-Volterra invariant | drift 8.18e-11 | below 1e-6 | 0 | pass | no |
| T6 | hare and lynx | phase lag, a quarter of the period | 2.368 yr | 1 to 2 yr | 1.18x | order | yes |
| T7 | the Sun | central temperature from the virial theorem | 7.706e6 K | 1.57e7 K | 2.04x | order | partly |
| T8 | the Sun | main-sequence lifetime | 10.36 Gyr | 10 Gyr | 3.6% | pass | yes |

The counts are: **3 exact, 3 pass, 2 order-of-magnitude, 0 fail.** And **4 independent, 3 internal, 1 partly independent.**

The result is that the reconstruction quality follows the science, not the architecture:

- The exact results are identities or exact solutions: the Rydberg formula, the stoichiometry, the RSA round trip.
- The pass results are models with small errors: the water rotational constant (2.5%), the invariant drift, the solar lifetime (3.6%).
- The order-of-magnitude results are crude estimates: the virial temperature is low by a factor 2.04, and the quarter-period lag is high by 1.18.

**A successful reconstruction is not proof that the model describes nature completely.** T3 and T4 are consistency checks: they show that the record is internally correct, not that the world matches it. T5 is a property of the model. Only T1, T2, T6 and T8 compare the reconstruction with an independent measurement.

One test failed to be a prediction: the Lotka-Volterra period of 9.472 years is close to the measured 9.6 years, but the parameters were chosen to be plausible, not fitted. **The agreement is not a prediction.** The structural feature is the quarter-period lag, and that is a genuine prediction of the model's form.

**Class:** `MATHEMATICAL` for the computations; `TESTED` for the verdicts.

---

## 9. Coverage

The matrix is `data/phase12-coverage.csv`: six systems against thirteen headings, **78 cells**.

| Status | Count | Share |
|---|---|---|
| filled | 63 | 0.808 |
| partial | 14 | 0.179 |
| not applicable | 1 | 0.013 |

The partial cells are not spread evenly. By heading:

| Heading | Partial cells |
|---|---|
| emergent | 5 |
| cross_level | 4 |
| possible_states | 3 |
| actual_states | 1 |
| organization | 1 |
| the other eight headings | 0 |

**Emergence and cross-level interaction are the two weak headings.** That is the same gap Phase Ten and Eleven found, now measured on six systems. The single not-applicable cell is the scale of RSA: a computational system has no physical scale.

No system was forced to fill a heading. The hydrogen atom has a partial organization cell because a two-body bound state has no interfaces. The Sun has a partial possible-state cell because its future evolution is a model, not a measured set.

**Class:** `OBSERVATION` for the cells; `INFERENCE` for the statuses.

---

## 10. Missing capabilities

The register is `data/phase12-gaps.csv`. It has seven gaps.

| Id | Gap | Exposed by | Fix type | Smallest fix |
|---|---|---|---|---|
| G1 | quantitative law | glycolysis, the Sun | new field | a law field on the operation slot |
| G2 | probability measure | hare and lynx | new field | a measure on the possible-state entry |
| G3 | lineage and history | glycolysis, hare and lynx | new field | a lineage sub-field in provenance |
| G4 | background and environment | hydrogen, the Sun | new field | an environment field in the header |
| G5 | model-relative base | water, the Sun | no new part | state the base rule |
| G6 | resource scale | RSA | schema extension | a resource scale in the level field |
| G7 | description relation | water, the Sun | new relationship | a relation between two records of one item |

The counts are: **new field 4, new relationship 1, schema extension 1, no new part 1, new dimension 0, new category 0.**

That is the answer to §7 of the directive. The architecture has gaps, and they are **fields, one relationship and one schema extension**, not dimensions or categories. No gap was used as a reason to add a category, and no category was added for one example.

Two of the gaps are worth naming because they change how the architecture is described:

- **G6, the resource scale.** The `S` part of `L = (B, C, S, O)` is not universal. For a computational system the scale is the key size or the running time, not a length. The field survives, but it is not one kind of quantity.
- **G7, the description relation.** The architecture can hold two records of one item, such as water as a quantum system and water as a fluid. It has no field for the relation between them. That is the next structural question, and it is not a new dimension.

**Class:** `INFERENCE`.

---

## 11. Scientific provenance

The register is `data/phase12-sources.csv`. It has **23 sources**.

| Kind | Count |
|---|---|
| theory | 8 |
| measurement | 4 |
| model | 3 |
| review | 5 |
| database | 3 |

Every benchmark has at least three sources. The register separates four things the directive asks to keep apart:

- **Established findings.** The hydrogen spectrum, the water geometry, the glycolytic stoichiometry, Euler's theorem, the fur record, the solar age.
- **Theoretical models.** Lotka–Volterra, the standard solar model. These are models, and they are labelled `model`.
- **Measurements.** The Lyman-alpha line, the water dipole, the fur record, the helioseismic data.
- **Derived quantities.** The virial temperature, the main-sequence lifetime, the rotational constant. These are computed, and the tests label them `MATHEMATICAL`.

Uncertainty is kept where it exists: the Lotka–Volterra parameters are illustrative, the virial temperature is a factor 2 estimate, and the water rotational constant is 2.5% high because the equilibrium geometry is not the effective geometry.

**Class:** `ESTABLISHED` for the sources; `INFERENCE` for the classification.

---

## 12. The scale-invariance result, correctly interpreted

Phase Eleven found that none of eight scale transformations changes the organizational level. The owner's caution is correct, and Phase Twelve narrows the claim.

- **What is established:** the eight named transformations (dimensional analysis, scaling law, fractal similarity, coarse-graining, renormalization, reduction, reconstruction, a scale-dependent property) are operations on scale, description or theory. None of them is an operation on organization.
- **What is not established:** that physical scale and organization are independent in every system. Phase Twelve did not test that, and it found one place where the level field's scale part fails (G6).
- **What Phase Twelve adds:** the scale part is not one kind of quantity. For a physical system it is length, time and energy. For a computational system it is a resource. The field needs that distinction, and it now has it.

So the correct statement is: **none of the eight named transformations is a level transformation.** It is not: **scale and organization are independent everywhere.** The first is a result about operations; the second is a claim about nature, and it is untested.

**Class:** `INFERENCE`.

---

## 13. What Phase Twelve corrects in Phase Eleven

Three corrections, recorded rather than applied silently.

| # | Phase Eleven claim | Phase Twelve correction | Severity |
|---|---|---|---|
| D1 | The cross-level reading is adequate in 4 of 4 systems | Under a stricter rule and six systems, it wins 3 of 6, and 1 of those is contested | major |
| D2 | The four-part level field is the answer | It works with three stated conventions, and the scale part is empty for a computational system | major |
| D3 | Level is a family of six senses, three already covered | Confirmed, and the practice adds two composition relations the earlier set did not name: aggregation and operation sequence | minor |

D1 is the important one. Phase Eleven chose four systems and a lenient rule, and the integrated reading won all four. Phase Twelve chose six systems, two of which were expected to favour a single level, and stated the rule before the scores. The result is 3 of 6.

That is not a contradiction. It is what happens when a judgement is tested with a harder instrument. The record keeps both numbers and the reason for the difference.

**Class:** `INFERENCE`.

---

## 14. What the architecture explains, describes and cannot represent

**It explains, with a numerical check:**

- the hydrogen spectrum (exact),
- the water geometry and its rotational constant (2.5%),
- the glycolytic yield and its regulation (exact stoichiometry),
- the RSA round trip (exact),
- the predator-prey invariant and the phase lag (drift 8e-11; lag 1.18x),
- the solar lifetime (3.6%).

**It describes but does not explain:**

- the Sun's central temperature (a factor 2.04 estimate),
- the water dipole from bond dipoles (a fitted bond moment),
- the ecosystem's stability (the parameters are fitted),
- the origin of the genetic code (outside this phase).

**It cannot currently represent:**

- a rate equation as a field (G1),
- a probability measure on possible states (G2),
- a selective history (G3),
- the environment or bath (G4),
- a resource scale inside the level field (G6, now partly fixed),
- the relation between two descriptions of one item (G7).

**It depends on assumptions:**

- the RSA security claim rests on an unproved hardness assumption,
- the Lotka–Volterra parameters are illustrative,
- the standard solar model assumes the physics it uses,
- the coverage statuses and the seven criteria are judgements.

**It remains experimentally untested:** no physical experiment was run. The numbers are arithmetic on published values, and the comparisons are structured judgements.

---

## 15. Preservation

- **Framework A** (six foundations, seven processes) is unchanged.
- **Framework B** (thirteen principles) is unchanged.
- **The six explanatory slots** are unchanged.
- **The four core dimensions** are unchanged.
- **The representation schema and the mode family** are unchanged.
- **The four-part level field** is unchanged in form; it gains three conventions and one resource-scale clause.
- **The four senses of relation** are unchanged.
- **Operation as rule and as execution** is unchanged.
- **The Phase Nine, Ten and Eleven tables** are unchanged.
- **The Unified Fractoid** stays a proposed synthesis and is not used as evidence.

**Class:** `TESTED` for the freeze; `INFERENCE` for the narrowings.

---

## 16. Limits

1. **The scores are judgements.** The rule is objective; the inputs are not. Four of six verdicts flip with one point.
2. **Six systems are a sample.** Two were chosen because a single level might suffice, which biases the set against the integrated reading. A different six would give different counts.
3. **The coverage statuses are judgements.** A second reader could move a cell from filled to partial.
4. **Three reconstructions are internal checks.** T3, T4 and T5 show that the record is consistent, not that nature matches it.
5. **The Lotka–Volterra period is not a prediction.** The parameters were chosen, not fitted.
6. **The level-field rules are deterministic on this set, not proven.** Three conventions were needed, and a fourth system could need a fourth.
7. **No physical experiment was run.**
8. **One reviewer.**

---

## 17. Registers

Phase Twelve adds **14 concepts**, `C-211` to `C-224`:

| Id | Concept | Class |
|---|---|---|
| C-211 | Reconstruction benchmark | `PROPOSAL` |
| C-212 | Level-field base rule | `PROPOSAL` |
| C-213 | Level-field composition rule | `PROPOSAL` |
| C-214 | Level-field organization score | `PROPOSAL` |
| C-215 | Explanation score | `PROPOSAL` |
| C-216 | Explanation decision rule | `PROPOSAL` |
| C-217 | Verdict strength | `INFERENCE` |
| C-218 | Reconstruction test | `INFERENCE` |
| C-219 | Explanatory coverage | `INFERENCE` |
| C-220 | Missing capability | `INFERENCE` |
| C-221 | Resource scale | `PROPOSAL` |
| C-222 | Description relation | `QUESTION` |
| C-223 | Reconstruction invariant | `ESTABLISHED` |
| C-224 | Quantitative-law field | `PROPOSAL` |

The register now has **224 concepts**.

`G-open-questions.md` adds **14 questions**, `Q-129` to `Q-142`, and **12 hypotheses**, `UF-H89` to `UF-H100`. The agenda extends from 72 to 82.

---

## 18. Laboratory and checker

`lab/phase12_lab.py` runs experiments 73 to 82 and writes `data/phase12-results.csv` with **159 rows**.

The experiments reproduce:

- 8 frozen components, 0 changed, 8 guards present.
- 6 systems; 78 coverage cells; 63 filled, 14 partial, 1 not applicable; the weakest headings are emergence (5) and cross-level (4).
- 6 level-field assignments; constitution 2, aggregation 2, implementation 1, operation sequence 1; organization 3 to 5, mean 4.17.
- 24 reproducibility entries; 21 unique by rule; 3 conventions; 24 with the conventions.
- 18 explanation rows; 7 criteria; constituent 2, system 1, cross-level 3; clear 2, contested 1, tie 3.
- 4 of 6 verdicts flip with one point; glycolysis needs 2; hare–lynx needs more than 2.
- 8 reconstruction tests; exact 3, pass 3, order 2, fail 0; independent 4, internal 3, partly 1.
- 7 gaps; new field 4, new relationship 1, schema extension 1, no new part 1; new dimension 0, new category 0.
- 23 sources; theory 8, measurement 4, model 3, review 5, database 3.

The checker extends to **224 concepts**, **139 files**, and the Phase Twelve guards.

---

## 19. Completion criterion

**Can the architecture reconstruct and explain several genuinely different systems without forcing them into an artificial common structure?**

**Reconstruct: yes, with a measured coverage.** Six systems, 78 cells, 63 filled, 14 partial and 1 not applicable. No system was forced to fill a heading, and no new category or dimension was needed.

**Explain: partly.** The integrated explanation wins 3 of 6, and only 2 of those wins are clear. In the other 3 the simplest complete explanation wins a tie. Four of six verdicts are one point from flipping.

**Where the architecture succeeds:** where the science is exact (the hydrogen spectrum, the RSA round trip, the glycolytic stoichiometry) and where a whole-level property depends on an interaction (the cycle, the net yield).

**Where it needs refinement:** a quantitative-law field, a probability measure, a lineage field, an environment field, a resource scale and a description relation. Seven fixes, none of them a dimension.

**Where established science explains more than the Encyclopedia:** the central temperature of the Sun, the water dipole, the ecosystem's stability and the origin of the genetic code. In each case the science has a model or a measurement that the architecture can record but not derive.

That is the honest state of the project. The architecture is a working explanatory form, not a validated theory. It reconstructs six systems, it fails to beat a single level half the time, and it names its own gaps.

The next step is not more registers. It is a second scorer, fitted parameters for the predator-prey record, and a system that the architecture cannot reconstruct.
