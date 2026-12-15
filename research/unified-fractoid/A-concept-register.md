# A. Master concept register

| Field | Value |
| --- | --- |
| Deliverable | A |
| Data | `data/concepts.csv` (260 rows). This file explains the register; it does not repeat it. |
| Decision log | `data/decisions.csv` |
| Status | `RESEARCH RECORD — NOT APPROVED` |

## 1. Why the register is a CSV and not a table here

The repository rule is "no duplication: a file lives in one place". A register that exists twice drifts. So the data is in `data/concepts.csv` and this file holds only the schema, the absences, and the four groups.

## 2. Schema

| Column | Meaning | Allowed values |
| --- | --- | --- |
| `id` | Stable register id | `C-01` … `C-272` |
| `term` | The term as written by its source | free text |
| `class` | The directive's label | `ESTABLISHED`, `USER CONCEPT`, `USER CONCEPT / SYNTHESIS`, `INFERENCE`, `PROPOSAL`, `HYPOTHESIS`, `QUESTION`, `CONFLICT`, `UNKNOWN` |
| `definition` | The definition held, or `NONE` | quoted owner wording, a cited external definition, or `NONE` |
| `source` | Where the definition is | repository path, or full citation |
| `register_status` | What state the record is in | `RECOVERED`, `RECOVERED as labels`, `RECOVERED as list`, `RECOVERED as rule`, `NAME ONLY`, `PROPOSED`, `PROPOSED as project number`, `CONFIRMED`, `WORKING DEFINITION`, `TESTED`, `OPEN`, `NOT IN REPOSITORY`, `HISTORICAL`, `PUBLISHED`, `PUBLISHED as thesis`, `CONFLICT` |
| `next_step` | The smallest action that would move it | free text |

Three rules apply to every row:

1. A `USER CONCEPT` row may not carry a definition that the owner did not write. If the repository has no definition, the cell reads `NONE`.
2. An `ESTABLISHED` row may not be used as evidence for an architectural claim. It is evidence for the external term only.
3. A `CONFIRMED` row means the owner has fixed its status, not that its content is defined. `C-14` is confirmed as Framework B and still has no per-principle definition.

## 3. The four groups

| Group | Ids | Count | What it answers |
| --- | --- | --- | --- |
| Project concepts | `C-01`–`C-26`, `C-67` | 27 | What the owner has named, defined, or confirmed |
| Mathematics and computation | `C-27`–`C-56` | 30 | What the established relatives are |
| Physics, biology and cosmology | `C-57`–`C-64` | 8 | What the reconstruction rests on |
| Negative and boundary findings | `C-65`–`C-66` | 2 | What does not exist, and where verification stops |
| Tested proposals and scope rulings | `C-68`–`C-78` | 11 | What the three invariances test, what the owner fixed as scope, and the Phase Three results |
| Phase Three and Phase Four | `C-79`–`C-100` | 22 | Physical correspondence, coarse-graining, failure types and the audit findings |
| Phase Five architecture | `C-101`–`C-113` | 13 | The six-slot record, composition topology, the multi-operation model and the audit findings |
| Phase Six relation architecture | `C-114`–`C-134` | 21 | The five primitives, the twenty-one relation types, the reconciliation and the separation and closure tests |

## 4. The load-bearing absences after the 13 December decisions

These are the rows where the register still says `NONE`, or where a name has no definition. They are the reason the programme cannot yet define the architecture's content. They are listed here because a reader who skims the CSV will miss them.

| Id | Term | What is missing | What would close it |
| --- | --- | --- | --- |
| `C-03` | Fractoid | Every definition of the **component** term. The Unified Fractoid now has a working definition (`C-02`); the component Fractoid does not | The owner's provisional definition, or a statement that `C-02` replaces it |
| `C-04` | Fulcrumoid | Every definition. The record holds a name, a naming sentence, six absences, five questions | The owner's provisional definition, or a statement that it is superseded |
| `C-06` | Recursive Arithmetic (`RA-01`) | Every definition. The identifier is reserved | The owner's statement, or a ruling that it is the same as `GA-01` |
| `C-11` | Six cosmic foundations | The **names** are confirmed (Q-03). There is no definition of Space, Time, Matter, Energy, Information or Waves as a foundation | One sentence per foundation |
| `C-12` | Seven cosmic processes | The **names** are confirmed (Q-03). There is no definition of Containment, Exchange, Regulation, Observation, Decomposition, Generation or Integration | One sentence per process |
| `C-14` | Thirteen principles | Framework B is confirmed (Q-05). There is no definition and no test for any of the thirteen | One sentence per principle |
| `C-15` | Thirteen principalities | Twelve labels, no definitions. `P-13` has a proposal. Not one of the two canonical frameworks | One sentence per label |
| `C-21` | Filter (`FLT-01`) | Every definition. The audit says Filter has three sub-components (Enlightenment, Observation, Inference) that are not in the framework | The owner's statement of the three |
| `C-22` | Universal Frequency | Every definition | The owner's statement |
| `C-23` | Blanket effect (`BLK-01`) | Every definition. Owner rule: relational, and not `P-13` | The owner's statement |

