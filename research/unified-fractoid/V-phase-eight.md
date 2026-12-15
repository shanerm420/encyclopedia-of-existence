# V. Phase Eight: adversarial audit of the typed architecture

| Field | Value |
| --- | --- |
| Question | Do the six kinds of Phase Seven mark necessary explanatory distinctions, do their assignments preserve meaning, and what has been overlooked? |
| Answer | **Six kinds are sufficient but not necessary. Five survive independent reconstruction; representation is a schema, not a kind; the supported count is five to seven, not six.** Measurement is a twelve-role schema, not a four-place type. Verification needs a stipulated specification, not a normative kind. Deontic and teleological status are modes, not counting kinds. |
| Method | Reconstruct each kind from its definition and its source inventories; reassess all 21 assignments; compare measurement against metrology and measurement theory; separate verification, validation and normative judgment; re-test 30 reduction cells under five grades; score 10 vocabularies under two coverage rules; test 7 systems in 7 domains; re-score 2 systems by cell |
| Data | `data/phase8-kinds.csv` (9), `data/phase8-assignments.csv` (21), `data/phase8-definitions.csv` (21), `data/phase8-measurement.csv` (12), `data/phase8-verification.csv` (7), `data/phase8-compatibility.csv` (30), `data/phase8-vocabularies.csv` (10), `data/phase8-systems.csv` (42), `data/phase8-disagreements.csv` (12), `data/phase8-profile.csv` (21), `data/phase8-results.csv` (285) |
| Code | `lab/phase8_lab.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Internal audit, not peer review. |
| Date | 14 December 2026 |

## 1. The question, and the answer

Phase Seven replaced a primitive count with a typed vocabulary. It found six kinds, and it showed that five do not cover the twenty-one types without loss. The owner asked for an independent challenge to that result, not an expansion of it.

**The answer, in eight points.**

1. **Five kinds survive reconstruction.** Entity, property, relation, operation and constraint. Each has a definition, a necessary condition, a sufficient condition and a boundary. Each is a role, not a box.
2. **Representation does not survive as a kind.** It is a schema over four kinds: the vehicle is an entity, standing-for is a relation, the convention is a constraint, and interpreting is an operation. Phase Seven counted K6 as primary for one type only, `R18`, and that assignment is revised.
3. **Six is not established.** Under the loose coverage rule the smallest adequate vocabulary is five; under the strict rule it is seven; six is adequate only under the loose rule with Phase Seven's assignments. The supported range is **five to seven**.
4. **The Phase Seven six-kind vocabulary fails its own strict rule.** `R12` potential carries State as its second kind, and State is not in the six. The record says the second kind matters, and then does not count it.
5. **Measurement is a twelve-role schema, not a four-place type.** The four places are source, instrument, observer and record. The schema adds the measurand, the quantity kind, the principle, the method, the procedure, calibration and traceability, the environment, the result and the uncertainty. The observer is optional; five roles are missing.
6. **Verification needs no normative kind.** Verification is confirmation that specified requirements are fulfilled (ISO 9000:2015, 3.8.12). The requirement is a stipulated constraint, and the check is an operation. Validation, fitness for an intended use (3.8.13), needs a purpose. A normative judgment needs authority. These are three schemas, not one kind.
7. **The eight "impossible" reduction cells are base-dependent.** Each becomes conditional under a stated ontology: tropes, process, relators, dispositionalism or a use theory of signs. None is impossible in every base. The matrix measures assumptions, not only kinds.
8. **The two layers are real, and they are not two sets of kinds.** The descriptive and evaluative layers differ by mode (descriptive, deontic, teleological) and by provenance (discovered or stipulated). Both are carried inside the five kinds.

**No minimal primitive set is declared.** The primitive-relation count stays tabled (`Q-58`). The kind count is now a range, not a number.

## 2. What "independent" means here, and what it does not

The audit re-derived each kind from its definition and from the source inventories, not from the Phase Seven assignment table. It then compared its assignments with Phase Seven's and kept both.

**What the 749 passing checks show.** They show that the implementation agrees with its inputs. They do not show that the inputs are correct. A matrix of one reviewer's judgments can pass every arithmetic check and still be wrong about the world.

**The limit of this audit.** It is one reviewer, with the same sources and the same author. Independence is procedural, not social. A second reviewer is the next test (`Q-58`, step 23). The audit says so in §13.

## 3. The kinds reconstructed

Nine rows are recorded: the eight Phase Seven kinds and one new candidate. Each row states a definition, a necessary condition, a sufficient condition, a boundary, a category and a status.

| Id | Kind | Necessary condition | Category | Status | Survives |
| --- | --- | --- | --- | --- | --- |
| `K1` | Entity and relatum | Can occupy an argument position; has identity; can be counted | Entity, a particular | Fundamental | **Yes** |
| `K2` | Property and distinction | Attributable to one bearer; admits comparison | Role, universal or trope | Conditional | **Yes** |
| `K3` | Relation | Two or more relata; a truth value; no output | Formal construct, used as a role | Conditional | **Yes** |
| `K4` | Operation and process | An input, an output and a direction | Role, with a type/occurrence mode | Conditional | **Yes, revised** |
| `K5` | Constraint and condition | Modal force: it says what may or must hold | Role, with descriptive, deontic and teleological modes | Conditional | **Yes, revised** |
| `K6` | Representation and measurement | A vehicle, a content and an interpretation | Schema, not a kind | Rejected as a kind | **No** |
| `K7` | State | A bearer, a time and an assignment | Formal construct | Unresolved | Candidate |
| `K8` | Deontic status | A deontic operator and a source of authority | Mode of `K5` plus a relation | Unresolved | Narrowed |
| `K9` | Teleology | A bearer, an end, and a selected effect or an intention | Mode of `K2` and `K5` | Unresolved | New candidate |

**The counts.** 9 rows; 5 survive, 1 is rejected, 3 are candidates, 2 are modes. One kind is fundamental. The five survivors are the ones the audit can state without a schema.

**Why `K4` is revised.** Phase Seven called operation and process one kind with an undecided subdivision. An operation is repeatable; a process is one occurrence. The algorithm and the run are not the same item, and the normal-mode family and one vibration are not either. The audit keeps one kind and adds a **type/occurrence mode**. The alternative, two kinds, would raise the count; it is recorded as `Q-91`.

**Why `K5` is revised.** Phase Seven's constraint is descriptive modality. The audit widens it to carry deontic and teleological modes. The widening is the alternative to adopting `K8` and `K9` as kinds. It is a real choice, and §11 states its cost.

**Why `K6` is rejected.** A representation has four components, and each is already a kind. The vehicle is an entity. Standing-for is a relation: the symbol does not resemble the state, and the relation is not a function. The convention is a constraint. Interpreting is an operation. Phase Seven's own definition says a representation "adds a procedure and a scale" — that is a schema, not a simple kind. The rejection is a **PROPOSAL**, not an established fact. §13 gives the falsifier.

**Signature test.** The five survivors do not coincide on what they take, what they yield and whether they have an output.

| Kind | Takes | Yields | Output |
| --- | --- | --- | --- |
| Entity | nothing; it is the argument | itself | none |
| Property | one bearer | truth value | none |
| Relation | two or more relata | truth value | none |
| Operation | an input state or entity | a state, an entity or an event | **yes** |
| Constraint | a state space, with a mode | permitted, excluded or required | none |

**The result.** Two kinds take one argument or a state space; one takes many relata; one yields an output. No two rows coincide. The signature separates the kinds. It does not separate the words: `R05` composition is a relation, and "composing" is an operation.

## 4. All twenty-one assignments challenged

Every type was reassessed. The original assignment is preserved. A disagreement is recorded with its reason and with the evidence that would settle it.

| Verdict | Count | Types |
| --- | --- | --- |
| Agree | 11 | `R02` `R03` `R04` `R06` `R08` `R09` `R14` `R15` `R16` `R17` `R19` |
| Contested, retained | 6 | `R01` `R07` `R10` `R12` `R20` `R21` |
| Revised | 4 | `R05` `R11` `R13` `R18` |

**The four revisions.**

- **`R05` composition.** Phase Seven: operation. Audit: **relation**, with the act of composing as the operation. Every one of the seven systems scores `R05` for a static whole. A crystal is composed of cells; no act of composing is recorded. The operation reading is the act, and the systems do not contain it.
- **`R11` scale.** Phase Seven: property. Audit: **relation**, with the property reading for a single description. The semantics row has arity two, and both domain and codomain are descriptions. A binary type is not monadic in this scheme.
- **`R13` emergence and reduction.** Phase Seven: operation. Audit: **split**. Reduction is an operation. Emergence is a relation between levels, not a second operation. The type id stays, and the record says two types.
- **`R18` measurement.** Phase Seven: representation. Audit: **operation**, with the record as a representation role. Measurement is a procedure that yields a record. The procedure is the type; the record is its product.

**The six contested, retained.** Identity is a constraint, but its relation reading is formal and defensible. Cause is a relation under an interventionist reading and an operation under a production reading. Symmetry is attributed to a structure, and the group is the second reading. Potential is attributed to a bearer, and the state is a second kind. Function is attributed to a bearer, and teleology is a mode. Similarity is a relation, and the measure is a third argument.

**The primary kind counts.**

| Kind | Phase Seven | Audit | Delta |
| --- | --- | --- | --- |
| Relation | 11 | 13 | +2 |
| Operation | 4 | 4 | 0 |
| Property | 4 | 3 | −1 |
| Constraint | 1 | 1 | 0 |
| Representation | 1 | 0 | −1 |
| Entity | 0 | 0 | 0 |
| **Distinct kinds used** | **5** | **4** | **−1** |

**The result.** The audit uses four primary kinds for the twenty-one types, and it needs five in the vocabulary because `R12` carries State as a second kind and `R18` and `R21` carry Representation. The gap between "kinds used" and "kinds needed" is the whole count problem in one line.

**Five definitions are revised.** `R05`, `R11`, `R13`, `R18` and `R21`. `R21` similarity now states three places: relatum, relatum and measure. Phase Seven hid the measure in an arity string. That is the same fault it corrected in `R18`, and it corrected it in one place only.

## 5. Measurement is a twelve-role schema

Three theories are compared on one table.

- **Phase Seven's four-place model.** Source, instrument, observer, record.
- **Metrology.** The VIM defines the measurand (2.3), the measurement principle (2.4), the method (2.5), the procedure (2.6), the result (2.9), the uncertainty (2.26), calibration (2.39) and metrological traceability (2.41).
- **The representational theory.** Measurement is a homomorphism from an empirical relational structure to a numerical one, with a scale type and a uniqueness theorem (Suppes and Zinnes 1963; Krantz, Luce, Suppes and Tversky 1971–1990; Stevens 1946).

**The twelve roles.** Measurand; quantity kind; principle; method; procedure; instrument; observer; calibration and traceability; environment; result; uncertainty; record and unit convention.

| Model | Roles present | Roles absent | Verdict |
| --- | --- | --- | --- |
| Phase Seven | 4 | 8 | **Incomplete** |
| VIM | 11, and the observer optional | 0 | Complete for metrology |
| Representational | 6, and the environment conditional | 5 | Complete for scale type, silent on uncertainty |

**The result.** The four-place model is a **special case** of the schema: one instrument, one observer, one record, and no procedure, standard, uncertainty or environment. It is not sufficient and it is not complete.

**The observer is not necessary.** Automated measurement has no observer. The VIM does not require one. Phase Seven's four-place model makes an optional role structural.

**Traceability is a property, not only a relation.** The VIM defines metrological traceability as a property of a measurement result, related to a reference through an unbroken chain of calibrations. The audit classes it as a property of the result plus a relation to the standard. That is a correction to its own first reading.

**The consequence for `R18`.** Measurement is an operation whose product is a record. The record is an entity that stands for a source under a convention. That is a schema with four kinds, and it is why `R18` moves from representation-primary to operation-primary.

## 6. Verification, validation and normative judgment

Phase Seven said verification needs a standard, and a standard is not a fact, so norm is a candidate kind. The audit separates three things that were bundled.

| Schema | Question | Established anchor | What it needs |
| --- | --- | --- | --- |
| **Verification** | Does it meet the specified requirement? | ISO 9000:2015, 3.8.12 | A stipulated specification, evidence, a procedure, a judgment |
| **Validation** | Is it fit for the intended use? | ISO 9000:2015, 3.8.13 | A purpose, and a use context |
| **Normative judgment** | Ought it to be so? | Deontic logic | A deontic mode and a source of authority |

**The seven roles.** Object; claim or specification; evidence; procedure; criterion; judgment; authority. Phase Seven states one of the seven as a role and one as a candidate. The audit states all seven with five kinds and the deontic mode.

| Model | Roles present | Roles absent | Norm kind needed |
| --- | --- | --- | --- |
| Phase Seven | 1, and 1 candidate | 5 | Yes (`UF-H47`) |
| Audit | 7 | 0 | **No** |

**The result.** Verification is **descriptive**: it compares evidence with a stipulated requirement. The requirement is a constraint, and the stipulation is a provenance, not a kind. Validation adds a purpose, which is the teleological mode. A normative judgment adds a deontic mode and an authority relation. No one of the three needs a sixth kind.

**`UF-H47` is refuted as stated.** "Verification needs a normative kind" is false when the criterion is stipulated. It becomes true only when the question shifts from conformance to obligation, and that is a different schema.

## 7. The kind count is a range, not a number

Ten vocabularies are scored under two coverage rules. The rule matters more than the number.

- **Loose rule (Phase Seven).** A type is covered when its primary kind is in the vocabulary; partial when only its second kind is; missing otherwise. A vocabulary is lossless when nothing is partial or missing.
- **Strict rule (audit).** A type is covered only when both its primary and its second kind are in the vocabulary.

| Scoring | Smallest adequate vocabulary | Size | Adequate vocabularies |
| --- | --- | --- | --- |
| Phase Seven assignments, loose rule | `V5` (six adopted kinds) | 6 | 4 (`V5` `V7` `V8` `V9`) |
| Audit assignments, loose rule | `V4` (five descriptive kinds) | 5 | 7 (`V4`–`V10`) |
| Either assignment set, strict rule | `V7` (six plus State) | 7 | 2 (`V7` `V9`) |

**The result.** The count moves from five to seven with the rule and the assignment set. Six is the answer under one combination only. **Six is sufficient; it is not necessary.**

**The six-kind vocabulary fails its own strict rule.** `R12` potential carries State as its second kind. State is not one of the six. Under the strict rule, the six-kind vocabulary is inadequate by one type. Phase Seven counted primary coverage, so it did not see this.

**Six is not unique as a set either.** Three different six-kind vocabularies are adequate under a stated rule: the Phase Seven six, five kinds plus deontic status, and five kinds plus State when the two representation second kinds are read as schema components. The number six recurs; the membership does not.

**The obligation test.** Nineteen roles from the measurement and verification schemas are scored, not the type labels. Each role states the kinds it needs. The Phase Seven reading needs seven kinds to state all nineteen. The audit reading needs five. The test does not settle the count; it shows where the sixth kind is spent: on content and on the criterion.

**No minimal primitive set is declared.** The primitive relation count remains four to six from the Phase Six audit. The kind count is five to seven. Neither is a number the record can prove.

## 8. Thirty reduction cells under five grades

Phase Seven had one token per cell: lossless, partial or impossible. That token could not distinguish "can be written in the other formalism" from "explains the same thing." The audit uses five grades.

| Grade | Question | Yes | No |
| --- | --- | --- | --- |
| Formal expressibility (`FE`) | Can the target formalism encode the source? | 30 | 0 |
| Lossless representation (`LR`) | Does the encoding keep all content? | 0 | 30 |
| Functional equivalence (`FUn`) | Does it do the source's job? | 2 | 28 |
| Explanatory equivalence (`EE`) | Does it explain what the source explains? | 0 | 30 |
| Conditional equivalence (`CE`) | Is it equivalent under a stated condition? | 30 | 0 |

**The result.** Formal expressibility is **universal**. Every kind can be encoded in every other with an explicit translation. Lossless representation is **empty**. Explanatory equivalence is **empty**. Functional equivalence holds in **two** cells: property to relation and relation to property, where a unary relation and a property column are the same object in a relational database.

**The eight former impossibilities.** Phase Seven marked eight cells `n`. Under the five grades they are formally expressible, losslessly not, functionally not, explanatorily not, and conditionally yes — under a different ontology.

| Cell | Base that makes it conditional |
| --- | --- |
| `K1`→`K2` | Trope theory or haecceity |
| `K1`→`K3` | Relator theory or structural realism |
| `K1`→`K4` | Process ontology |
| `K1`→`K5` | Reism about rules |
| `K1`→`K6` | Use theory of signs |
| `K2`→`K1` | Trope theory |
| `K2`→`K4` | Dispositionalism |
| `K3`→`K4` | Process-relational ontology |

**The result.** The matrix measures the **ontological base** as much as the kinds. Phase Seven's default base was particulars, categorical properties and relations as truth-makers. Under that base the eight are impossible. Under another they are conditional. An impossibility claim needs its base stated, and Phase Seven did not state it.

**The five-kind matrix.** Dropping representation leaves 20 off-diagonal cells: 20 formally expressible, 2 functional, 0 lossless, 0 explanatory, 20 conditional; 7 base-dependent and 13 condition-only.

## 9. Seven independent systems, forty-two elements

Seven domains, one system each, six explanatory elements per system. Each element is scored twice: under the Phase Seven six kinds, and under the audit's five kinds plus modes.

| Domain | System | Elements | Phase Seven | Audit |
| --- | --- | --- | --- | --- |
| Physical | Ideal crystal | 6 | 4 preserved, 2 weakened | 6 preserved |
| Biological | Bone | 6 | 5 preserved, 1 weakened | 5 preserved, 1 weakened |
| Information | Relational database | 6 | 5 preserved, 1 weakened | 6 preserved |
| Mathematical | Fibre bundle | 6 | 5 preserved, 1 weakened | 5 preserved, 1 weakened |
| Measurement | Calibration chain | 6 | 4 preserved, 2 weakened | 6 preserved |
| Verification | Replication study | 6 | 4 preserved, 2 weakened | 5 preserved, 1 weakened |
| Social | Promotion rule | 6 | 4 preserved, 2 lost | 4 preserved, 2 weakened |
| **Total** | | **42** | **31 / 9 / 2** | **37 / 5 / 0** |

**The Phase Seven result.** 31 of 42 elements are preserved (0.7381), 9 are weakened (0.2143), 2 are lost (0.0476). The two losses are obligation and legitimacy in the social system. The six adopted kinds have no deontic content.

**The audit result.** 37 of 42 are preserved (0.881), 5 are weakened, none is lost. The gain is real and it is not free: it comes from adding modes and provenance, not from adding a kind.

**The five residues.** Teleology in bone; cover dependence in the fibre bundle; authority and legitimacy in the social system; community acceptance in the replication study. They cluster into three families: purpose, context dependence, and authority. These are the unresolved distinctions, and they are where a seventh kind would have to earn its place.

**No label assignment is counted as an explanation.** An element is preserved only when the architecture states what the element does in the answer to the system's question. A crystal's diffraction record is preserved under the audit because the record, its standing-for relation and the convention are all stated. It is weakened under Phase Seven because the record is called a representation and the schema behind the word is not stated.

## 10. The cell-level probe

Phase Seven assigned kinds at the type level. A type can carry a different kind in a different system. Two systems are re-scored cell by cell.

| System | Cells | Changed | Relations before | Relations after | Non-relational before | Non-relational after |
| --- | --- | --- | --- | --- | --- | --- |
| `S1` ideal crystal | 11 | 2 | 5 | 6 | 6 | 5 |
| `S6` rewrite system | 10 | 1 | 5 | 5 | 5 | 5 |

**The result.** In a static crystal, `R05` is a relation and `R18` is an operation. In a rewrite system, `R05` is an operation and `R18` is an operation. Three of twenty-one probed cells change. The relational share of `S1` rises from 5/11 to 6/11, and its non-relational content falls by one cell.

**The limit.** Two systems are not seven. `Q-77` is partly answered: a cell can carry a kind, and the type-level profile overstates the non-relational content of a static system by one cell. The full seven-system re-score is not done.

## 11. The two layers, and why they are not two sets of kinds

The owner's observation is that the Encyclopedia needs an architecture of what exists and an architecture of how we describe, measure, test and evaluate it. The audit supports the distinction and rejects the reading that it needs a sixth kind.

| Marker | Descriptive layer | Evaluative layer |
| --- | --- | --- |
| Source of the standard | Discovered | Stipulated or instituted |
| Direction of fit | Word to world | World to word |
| Question | Does it hold? | Does it meet the requirement, the use, or the obligation? |
| Carrier | Constraint without a deontic mode | Constraint with a deontic or teleological mode, plus provenance |

**Why a mode, not a kind.** The same constraint can be descriptive ("the pressure must not exceed 10 bar") or deontic ("the pressure shall not exceed 10 bar"). The content is the same; the mode differs. A kind cannot separate them without splitting the constraint kind in two, and then the descriptive and the deontic constraints would no longer share a signature. A mode can.

**Why provenance, not a kind.** A unit definition, a test specification and a budget are all constraints. What separates them is where they come from: stipulated, instituted or measured. Provenance is a property of the constraint, not a new kind.

**The cost.** The five-kind reading treats content as a constraint on the cases a representation admits. That is a substantive semantic assumption. It is the possible-worlds reading, and it is not universal. A structured-proposition theory, a Fregean sense theory, or a teleosemantic theory could resist it, and then representation would be a kind again. That is the falsifier, and it is `Q-90`.

**The second cost.** The audit classes authority as a relation and legitimacy as a deontic mode. If legitimacy is not a relation to an accepted source but a primitive status, the audit is wrong and `K8` is a kind. That is `Q-86`.

## 12. What is preserved

- **Framework A** (six foundations and seven processes) and **Framework B** (thirteen principles) stay separate. No kind is mapped onto a process. No process is derived from a kind.
- **The six explanatory slots** stay separate from both and from the kinds. No seventh slot is added.
- **The 42-cell field, the historical matrices and the owner's terminology** are unchanged.
- **Phases Two to Seven and the Phase Six and Seven audits** are unchanged. Phase Eight adds a layer, revises four assignments in its own table, and re-reads the same data.
- **Every Phase Seven assignment is preserved** in `data/phase8-assignments.csv`, beside the audit's alternative.

## 13. Limits

1. **The audit is one reviewer.** It is independent in procedure, not in person. A second reviewer is untested.
2. **The kind rejection is a proposal.** Representation could be a kind if content is not a constraint on cases. `Q-90` states the test.
3. **The measurement schema is a comparison, not a measurement.** Twelve roles are read from three theories. No instrument was calibrated.
4. **The verification separation is anchored in a standard, not a proof.** ISO 9000 separates verification from validation. It does not settle whether obligation is a kind or a mode.
5. **The base-dependence result is an argument, not an experiment.** Eight ontologies are named; none is tested.
6. **The system scores are judgments.** Forty-two elements, two verdicts each, one reviewer.
7. **The strict rule is a choice.** It is a better fit to "kinds are roles," and it is not forced.
8. **No physical experiment was run.** The record is a vocabulary audit. The systems remain the test.

## 14. Register and questions

Twelve concepts are added, `C-161` to `C-172`, for a total of 172.

| Id | Term | Class | What it adds |
| --- | --- | --- | --- |
| `C-161` | Kind count range | `INFERENCE` | Five to seven kinds, not six |
| `C-162` | Coverage rule | `INFERENCE` | Loose primary coverage or strict two-kind coverage; the rule changes the count |
| `C-163` | Representation schema | `PROPOSAL` | Entity, relation, constraint and operation, not a kind |
| `C-164` | Measurement schema | `PROPOSAL` | Twelve roles; the four-place model is a special case |
| `C-165` | Measurand | `ESTABLISHED` | The quantity intended to be measured (VIM 2.3) |
| `C-166` | Metrological traceability | `ESTABLISHED` | A property of the result, related to a reference by an unbroken calibration chain (VIM 2.41) |
| `C-167` | Measurement uncertainty | `ESTABLISHED` | A non-negative parameter of the dispersion of values attributed to the measurand (VIM 2.26) |
| `C-168` | Verification and validation | `ESTABLISHED` | Conformance to specified requirements versus fitness for an intended use (ISO 9000:2015, 3.8.12–3.8.13) |
| `C-169` | Deontic mode | `PROPOSAL` | Requirement, permission and prohibition as a mode of constraint |
| `C-170` | Teleological mode | `PROPOSAL` | Function and purpose as a mode of property and constraint |
| `C-171` | Ontological base | `INFERENCE` | The assumptions that make a reduction impossible or conditional |
| `C-172` | Five-grade reduction | `PROPOSAL` | Formal, lossless, functional, explanatory and conditional equivalence |

Twelve questions are added, `Q-81` to `Q-92`:

| Id | Question | Route |
| --- | --- | --- |
| `Q-81` | Is the kind count five, six or seven? | Apply the strict rule to a second reviewer's assignments |
| `Q-82` | Does a second kind count for coverage? | Decide the rule before scoring |
| `Q-83` | Is representation a kind or a schema? | Test intrinsic standing-for |
| `Q-84` | Is measurement a twelve-role schema? | Apply it to one real calibration |
| `Q-85` | Is the observer necessary in measurement? | Find a measurement that needs one |
| `Q-86` | Is deontic status a mode or a kind? | State an obligation that no modal constraint carries |
| `Q-87` | Is teleology a mode or a kind? | State a function with no bearer and no end |
| `Q-88` | Does verification need a norm? | Verify against a stipulated specification only |
| `Q-89` | Which ontological base is correct? | Test a trope, process or relator reading |
| `Q-90` | Is content a constraint on cases? | Test a structured-proposition reading |
| `Q-91` | Does `K4` need a type/occurrence split? | Find a case where the algorithm and the run are one item |
| `Q-92` | Is a sixth reduction grade needed? | Find an equivalence that the five grades miss |

Ten hypotheses are added, `UF-H49` to `UF-H58`:

| Id | Hypothesis | Killed by |
| --- | --- | --- |
| `UF-H49` | The supported kind range is five to seven | A proof that one coverage rule is correct |
| `UF-H50` | The six-kind vocabulary fails the strict rule on `R12` | A sixth kind that covers State |
| `UF-H51` | Representation is a schema, not a kind | Intrinsic standing-for with no interpreter |
| `UF-H52` | Measurement is a twelve-role schema | A measurement that needs only four roles |
| `UF-H53` | Verification needs no normative kind | A verification with no stipulated specification |
| `UF-H54` | Deontic status is a mode of constraint | An obligation no modal constraint can carry |
| `UF-H55` | The eight impossible cells are base-dependent | A cell that is impossible in every base |
| `UF-H56` | Formal expressibility is universal and explanatory equivalence is empty | One lossless explanatory reduction |
| `UF-H57` | Cell-level kinds change the system profile | Two systems with identical cell-level and type-level profiles |
| `UF-H58` | The evaluative layer is a mode and provenance distinction | An evaluative fact that no descriptive constraint carries |

Agenda steps 41 to 48: apply the strict rule to a second reviewer; test representation without an interpreter; apply the measurement schema to one real calibration; separate verification, validation and normative judgment in one case; decide the ontological base; test the deontic mode on an institution; test teleology on bone; apply the five grades to an independent assignment set.

## 15. Checker guards

The checker now enforces:

1. The register has 172 rows, `C-01` to `C-172`.
2. `V-phase-eight.md` exists and states the five-to-seven range, the representation-schema result, the measurement incompleteness and the verification result.
3. `phase8-kinds.csv` has 9 rows: 5 survive, 1 rejected, 3 candidates, 2 modes; every row states a necessary and a sufficient condition and a boundary.
4. `phase8-assignments.csv` has 21 rows: 11 agree, 6 contested and 4 revised; the audit counts 13 relations, 4 operations, 3 properties, 1 constraint and 0 representations.
5. `phase8-measurement.csv` has 12 rows: 4 present in the four-place model, 8 absent; the observer is optional.
6. `phase8-verification.csv` has 7 rows: 1 present in Phase Seven, 7 in the audit, and 0 needing a norm kind.
7. `phase8-compatibility.csv` has 30 rows: 30 formally expressible, 0 lossless, 2 functional, 0 explanatory and 30 conditional; 8 are base-dependent.
8. `phase8-vocabularies.csv` has 10 rows; the loose minimum is 6 under Phase Seven and 5 under the audit; the strict minimum is 7.
9. `phase8-systems.csv` has 42 rows in 7 domains: 31 preserved, 9 weakened and 2 lost under Phase Seven; 37 preserved, 5 weakened and 0 lost under the audit.
10. `phase8-profile.csv` has 21 rows and 3 changed cells.
11. `phase8-disagreements.csv` has 12 rows: 10 major and 2 minor.
12. The frameworks remain separate: no kind is mapped to a process, and no seventh slot is added.

The guards check the record, not the world.

## 16. The completion criterion

The criterion was to determine whether the six-kind architecture survives independent challenge, what needs revision, and what explanatory distinctions remain unresolved.

| Question | Answer |
| --- | --- |
| Does it survive? | **As sufficient, not as necessary.** Five kinds state the twenty-one types; six are one adequate vocabulary among three; seven are needed if second kinds count. |
| What needs revision? | Representation moves from kind to schema. Measurement moves from a type to a schema. `R05`, `R11`, `R13`, `R18` and `R21` are redefined. The compatibility matrix gains five grades and an ontological base. |
| What is unresolved? | The coverage rule; the analysis of content; teleology; authority and legitimacy; the ontological base; the type/occurrence split. |
| What was preserved? | Frameworks A and B, the six slots, the 42-cell field, every Phase Seven assignment and every prior matrix. |
| Is the primitive count settled? | **No.** `Q-58` stays open. No minimal primitive set is declared. |
| Is six fundamental? | **Not established.** The evidence supports five to seven. Six is a point in the range, not the range. |

**The one sentence to carry forward.** The typed architecture survives as a **working vocabulary of five kinds with three modes**, and it does not survive as a claim that existence has six fundamental kinds.
