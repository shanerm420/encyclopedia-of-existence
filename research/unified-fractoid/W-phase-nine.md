# W. Phase Nine: ontological levels and explanatory roles

| Field | Value |
| --- | --- |
| Question | Are the five surviving kinds of Phase Eight equivalent categories, or do they belong to different ontological and explanatory levels? |
| Answer | **They are not equivalent. The architecture needs six coordinated dimensions, not one flat list.** Entity, property, relation and operation are categories on one dimension; constraint is a role on another; state is a configuration; representation is a schema. The Phase Eight range of five to seven collapses to five dimension-values once state and representation are reclassified. |
| Method | Separate the classification questions; test each surviving kind against the dimensions; analyse state and potentiality; test the representation schema in six domains; compare eight established frameworks; rebuild the 30-cell matrix as category change plus role change; test eight systems on seven questions; test six descriptive and evaluative distinctions |
| Data | `data/phase9-dimensions.csv` (6), `data/phase9-categories.csv` (6), `data/phase9-roles.csv` (8), `data/phase9-dynamic.csv` (5), `data/phase9-kinds.csv` (5), `data/phase9-state.csv` (4), `data/phase9-representation.csv` (6), `data/phase9-frameworks.csv` (8), `data/phase9-compatibility.csv` (30), `data/phase9-systems.csv` (56), `data/phase9-modes.csv` (6), `data/phase9-results.csv` (102) |
| Code | `lab/phase9_lab.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Internal record, not peer review. |
| Date | 14 December 2026 |

## 1. The question, and the answer

Phase Eight ended with a flat list of five kinds and a range of five to seven. The owner asked whether those five are equivalent categories, or whether they sit at different ontological and explanatory levels. The answer is that they are not equivalent, and the flat list was a compression of several dimensions.

**The answer, in eight points.**

1. **A dimension is not a kind.** A dimension is the question along which a classification is made. A kind is a value on one dimension, used to classify an element. A schema is an arrangement of several elements across dimensions. Phase Eight used one word, "kind," for all three.
2. **Six dimensions are required.** Ontological category, explanatory role, dynamic status and representational role are primary. Mode and provenance are cross-cutting. They carry 34 values.
3. **The five kinds are four categories and one role.** Entity, property, relation and operation are categories. Constraint is not a category; it is the **governor** role, carried by a rule, a disposition, a relation or a condition.
4. **State is a configuration, not a kind.** A configuration is a complex of particulars, attributes and relations. It adds no primitive. A possible state is a representation. A transition is an occurrent. Potentiality is a disposition.
5. **Representation is a schema with seven roles.** Vehicle, content, referent, convention, interpreter, context. Five of six domains are preserved; genetic information needs the context role, because the sequence does not fix the content alone.
6. **No framework has constraint or relation as a top-level category.** BFO, DOLCE, UFO, process ontology, mereology, event and state ontology, dispositionalism and semiotics cover 27 of 48 dimension-cells. The Encyclopedia coordinates them; it does not replace them.
7. **Every reduction changes a role.** Of the 30 off-diagonal cells, 10 are role-only changes and 20 change both category and role. None changes only a category. The Phase Eight grades are unchanged; the reason is now visible.
8. **The count collapses from seven to five.** Phase Eight needed seven under the strict rule because it counted State and Representation as kinds. Both are now schemas or configurations, so the strict rule needs four categories plus one role. Five dimension-values remain.

**No universal list of kinds is declared.** The five questions — what exists, what happens, what relates, what governs, how it is represented — are answered on different dimensions. That is the result the owner asked for.

## 2. What Phase Eight left open

Phase Eight found that the five kinds are roles, not boxes. It did not ask what the roles are roles **of**. That is the level problem.

The warning signs were already in the data:

- `R18` measurement is an operation and a representation at once. A single kind cannot carry both.
- `R12` potential is a property and a state at once. The state is not a kind.
- `R05` composition is a relation in a static crystal and an operation in a rewrite system. The type is stable; the category and the role change with use.
- `R01` identity is a constraint and a relation. The constraint reading is a role, not a category.
- `R20` function is a property with a teleological mode. The mode is not a second kind.

Each sign has the same shape: **one word is being asked to carry a category, a role and a mode at the same time.** Phase Nine separates them.

## 3. The six dimensions

A dimension is a question. It is not a list of things. The same item can have a value on every dimension.

| Id | Dimension | Question | Values | Primary |
| --- | --- | --- | --- | --- |
| `D1` | Ontological category | What exists, and what depends on what? | 6 | yes |
| `D2` | Explanatory role | What part does it play in an explanation? | 8 | yes |
| `D3` | Dynamic status | Does it persist, occur, hold, change or remain potential? | 5 | yes |
| `D4` | Representational role | How does something stand for something else? | 6 | yes |
| `D5` | Mode | Under what mode does it hold? | 5 | no |
| `D6` | Provenance | Where does it come from? | 4 | no |

**The counts.** 6 dimensions: 4 primary and 2 cross-cutting. 34 values. Every dimension has a distinct question; no two questions coincide.

**Why mode and provenance are cross-cutting.** They do not classify an item on their own. They modify a value on another dimension: a constraint can be descriptive or deontic, a representation can be discovered or stipulated, an occurrence can be actual or intended. A cross-cutting marker is not a sixth kind of thing; it is a way of qualifying one.

**The relation to Phase Eight.** Phase Eight's "kind" is a value on `D1` or `D2`, depending on the row. That is why the list looked flat and why the count moved: two different dimensions were being counted as one.

## 4. The five kinds re-read

Each Phase Eight kind is placed on every dimension. A cell that is not applicable is marked `none`.

| Kind | Ontological category | Explanatory role | Dynamic status | Mode | Verdict |
| --- | --- | --- | --- | --- | --- |
| Entity | particular | bearer | continuant | descriptive | category + role |
| Property | attribute | attribute | continuant, dependent | descriptive | category + role |
| Relation | relation | connector | continuant or occurrent | descriptive | category + role |
| Operation | occurrent | transformer | occurrent or transition | descriptive | category + role |
| Constraint | **none** | governor | configuration or disposition | deontic or nomological | **role only** |

**The counts.** Five kinds, 19 dimension-values, an average of 3.8 per kind. Four are category-plus-role; one is role-only. One has no ontological category. One carries a non-descriptive mode.

**The result.** The flat five is not five equivalent categories. It is four categories plus one role. The role is real: a constraint does explanatory work that no category does. But it is not a kind of thing alongside particulars, attributes, relations and occurrents.

**The cross-framework evidence.** No established framework has constraint as a top-level category. BFO places a constraint under realizable entity, quality or rule. DOLCE places it under quality or description. UFO places it under deontic mode or social relator. Process ontology, mereology, event ontology, dispositionalism and semiotics do not name it at all. Eight frameworks, zero top-level constraint categories (§7).

**The relation problem.** Relation is also not a top-level category in BFO or DOLCE. BFO handles it with the Relation Ontology; DOLCE with a separate relation layer; UFO reifies it as a **relator**, a dependent moment that is the truth-maker of a material relation. So relation is a category in some frameworks, a formal construct in others, and an entity-like dependent object in UFO. That is exactly the owner's point.

## 5. The category register

Six categories are recorded: five simple and one derived.

| Id | Category | Definition | Depends on | Simple |
| --- | --- | --- | --- | --- |
| `C1` | Particular | An individual that exists in its own right and can bear attributes | Nothing | yes |
| `C2` | Attribute | A quality that inheres in one particular and can be compared | One particular | yes |
| `C3` | Relation | A connection or order among two or more relata | Its relata | yes |
| `C4` | Occurrent | An event, process or action that unfolds in time | Its participants | yes |
| `C5` | Configuration | A complete assignment of attributes and relations at a time | Its particulars, attributes and relations | **no, derived** |
| `C6` | Abstract | A number, set, type, proposition or structure | No particular; a convention for its symbol | yes |

**The counts.** 6 categories: 5 simple and 1 derived. The derived category is a complex, not a primitive.

**The result.** The register agrees with the convergence of BFO, DOLCE and UFO on four simple categories: particular, attribute, occurrent and abstract. Relation is the disputed one: a category for some, a construct for others, a relator for UFO. Configuration is derived, not simple.

**What this does not show.** It does not show that these six are the only categories. It shows that the five Phase Eight kinds cannot all be categories on this register.

## 6. The role register

Eight roles are recorded. A role is what an item does in an explanation, not what it is.

| Id | Role | Definition | Carried by | Cross-categorical |
| --- | --- | --- | --- | --- |
| `P1` | Bearer | What an attribute inheres in | particular | no |
| `P2` | Attribute | What is attributed to a bearer | attribute | no |
| `P3` | Connector | What connects or orders relata | relation | no |
| `P4` | Transformer | What acts on an input and yields an output | occurrent | no |
| `P5` | Governor | What limits, enables or governs possible states | **any category** | **yes** |
| `P6` | Vehicle | What carries a content | particular or abstract | **yes** |
| `P7` | Content | What a vehicle stands for | abstract or configuration | **yes** |
| `P8` | Interpreter | What assigns a content | particular or abstract | **yes** |

**The counts.** 8 roles: 4 are carried by a single category, 4 are cross-categorical.

**The result.** Half the roles cross categories. A governor can be a rule (particular), a disposition (attribute), a boundary (relation) or a condition (configuration). A vehicle can be a mark (particular) or a symbol string (abstract). This is why a role cannot be reduced to a category, and why the flat list failed: it put four categories and one role in the same column.

## 7. State and potentiality

Four items are distinguished. They are not four kinds of state.

| Id | Item | Reading | Category | Mode |
| --- | --- | --- | --- | --- |
| `S1` | Actual state | A configuration of attributes and relations at a time | configuration | actual |
| `S2` | Possible state | A point in a state space or a model | abstract | possible |
| `S3` | Transition | A change from one configuration to another | occurrent | actual |
| `S4` | Potentiality | A disposition to manifest in a state or an event | attribute, realizable | actual as disposition, possible in manifestation |

**The counts.** 1 configuration, 1 abstract, 1 occurrent, 1 realizable attribute. 0 simple state kinds. 2 actual, 1 possible, 1 mixed.

**The result.** A state is a **configuration**, not a primitive. It is composed of particulars, attributes and relations. A possible state is a **representation** of a configuration, not a configuration. A transition is an **occurrent**. A potentiality is a **disposition**, not a state.

**Why this matters for the count.** Phase Eight's strict rule needed a seventh kind because `R12` carries State as its second kind. If state is a configuration, it is composed of the four simple categories and adds no primitive. The strict rule then needs four categories plus the governor role: five dimension-values, not seven.

**The BFO and DOLCE comparison.** BFO has no state category; a state is a quality region or a process. DOLCE treats a state as a static perdurant. UFO treats it as a situation. None makes it a simple category alongside particulars and attributes. The Phase Nine reading agrees with that convergence.

## 8. Representation as a schema

Phase Eight proposed that representation is a schema. Phase Nine tests it in six domains.

| Domain | Vehicle | Content | Referent | Convention | Interpreter | Context | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Language | Utterance | Proposition | Object or situation | Grammar | Speaker or hearer | Shared situation | preserved |
| Mathematics | Symbol string | Structure or proof | Abstract object | Syntax and semantics | Mathematician | Proof context | preserved |
| Maps | Marks | Spatial layout | Terrain | Cartographic convention | Map reader | Scale and projection | preserved |
| Measurement | Instrument reading | Quantity value | Measurand | Unit and calibration | Operator or community | Environmental conditions | preserved |
| Computer data | Bit pattern | Value or record | Modelled entity | Encoding and schema | Program | Machine state | preserved |
| Genetic information | DNA sequence | Protein or regulatory content | Organism and environment | Genetic code | Ribosome and cell | Cellular state | **weakened** |

**The counts.** 6 domains: 5 preserved, 1 weakened, 0 lost. 7 roles, not 5. 42 role-cells, 1 insufficient.

**The result.** The schema works for language, mathematics, maps, measurement and computer data. It works for genetic information only with the **context** role: the sequence does not fix the content without the cellular state. The context role is needed in every domain; genetic information makes it visible.

**The revision.** Phase Eight's schema had five roles. Phase Nine has seven: vehicle, content, referent, convention, interpreter and context, plus the standing-for relation that connects vehicle to content. The schema is an arrangement, not a kind.

## 9. The eight frameworks

Eight established frameworks are compared on the six dimensions. The coverage score is the number of dimensions the framework addresses, from 0 to 6. It is an inference, not a fact about the framework.

| Framework | Top split | Constraint as top level | Relation as top level | Dependence | Process | Coverage |
| --- | --- | --- | --- | --- | --- | --- |
| BFO | continuant / occurrent | no | no | yes | yes | 5 |
| DOLCE | endurant / perdurant / quality / abstract | no | no | yes | yes | 4 |
| UFO | endurant / perdurant; substantial / moment | no | no | yes | yes | 5 |
| Process ontology | actual occasion / process | no | no | no | yes | 3 |
| Mereology | part / whole | no | no | no | no | 2 |
| Event and state | event / state | no | no | no | yes | 3 |
| Dispositionalism | power / manifestation | no | no | yes | no | 3 |
| Semiotics | sign / object / interpretant | no | no | no | no | 2 |

**The counts.** 8 frameworks, 27 of 48 dimension-cells (0.5625), an average of 3.375. 0 have constraint as a top-level category. 0 have relation as a top-level category. 4 supply the dependence axis. 5 supply a process axis. 1 supplies the full representation triad.

**The result.** No framework covers all six dimensions. BFO and UFO come closest. The Encyclopedia's contribution is **coordination**, not a new category: it puts the category, role, dynamic, representation, mode and provenance questions in one architecture and keeps them separate.

**What the Encyclopedia can explain that the frameworks do not.** It can state why a constraint is not a category (the governor role is cross-categorical), why a state is not a kind (it is a configuration), and why representation is a schema (seven roles, not one). It can also compare the frameworks on the same dimensions without collapsing them.

**What it synthesizes.** The category register follows BFO, DOLCE and UFO. The role register follows BFO's realizable entities and UFO's moments. The representation schema follows Peirce's triad and adds context. The dynamic register follows BFO's continuant/occurrent split and DOLCE's endurant/perdurant split. The record says so; it does not present the synthesis as a new discovery.

## 10. The revised compatibility matrix

The 30 off-diagonal cells are re-read as a **category change** and a **role change**.

| Change | Cells | What it means |
| --- | --- | --- |
| Role only | 10 | The constraint is carried by the target category; only the governor role changes |
| Category and role | 20 | Both the category and the role change |
| Category only | 0 | No cell changes a category and keeps its role |

**The counts.** 30 cells: 10 role-only, 20 both, 0 category-only. Every cell changes a role. The five grades are unchanged: 30 formally expressible, 0 lossless, 2 functionally equivalent, 0 explanatorily equivalent, 30 conditionally equivalent.

**The result.** A reduction is never a pure category change. It always changes what the item does in the explanation. That is the formal version of the owner's point: classifying what exists is not the same as classifying what an item does.

**The two functional equivalences.** Property to relation and relation to property. A unary relation and a property column are the same object in a relational database. The category changes; the role changes; the function survives. That is why functional equivalence is not explanatory equivalence.

## 11. Eight systems, seven questions

Eight domains are tested on seven questions: what exists, persists, changes, relates, constrains, represents and emerges. Each cell is scored as preserved, weakened or lost.

| Domain | System | Exists | Persists | Changes | Relates | Constrains | Represents | Emerges |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Physics | Hydrogen atom | P | P | P | P | P | P | W |
| Chemistry | Covalent bond | P | P | P | P | P | P | P |
| Biology | Cell membrane | P | P | P | P | P | P | P |
| Computing | Stack machine | P | P | P | P | P | P | P |
| Mathematics | Group action | P | P | P | P | P | P | W |
| Measurement | Thermometer calibration | P | P | P | P | P | P | P |
| Language | Sentence | P | P | P | P | P | P | W |
| Ecosystems | Food web | P | P | P | P | P | P | W |

**The counts.** 56 cells: 52 preserved (0.9286), 4 weakened, 0 lost. The six descriptive questions are preserved in all eight domains: 48 of 48. Emergence is preserved in four and weakened in four.

**The result.** The architecture handles what exists, persists, changes, relates, constrains and represents. It is weakest on emergence, and the weakness is consistent: in physics, mathematics, language and ecosystems, the "emergent" item is a representation, a theorem, a composition or a property of the dynamics, not a new entity. Emergence is not a seventh category; it is a relation between levels plus a failure of derivation.

**No label is counted as an explanation.** A cell is preserved only when the architecture states the item on the right dimension. The spectral line is preserved as a representation and weakened as an emergent entity. The distinction is the explanation.

## 12. Descriptive and evaluative modes

Six distinctions are tested. None needs a new kind.

| Distinction | Dimension | Carrier | New kind |
| --- | --- | --- | --- |
| Actual versus possible | mode and dynamic status | configuration or representation | no |
| True versus false | mode and representational role | content | no |
| Valid versus invalid | mode and relation | logical consequence | no |
| Conforming versus nonconforming | mode and explanatory role | governor | no |
| Functional versus dysfunctional | mode and attribute | disposition | no |
| Intended versus unintended | provenance and mode | particular or occurrent | no |

**The counts.** 6 distinctions, 0 new kinds, 6 use a mode, 1 uses provenance.

**The result.** The descriptive and evaluative layers are distinguished by **mode and provenance**, not by a sixth kind. A constraint can be descriptive or deontic. A representation can be discovered or stipulated. A function can be functional or dysfunctional. The distinction is real; it is not a category.

## 13. The count

Phase Eight left a range of five to seven. Phase Nine explains the range and narrows it.

| Step | Result |
| --- | --- |
| Phase Eight, loose rule | 5 kinds |
| Phase Eight, strict rule | 7 kinds, because State and Representation counted as kinds |
| Phase Nine, State | a configuration; adds no primitive |
| Phase Nine, Representation | a schema; adds no primitive |
| Phase Nine, strict rule | **5 dimension-values: four categories plus the governor role** |

**The counts.** Phase Eight strict minimum 7; Phase Nine minimum 5; collapsed by 2. The two removed kinds are State and Representation.

**The result.** The range was model-dependent, as the owner said. The model dependence is now specific: it was the treatment of state and representation as kinds. Once they are configurations and schemas, the strict rule and the loose rule agree on five. The five are not co-equal kinds; they are four categories and one role.

## 14. What is preserved

- **Framework A** (six foundations and seven processes) and **Framework B** (thirteen principles) stay separate. No dimension is mapped onto a process, and no process is derived from a dimension.
- **The six explanatory slots** stay separate from both and from the dimensions. No seventh slot is added.
- **The 42-cell field, the historical matrices and the owner's terminology** are unchanged.
- **Phases Two to Eight and the Phase Six, Seven and Eight audits** are unchanged. Phase Nine adds a layer, re-reads the same data and preserves every prior assignment.
- **The Phase Eight five-grade matrix** is preserved cell by cell in `data/phase8-compatibility.csv`; the Phase Nine matrix adds the category and role decomposition beside it.

## 15. Limits

1. **The registers are judgments.** Six categories, eight roles and five dynamic statuses are a proposal, not a census.
2. **The framework comparison is a reading.** The coverage score is an inference from the cited definitions, not a test.
3. **The state analysis is conceptual.** No state was measured; the four readings are argued from the definitions.
4. **The representation schema is tested in six domains, not all.** Genetic information is the only weakened case.
5. **The system scores are judgments.** Fifty-six cells, one reviewer.
6. **The compatibility decomposition is analytic.** It follows from the category and role assignments, not from a new experiment.
7. **The count is a count of dimension-values, not of things.** It does not say how many kinds of thing exist.
8. **No physical experiment was run.** The record is an architecture audit. The systems remain the test.

## 16. Register and questions

Twelve concepts are added, `C-173` to `C-184`, for a total of 184.

| Id | Term | Class | What it adds |
| --- | --- | --- | --- |
| `C-173` | Classification dimension | `PROPOSAL` | The question along which a classification is made; not a kind |
| `C-174` | Ontological category | `PROPOSAL` | Particular, attribute, relation, occurrent, configuration, abstract |
| `C-175` | Explanatory role | `PROPOSAL` | Bearer, attribute, connector, transformer, governor, vehicle, content, interpreter |
| `C-176` | Cross-categorical role | `INFERENCE` | A role carried by more than one category; half the register |
| `C-177` | Configuration | `PROPOSAL` | A state as a complex of particulars, attributes and relations |
| `C-178` | Realizable attribute | `ESTABLISHED` | A disposition that may exist without manifesting (BFO) |
| `C-179` | Relator | `ESTABLISHED` | A relation reified as a dependent entity (UFO) |
| `C-180` | Representation context | `PROPOSAL` | The seventh representation role; the cellular state for genetic information |
| `C-181` | Role-only reduction | `INFERENCE` | A reduction that changes the role and keeps the category |
| `C-182` | Dimension collapse | `INFERENCE` | The Phase Eight range of five to seven narrows to five |
| `C-183` | Framework coordination | `INFERENCE` | The architecture coordinates eight frameworks; it does not replace them |
| `C-184` | Emergence limit | `INFERENCE` | Four of eight systems weaken on emergence; it is not a category |

Twelve questions are added, `Q-93` to `Q-104`:

| Id | Question | Route |
| --- | --- | --- |
| `Q-93` | Are six dimensions necessary, or can two be merged? | Merge mode into role and test the system scores |
| `Q-94` | Is constraint always a role, or is there a constraint category? | Find a constraint that is not carried by a rule, disposition, relation or condition |
| `Q-95` | Is relation a category, a construct or a relator? | Compare the three readings on one relation |
| `Q-96` | Is configuration a category or a complex? | State a configuration with no particulars, attributes or relations |
| `Q-97` | Is the abstract category needed for the 21 types? | Remove it and re-score the mathematical system |
| `Q-98` | Is the context role separate from the interpreter? | Find a case where the interpreter and the context are the same item |
| `Q-99` | Is emergence a relation, a property or a failure of derivation? | State an emergence with no level relation |
| `Q-100` | Do the eight frameworks agree on the category list? | Compare BFO, DOLCE and UFO row by row |
| `Q-101` | Is mode a dimension or a qualification of a value? | Test a deontic and a descriptive constraint with the same content |
| `Q-102` | Is provenance a dimension or a property of a source? | Test a stipulated and a discovered constraint |
| `Q-103` | Does the dimension architecture change the 21 assignments? | Re-score the assignments on each dimension |
| `Q-104` | Is the five-dimension-value minimum stable under a second reviewer? | Repeat the strict rule |

Ten hypotheses are added, `UF-H59` to `UF-H68`:

| Id | Hypothesis | Killed by |
| --- | --- | --- |
| `UF-H59` | The five kinds are four categories and one role | A kind that is neither a category nor a role |
| `UF-H60` | Constraint is a role, not a category | A framework with constraint as a top-level category |
| `UF-H61` | State is a configuration, not a kind | A state with no particulars, attributes or relations |
| `UF-H62` | Representation is a seven-role schema | A domain that needs a different role set |
| `UF-H63` | Every reduction changes a role | A cell that changes only a category |
| `UF-H64` | The six descriptive questions are preserved in all eight domains | A descriptive cell that fails |
| `UF-H65` | Emergence is not a category | An emergent item that is not a representation, theorem, composition or dynamical property |
| `UF-H66` | No framework has constraint or relation as a top-level category | A framework that does |
| `UF-H67` | The Phase Eight range collapses to five dimension-values | A state or representation that adds a primitive |
| `UF-H68` | Mode and provenance are cross-cutting, not kinds | An evaluative distinction that needs a new kind |

Agenda steps 49 to 56: merge or keep the six dimensions; test constraint as a role; compare the three readings of relation; test configuration as a complex; test the abstract category; separate context from interpreter; test emergence; repeat the strict rule with a second reviewer.

## 17. Checker guards

The checker now enforces:

1. The register has 184 rows, `C-01` to `C-184`.
2. `W-phase-nine.md` exists and states the six dimensions, the category/role split, the configuration result and the collapse to five.
3. `phase9-dimensions.csv` has 6 rows: 4 primary and 2 cross-cutting; 34 values.
4. `phase9-categories.csv` has 6 rows: 5 simple and 1 derived.
5. `phase9-roles.csv` has 8 rows: 4 single-category and 4 cross-categorical.
6. `phase9-dynamic.csv` has 5 rows.
7. `phase9-kinds.csv` has 5 rows: 4 category-plus-role and 1 role-only; 1 has no category.
8. `phase9-state.csv` has 4 rows: 1 configuration, 1 abstract, 1 occurrent, 1 realizable attribute; 0 simple state kinds.
9. `phase9-representation.csv` has 6 rows: 5 preserved and 1 weakened; 7 roles.
10. `phase9-frameworks.csv` has 8 rows: 0 constraint top-level, 0 relation top-level, 27 of 48 coverage.
11. `phase9-compatibility.csv` has 30 rows: 10 role-only, 20 both and 0 category-only; the five grades are unchanged.
12. `phase9-systems.csv` has 56 rows in 8 domains: 52 preserved, 4 weakened and 0 lost; 48 of 48 descriptive.
13. `phase9-modes.csv` has 6 rows and 0 new kinds.
14. The frameworks remain separate: no dimension is mapped to a process, and no seventh slot is added.

The guards check the record, not the world.

## 18. The completion criterion

The criterion was to determine whether the Encyclopedia requires multiple coordinated classification dimensions instead of one universal list of kinds.

| Question | Answer |
| --- | --- |
| Does it require multiple dimensions? | **Yes.** Six dimensions, four primary and two cross-cutting. |
| Are the five kinds equivalent? | **No.** Four are categories; one is a role. |
| Is constraint a category? | **No.** It is the governor role, carried by four different categories. |
| Is state a kind? | **No.** It is a configuration, a complex of the simple categories. |
| Is representation a kind? | **No.** It is a seven-role schema. |
| Is there a universal list? | **No.** The list was a compression of dimensions. |
| What is the count? | Five dimension-values: four categories plus the governor role. |
| What is preserved? | Frameworks A and B, the six slots, the 42-cell field, every prior assignment and matrix. |

**The one sentence to carry forward.** The Encyclopedia needs six coordinated dimensions, not one list of kinds, and the five Phase Eight kinds were four categories and one role.

**No minimal primitive set is declared.** The primitive-relation count stays tabled (`Q-58`). The category count is a register, not a census.
