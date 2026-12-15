# Phase Ten — Ontological Architecture Validation and Cross-Framework Audit

**Status:** independent audit of the Phase Nine dimensions and the framework comparison.
**Scope:** correct the framework claims, test the six dimensions for independence, re-examine state and potentiality, validate the representation schema, rebuild the crosswalk, and set translation rules.
**Preserved:** Framework A, Framework B, the six explanatory slots, the six-dimensional architecture, every earlier record and table.
**No commit, no push.**

---

## 1. The question and the answer

Phase Nine said the architecture needs six coordinated dimensions. Phase Ten asks a harder question: are the dimensions genuinely distinct, and are the framework assignments correct?

The answer has two parts.

1. **The dimensions are a coherent coordination system, not six equivalent axes.** Four are core dimensions (category, role, dynamic status, provenance). One is a schema (representation). One is a family of four semantics (mode). One is a missing candidate (level). One is a meta-dimension (evidence). The six survive as a working set, with these qualifications.
2. **The framework comparison needed correction.** Phase Nine said no framework treats relations as a top-level category. That is true in one sense and misleading in another. No framework has relation as a top-level **entity category**, but all eight recognize relations as **fundamental relation types**, and UFO **reifies** some as relators. The distinction between a category, a relation type, a reified relation and a relational expression was missing. It is now explicit.

The corrections do not discard the architecture. They make its claims narrower and more accurate.

**Class:** `INFERENCE`. The audit is a reading of published frameworks, not a new experiment.

---

## 2. What Phase Nine got wrong

Ten findings are in `data/phase10-disagreements.csv`: eight major, two minor. Seven are revised, one is narrowed, one is open, one is replaced.

| # | Phase Nine claim | Phase Ten correction | Severity |
|---|---|---|---|
| D1 | No framework treats relations as top-level | True only for the entity taxonomy. Four senses must be separated | major |
| D2 | Operation is a species of occurrent | Operation is a species of process, which is a species of occurrent | major |
| D3 | A possible state is a representation | A real possible configuration is a modal fact; a represented possibility is a separate item | major |
| D4 | Potentiality is a disposition | Five readings; disposition is one | major |
| D5 | Six distinctions are modes of one dimension | Four semantics; truth and validity are not modes of an object | major |
| D6 | DNA is a representation | DNA is information-bearing; the code and the ribosome make it a representation | major |
| D7 | Occurrent is a category and a dynamic value | Rename the dynamic value to unfolding | minor |
| D8 | Six dimensions are sufficient | Level is a missing candidate dimension | major |
| D9 | The six dimensions are the architecture | Evidence status is a meta-dimension | major |
| D10 | The frameworks cover 27 of 48 cells | The score conflates a missing category with a different treatment | minor |

The most important correction is D1. The rest follow from taking the frameworks at their own word.

---

## 3. The four senses of relation

Phase Nine used one question: is relation a top-level category? That question hides four different questions. The corrected table separates them.

| Sense | Question | BFO | DOLCE | UFO | Count of eight |
|---|---|---|---|---|---|
| Top-level entity category | Is relation a class in the entity taxonomy? | no | no | no | **0** |
| Fundamental relation type | Does the framework treat relations as part of its foundation? | yes: RO, U-U, U-P, P-P | yes: a relation layer | yes: material and formal | **8** |
| Formally reified relation | Is a relation itself an entity? | no | no: qualities are truth-makers | yes: relators for material relations | **1** |
| Relational expression | Does the framework use relations in its axioms? | yes | yes | yes | **8** |

The corrected claim is:

> No framework has relation as a top-level entity category. All eight treat relations as foundational. One reifies some relations as entities. The Encyclopedia's relation category is a coordination device, not a copy of any one framework.

This is the owner's correction, and it changes the finding from a refutation to a placement. BFO's relation types are U-U, U-P and P-P; these are relation **types**, not classes in the entity hierarchy. UFO's relator is a **dependent moment**, not every relation. DOLCE's relation layer is separate from its four top categories. The four senses keep these apart.

**Class:** `ESTABLISHED` for the framework facts; `INFERENCE` for the count and the corrected claim.

---

## 4. Operation is not occurrent

