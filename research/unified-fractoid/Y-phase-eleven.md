# Phase Eleven — Levels, Scales and Emergent Organization

**Status:** independent test of the candidate level dimension and of the two Phase Ten repairs.
**Scope:** separate the senses of level, re-examine emergence, register the cross-level relations, reconstruct nine systems, test the scale transformations, evaluate the candidate dimension, and compare explanations.
**Preserved:** Framework A, Framework B, the six slots, the four core dimensions, the representation schema, the mode family, every earlier record and table.
**No commit, no push.**

---

## 1. The question and the answer

Phase Ten left level as a candidate. Phase Eleven asks the harder question: is level one dimension, a family of relationships, or several distinct concepts?

The answer has three parts.

1. **Level is a family of six senses, not one dimension.** Two are orderings. One is a magnitude. One is a directed relation. One belongs to descriptions. One is an explanatory claim. Only one sense is one-place; the other five need a base, a relator or a description.
2. **Three of the six senses are already in the architecture.** Mereological depth is derived from parthood. Hierarchical level is `R17` regulation and `P4` dependence. Abstraction level is the `D4` representation schema. So level adds no seventh axis.
3. **Two senses add a value, and one adds a claim.** Physical scale adds a magnitude. Organizational level adds a relation with a base. Emergence adds an explanatory claim. None of the three is a dimension value of the kind the four core dimensions are.

So **level is not an independent dimension**. The Encyclopedia needs a **four-part level field**, not a seventh axis. The four parts are: the base, the composition relation, the scale, and the organization.

**Class:** `INFERENCE`. The tables are readings of published work and of the project's own records.

---

## 2. Method and what counts as a test

Phase Ten could pass by checking a table against a source. Level cannot be tested that way, because the word covers several things. Phase Eleven uses three tests.

1. **A witness family.** Fourteen cases are scored on all six senses, from 0 to 3. The test asks whether any two senses give the same ordering. Two senses are separable when one pair of cases has the same value on one sense and different values on the other. Six senses give **15 pairs**.
2. **A discordance count.** For the two orderings, the test counts the case pairs where one ordering rises and the other falls. A monotone map cannot remove a discordance.
3. **A transformation test.** Each of the eight standard scale operations is checked against the organizational level of the system it acts on.

The witness table is `data/phase11-witnesses.csv`. The scores are judgements, not measurements. A different reader could move one case by one rank. The separation result is robust to one such move, because each separating pair has a witness.

---

## 3. The six senses of level

The table is `data/phase11-levels.csv`.

| Id | Sense | Question | Scale type | One place | Derived | Adds | Verdict |
|---|---|---|---|---|---|---|---|
| L1 | Physical scale | How large, long, massive or energetic is it? | ratio | yes | no | a magnitude | keep separate |
| L2 | Mereological level | How many composition steps from a chosen base? | partial order | no | parthood and a base | nothing | derive |
| L3 | Organizational level | Is it an organized system whose parts are organized systems? | partial order | no | no | organization | keep as a relation |
| L4 | Hierarchical level | Which item constrains or controls which? | directed graph | no | `R17`, `P4` | nothing | relation register |
| L5 | Abstraction level | How much detail does this description keep? | ordinal | no | `D4` | nothing | representation schema |
| L6 | Emergent level | Does the whole have a property the parts lack? | predicate | no | `P5` and novelty | a claim | explanatory claim |

The counts are:

- **6 senses.**
- **1 one-place sense** (physical scale). Five are two-place or three-place.
- **4 derived senses.** Only organizational level is not derived from an existing relation or schema.
- **Adds a value: 2** (scale, organization). **Adds nothing: 3** (mereological, hierarchical, abstraction). **Adds a claim: 1** (emergence).
- **Scale types:** ratio 1, partial order 2, directed graph 1, ordinal 1, predicate 1.

The important difference is structural, not numerical. The four core dimensions of Phase Nine are one-place: a category, a role, a dynamic status and a provenance are values of a single item or a single claim. Level is not. You cannot say that a hydrogen atom is at level 2 without naming the base and the composition relation. A cell and a sand heap can have the same composition depth and different organization. A general and a private have the same size and different rank.

This is why a single "level" field fails. It must choose one of the six senses, and whichever it chooses, it loses the other five.

---

## 4. The separation test

The witness family has **14 cases**: a free electron, a hydrogen atom, a water molecule, a protein, a ribosome, a bacterium, a whale, an ant colony, an ecosystem, a bureaucracy, a computer program, the group `Z/2`, a sand heap and a crystal.