**Why these are absences and not gaps in the work.** The owner's rule, recorded at `src/framework/architecture-working-map.md` §7, is that he will not fill spaces with invented definitions and attribute them to himself. This register keeps that rule.

## 5. The two canonical frameworks, and one register that is not canonical

Decision `Q-05` fixes the status: **Framework A and Framework B are both canonical in their own right, and must not be merged or substituted.** The numeric register is a third list. It is retained as a record and is not one of the two frameworks.

### 5.1 Framework A: the Cosmic Cycle

| # | Six foundations | Seven processes |
| --- | --- | --- |
| 1 | Space | Containment |
| 2 | Time | Exchange |
| 3 | Matter | Regulation |
| 4 | Energy | Observation |
| 5 | Information | Decomposition |
| 6 | Waves | Generation |
| 7 | — | Integration |

`6 + 7 = 13`, and `6 × 7 = 42`. Decision `Q-03` makes this the canonical field. The canonical matrix is `data/field-42.csv`.

### 5.2 Framework B: the Thirteen Principles

| # | Principle | # | Principle |
| --- | --- | --- | --- |
| 1 | Potential | 8 | Differentiation |
| 2 | Activation | 9 | Integration |
| 3 | Expression | 10 | Emergence |
| 4 | Interaction | 11 | Synchronization |
| 5 | Deconstruction | 12 | Verification |
| 6 | Reconstruction | 13 | Universal Reconnection |
| 7 | Filter | | |

Decision `Q-05`: canonical, in its own framework, with no merge into Framework A.

### 5.3 The numeric register: not one of the two frameworks

| # | Label | # | Label |
| --- | --- | --- | --- |
| 1 | UNITY | 8 | RECURRENCE / BALANCE |
| 2 | DUALITY | 9 | THREEFOLD COMPLETION |
| 3 | TRIAD | 10 | DECAD / DECIMAL COMPLETION |
| 4 | STRUCTURE | 11 | BEYOND TEN |
| 5 | HUMAN SCALE / UNRESOLVED ROLE | 12 | ORDERED MULTIPLICITY |
| 6 | RELATIONSHIP / PERFECT NUMBER | 13 | UNIVERSAL RECONNECTION |
| 7 | FOUNDATIONAL DIMENSIONS | | |

`registry/principalities.json`: 13 named, 0 defined, 1 proposed (`P-13`). The labels are owner labels, not repository names.

### 5.4 What the three lists show

- Framework A and Framework B share exactly one name, `Universal Reconnection`, at position 13 in B. Framework A has no `Universal Reconnection`; its 13th item is `Integration`. So the match is between B and the numeric register, not between A and B.
- Framework A and Framework B share the word `Integration`, at different positions and in different roles.
- Framework A and Framework B share the stems `Decomposition`/`Deconstruction`. A stem is not an identity.
- No list is a definition of another. The decision forbids a merge.

**A shared count is not a connection** (`research/architecture/thirteen-part-architecture.md` §2–§3). The table is here to show exactly how small the overlap is, not to invite a mapping.

## 6. The one owner statement the register cannot classify

Framework A contains the owner's statement **"X is the time. Time is X."** (`directive §6`). `X` is a placeholder. No repository file contains the sentence.

What the 13 December decision does fix: Time is a **cross-cutting variable** and must not become an ordinary column. What it does not fix: what `X` names. The register marks it `USER CONCEPT` with definition `NONE` and status `OPEN`. `G-open-questions.md` `Q-07` lists the candidate readings without choosing one.

## 7. Rows that changed on 13 December 2026

