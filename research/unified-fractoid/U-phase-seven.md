# U. Phase Seven: typed ontology and relation semantics

| Field | Value |
| --- | --- |
| Question | What kinds of things can exist in the explanatory architecture, and what rules govern their relationships? |
| Answer | **Six kinds, one primitive kind, five conditionally derivable, none losslessly reducible.** The kinds are distinct as roles, not as disjoint sorts: all 21 relation types carry a second kind. Eleven of the 21 are relations. The other ten are operations, properties, a constraint and a representation. |
| Method | Define the kinds, test distinctness by signature and by reduction, re-read the 21 types and the Phase Six models under the kinds, then test six vocabularies on the same 21 types |
| Data | `data/phase7-types.csv` (8 kinds), `data/phase7-semantics.csv` (21 types), `data/phase7-compatibility.csv` (36 cells), `data/phase7-vocabularies.csv` (6 vocabularies), `data/phase7-witnesses.csv` (30 models), `data/phase7-systems.csv` (7 systems), `data/phase7-results.csv` (172) |
| Code | `lab/phase7_lab.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Internal record, not peer review. |
| Date | 14 December 2026 |

## 1. The question, and the answer

Phase Six asked how many primitives there are. Its audit showed that the question was premature: the count depended on what counted as a relation. Phase Seven asks the prior question.

**The answer.**

1. **Six kinds carry the 21 types with no loss, and no five-kind vocabulary does.** Entities and relata; properties and distinctions; relations; operations and processes; constraints and conditions; representations and measurements.
2. **The kinds are roles, not boxes.** All 21 types carry a primary kind and a second kind. The same word can name a relation in one use and an operation in another. A type label alone does not fix the kind.
3. **Only entities are primitive as a kind.** The other five are conditionally derivable, each with a stated loss. No kind is losslessly reducible to another: 0 of 30 off-diagonal reductions is lossless.
4. **The Phase Six error is explained.** Phase Six treated operations, a constraint and a representation as relations. Those are exactly the three kinds that are expressible in relational terms only with loss.
5. **The primitive count is tabled.** This record does not choose a number of primitive relations. It shows why the number moved: the kinds were mixed.

## 2. Why the question changed

The Phase Six audit found five problems with the primitive search:

- the reconciliation could not fail;
- sixteen "derived" types had no derivation;
- distinction is a precondition, not a relation;
- four types need a relatum the five cannot supply;
- closure is reading-dependent.

Each problem has the same shape: a **kind** error. Distinction is a condition. Measurement is a representation. Composition is an operation. Identity is a constraint. Cause, regulation and verification carry operations. The vocabulary was one kind pretending to be all kinds. That is why a count was the wrong output.

## 3. The six kinds

Eight rows are recorded: six adopted and two candidates. Each row states a definition, instances, non-instances, how it participates in other kinds, what it derives from, and its assumptions.

| Id | Kind | Definition, in one line | Derived from | Verdict |
| --- | --- | --- | --- | --- |
| `K1` | Entity and relatum | A bearer: what can be named, counted and used as an argument | Nothing. Every other kind presupposes a bearer | **Adopted, primitive** |
| `K2` | Property and distinction | What can be attributed to an entity, or used to separate it | `K3` as a monadic relation, with loss | Adopted, conditional |
| `K3` | Relation | What connects or orders relata; it has a truth value, not an output | `K2` as a relational property, with loss | Adopted, conditional |
| `K4` | Operation and process | What acts on an entity or a state and yields an entity, state or event | `K3` plus time, with loss of the change | Adopted, conditional |
| `K5` | Constraint and condition | What limits, enables or governs possible states; it is modal | `K3` as a relation on a state space, with loss of modality | Adopted, conditional |
| `K6` | Representation and measurement | How something is described, observed or quantified; a vehicle stands for a content | `K3` and `K2` as a relation plus an interpretation, with loss of standing-for | Adopted, conditional |
| `K7` | State (candidate) | A complete assignment of properties to an entity at a time | `K1` and `K2`, with loss of the entity | Candidate, open |
| `K8` | Norm or value (candidate) | What says how something ought to be, or what it is for | Not derived from `K5` without loss | Candidate, open |

**Counts.** 8 kinds: 6 adopted and 2 candidates. 1 primitive kind and 5 conditional. 0 lossless derivations. 3 subdivisions proposed and 0 decided: property as universal or trope, operation as discrete or extended, measurement as representation plus procedure.

**Why `K7` and `K8` are candidates, not adopted.** Potential and actuality need a state, and every operation has a state as its domain. Verification and function need a standard that a descriptive constraint does not carry. Neither candidate is needed for the 21 types to be stated. Both are needed to explain why some of them matter. They stay open (`Q-74`, `Q-75`).

## 4. Are the kinds distinct?

Distinctness was tested in two ways.

### 4.1 By signature

Each kind has a signature: what it takes, what it yields, and whether it has an output.

| Kind | Takes | Yields | Output |
| --- | --- | --- | --- |
| Entity | nothing; it is the argument | itself | none |
| Property | one bearer | truth value | none |
| Relation | two or more relata | truth value | none |
| Operation | a state or an entity | a state, an entity or an event | **yes** |
| Constraint | a state space, a relation or an operation | permitted or excluded | none |
| Representation | a source and a vehicle | a content that stands for the source | **yes, a symbol** |

**The result.** Two kinds yield an output (`K4`, `K6`); four do not. Three take one argument or a state space (`K2`, `K4`, `K5`); one takes two or more relata (`K3`). No two rows coincide. The signature separates the kinds. It does not separate the words: `R05` "composition" is an operation, and "is composed of" is a relation with the same name.

### 4.2 By reduction

Thirty off-diagonal cells ask: can this kind be stated as that kind without loss? The tokens are `y` lossless, `p` partial, `n` impossible.

| Source \ Target | Entity | Property | Relation | Operation | Constraint | Representation |
| --- | --- | --- | --- | --- | --- | --- |
| Entity | — | n | n | n | n | n |
| Property | n | — | p | n | p | p |
| Relation | p | p | — | n | p | p |
| Operation | p | p | p | — | p | p |
| Constraint | p | p | p | p | — | p |
| Representation | p | p | p | p | p | — |

**The counts.** 0 lossless, 22 partial, 8 impossible. Density 0.733.

**The result.** No kind collapses into another. That is what makes the six a type system and not a list of synonyms. But only three kinds have impossible targets: entity, property and relation. Operation, constraint and representation are expressible in every other kind **with loss**. Those three are therefore the kinds most likely to be absorbed by a relational vocabulary, and they are exactly the three that Phase Six absorbed.

**The class.** `PROPOSAL` for the matrix. `INFERENCE` for the density result. The matrix is one author's judgment; a second reviewer could move a `p` to an `n`.

## 5. The 21 types under the kinds

Every Phase Six type is carried forward. None is dropped. The primary kind is what the type is; the second kind is what the pair's other member is, or a second reading of the same type.

| Type | Primary kind | Second kind | Type | Primary kind | Second kind |
| --- | --- | --- | --- | --- | --- |
| `R01` identity and distinction | Constraint | Relation | `R12` potential and actuality | Property | State |
| `R02` part and whole | Relation | Entity | `R13` emergence and reduction | Operation | Relation |
| `R03` containment and boundary | Relation | Property | `R14` location | Relation | Entity |
| `R04` connection and separation | Relation | Property | `R15` constitution | Relation | Entity |
| `R05` composition and decomposition | **Operation** | Relation | `R16` instantiation | Relation | Entity |
| `R06` dependency and independence | Relation | Property | `R17` regulation | **Operation** | Relation |
| `R07` cause and effect | Relation | Entity | `R18` measurement | **Representation** | Operation |
| `R08` input and output | Relation | Entity | `R19` precedence | Relation | Entity |
| `R09` transformation and preservation | **Operation** | Property | `R20` function | **Property** | Relation |
| `R10` symmetry and asymmetry | **Property** | Relation | `R21` similarity | Relation | Representation |
| `R11` scale and level | **Property** | Relation | | | |

**The counts.** Primary: 11 relations, 4 operations, 4 properties, 1 constraint, 1 representation, 0 entities. Second kind: all 21 have one.

**The result.** Eleven of twenty-one types are relations. Phase Six was right about half the list and wrong about the rest. The words did not change; the kind did.

**No entity is a type.** `K1` has no member in the 21. Entities are the arguments, not the relation types. That is why an entity never appears as a primary kind in this table, and why the count of "kinds used" is five, not six.

## 6. The fourteen named items

The task named fourteen items for special attention. Two of them are not Phase Six types: determination is a primitive, and observation and verification were header fields.

| Item | Primary kind | Second kind | Why |
| --- | --- | --- | --- |
| Identity | Constraint | Relation | It is a condition on relata, not a connection between them |
| Part and whole | Relation | Entity | A partial order; the whole is the second relatum |
| Connection | Relation | Property | Symmetric, no output |
| Dependence | Relation | Property | Directed, modal, no output |
| Determination | Operation | Relation | A map applied to a domain yields a codomain |
| Instance | Relation | Entity | A type is not an instance and the relation has no output |
| Location | Relation | Entity | An occupation relation between a thing and a region |
| Temporal precedence | Relation | Entity | A strict order on events |
| Measurement | **Representation** | Operation | A record stands for a source, under a procedure |
| Similarity | Relation | Representation | A comparison that needs a measure |
| Transformation | **Operation** | Property | It acts on a state and preserves a structure |
| Regulation | **Operation** | Relation | It acts on a target determination |
| Observation | **Representation** | Operation | It yields a record that stands for a state |
| Verification | **Operation** | Norm (candidate) | It checks a claim against a standard, not against a fact alone |

**The counts.** 7 relations, 4 operations, 2 representations, 1 constraint. Verification needs the candidate normative kind (`K8`): a check is against a standard, and a standard is not a fact.

## 7. Relation semantics

Every type has a full row in `data/phase7-semantics.csv`: arity, domain, codomain, direction, reflexivity, symmetry, transitivity, whether it composes, under what condition, whether composition preserves meaning, and whether it is explanatorily reducible.

**The totals.**

| Field | Yes | Conditional | No | Not applicable |
| --- | --- | --- | --- | --- |
| Composes | 5 | 8 | 8 | 0 |
| Composition preserves meaning | 6 | 5 | 10 | 0 |
| Explanatorily reducible | 6 | 6 | 8 | 1 |

**The signatures are not uniform.** There are 12 distinct arity strings and 10 binary types. The 21 types are not one formal object with 21 names.

**The four-place outlier.** `R18` measurement has arity 4: source, instrument, observer and record. It is the only four-place type, and it is the only representation. Phase Six treated it as a two-place relation plus hidden arguments. The type system makes the hidden arguments explicit.

## 8. Closure is not explanation

Thirteen types compose, 5 unconditionally and 8 under a stated condition. Of those thirteen, **six preserve their meaning under composition and seven weaken or lose it**.

| Group | Types | What happens |
| --- | --- | --- |
| Composes, preserves | `R02`, `R03`, `R08`, `R10`, `R14`, `R19` | The composite is the same relation |
| Composes, weakens | `R05`, `R06`, `R09`, `R11`, `R17` | The composite holds only under a condition |
| Composes, loses | `R07`, `R13` | A causal chain is not a cause; a reduction of a reduction is not emergence |
| Does not compose | `R01`, `R04`, `R12`, `R15`, `R16`, `R18`, `R20`, `R21` | No composite of the same type |

**Four composable types are not explanatorily reducible**: `R02` (primitive), `R07`, `R09` and `R13` (partial). This is the precise form of the owner's point: representing a relation through another relation does not explain it.

**A worked case, measurement.** Compose two measurements: a thermometer reads a body, and a camera reads the thermometer. The second record is a measurement of the thermometer, not of the body, unless a calibration relation is added. Closure fails, and meaning fails. The type table records both.

## 9. Alternative vocabularies

Six vocabularies were scored on the same 21 types. A type is **covered** when its primary kind is in the vocabulary, **partial** when only its second kind is, and **missing** otherwise.

| Vocabulary | Kinds | Covered | Partial | Missing | Covers without loss |
| --- | --- | --- | --- | --- | --- |
| `V1` entity and relation | 2 | 11 | 7 | 3 | No |
| `V2` add property | 3 | 15 | 5 | 1 | No |
| `V3` add operation | 3 | 15 | 5 | 1 | No |
| `V4` add representation | 4 | 16 | 4 | 1 | No |
| `V5` add constraint | 5 | 20 | 1 | 0 | No |
| `V6` all six | 6 | 21 | 0 | 0 | **Yes** |

**The result.** The Phase Six vocabulary is `V1`-shaped: entities and relations. It covers 11 of 21 types and misses three entirely. Only the six-kind vocabulary covers all 21 without loss. Five kinds leave measurement partial, because representation is the kind that a procedure and a symbol add.

**What this does not show.** It does not show that six is the smallest possible vocabulary. It shows that six is the smallest of the six tested. A different decomposition could do better (`Q-76`).

**The test is arithmetic on the assignments.** Each kind is the primary kind of at least one type, so a vocabulary without it leaves that type partial or missing. The evidence is therefore the assignment, and the assignment is a judgment. The test shows that these six assignments cannot be reduced to five without loss. It does not show that the assignments are forced.

## 10. The witnesses re-read by kind

The 30 Phase Six models were re-read. Each held type was replaced by its primary kind.

**The counts.** The 30 models hold 85 type instances: 25 relations, 30 constraints, 20 operations, 8 properties, 2 representations and 0 entities.

| Measure | Value |
| --- | --- |
| Held type instances | 85 |
| Non-relation instances | 60 |
| Non-relation share | 0.7059 |
| Models with more than one kind | 29 |
| Models with one kind | 1 |

**The result.** Seventy-one percent of the witness content is not relational. `R01` alone supplies 30 of the 60 non-relational instances, because every model holds it. Without `R01`, 30 of 55 instances are non-relational, a share of 0.5455. The witness family was sound in Phase Six, and it was misdescribed: it tests a mixed vocabulary, not a family of relations.

**The limit.** This is a re-reading of the same 30 finite models. It does not add a model and it does not show that the kind assignments are forced.

## 11. The seven systems re-read by kind

The 147 cells carry 84 `y` and 16 `p`. Each held cell now has a kind.

| System | `y` | Relational | Non-relational | `p` |
| --- | --- | --- | --- | --- |
| `S1` ideal crystal | 11 | 5 | 6 | 1 |
| `S2` crystal with a vacancy | 12 | 8 | 4 | 2 |
| `S3` polymer chain | 10 | 7 | 3 | 5 |
| `S4` bone | 17 | 10 | 7 | 3 |
| `S5` two-scale graph | 11 | 5 | 6 | 2 |
| `S6` rewrite system | 10 | 5 | 5 | 1 |
| `S7` fibre bundle | 13 | 7 | 6 | 2 |
| **Total** | **84** | **47** | **37** | **16** |

**The result.** Fifty-six percent of the held cells are relations. Forty-four percent are operations, properties, constraints or representations. A profile built only from relations would drop 37 held cells, including every measurement, every symmetry, every scale and the whole of composition.

**The limit.** The kinds are assigned at the type level, not the cell level. A cell could carry a different kind in a different system; that is `Q-77`.

## 12. The completion criterion

The criterion was: distinguish what exists, what properties it has, how it relates, what acts upon it, what constrains it, and how it is represented or measured.

| Question | Kind | Answer |
| --- | --- | --- |
| What exists? | `K1` entity | The relata |
| What properties does it have? | `K2` property | Attribution and distinction |
| How does it relate? | `K3` relation | Connection and order |
| What acts upon it? | `K4` operation | Action, process and change |
| What constrains it? | `K5` constraint | Permission, prohibition and boundary |
| How is it represented or measured? | `K6` representation | Description, observation and quantity |

**The result.** Six questions, six kinds, one kind per question and no kind left over. Each kind answers one question, and each question has one kind. Kinds overlap at the level of items, not at the level of questions. That is the test the record was asked to pass.

**No minimal primitive set is declared.** `K1` is the only primitive kind, and that is a kind-level statement, not a count of primitive relations. `Q-58` remains open.

## 13. What is preserved

- **Framework A** (six foundations and seven processes) and **Framework B** (thirteen principles) stay separate. No kind is mapped onto a process, and no process is derived from a kind.
- **The six explanatory slots** stay separate from both and from the kinds. A slot is a question about a system; a kind is a category of item. No seventh slot is added.
- **The 42-cell field, the historical matrices and the owner's terminology** are unchanged.
- **Phases Two to Six and the Phase Six audit** are unchanged. Phase Seven adds a layer and re-reads two tables; it does not rewrite them.

## 14. Limits

1. **The kinds are roles.** All 21 types carry two kinds, so a word alone does not fix its kind. The role label must be stated per use.
2. **The assignments are one author's judgment.** A second reviewer could move `R10` from property to relation, or `R17` from operation to relation.
3. **The matrix is a judgment.** Twenty-two partial reductions and eight impossible ones are readings, not theorems.
4. **The vocabulary test is internal.** It scores six vocabularies on 21 types. A seventh vocabulary could score better.
5. **The witness re-reading is finite.** 30 models, no new structure.
6. **The system profile is cell-level by type, not by use.** `Q-77` records the gap.
7. **The two candidates are unresolved.** State and norm are needed for explanation and are not needed for the 21 types. Adopting them would change the count.
8. **No physical experiment was run.** The record is a formal vocabulary, and the systems remain the test.

## 15. Register and questions

Eleven concepts are added, `C-150` to `C-160`, for a total of 160.

| Id | Term | Class | What it adds |
| --- | --- | --- | --- |
| `C-150` | Kind (typed ontology) | `PROPOSAL` | A category of item defined by signature, not by a list of members |
| `C-151` | Kind signature | `PROPOSAL` | What a kind takes, what it yields and whether it has an output |
| `C-152` | Kind role | `INFERENCE` | A kind assigned to a use of a word, not to the word |
| `C-153` | Kind-mixed type | `OBSERVATION` | A type whose pair names two kinds |
| `C-154` | Lossless reduction | `INFERENCE` | A reduction that keeps the defining feature; none found |
| `C-155` | Partial reduction | `INFERENCE` | A reduction that states the kind and loses its defining feature |
| `C-156` | Candidate kind | `QUESTION` | State and norm: needed for explanation, not for the 21 types |
| `C-157` | Meaning-preserving composition | `INFERENCE` | A composite that is the same relation, not only a closed operation |
| `C-158` | Kind profile | `PROPOSAL` | A system profile reported by kind as well as by token |
| `C-159` | Four-place measurement | `ESTABLISHED` | Source, instrument, observer and record; the arity that Phase Six hid |
| `C-160` | Relational absorption | `INFERENCE` | The loss of a non-relational kind into a relational vocabulary |

Seven questions are added, `Q-74` to `Q-80`:

| Id | Question | Route |
| --- | --- | --- |
| `Q-74` | Is state a seventh kind, or a property of an entity at a time? | Try to state every operation domain without a state |
| `Q-75` | Is norm a seventh kind? | Try to state verification without a standard |
| `Q-76` | Is six the smallest kind vocabulary, or only the smallest tested? | Search for a five-kind vocabulary with no partial type |
| `Q-77` | Can a profile cell carry a kind, not only a type? | Re-score one system with a kind per cell |
| `Q-78` | Is property a kind or a role? | Decide the universal-versus-trope assumption |
| `Q-79` | Does an operation need time as a separate kind? | State an operation with no temporal parameter |
| `Q-80` | Is representation normative or causal? | Define standing-for without a norm |

Six hypotheses are added, `UF-H43` to `UF-H48`:

| Id | Hypothesis | Killed by |
| --- | --- | --- |
| `UF-H43` | Six kinds separate the 21 types without loss, and five do not | A five-kind vocabulary with no partial type |
| `UF-H44` | No kind is losslessly reducible to another | One lossless off-diagonal reduction |
| `UF-H45` | The Phase Six error was relational absorption of three kinds | A Phase Six type that cannot be assigned a non-relational kind |
| `UF-H46` | Closure and explanatory reduction come apart | A type that composes, loses meaning and is still explained by the composite |
| `UF-H47` | Verification needs a normative kind | A statement of verification with no standard |
| `UF-H48` | A kind profile changes the reading of a system | Two systems with the same token profile and different kind profiles |

Agenda steps 35 to 40: test state; test norm; search a five-kind vocabulary; re-score one system with a kind per cell; decide property as kind or role; state representation without a norm.

## 16. Checker guards

The checker now enforces:

1. The register has 160 rows, `C-01` to `C-160`.
2. `U-phase-seven.md` exists and states the six kinds, the role result and the tabled count.
3. `phase7-types.csv` has 8 rows: 6 adopted and 2 candidates; 1 primitive and 5 conditional.
4. `phase7-semantics.csv` has 21 rows, one for each `R01` to `R21`, with a valid kind, arity, direction, composition, meaning and reduction token.
5. `phase7-compatibility.csv` has 36 cells: 6 self, 0 lossless, 22 partial and 8 impossible.
6. `phase7-results.csv` reproduces 11 relational types, 13 composable types, 7 weakened, 4 without reduction, the vocabulary counts 11/15/15/16/20/21, 85 held type instances, 60 non-relational, and 84 profile cells with 47 relational.
7. `phase7-witnesses.csv` has 30 rows and `phase7-systems.csv` has 7 rows and 31 columns.
8. The seven frameworks remain separate: no kind is mapped to a process, and no seventh slot is added.

The guards check the record, not the world.