Every sense takes at least three distinct values, so no sense is constant: physical scale 5, mereological depth 7, organizational level 5, hierarchical level 4, abstraction level 4, emergence 3.

**All 15 pairs separate.** Each pair has a case with the same value on one sense and a different value on the other. The sharpest witnesses are:

| Pair | Witness | Why it separates |
|---|---|---|
| scale vs organization | bacterium and sand heap | both at one length bin; organism versus heap |
| composition vs organization | crystal and sand heap | both at depth 3; lattice order versus no order |
| organization vs hierarchy | ecosystem and ant colony | both at organization 4; no controller versus one |
| abstraction vs emergence | bureaucracy and ribosome | both at abstraction 1; one weak claim, one strong |
| composition vs emergence | protein and ribosome | both at depth 3; one weak claim, one strong |
| scale vs composition | bacterium and sand heap | both at one length bin; depth 4 versus 3 |

The two orderings are not the same ordering. Across the 14 cases, **67 pairs are comparable** on both, **5 are discordant** and 62 are concordant. A monotone map cannot remove a discordance, so no single rank reproduces both.

The correlation is real, and the record states it. Composition depth and organization rise together in most of the family. The two are **not independent in practice**; they are **not identical in principle**. Five strict inversions are enough to show that one field cannot carry both. The clearest inversion is the computer program: depth 2, organization 3. The clearest is the sand heap: depth 3, organization 0.

A single level field also has to choose a rank. The mereological rank and the organizational rank differ in **11 of 14 cases**. The three agreements are the electron, the hydrogen atom and the ribosome.

**Class:** `TESTED` over the witness family; `INFERENCE` for the reading.

---

## 5. Emergence re-examined

The table is `data/phase11-emergence.csv`. It has ten candidates.

| Slot | Count | Items |
|---|---|---|
| process | 4 | collective behaviour, nonlinear interaction, self-organization, phase transition |
| explanation | 2 | weak emergence, explanatory irreducibility |
| property | 1 | novel property |
| organization | 1 | functional organization |
| computation | 1 | computational irreducibility |
| metaphysics | 1 | strong emergence |
| **entity category** | **0** | none |

The verdicts are: necessary 1, mechanism 4, role 1, adopted 2, rejected 1, separate 1.

The result is that **emergence is a combination, not a kind.**

- **Novel property is the necessary condition.** A property of the whole that no part has. It is not sufficient: a heap has a weight that no grain has, and a heap is not emergent.
- **Four mechanisms can produce novelty.** Collective behaviour, nonlinear interaction, self-organization and a phase transition. Each is established. None is a criterion, because each occurs in systems that no one calls emergent.
- **Functional organization is an explanatory role.** It says what the arrangement does. It is a teleological reading, not a mark of emergence.
- **Weak emergence and explanatory irreducibility are the two adopted claims.** Weak emergence says that the macro state is derivable only by simulation. Explanatory irreducibility says that the macro explanation cannot be replaced without loss. Phase Eight supports the second with 0 of 30 explanatory equivalences.
- **Strong emergence is rejected as a working claim.** No test separates it from weak emergence, and no established instance exists. It stays in the register as a hypothesis.
- **Computational irreducibility is separate.** It is a claim about a class of computations, and it is not the same as emergence.

**Complexity is not a candidate.** It is a feature of several mechanisms. The table tests the mechanisms and not the complexity, because complexity alone is a description and not a criterion.

So emergence is not an entity category. Its bearer is a property, its content is relational, its mechanisms are processes, its function reading is an organization role, and its test is an explanatory claim. The relation is between the property set of the whole and the property set of the parts. The claim is that the dependence fails in a stated way.

**Class:** `ESTABLISHED` for the mechanisms; `INFERENCE` for the classification.

---

## 6. Cross-level relations

The register is `data/phase11-crosslevel.csv`. It has eleven candidates.

| Direction | Count | Relations |
|---|---|---|
| up | 4 | composition, constitution, realization, upward influence |
| down | 2 | constraint, downward influence |
| both | 1 | feedback |
| not directed | 4 | instantiation, dependence, causation, cross-scale interaction |

**Nine of the eleven are cross-level.** Two are not:

- **Instantiation** relates a particular to a type. That is a member-class relation, not a vertical one. It appears on every list of levels and it does not belong there.
- **Cross-scale interaction** relates a process at one scale to a quantity at another. That is a scale relation, not a level relation. It belongs with §9.