| Finding | Effect on the register |
| --- | --- |
| `Q-01` fixed a working definition of the Unified Fractoid | `C-02` becomes `USER CONCEPT / SYNTHESIS` with status `WORKING DEFINITION` |
| `Q-03` fixed the canonical six and seven | `C-11`, `C-12`, `C-13` become `CONFIRMED`; `C-17` becomes the canonical field |
| `Q-05` kept both thirteen-item frameworks | `C-14` becomes `CONFIRMED`; `C-15` is recorded as a non-canonical register |
| The committed matrix is preserved, not canonical | `C-67` added as `HISTORICAL`; `C-25` moves from `CONFLICT` to `HISTORICAL` |
| The four transformations have owner definitions | `C-07`–`C-10` are `RECOVERED` (statement, not condition) |
| Shkuratov and Brey exist and are different | `C-34`, `C-35` are `ESTABLISHED`, with the thesis's unpublished status recorded |
| `Transcendent algebra` is a 1921 language project | `C-56` is `ESTABLISHED` historical fact, and the project term stays a project term |
| The owner fixed the scope and the model-nature boundary | `C-72` and `C-73` are added as `CONFIRMED` owner concepts (`S-01`); no experiment changed |
| Phase Three tested the invariances externally | `C-68`, `C-69` and `C-70` are revised to name their refinement and law; `C-74` to `C-78` are added |
| The strong criterion is separated from the weak one | `C-68` records `S_weak`, `S*` and `S**`; the external matrix reports both |

## 8. Phase Five additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-101` | Architecture slot | `PROPOSED` | Six questions: existence, relation, formation, operation, transformation and emergence |
| `C-102` | Representation declaration | `PROPOSED` | State the object and its domain before a test |
| `C-103` | Composition topology | `TESTED` | The partition changes the whole-system strength |
| `C-104` | Plural architecture | `PROPOSED` | Different slots may use different mathematics |
| `C-105` | Multi-operation schedule | `TESTED` | Four maps; only the full set reaches the stated final state |
| `C-106` | Architecture-dependent property | `TESTED` | Constituents and local law do not determine the property |
| `C-107` | Architecture record | `PROPOSED` | Six slots, five outcomes, no global verdict |

## 9. Phase Five audit additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-108` | Slot outcome definition | `PROPOSED` | Descriptive slots and testable slots use the same tokens with different meanings |
| `C-109` | Per-slot representation profile | `PROPOSED` | Six tokens per system; the single or multi summary is derived |
| `C-110` | Cell-level evidence | `TESTED` | 42 cells, each with a source, a class and a confidence |
| `C-111` | Record header | `PROPOSED` | Boundary, observer and verification before the six slots |
| `C-112` | Architecture coverage | `PROPOSED` | The six slots are an explanatory core, not a complete ontology |
| `C-113` | Framework comparison | `PROPOSED` | One direct match in each framework; no merge |

## 10. Phase Six additions, 14 December 2026

Twenty-one concepts, `C-114` to `C-134`, record the relation vocabulary: five relation primitives, twenty-one relation types, derivation depth, entailment closure, the twenty-three witness structures, the seven-system profile, regulation and measurement as relations, and the header grounding. They are listed in `data/concepts.csv`, not repeated here.

## 11. Phase Six audit additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-135` | Audit falsifier | `PROPOSED` | A source relation that cannot be stated with the five |
| `C-136` | Primitive precondition | `TESTED` | A condition on relata, not a relation |
| `C-137` | Relational base | `TESTED` | The four relations that remain when the precondition is removed |
| `C-138` | Derivation verdict scale | `PROPOSED` | Primitive, derived, conditional, partial, trivial |
| `C-139` | External relatum | `TESTED` | A relatum the scored system does not contain |
| `C-140` | Representation gap | `TESTED` | A symbol standing for a state is not a morphism |
| `C-141` | Structural witness evaluation | `TESTED` | Evaluate the structure, not the label |
| `C-142` | Probe witness | `TESTED` | A witness built to break an entailment |
| `C-143` | Entailment class | `TESTED` | Tautological, definitional or substantive |
| `C-144` | Reading-dependent closure | `TESTED` | Closure that depends on which relation is meant |
| `C-145` | Observer-relative cell | `TESTED` | A profile cell whose relatum is outside the system |
| `C-146` | Primitive-count range | `TESTED` | The evidence supports four to six |
| `C-147` | Source primitive loss | `TESTED` | A source primitive translated into a derived type |
| `C-148` | Similarity measure | `TESTED` | The parameter that similarity needs |
| `C-149` | Realizable entity correction | `TESTED` | BFO has three kinds; quality is separate, which corrects `C-134` |