Phase Nine's kind table put "Operation" in the occurrent category. That subsumption is correct, but the wording was too broad. Operation is not the category; it is one species inside it. Operation is a species of process, which is a species of occurrent.

| Level | Item | Parent | Example |
|---|---|---|---|
| 1 | Occurrent | entity | a life, a process, a meeting |
| 2 | Process | occurrent | a rewrite, a vibration, a growth |
| 2 | Event | occurrent | a collision, an emission, a birth |
| 2 | Temporal region | occurrent | an interval, an instant |
| 3 | Operation | process | a measurement, a computation, a transformation |
| 3 | Transition | event | a push, an excitation, a rewrite step |

Six species are recorded. Three are direct species of occurrent (process, event, temporal region). Operation is one of the two third-level species, with depth three from occurrent. The category register does not need a new top-level category; it needs the **sub-category** relation.

**Class:** `ESTABLISHED` for occurrent, process, event and temporal region; `PROPOSAL` for operation and transition as the project's terms.

---

## 5. The dimension audit

Each dimension was tested for independence, dependence, overlap and missing values. The table is in `data/phase10-dimensions.csv`; the result is eight rows: six dimensions, one candidate and one meta-dimension.

| Id | Dimension | Status | Depends on | Overlap | Verdict |
|---|---|---|---|---|---|
| D1 | Ontological category | independent | nothing | none | keep |
| D2 | Explanatory role | independent, with carrier dependence | D1 for a carrier | none | keep |
| D3 | Dynamic status | independent | D1 for the item | "occurrent" is also a D1 category | rename the value to unfolding |
| D4 | Representational role | schema, not a simple dimension | D1 and D2 for its roles | none | keep as a schema |
| D5 | Mode | family, not one dimension | the item and the semantics | "mode" also covers the six evaluative distinctions | split into four semantics |
| D6 | Provenance | independent, cross-cutting | modifies D1 to D5 | none | keep as cross-cutting |
| D7 | Level | candidate | D1 and D3 | none | add as a candidate |
| E1 | Evidence status | meta-dimension | classifies claims, not items | none | keep separate |

The counts are:

- **4 core dimensions:** D1, D2, D3, D6.
- **1 schema:** D4, with seven roles.
- **1 family:** D5, with four semantics (alethic, deontic, teleological, intentional).
- **1 candidate:** D7, level, with micro, meso and macro.
- **1 meta-dimension:** E1, evidence, with the six labels.
- **2 collisions:** "occurrent" in D1 and D3; "mode" in D5 and the evaluative distinctions.

Two values are relational rather than intrinsic: "possible" qualifies a configuration relative to a modal base, and "stipulated" qualifies a source relative to a community. They are values on a dimension, but their content is a relation to something outside the item.

The important result is not that the number changed. It is that the dimensions have **different kinds of independence**. D1 and D6 are independent. D2 needs a carrier. D3 is independent but shares a word with D1. D4 is a schema that depends on D1 and D2. D5 is four semantics under one name. The architecture is a coordination system with internal dependencies, not a flat list of six axes.

The candidate level dimension is required by the four emergence cells that Phase Nine weakened. It is not established; it is a `QUESTION` until Phase Eleven tests it.

**Class:** `INFERENCE`.

---

## 6. State and potentiality

Phase Nine said state is a configuration, possible state is a representation, and potentiality is a disposition. Phase Ten keeps the first, corrects the second and narrows the third.

| Id | Item | Category | Mode | Representation | Disposition |
|---|---|---|---|---|---|
| S1 | Actual state | configuration | actual | no | no |
| S2 | Real possible state | configuration | possible | **no** | no |
| S3 | Represented possible state | abstract | possible | yes | no |
| S4 | State space | abstract | possible | yes | no |
| S5 | Transition | occurrent | actual | no | no |
| P1 | Disposition | attribute | actual as disposition | no | yes |
| P2 | Capacity | attribute | possible | no | no |
| P3 | Physical possibility | configuration | possible | no | no |
| P4 | Mathematical possibility | abstract | possible | yes | no |
| P5 | Metaphysical possibility | mode | possible | no | no |

The counts are:

- **5 state readings and 5 potentiality readings.**
- **3 of 10 readings are representations.** Two of the five state readings are representations (S3, S4); one of the five potentiality readings is a representation (P4).
- **1 of 10 readings is a disposition** (P1). One of the five potentiality readings.
- **Categories:** configuration 3, abstract 3, attribute 2, mode 1, occurrent 1.

A real possible state is not a representation. The correction is direct: **a possible state is not automatically a representation.** S2 is a possible configuration attributed to the system, grounded in its capacities and constraints. S3 is a model that stands for such a configuration. S4 is a model of the whole space. These are three different items. The owner's example is exactly this distinction.

Potentiality is also wider than disposition. Disposition is one of five readings. Capacity, physical possibility, mathematical possibility and metaphysical possibility are not all dispositions, and they do not all have the same bearer. The Encyclopedia should not reduce them to one category.

**Class:** `PROPOSAL` for the table; `ESTABLISHED` for disposition and physical possibility as established readings.

---

## 7. Representation, information-bearing and interpretation

The seven-role schema is retained: vehicle, content, referent, convention, interpreter, context, standing-for. The Phase Ten test adds a distinction the Phase Nine table did not have: **the mode of bearing**.

| Domain | Mode of bearing | Verdict | Why |
|---|---|---|---|
| Language | conventional | preserved | all seven roles are filled |
| Mathematical notation | conventional | preserved | the referent is abstract and the schema admits it |
| Maps | conventional | preserved | the projection is a convention |
| Measurement | mixed | preserved | the instrument covaries and the unit is stipulated |
| Computer data | conventional | preserved | the encoding is stipulated; the machine is the interpreter |
| Genetic information | mixed | weakened | the sequence covaries; the code and the ribosome make it a representation |
| Physical information-bearing structure | causal | weakened | the ring covaries; the content needs a reading convention |

The counts are **7 domains, 5 preserved, 2 weakened, 0 lost**. The modes are conventional 4, mixed 2, causal 1.

The correction is:

> A physical structure can carry information by covariation without being a representation. It becomes a representation when a convention assigns content and an interpreter reads it.

DNA is the clearest case. The sequence covaries with the protein it codes for. The genetic code is the convention. The ribosome is the interpreter. The cell is the context. The sequence alone is information-bearing; the whole system is representational. The same holds for tree rings, sediment layers and a thermometer column.

This is not a rejection of the schema. It is a clarification of what the schema applies to. The schema works across all seven domains, but it must say whether the vehicle bears its content causally, conventionally or both.

**Class:** `ESTABLISHED` for the biology; `PROPOSAL` for the schema.

---

## 8. The translation matrix

The matrix has 40 mappings: eight frameworks, five terms each. Every mapping records the source definition, the target dimension and value, what is preserved, what is lost, the assumptions, and a mapping type.

| Type | Count | Meaning | Example |
|---|---|---|---|
| exact | 19 | The definitions match on the tested content | BFO quality to D1 attribute |
| partial | 13 | Some content is preserved, some is lost | UFO moment to D1 attribute |
| conditional | 6 | Preserved only under stated assumptions | BFO relation to D2 connector |
| analogical | 2 | Similar word, different content | Process prehension to D2 connector |

The exact share is **19 of 40, or 0.475**. Less than half the mappings are exact. The largest non-exact group is partial (13), then conditional (6), then analogical (2).

The rule that follows is the owner's rule:

> Do not claim that two frameworks agree because they use similar words. Record the source definition, the destination definition, what is preserved, what is lost and the assumptions. Then state the mapping type.

The two analogical mappings are the clearest cases. Whitehead's prehension is not the Encyclopedia's connector role, and an actual occasion is not a particular in the entity-first sense. The similar word hides a different architecture. The matrix says so.

**Class:** `ESTABLISHED` for the source definitions; `INFERENCE` for every mapping judgement.

---

## 9. The revised crosswalk

The 56 cells were rebuilt from the Phase Nine system table. Each cell now records:

- the source (the system and the element);
- the explanatory role;
- the ontological category;
- the dimensions it engages;
- an evidence confidence;
- a missing explanation, if any.

The counts are:

- **56 cells, 8 domains.**
- **Confidence:** 38 high, 15 medium, 3 low.
- **Missing explanations:** 4, all in the emergence question (physics, mathematics, language, ecosystems). The missing item is the same in each: **a level dimension**.
- **Verdicts:** 52 preserved, 4 weakened, 0 lost.

The confidence is a judgement, not a measurement. High means the element is a direct established result in the domain. Medium means the element depends on a model or a convention. Low means the element is interpretive or contested. The distribution shows where the architecture is strongest and where it is thinnest: physics, chemistry and measurement carry the most high-confidence cells; language and ecosystems carry the low ones.

The four missing explanations are the important result. The six descriptive questions are preserved in all eight domains, but the emergence question is not. That is the same gap as D8: the architecture has no level dimension. The crosswalk makes the gap explicit instead of hiding it in a preserved verdict.

**The four attention points.**

- **Emergence:** all four weakened cells are emergence cells. The missing explanation is the level dimension. No cell needs a new category.
- **Teleology:** function appears in biology (organ function) and in artifacts. It is a mode of property and constraint, and its basis is a selected effect or a design. The crosswalk does not need a new category.
- **Context dependence:** language, ecosystems and genetic information carry the context role. The context changes the content; it does not change the vehicle.
- **Authority:** the deontic constraint has a source. The source is a provenance value, not a category.

**What is possible, per system.** The crosswalk does not carry a possibility question, because possibility is a mode of a configuration, not a separate element. The state table supplies the reading; the system test applies it.

| System | What is possible | Reading | Category |
|---|---|---|---|
| hydrogen atom | excitation to a higher level | real | configuration |
| covalent bond | rotation and vibration | real | configuration |
| cell | division and differentiation | real | configuration |
| program | any reachable machine state | real | configuration |
| group | any element by composition | represented | abstract |
| measurement | any value in the uncertainty interval | represented | abstract |
| sentence | any grammatical continuation | represented | abstract |
| ecosystem | alternative stable states | real | configuration |

Five are real possibilities and three are represented possibilities. The distinction is the same one as S2 and S3 in §6: the configuration can be possible without a model, and the model can represent it without being the possibility.

**Class:** `OBSERVATION` for the elements; `INFERENCE` for the role, category, dimensions and confidence.

---

## 10. What is supported and what is synthesized

The audit separates two things that Phase Nine sometimes ran together.

**Supported by existing ontology:**

- The category distinctions: continuant and occurrent (BFO), endurant and perdurant (DOLCE), substantial and moment (UFO).
- The attribute treatment: quality as a specifically dependent continuant (BFO, DOLCE, UFO).
- The realizable treatment: role, disposition and function as realizable entities (BFO); relators as dependent moments (UFO).
- The relation treatment: relation types with domain and range (BFO), material and formal relations (UFO), a relation layer (DOLCE).
- The representation triad: sign, object, interpretant (semiotics).
- The information-bearing distinction: covariation versus convention (a synthesis of measurement and biosemiotics, not one framework).

**The Encyclopedia's own synthesis:**

- The separation of ontological category from explanatory role as two dimensions.
- The governor role as cross-categorical: a constraint can be carried by a rule, a disposition, a relation or a condition.
- The seven-role representation schema with a separate context role.
- The distinction between information-bearing and representational, added in Phase Ten.
- The four-semantics split of mode.
- The level candidate.
- The evidence meta-dimension.
- The five-grade reduction and the count collapse from seven to five.

The synthesis is not a competitor to BFO, DOLCE or UFO. It is a coordination layer that says which question each framework answers. That is the value the owner named: the ability to translate between scientific, mathematical, philosophical and informational descriptions without flattening them.

**Class:** `INFERENCE`.

---

## 11. Preservation

Phase Ten corrects Phase Nine but does not erase it.

- **Framework A** (six foundations, seven processes) is unchanged.
- **Framework B** (thirteen principles) is unchanged.
- **The six explanatory slots** are unchanged.
- **The six dimensions** are retained as the working set, with the audit's qualifications.
- **The Phase Eight and Phase Nine tables** are unchanged. The corrections are in the Phase Ten tables.
- **The historical records** are unchanged.