Each relation has a condition. Composition needs an arrangement. Constitution needs a difference of kind and a non-identity. Realization needs a causal role. Dependence needs a determinant. Constraint needs a restriction of possible states. Downward influence needs a mechanism: a boundary condition, a selection, or a control. Feedback needs a closed loop.

Only one relation is contested: **realization**. The relation is established; the theory of what realizes what is not. The record keeps the relation and marks the theory.

**Downward influence is established for mechanisms and a hypothesis for strong downward causation.** A whole can change the boundary conditions of its parts, select among them, or control them. That is ordinary. A whole that causes a part to move without any such mechanism is the strong claim, and no established case exists.

**Class:** `ESTABLISHED` for the relations; `INFERENCE` for the placement.

---

## 7. Nine systems, five chains

The matrix is `data/phase11-systems.csv`. It has nine domains.

| Chain | Systems | Count |
|---|---|---|
| physical | fields and particles; hadrons, nuclei and atoms; molecules and macromolecules | 3 |
| biological | DNA and cells; tissues, organs and organisms; populations and ecosystems | 3 |
| planetary | geological and planetary systems | 1 |
| stellar | stars and galaxies | 1 |
| computational | computing and information systems | 1 |

**There are five chains and four chain starts.** The continuous composition series is the five systems from hadrons to ecosystems. The four starts are the fields, the planetary systems, the stellar systems and the computers.

Composition is different in each start:

- **field-excitation, 1:** a particle is an excitation of a field. It is not made of the field the way a nucleus is made of nucleons.
- **parthood, 7:** the ordinary composition relation.
- **implementation, 1:** a program is implemented in physical parts. It is not composed of them in the parthood sense.

So the nine-domain ladder is not one ladder. It branches at the bottom, where fields are not parts; it branches at the top, where computation is implemented and not composed; and the planetary and stellar chains share atomic constituents with the biological chain without continuing it.

Three further features break the linear reading.

- **Convergence.** An ecosystem has abiotic constituents, so the biological and the physical chains meet in one system.
- **Overlap.** One item sits in more than one chain. An organism is in the biological chain, and its atoms are in the physical chain.
- **Feedback.** The cross-level register carries it as `X10`. An ecosystem is the clearest case: the whole changes the selection on its parts.

The organization is a separate matter again. The composition series is continuous from hadrons to ecosystems, but the organization is not: a cell is not a large molecule, and an organism is not a large cell. **Composition is continuous; organization is not.** That is the second reason one field cannot carry both.

**Class:** `OBSERVATION` for the constituents and the scales; `INFERENCE` for the chain reading.

---

## 8. The candidate dimension

The evaluation is `data/phase11-dimension.csv`. It has eight candidates.

| Verdict | Count | Candidates |
|---|---|---|
| reject | 1 | one level dimension (micro, meso, macro) |
| adopt as a proposal | 1 | the four-part level field |
| keep separate | 2 | physical scale, organizational level |
| fold into an existing part | 4 | mereological depth, hierarchy, abstraction, emergence |

**The one-dimension candidate is rejected** for three reasons. It conflates six senses. It gives 1 field where the data need at least 4. And its meaning changes most across domains: organization means something different in a cell, an ecosystem, a program and a proof.

**The four-part field is adopted as a proposal.** The four parts are:

1. **Base.** The constituents or the lowest items that the description counts.
2. **Composition.** The relation that builds the whole: parthood, constitution, implementation or excitation.
3. **Scale.** The magnitude, with units, on each axis that matters.
4. **Organization.** The arrangement, the interfaces and the constraints, with a statement of whether the parts are themselves organized.

A record that fills the four parts cannot confuse size with composition, or composition with organization. A record that fills one field can.

The counts for the six senses are: **2 add a value, 3 are already covered, 1 adds a claim.** So level does not add a new axis. It adds a structured field and a rule: **never use the word level without naming the sense.**

**Class:** `PROPOSAL` for the field; `INFERENCE` for the rejection.

---

## 9. Scale invariance and transformation

The tests are `data/phase11-scaling.csv`. It has eight transformations: dimensional analysis, similarity and scaling law, fractal self-similarity, coarse-graining, renormalization, reduction, reconstruction and a scale-dependent property.

**None of the eight changes the organizational level of the system.** All eight preserve it. What they change is different:

| What changes | Count | Transformations |
|---|---|---|
| scale | 3 | scaling law, fractal similarity, renormalization |
| description | 2 | coarse-graining, reconstruction |
| theory | 2 | dimensional analysis, reduction |
| property | 1 | scale-dependent property |