## 12. Phase Seven additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-150` | Kind (typed ontology) | `PROPOSED` | Entity, property, relation, operation, constraint, representation |
| `C-151` | Kind signature | `PROPOSED` | Arity, yielded value and output |
| `C-152` | Kind role | `TESTED` | A kind assigned to a use, not to a word |
| `C-153` | Kind-mixed type | `TESTED` | A type whose pair names two kinds |
| `C-154` | Lossless reduction | `TESTED` | No lossless reduction between kinds was found |
| `C-155` | Partial reduction | `TESTED` | 22 of 30 off-diagonal cells are partial |
| `C-156` | Candidate kind | `OPEN` | State and norm, not adopted |
| `C-157` | Meaning-preserving composition | `TESTED` | 6 of 13 composable types preserve meaning |
| `C-158` | Kind profile | `PROPOSED` | A profile by kind as well as by token |
| `C-159` | Four-place measurement | `PUBLISHED` | Source, instrument, observer, record |
| `C-160` | Relational absorption | `TESTED` | The loss of a non-relational kind into a relation vocabulary |

## 13. Phase Eight additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-161` | Kind count range | `TESTED` | The supported kind count is five to seven, not six |
| `C-162` | Coverage rule | `TESTED` | Loose primary coverage or strict two-kind coverage; the rule changes the count |
| `C-163` | Representation schema | `PROPOSED` | A vehicle, a standing-for relation, a convention and an interpretation; not a kind |
| `C-164` | Measurement schema | `PROPOSED` | Twelve roles; the four-place model is a special case |
| `C-165` | Measurand | `PUBLISHED` | The quantity intended to be measured (VIM 2.3) |
| `C-166` | Metrological traceability | `PUBLISHED` | A property of the result, tied to a reference by an unbroken calibration chain (VIM 2.41) |
| `C-167` | Measurement uncertainty | `PUBLISHED` | A parameter of the dispersion of values attributed to the measurand (VIM 2.26) |
| `C-168` | Verification and validation | `PUBLISHED` | Conformance to specified requirements versus fitness for an intended use (ISO 9000:2015) |
| `C-169` | Deontic mode | `PROPOSED` | Requirement, permission and prohibition as a mode of constraint |
| `C-170` | Teleological mode | `PROPOSED` | Function and purpose as a mode of property and constraint |
| `C-171` | Ontological base | `TESTED` | The assumptions that make a reduction impossible or conditional |
| `C-172` | Five-grade reduction | `PROPOSED` | Formal, lossless, functional, explanatory and conditional equivalence |

## 14. Phase Nine additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-173` | Classification dimension | `PROPOSED` | The question along which a classification is made; not a kind |
| `C-174` | Ontological category | `PROPOSED` | Particular, attribute, relation, occurrent, configuration and abstract |
| `C-175` | Explanatory role | `PROPOSED` | Bearer, attribute, connector, transformer, governor, vehicle, content and interpreter |
| `C-176` | Cross-categorical role | `TESTED` | Four of eight roles are carried by more than one category |
| `C-177` | Configuration | `PROPOSED` | A state as a complex of particulars, attributes and relations |
| `C-178` | Realizable attribute | `PUBLISHED` | A disposition that may exist without manifesting (BFO) |
| `C-179` | Relator | `PUBLISHED` | A relation reified as a dependent entity (UFO) |
| `C-180` | Representation context | `PROPOSED` | The seventh representation role; the cellular state for genetic information |
| `C-181` | Role-only reduction | `TESTED` | Ten of thirty cells change the role and keep the category |
| `C-182` | Dimension collapse | `TESTED` | The Phase Eight range of five to seven narrows to five |
| `C-183` | Framework coordination | `TESTED` | The architecture coordinates eight frameworks; it does not replace them |
| `C-184` | Emergence limit | `TESTED` | Four of eight systems weaken on emergence; it is not a category |