The corrections are recorded as disagreements with the earlier phase, not as silent edits. A reader can see what changed and why.

---

## 12. Limits

1. **The framework comparison is a reading.** It cites definitions, but it does not test the frameworks against each other in a formal system.
2. **The translation matrix is a judgement.** Nineteen exact mappings is one reader's classification. A different reader could move a mapping between partial and conditional.
3. **The confidence values are judgements.** They are not measured error rates.
4. **The level dimension is a candidate.** It is not established. Phase Eleven must test whether micro, meso and macro are one dimension or three.
5. **The mode split is a proposal.** Four semantics is a working division, not a settled consensus.
6. **No physical experiment was run.** The lab reproduces counts; it does not test the world.
7. **One reviewer.** The audit is not independent peer review.

These limits are stated so that the next phase does not treat the synthesis as established.

---

## 13. Registers

Phase Ten adds **12 concepts**, `C-185` to `C-196`:

| Id | Concept | Class |
|---|---|---|
| C-185 | Four senses of relation | `INFERENCE` |
| C-186 | Top-level entity category | `ESTABLISHED` (as a distinction) |
| C-187 | Fundamental relation type | `ESTABLISHED` |
| C-188 | Reified relation | `ESTABLISHED` |
| C-189 | Relational expression | `ESTABLISHED` |
| C-190 | Occurrent species | `ESTABLISHED` |
| C-191 | Real possible state | `PROPOSAL` |
| C-192 | Information-bearing structure | `ESTABLISHED` |
| C-193 | Mode of bearing | `PROPOSAL` |
| C-194 | Translation mapping type | `PROPOSAL` |
| C-195 | Level dimension | `QUESTION` |
| C-196 | Evidence meta-dimension | `INFERENCE` |

The register now has **196 concepts**.

`G-open-questions.md` adds **12 questions**, `Q-105` to `Q-116`, and **10 hypotheses**, `UF-H69` to `UF-H78`. The agenda extends from 57 to 64.

---

## 14. Laboratory and checker

`lab/phase10_lab.py` runs experiments 53 to 61 and writes `data/phase10-results.csv` with **74 rows**. It also writes the revised crosswalk, `data/phase10-crosswalk.csv`, with **56 rows**.

The experiments reproduce:

- 8 frameworks; 0 top-level relation categories; 8 fundamental relation types; 1 reified relation; 8 relational expressions; 0 constraint top-level.
- 6 dimensions; 4 core, 1 schema, 1 family, 1 candidate, 1 meta; 2 collisions.
- 6 occurrent species; operation depth 3.
- 10 state and potentiality readings; 2 of 5 state readings are representations; 1 of 5 potentiality readings is a disposition.
- 7 representation domains; 5 preserved, 2 weakened; 7 roles.
- 56 crosswalk cells; 38 high, 15 medium, 3 low; 4 missing.
- 40 translation mappings; 19 exact, 13 partial, 6 conditional, 2 analogical; exact share 0.475.
- 10 disagreements; 8 major, 2 minor.

The checker extends to **196 concepts**, **114 files**, and the Phase Ten guards.

---

## 15. Completion criterion

**Is the six-dimensional architecture a coherent explanatory coordination system?**

Yes, with the corrections in this record. The six dimensions are not six equivalent axes. Four are core, one is a schema, one is a family of four semantics, one is a candidate and one is a meta-dimension. The dependencies and collisions are now explicit.

**Which parts are supported by existing ontology?**

The category distinctions, the quality and realizable treatments, the relation types, the relator, the endurant and perdurant split, and the sign triad. These are cited, not invented.

**Which parts are the Encyclopedia's synthesis?**

The role dimension, the governor role, the seven-role representation schema, the information-bearing distinction, the mode split, the level candidate, the evidence meta-dimension and the grade reduction. These are the project's own proposals, marked as such.

**Remaining limitations.**

The framework comparison is a reading. The translation matrix and the confidence values are judgements. The level dimension is a candidate. The mode split is a proposal. No physical experiment was run. One reviewer.

The architecture is now more accurate about what it can and cannot claim. It coordinates the frameworks without pretending to replace them. That is the result the owner asked for.