That is the decisive separation for the owner's §6. A scale transformation is not a level transformation. Coarse-graining a lattice does not move the system to a new level; it gives a coarser description of the same system. Renormalization changes the scale and keeps the organization.

The computed numbers are:

- **Koch curve.** The dimension is `log 4 / log 3 = 1.2619`. The topological dimension is 1. The gap is 0.2619. This is a fractal in Mandelbrot's sense.
- **Shkuratov's fractoid is the opposite case.** It is defined by the equality of the two dimensions. Phase Eleven does not use either as evidence about nature. The contrast shows that "self-similar" names two different mathematical situations.
- **Reynolds number.** At a fixed density and viscosity, a bacterium at 30 µm/s has `Re = 3e-5`; a whale at 10 m/s has `Re = 2e8`. The range is **12.82 orders of magnitude**, at one organizational level.
- **Kleiber's law.** Over a mouse to an elephant, the mass ratio is `2.5e5`. The 3/4 exponent predicts `1.118e4`; the surface 2/3 exponent predicts `3969`. The two predictions differ by a factor of **2.817**. The exponent is an empirical result, not a level.
- **Blocking.** Eight spins to four blocks gives **16 preimages** for every coarse configuration and loses **4 bits**.

The same organizational level spans 12.82 orders of Reynolds number, and the same scale can hold a crystal and a sand heap. Size and organization are separate.

**The Unified Fractoid is not evidence here.** It stays a proposed synthesis. The Koch curve is a mathematical example of exact self-similarity. It is not evidence that a physical system is self-similar, and it is not evidence for the Fractoid.

**Class:** `ESTABLISHED` for the mathematics; `TESTED` for the counts; `INFERENCE` for the separation.

---

## 10. Explanatory adequacy

The comparison is `data/phase11-explanatory.csv`. It has four systems and three readings: 12 cells.

| Reading | Adequate | Count |
|---|---|---|
| constituent | 0 | 4 |
| system | 0 | 4 |
| cross-level | 4 | 4 |

**The cross-level reading is adequate in 4 of 4 systems. Neither single-level reading is adequate in 0 of 8.**

The four systems are an ideal gas, an enzyme, an ecosystem and a sorting algorithm. In each one:

- The **constituent** reading explains the parts and leaves out the aggregate law, the function or the stability.
- The **system** reading explains the aggregate and leaves out the mechanism. It is often predictive. The ideal-gas law predicts without explaining why it holds.
- The **cross-level** reading adds the bridge: a derivation from the constituents, or a mechanism that produces the aggregate. It is the only reading that answers both questions.

Prediction is wider than explanation. **8 of 12 cells are predictive and 4 are partial.** Only 4 are adequate. The ideal-gas law and the ecosystem model predict well and explain little. The molecular simulation explains and predicts badly at the aggregate.

So **predictive success is not explanatory completeness**. The cross-level model is more complete than either single level, and it is still not complete: it needs both descriptions and a mapping, and it inherits the limits of both. The ecosystem cross-level reading is adequate for its stated question and not predictive outside its range.

**Class:** `OBSERVATION` for the systems; `INFERENCE` for the comparison.

---

## 11. The two Phase Ten repairs

### 11.1 Operation is two readings, not one

The owner's first objection was correct. "Operation" has two ontological readings. The table is `data/phase11-operations.csv`; it has six readings.

| Reading | Category | Temporal | Count |
|---|---|---|---|
| mathematical operation | abstract | atemporal | 3 |
| abstract computational operation | abstract | atemporal | |
| transformation rule | abstract | atemporal | |
| execution of an operation | occurrent | located in time | 2 |
| biological operation | occurrent | located in time | |
| measurement procedure | mixed | the procedure is atemporal; the measurement is located | 1 |

**Operation-as-rule is an abstract item.** It has no location in time. Many executions can instantiate one rule, and the rule is the same rule in each. Addition, a Turing machine table and a rewrite schema are of this kind.

**Operation-as-execution is an occurrent.** One run, one transcription, one measurement. It is located in time and it has a record.

The Phase Ten depth-three claim (`entity > occurrent > process > operation`) holds for **O4 and O6 only**. It does not hold for **O1, O2, O3 and O5**. For those, operation is not a species of process, because it is not an occurrent at all.

The architecture keeps both readings and records which one a claim uses. A relation type can be an operation-as-rule in one system and an operation-as-execution in another. The type register must say which.