## 15. Phase Ten additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-185` | Four senses of relation | `TESTED` | Top-level category, fundamental type, reified relation, relational expression |
| `C-186` | Top-level entity category | `PUBLISHED` | A class in an entity taxonomy; a relation type is not one |
| `C-187` | Fundamental relation type | `PUBLISHED` | A relation the framework treats as foundational |
| `C-188` | Reified relation | `PUBLISHED` | A relation that is itself an entity, such as a UFO relator |
| `C-189` | Relational expression | `PUBLISHED` | A relation used in a logical language; all eight frameworks use them |
| `C-190` | Occurrent species | `PUBLISHED` | Process, event and temporal region; operation is a species of process |
| `C-191` | Real possible state | `PROPOSED` | A possible configuration, not a representation |
| `C-192` | Information-bearing structure | `PUBLISHED` | A pattern that carries information by covariation |
| `C-193` | Mode of bearing | `PROPOSED` | Causal, conventional or mixed; added to the representation schema |
| `C-194` | Translation mapping type | `PROPOSED` | Exact, partial, conditional or analogical |
| `C-195` | Level dimension | `OPEN` | A candidate seventh dimension: micro, meso, macro |
| `C-196` | Evidence meta-dimension | `TESTED` | The six labels classify claims, not items |

## 16. Phase Eleven additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-197` | Mereological level | `PUBLISHED` | A rank induced by parthood from a chosen base; derived and partial |
| `C-198` | Hierarchical level | `PUBLISHED` | A rank in a directed relation of constraint or control |
| `C-199` | Abstraction level | `PROPOSED` | The detail a description keeps; a property of the description |
| `C-200` | Level family | `TESTED` | Six senses, not one dimension; three covered, two add a value, one adds a claim |
| `C-201` | Four-part level field | `PROPOSED` | Base, composition, scale and organization |
| `C-202` | Weak emergence | `PUBLISHED` | Derivable only by simulation (Bedau 1997) |
| `C-203` | Strong emergence | `OPEN` | No test separates it from weak emergence |
| `C-204` | Cross-level relation | `TESTED` | Nine of eleven candidates qualify |
| `C-205` | Downward influence | `PUBLISHED` | Boundary condition, selection or control |
| `C-206` | Operation-as-rule | `TESTED` | An abstract item, atemporal, instantiated by many executions |
| `C-207` | Operation-as-execution | `TESTED` | An occurrent, located in time and recorded |
| `C-208` | Biological representation layer | `PROPOSED` | Five layers; representation needs the convention and the interpreter |
| `C-209` | Genetic code as convention | `OPEN` | The literal reading is contested |
| `C-210` | Scaling transformation | `PUBLISHED` | Eight recorded; none changes the organizational level |

## 17. Phase Twelve additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-211` | Reconstruction benchmark | `PROPOSED` | A system with established science and one numerical check |
| `C-212` | Level-field base rule | `PROPOSED` | The smallest constituents for which the model states the composition law |
| `C-213` | Level-field composition rule | `PROPOSED` | A closed list of six composition relations |
| `C-214` | Level-field organization score | `PROPOSED` | Five checks; a count, not a measure |
| `C-215` | Explanation score | `PROPOSED` | Seven criteria scored 0 to 2 |
| `C-216` | Explanation decision rule | `PROPOSED` | Highest total; a tie goes to the simpler reading |
| `C-217` | Verdict strength | `TESTED` | Clear, contested or tie, from the lead and the exclusive count |
| `C-218` | Reconstruction test | `TESTED` | Exact, pass, order-of-magnitude or fail; four of eight independent |
| `C-219` | Explanatory coverage | `TESTED` | 63 filled, 14 partial, 1 not applicable; revised to 66, 11 and 1 |
| `C-220` | Missing capability | `TESTED` | Seven gaps; no new dimension |
| `C-221` | Resource scale | `PROPOSED` | Key size, time steps or memory for a computational system |
| `C-222` | Description relation | `OPEN` | The relation between two descriptions of one item |
| `C-223` | Reconstruction invariant | `PUBLISHED` | A quantity the reconstruction must preserve |
| `C-224` | Quantitative-law field | `PROPOSED` | The equation, its variables and its units |