**Class:** `ESTABLISHED` for the examples; `INFERENCE` for the split.

### 11.2 DNA has five layers, and representation is the joint product of two

The owner's second objection was also correct. The table is `data/phase11-dna.csv`; it has **five layers**.

| Layer | What it is | Category | Disputed |
|---|---|---|---|
| D1 | the order of bases and the double helix | particular | no |
| D2 | the covariation of the sequence with the amino acid sequence | relation | no |
| D3 | the codon table and the tRNA adaptors | convention | yes |
| D4 | the ribosome reading the mRNA and building the protein | operation | no |
| D5 | the protein acting in the cell, under selection | function | no |

**D3 and D4 together make the sequence representational.** D3 supplies the convention. D4 supplies the interpreter. Neither alone is enough:

- **D1 is a physical structure.** It carries no content.
- **D2 is information-bearing.** The sequence covaries with the product. That is correlation, not representation.
- **D5 is function.** A selected effect is not a representation.

The disputed layer is D3. The word "code" can be read literally, as a convention that the translation apparatus enforces, or metaphorically, as a name for a causal regularity. The record keeps both readings and cites the debate: Crick 1958 and 1970; Maynard Smith 2000, *Philosophy of Science* 67(2), 177–194, DOI 10.1086/392768; Griffiths 2001, *Philosophy of Science* 68(3), 394–412, DOI 10.1086/392891; Bergstrom and Rosvall 2011, *Biology & Philosophy* 26, 159–176, DOI 10.1007/s10539-009-9180-z; Godfrey-Smith and Sterelny, "Biological Information", *Stanford Encyclopedia of Philosophy* (2007; the current entry is Artiga 2024).

The cautious claim is: **the sequence is information-bearing by D2, and the cell treats it as a representation through D3 and D4.** The stronger claim, that the sequence represents by itself, is not supported. This is narrower than the Phase Ten sentence and it is the sentence the record keeps.

**Class:** `ESTABLISHED` for the molecular biology; `INFERENCE` for the layering; `HYPOTHESIS` for the literal reading of the code.

---

## 12. What is supported and what is synthesized

**Supported by existing work:**

- The distinction between scale and level (Phase Four; the definition audit `A-14`).
- Mereological level as a derived ordering (ground mereology).
- Constitution as distinct from parthood (Baker 2000).
- Realization and the subset account (Shoemaker 2001).
- Downward influence through boundary conditions, selection and control (Kim 1998; Woodward 2003).
- Weak emergence (Bedau 1997).
- Computational irreducibility (Wolfram 2002).
- The five layers of the DNA case (molecular biology; the information debate).
- The scale transformations and their limits (Phase Four; Wilson and Kogut 1974).
- The allometric exponent (Kleiber 1932; West, Brown and Enquist 1997).

**The Encyclopedia's own synthesis:**

- The six-sense taxonomy of level.
- The separation test and the witness family.
- The rejection of one level dimension and the four-part level field.
- The claim that composition is continuous and organization is not.
- The five-chain reading of the nine domains.
- The two-reading treatment of operation.
- The five-layer treatment of DNA, with representation at D3 and D4.
- The finding that the cross-level reading is adequate in 4 of 4 systems and the single-level readings in 0 of 8.

The synthesis is a coordination layer. It does not replace mereology, ontology or the philosophy of biology. It says which question each part answers.

**Class:** `INFERENCE`.

---

## 13. Preservation

Phase Eleven corrects nothing in Phase Ten. It answers the three questions Phase Ten left open.

- **Framework A** (six foundations, seven processes) is unchanged.
- **Framework B** (thirteen principles) is unchanged.
- **The six explanatory slots** are unchanged.
- **The four core dimensions** are unchanged.
- **The representation schema and the mode family** are unchanged.
- **The Phase Nine and Phase Ten tables** are unchanged.
- **`C-82` organisational level** is unchanged. It said "a rank in a whole-part or control hierarchy", which mixed two senses. Phase Eleven records the split in `C-197`, `C-198` and `C-200` and does not edit the earlier row.
- **The Unified Fractoid** stays a proposed synthesis and is not used as evidence.

The corrections are recorded as new rows and new sections, not as silent edits.

---

## 14. Limits

1. **The witness ranks are judgements.** Fourteen cases and six ranks are one reader's encoding. A different reader could move a case by one rank.
2. **The separation is categorical, not metric.** The test shows that the senses are not the same ordering. It does not measure how far apart they are.
3. **The two orderings are correlated.** 62 of 67 comparable pairs are concordant. They are not independent in practice. The record says so.
4. **Nine domains are a sample.** A different nine would change the chain counts. The claim is about these nine, not about every system.
5. **The numbers are computed from stated values.** The Reynolds numbers and the Kleiber factor are arithmetic on stated inputs, not measurements.
6. **The four-part field is a proposal.** It has not been applied to a full system record.
7. **The DNA layering is a reconstruction.** The biology is established; the five-layer boundary is a reading.
8. **One reviewer.** This is not independent peer review.

---

## 15. Registers

Phase Eleven adds **14 concepts**, `C-197` to `C-210`:

| Id | Concept | Class |
|---|---|---|
| C-197 | Mereological level | `ESTABLISHED` |
| C-198 | Hierarchical level | `ESTABLISHED` |
| C-199 | Abstraction level | `PROPOSAL` |
| C-200 | Level family | `INFERENCE` |
| C-201 | Four-part level field | `PROPOSAL` |
| C-202 | Weak emergence | `ESTABLISHED` |
| C-203 | Strong emergence | `HYPOTHESIS` |
| C-204 | Cross-level relation | `INFERENCE` |
| C-205 | Downward influence | `ESTABLISHED` |
| C-206 | Operation-as-rule | `INFERENCE` |
| C-207 | Operation-as-execution | `INFERENCE` |
| C-208 | Biological representation layer | `PROPOSAL` |
| C-209 | Genetic code as convention | `HYPOTHESIS` |
| C-210 | Scaling transformation | `ESTABLISHED` |

The register now has **210 concepts**.

`G-open-questions.md` adds **12 questions**, `Q-117` to `Q-128`, and **10 hypotheses**, `UF-H79` to `UF-H88`. The agenda extends from 64 to 72.

---

## 16. Laboratory and checker

`lab/phase11_lab.py` runs experiments 62 to 72 and writes `data/phase11-results.csv` with **135 rows**.

The experiments reproduce:

- 6 senses; 1 one-place; 4 derived; 2 add a value, 3 add nothing, 1 adds a claim.
- 10 emergence candidates; 0 entity categories; 4 mechanisms; 2 adopted; 1 rejected.
- 11 cross-level candidates; 9 cross-level; 2 not; up 4, down 2, both 1, none 4; 1 contested.
- 9 systems; 5 chains; 4 chain starts; 5 in the continuous series; parthood 7, field-excitation 1, implementation 1.
- 8 scale transformations; 8 preserve the level; 0 change it; Koch 1.2619; Reynolds range 12.82; Kleiber factor 2.817; 16 preimages and 4 bits.
- 8 dimension candidates; 1 rejected; 1 adopted; 2 kept; 4 folded in.
- 12 explanatory cells; 4 adequate; 4 of 4 cross-level; 0 of 8 single-level; 8 predictive, 4 partial.
- 6 operation readings; 3 abstract, 2 occurrent, 1 mixed.
- 5 DNA layers; representation at D3 and D4; 1 disputed.
- 14 witnesses; 15 of 15 pairs separable; 5 of 67 discordant; 11 of 14 single-field mismatches.

The checker extends to **210 concepts**, **127 files**, and the Phase Eleven guards.

---

## 17. Completion criterion

**Is level an independent dimension, a family of relationships, or several distinct concepts?**

It is a family of six distinct concepts. Two are orderings, and only one of those is not derived (organization). One is a magnitude (scale). One is a directed relation (hierarchy). One belongs to descriptions (abstraction). One is an explanatory claim (emergence). Three are already in the architecture, two add a value, and one adds a claim.

**How can the Encyclopedia describe systems across scales without confusing size, composition, organization, abstraction and emergence?**

By using a **four-part level field** and a rule. The field records the base, the composition relation, the scale and the organization. The rule says: never use the word level without naming the sense. A record that fills the field cannot confuse a large thing with a composed thing, or a composed thing with an organized thing, or an organized thing with a described one.

**What follows for the architecture?**

The six-dimension working set does not become seven. Level is not a seventh axis. The four core dimensions, the representation schema and the mode family stay as Phase Ten left them. The candidate is resolved: it was a family all along.

**What remains open.**

The four-part field has not been applied to a full system record. The organization part has no measure. The DNA layering is a reading. The witness ranks are judgements. The two orderings are correlated, and the correlation is not explained.

That is the honest result. The architecture can now describe systems across scales, and it can say which of the six things it means each time.