## 18. Phase Thirteen additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-225` | Independent replication | `TESTED` | A second pass that does not copy the first result |
| `C-226` | Evaluator agreement | `TESTED` | 74 of 78 coverage cells; 122 of 126 score cells |
| `C-227` | Self-audit ceiling | `TESTED` | One author's agreement is an upper bound |
| `C-228` | Coverage disagreement | `TESTED` | Four, all in emergence and cross-level |
| `C-229` | Convention verdict | `TESTED` | Necessary 1, avoidable 1, underspecified 1 |
| `C-230` | Weighting scenario | `TESTED` | Seven; no winner changes |
| `C-231` | Identical score vector | `TESTED` | 3 of 6 systems; the rubric cannot separate them |
| `C-232` | Criterion correlation | `TESTED` | Causal and predictive at 0.86 |
| `C-233` | Halo effect | `TESTED` | Not found; highest on 3 of 7 criteria |
| `C-234` | Second route | `TESTED` | 6 of 8 tests have one; all agree |
| `C-235` | Non-compositional item | `OPEN` | An item with inputs and no parts |
| `C-236` | Reliability ceiling | `TESTED` | Claim strength limited by agreement |

## 19. Phase Fourteen additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-237` | Explanatory function | `TESTED` | Four functions replace seven criteria |
| `C-238` | Coverage gate | `TESTED` | Coverage alone never earns a level |
| `C-239` | Incremental explanatory gain | `TESTED` | The gain decides, not the total |
| `C-240` | Prospective prediction | `TESTED` | Stated before the observation; scores 2 |
| `C-241` | Retrospective prediction | `TESTED` | A derivation of a known value; scores 1 |
| `C-242` | Complexity cost vector | `TESTED` | Levels, assumptions, unsupported, mechanisms |
| `C-243` | Parsimony constraint | `TESTED` | Blocks only unsupported complexity (T3) |
| `C-244` | Indeterminate verdict | `TESTED` | No winner when the evidence cannot settle |
| `C-245` | Minimal win | `TESTED` | A one-point gain; the smallest on the scale |
| `C-246` | Retired criterion | `TESTED` | Emergence, uncertainty and item count |
| `C-247` | Constituent boundary | `TESTED` | The species that carry mass and energy |
| `C-248` | Profile family | `TESTED` | Fails to reach the solar central temperature |

## 20. Phase Fifteen additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-249` | Procedural simulation | `TESTED` | A mechanical second channel, not a person |
| `C-250` | Second channel | `TESTED` | Reads the evidence, not the earlier scores |
| `C-251` | Out-of-sample prediction | `TESTED` | Tested on data not used to build the reading |
| `C-252` | Capability threshold | `TESTED` | The simpler reading must score 0. Gives 0 wins |
| `C-253` | Degree gain | `TESTED` | 1 to 2 on one function, not 0 to 2 |
| `C-254` | Evidence channel | `TESTED` | The input a scorer reads; it moves one verdict |
| `C-255` | Prediction register | `TESTED` | Cutoff, assumptions, expected, validation |
| `C-256` | Energy-balance constraint | `TESTED` | The missing constraint in T7 |
| `C-257` | Uncertainty decomposition | `TESTED` | Input, model and numerical parts |
| `C-258` | Provisional threshold | `TESTED` | Chosen by argument, not measured |
| `C-259` | Function agreement | `TESTED` | 69 of 72 cells |
| `C-260` | Verdict agreement | `TESTED` | 5 of 6 verdicts |

## 21. Phase Sixteen additions, 14 December 2026

| Id | Term | Status | What it adds |
| --- | --- | --- | --- |
| `C-261` | Blind package | `TESTED` | Seven files, no scores, no verdicts |
| `C-262` | Evaluator independence | `TESTED` | A property of the package and the person |
| `C-263` | Activity | `TESTED` | A calculation, an operation, a derivation, a simulation |
| `C-264` | Explanatory structure | `TESTED` | An operation chain or a mechanism |
| `C-265` | Operation chain | `TESTED` | The paradigm mechanism |
| `C-266` | Derivation | `TESTED` | Names a mechanism only through physical steps |
| `C-267` | Record completeness | `TESTED` | It decides the water cell, not the rule |
| `C-268` | Validation-unavailable prediction | `TESTED` | Neither a success nor a failure |
| `C-269` | Theoretical result | `TESTED` | A theorem, not a prediction |
| `C-270` | Prospective protocol | `TESTED` | Four claims with a cutoff and a test |
| `C-271` | Structure factor | `TESTED` | 0.47 reached, 1.14 required |
| `C-272` | Recursive methodological examination | `TESTED` | The method can lose its own claims |
