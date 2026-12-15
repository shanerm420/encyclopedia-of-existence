# T. Phase Six independent audit

| Field | Value |
| --- | --- |
| Scope | The eleven inventories, the five primitives, the thirteen pairs, the eight additions, the 23 witnesses, the composition result, the 147-cell profile and the header |
| Method | Independent reconstruction. The audit reads the Phase Six tables and does not import the Phase Six lab. Every witness is re-encoded as a finite structure and evaluated from its definition, not from its label |
| Data | `data/phase6-audit.csv` (17 findings), `data/phase6-audit-inventories.csv` (11), `data/phase6-audit-derivations.csv` (21), `data/phase6-audit-bases.csv` (7), `data/phase6-audit-models.json` (30), `data/phase6-audit-witnesses.csv` (30), `data/phase6-audit-profile.csv` (147), `data/phase6-audit-results.csv` (202) |
| Code | `lab/phase6_audit.py`. Standard library only. Deterministic. |
| Status | `RESEARCH RECORD — NOT APPROVED`. Internal audit, not peer review. |
| Date | 14 December 2026 |

## 1. The central question and the answer

The question was: are distinction, parthood, connection, dependence and determination genuinely sufficient foundations for the relationship architecture, or did the reconciliation force different established concepts into an artificially small classification?

**The answer is in two parts.**

1. **The five are not shown to be foundations.** The reconciliation procedure cannot fail: it asks which of five fixed columns each inventory covers, so every inventory is found to cover a subset. Of the twenty-one types, four need a relatum that the five cannot supply. Three primitive relations of RO 2005 were translated into derived types. Two reductions of the base are available. The claim that five are necessary and sufficient is not supported by the procedure that produced it.
2. **The five are not arbitrary either.** Each is the formal core of a published tradition. The twenty-one types do separate: 23 of 23 witnesses survive a structural re-evaluation, 383 of 383 required pairs are covered, and the result holds under a stricter reading. The base works as a vocabulary for the seven systems.

**Verdict.** The five-primitive model survives as a **working vocabulary**. It does not survive as a **proved foundation**. The count that the evidence supports is **four to six**, and the number depends on two decisions: whether distinction counts as a relation, and whether representation is a primitive. Five is one point in that range, not the answer.

## 2. Are the eleven inventories read correctly?

Each inventory was read at its source. The question is not whether the five can cover it, but what it treats as primitive, and what the translation lost.

| Inventory | Primitives in the source | What the reconciliation did | What was lost |
| --- | --- | --- | --- |
| `E1` RO | 8: `instance_of`, `part_of`, `located_in`, `adjacent_to`, `earlier`, `derives_from`, `has_participant`, `has_agent` | Mapped all to the five; made `instance_of`, `located_in` and `earlier` derived | The time argument on three relations; the instance/class split; the primitive status of three relations |
| `E2` BFO | Continuant and occurrent; independent, specifically and generically dependent continuant; inherence; participation | Mapped to `P1 P2 P4` | The process category; inherence as a relation; realizable entity as a dependent continuant |
| `E3` Mereology | Parthood, with P.1–P.3 and supplementation | Mapped to `P2` | Supplementation; the unrestricted sum axiom, which the source does not have |
| `E4` RCC-8 | Connection `C`; parthood is **defined** from `C` | Counted `P2` and `P3` as two primitives | The definition. RCC does not have two independent primitives here |
| `E5` Category theory | Object, morphism, composition, identity, functor, natural transformation | Mapped to `P5` | The 2-cell: a natural transformation is a relation between relations |
| `E6` Causal inference | Structural causal model; the do operation | Mapped to `P4 P5` | Intervention, modularity, acyclicity |
| `E7` Grounding | Dependence, grounding, supervenience, kept apart | Mapped all three to `P4` | The distinction the inventory exists to make |
| `E8` Symmetry | Group action; Noether's theorem | Mapped to `P5` | The variational setting and the conserved quantity |
| `E9` Hierarchy | Level of organisation; coarse-graining | Mapped both to `R11` | The difference between a level and a scale |
| `E10` Process | Occurrent; open system; boundary | Mapped to `P3 P5` | Becoming. A static map is not a process |
| `E11` Identity and constitution | Identity; sortal identity; constitution | Mapped to `P1 P2 P5` | The modal condition; sortal kinds; coincidence |

**Counts.** The eleven sources name 25 primitive relations between them. Three RO primitives became derived types here. Four inventories contain a conflict with the reconciliation: `E4`, `E7`, `E9` and `E11`. Every inventory loses at least one distinction in translation.

**The class.** `ESTABLISHED` for each source list, verified at the source. `INFERENCE` for the loss. The losses are not errors of reading. They are the price of a five-column table, and the record did not state the price.

**What this changes.** The reconciliation is a **coverage reading**, not evidence of sufficiency. The record's sentence "none needs a sixth primitive" is true only because a sixth column was never offered. That sentence is withdrawn in this audit.

## 3. Were the derivations shown?

No. Section 4 of `S-phase-six.md` assigns a primitive set to each type. Section 6 records entailments from a type to weaker types. Neither is a derivation: an assignment says which primitives a type uses; a derivation says how the type is defined from them, by which operation, and what the definition preserves.

All twenty-one types were re-derived or rejected in `data/phase6-audit-derivations.csv`.

| Verdict | Meaning | Count | Types |
| --- | --- | --- | --- |
| `PRIMITIVE` | A definition from the others was not found | 4 | `R02 R04 R06 R09` |
| `PRIMITIVE-PRECONDITION` | Not a relation; a condition on relata | 1 | `R01` |
| `DERIVED` | A definition is given and preserves the meaning | 5 | `R03 R08 R14 R17 R19` |
| `CONDITIONAL` | A definition needs a stated parameter or axiom | 7 | `R05 R10 R11 R13 R15 R16 R20` |
| `PARTIAL` | A definition exists but loses content the five cannot recover | 4 | `R07 R12 R18 R21` |

**The owner's 5 + 8 split.** Of the eight pairs that Phase Six called derived, **two** survive as clean derivations (`R03` containment, `R08` input and output), **four** need a parameter or an axiom (`R05`, `R10`, `R11`, `R13`), and **two** lose content (`R07` cause, `R12` potential and actuality). Of the five primitive-level pairs, two are solid (`R04`, `R09`), one is a precondition (`R01`), one is reducible for regions (`R02`), and one is reducible if partial maps are allowed (`R06`).

**The split survives as a classification.** It does not survive as a proof of fundamentality. The correct statement is: five of the owner's pairs are the primitive-level vocabulary, eight are composites of two or three, and of those eight only two are cleanly derivable without an extra assumption.

**Depth.** The claimed distribution is 5 at depth 1, 8 at depth 2 and 8 at depth 3. The audit's distribution is **11 at depth 1, 8 at depth 2 and 2 at depth 3**. Ten depths change. The cause is decorative `P1`: it appears in 12 of 21 primitive sets and survives in only 2. `P1` is removed from ten types, because a relation between two relata is already distinct from itself.

**Two concrete errors.** `R10` symmetry has `P1` in its set, but the identity map is a symmetry, so `P1` excludes a member of the type. `R19` precedence has depth 2, but a preorder is a thin category: at most one map between two objects, so `P5` alone carries it and the depth is 1.

**A worked derivation, `R03`.** Let `P2` give a partial order on regions and `P3` a symmetric connection. Define `contained(x, y)` as `P(x, y)` with `x` distinct from `y` and `x` a region. Define the boundary of `x` as the set of `z` with `C(z, x)` and `C(z, x̄)`, where `x̄` is the complement that `P1` supplies. Two operations are used, restriction and complement-boundary, and no extra relatum is needed. This is what a derivation looks like, and it is why `R03` passes.

**A worked conditional, `R05`.** Define `compose(F)` as the sum of the family `F`. The sum is not in ground mereology: ground mereology has no unrestricted sum axiom. Composition is therefore defined only where the whole already exists, and the whole is an added axiom. This is the difference between a derivation and a condition, and it is why `R05` is conditional.

## 4. Is five the right number?

Each primitive was challenged on four tests: is it distinct from the other four, can it be reduced, is there a counterexample to its scope, and is it necessary or sufficient.

| Primitive | Distinct | Reducible | Counterexample to the scope | Necessity | Verdict |
| --- | --- | --- | --- | --- | --- |
| `P1` Distinction | No: it is the precondition of relata, not a relation | Not applicable | The identity map: a relation whose relata are the same | Logical, not relational | **A precondition, not a primitive relation** |
| `P2` Parthood | Yes for objects | Yes for regions: RCC defines `P` from `C` | A statue and its clay are not part and whole | Necessary for objects | **Primitive, with a domain restriction** |
| `P3` Connection | Yes | No, without adding a topology | Set containment is containment without connection | Necessary | **Primitive** |
| `P4` Dependence | Yes | Yes, as a partial determination | Generic dependence is not transitive | Not necessary in the strong sense | **A type, not a primitive** |
| `P5` Determination | Yes | No | A natural transformation is a relation between relations | Necessary | **Primitive** |

**The sufficiency test.** Four types need a relatum the five cannot supply: `R15` constitution needs coincidence and a modality, `R16` instantiation needs a type layer, `R18` measurement needs representation, `R21` similarity needs a comparator or a measure. That is the falsifier the reconciliation lacked: a relation that cannot be stated with the five.

### 4.1 Alternative primitive sets

Seven candidates were compared on the same derivations. Coverage is computed, not asserted.

| Base | Primitives | Covered | Clean | Conditional | Missing | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `B0` Phase Six | `P1 P2 P3 P4 P5` | 21 | 9 | 12 | 0 | Works as a vocabulary. Not minimal, not sufficient |
| `B1` No dependence | `P1 P2 P3 P5` | 15 | 7 | 8 | 6 | Plausible reduction. Costs the modal force in six types |
| `B2` No connection | `P1 P2 P4 P5` | 17 | 7 | 10 | 4 | Needs a topology. Count unchanged |
| `B3` No parthood | `P1 P3 P4 P5` | 16 | 6 | 10 | 5 | Works for regions, fails for objects |
| `B4` Add representation | `P1 P2 P3 P4 P5 P6` | 21 | 9 | 12 | 0 | No type names `P6`. The arithmetic does not change |
| `B5` Add participation | `P1 P2 P3 P4 P5 P6` | 21 | 9 | 12 | 0 | Agency is used by no type. The sixth primitive is idle |
| `B6` Process-first | not assessed | — | — | — | — | Needs a separate reconstruction (`Q-65`) |

**The result.** Two four-primitive reductions are available: `B1` drops dependence with a modal cost, `B3` drops parthood for regions only. `B4` and `B5` show something important: adding a sixth primitive changes nothing unless a type is redefined to use it. The missing element is a **feature the definitions omit**, not a **name they lack**. The count of five is therefore not a count of necessary names. It is a count of names that happen to be in the table.

**The class.** `HYPOTHESIS` for each alternative base. `TESTED` for the coverage arithmetic. The range **four to six** is `INFERENCE`.

## 5. The eight additions, challenged

The owner was right to ask whether these are merely composite. Three of the eight are not safely derived.

| Type | Claimed | Audit | The problem | What is lost |
| --- | --- | --- | --- | --- |
| `R14` Location | `P3 P2`, derived | **Derived, corrected to `P2 P5`** | Connection and parthood cannot produce location without an occupation map | Nothing, once the map is stated |
| `R15` Constitution | `P1 P2 P5`, derived | **Conditional** | The stated set is exactly identity, parthood and composition, which the type's own definition says it is not | The derivation must pass through `R14`; the modality is extra |
| `R16` Instantiation | `P1 P5`, derived | **Conditional** | RO 2005 makes `instance_of` primitive. A bare membership fact satisfies the type with no map | The type layer. Instantiation is a different kind of relatum |
| `R17` Regulation | `P5 P4 P1`, derived | **Derived** | Regulation of a target determination is a determination of a determination | The magnitude or rate that regulation changes |
| `R18` Measurement | `P5 P3 P4`, derived | **Partial** | Representation is not a morphism. The record must stand for the source | Representation. This is the irreducible element, not the observer |
| `R19` Precedence | `P5 P1`, derived | **Derived, trivial, depth 1** | A preorder is a thin category. `P1` does nothing | RO makes `earlier` primitive; the derivation shows only an encoding |
| `R20` Function | `P4 P5`, derived | **Conditional** | Needs the bearer's kind and a correlated realization process | BFO splits function, disposition and role; the owner list has one pair |
| `R21` Similarity | `P5 P1`, derived | **Partial** | Determination composes; similarity does not. RO's similarity is not transitive | A measure and a per-pair map class |

**The count.** Two survive cleanly (`R14`, `R17`), three are conditional (`R15`, `R16`, `R20`), two are partial (`R18`, `R21`), and one is trivial (`R19`).

**The owner's example holds.** Measurement introduces an observer, a procedure and a representation, and it is not reducible to ordinary connection. The audit sharpens the point: the observer and the instrument can be carried as objects in a map. **Representation** cannot, because a symbol standing for a state is not a structure-preserving map. That is the content the five primitives do not have.

## 6. Reproducing the witnesses

The Phase Six test reads the `held` column and checks set coverage. That is a consistency check on labels, not a demonstration. The audit re-encoded all 23 witnesses as finite structures and evaluated all twenty-one predicates from the definitions, under two readings:

- **generous**: the type holds when its defining fact is present;
- **strict**: the type holds when the fact and its obligation are present, for example a boundary for containment, an intervention for cause, a four-relatum measurement.

Seven probes were added to test the entailments, not the labels.

| Probe | Structure | What it tests | Result |
| --- | --- | --- | --- |
| `W24` | a record labelled as a measurement, with no dependence | Does measurement require dependence? | No. `R18` holds without `R06` |
| `W25` | three lattices, a similar to b, b similar to c, a not similar to c | Is similarity transitive? | No. One violation |
| `W26` | three blocks in a heap | Is connection composition? | No. `R04` without `R05` or `R02` |
| `W27` | a thermostat that switches a heater, with no target determination | Is causation regulation? | No. `R07` without `R17` |
| `W28` | a bare membership fact | Does instantiation entail a determination? | **No.** `R16` without `R09`, against `X17` |
| `W29` | a set contained in a larger set, no boundary, no connection | Does containment entail connection? | **Not in general.** Only spatial containment does, against `X23` |
| `W30` | a mere sum with no map | Does composition entail a determination? | By definition only. `X05` is definitional, not discovered |

**The results.**

- 23 of 23 declared held-sets agree with the structural evaluation. 0 differences.
- 0 entailment violations among the 23 family models.
- 383 of 383 required separations covered, under the generous reading **and** under the strict reading. 0 uncovered.
- Three declared entailments are domain-limited, not universal: `X05`, `X17`, `X23`. The probes are the witnesses that show it.

**The honest reading.** The witness family is sound. The Phase Six test did not show that it is sound, because it never evaluated a structure. This audit does. The 383/383 result stands, and it now has a method behind it.

### 6.1 The entailment graph is mostly bookkeeping

The 25 declared entailments split by kind:

| Kind | Count | What it says |
| --- | --- | --- |
| Tautological | 8 | "A relation relates two relata" (`X01`, `X03`, `X06`, `X10`, `X20`, `X22`, `X24`, `X25`) |
| Definitional | 10 | The type was defined with a determination, so it entails one |
| Substantive | 7 | `X02`, `X04`, `X08`, `X13`, `X16`, `X21`, `X23` |

Twenty of the thirty-seven excluded pairs are excluded because every type except `R01` entails `R01`. They cost no witness and they carry no information. The substantive exclusion count is 17, and the substantive separation requirement is **403**, not 383. The Phase Six figure is arithmetically right and evidentially weaker than it looks.

## 7. Composition closure under two readings

| Relation | Reading 1 | Violations | Reading 2 | Violations |
| --- | --- | --- | --- | --- |
| Parthood | partial order | 0 of 125 | — | — |
| Determination | maps on four elements | 0 of 36 pairs, 0 of 216 triples | — | — |
| Connection | adjacency on a five-point path | 3 | connected component | 0 |
| Distinction | inequality on two elements | 2 | — | — |
| Dependence | generic artifact chain | 1 | strict existential order | 0 |
| Similarity | two-step lattice chain | 1 | — | — |

**The result.** Parthood and determination are closed under every reading tested. Connection and dependence are **reading-dependent**: each is closed under one standard reading and open under another. Distinction is never closed. Similarity is not closed, which is why `R21` cannot be derived from a compositional primitive.

**The correction.** "Only parthood and determination are closed" is true of the two readings Phase Six chose and false as a general claim about the relations. The record now says: two relations are closed under every reading, two are closed under one reading, one is never closed.

## 8. The 147-cell profile

Eleven cells were re-scored. The two largest causes are that `R21` similarity needs a comparator outside the system, and that `R18` measurement is observer-relative.

| Cell | Claimed | Audit | Reason |
| --- | --- | --- | --- |
| `S1 R19` | y | n | a static ideal crystal has no event relata |
| `S1 R21` | y | p | similarity needs a comparator |
| `S2 R09` | f | p | a vacancy preserves the lattice translations; the failure is local |
| `S2 R21` | y | p | comparator |
| `S3 R03` | n | p | a pervaded volume and a surface, not a sharp container |
| `S3 R07` | n | p | scission and conformational change are causal |
| `S3 R21` | y | p | comparator |
| `S4 R21` | y | p | comparator |
| `S5 R21` | y | p | comparator |
| `S6 R15` | y | p | term and subterm are syntactic, not material coincidence |
| `S7 R21` | y | p | comparator |

**The token counts.**

| | y | p | f | n | ? |
| --- | --- | --- | --- | --- | --- |
| Claimed | 92 | 6 | 1 | 48 | 0 |
| Audit | **84** | **16** | **0** | **47** | 0 |

**Per system after the audit.**

| System | y | p | f | n |
| --- | --- | --- | --- | --- |
| `S1` ideal crystal | 11 | 1 | 0 | 9 |
| `S2` crystal with a vacancy | 12 | 2 | 0 | 7 |
| `S3` polymer chain | 10 | 5 | 0 | 6 |
| `S4` bone | 17 | 3 | 0 | 1 |
| `S5` two-scale graph | 11 | 2 | 0 | 8 |
| `S6` rewrite system | 10 | 1 | 0 | 10 |
| `S7` fibre bundle | 13 | 2 | 0 | 6 |

**Held by all seven.** The audit list is **six**: `R01`, `R02`, `R05`, `R06`, `R09` and `R18`. `R09` joins the list because `S2 R09` was the only failing cell and the failure was local. Phase Six reported five.

**The universality is definition-dependent.** `R16` needs a type, `R18` an observer, `R19` events and `R21` a comparator. None of these lies inside the system. With observer-relative types excluded, the list is **five**; with the near-trivial `R01` also excluded, the substantive list is **four**: `R02`, `R05`, `R06`, `R09`. Phase Six reported "five held by all" and did not say what the relatum was.

**Absence does not mean impossibility.** Of the 47 absent cells, **11** are absent because the description has no relatum (location, constitution, instantiation, precedence, similarity), and **36** because the relation itself is not in the system's description. The owner's distinction is preserved: absent is a record-relative token.

**Every cell was reviewed.** The profile table in `data/phase6-audit-profile.csv` has one row for each of the 147 cells. Eleven carry a change and a reason; the other 136 are unchanged after review, and the row records that.

## 9. Observer, measurement and verification

The record placed observation, measurement and verification in a header and grounded them in relations. The audit asks what kind of thing each is.

| Item | Relation | Operation | Property of a model | Epistemic process | Fits one place? |
| --- | --- | --- | --- | --- | --- |
| Observation | yes | yes | — | yes | No |
| Measurement | yes | yes | yes | yes | No |
| Verification | — | yes | — | yes | No |
| Regulation | yes | yes | — | — | No |

**The result.** None of the four fits one category. Measurement fits four. The record's grounding of the header in `R18` is correct but incomplete: it records the relation and omits the operation, the representation and the inference.

**What this means for `UF-H36`.** The hypothesis that regulation, observation and verification are relations, so the header needs no seventh slot, is **partly supported**. They are relations, and no seventh slot is needed. They are also operations and processes, and a single relation type cannot carry that. The honest statement is: the header is a **record of several roles per item**, not a mapping from each item to one relation.

## 10. Verdict: what survives, what is an abstraction, what needs revision

### 10.1 What survives independent examination

1. **`P3` connection is a primitive.** No reduction without an added topology. It separates from the other four.
2. **`P5` determination is a primitive.** Closed under composition, associative, and the formal core of category theory.
3. **`P2` parthood is primitive for objects.** It is definable from connection for regions, which is a domain restriction, not a refutation.
4. **The twenty-one types are a usable vocabulary.** Every one is used by at least one of the seven systems, and all 383 required separations have a witness.
5. **The witness family is sound.** 23 of 23 labels match a structural evaluation, under two readings.
6. **The eight additions are not decoration.** All eight are used, and four of them (`R15`, `R16`, `R18`, `R21`) mark a real gap in the owner's list.
7. **The header is grounded in relations.** Boundary, observer and verification each have at least one relation.
8. **Parthood and determination are closed under composition.** No reading tested changes that.

### 10.2 What is a useful abstraction, not a foundation

1. **The five-column reconciliation.** It is a coverage reading with no falsifier. Useful as a map, not as a proof.
2. **The 5 + 8 split.** A good classification of the owner's pairs. Only two of the eight are clean derivations.
3. **The depth numbers.** They count primitives used, not fundamentality. Ten of them changed.
4. **The 383/383 separation result.** Correct, but 20 of the exclusions are tautologies; the substantive requirement is 403.
5. **The 147-cell profile.** A useful crosswalk, not a measurement. Eleven cells changed, and the universal set is definition-dependent.
6. **The four "universal" relations.** `R02`, `R05`, `R06` and `R09` are held by all seven systems under the record's definitions. That is a property of broad definitions as much as of the systems.

### 10.3 What needs revision

1. **The claim that five are necessary and sufficient.** Withdrawn. The supported range is four to six.
2. **`P1` as a primitive relation.** Reclassified as a precondition.
3. **The claim that no inventory needs a sixth primitive.** Withdrawn: the test could not fail.
4. **Three RO primitives translated as derived.** `instance_of`, `located_in` and `earlier` are primitive in the source.
5. **`R18` measurement as derived.** Partial. Representation is not a morphism.
6. **`R21` similarity as derived.** Partial. It is not transitive and it needs a measure.
7. **`R10` symmetry with `P1`.** Wrong: the identity map is a symmetry.
8. **`R19` precedence at depth 2.** Trivial at depth 1.
9. **The closure summary.** Reading-dependent for connection and dependence.
10. **The profile's universal set.** Six, not five, and four substantive.
11. **`R15` constitution's primitive set.** The stated set is the three things the type is defined against.
12. **The four kinds of realizable entity.** BFO 2020 recognises three: disposition, function and role. Quality is a separate category, not a realizable entity.

## 11. Findings

Seventeen findings are recorded in `data/phase6-audit.csv`: **12 major and 5 minor**. The major findings are M1 to M12 in §2 to §9. The minor findings are the ten depth changes, the `R10` error, the composition axiom, the single `f` cell and the missing relatum column. Each has a disposition and a status. Sixteen are marked `Fixed` or `Corrected`; one remains `Open` (m5, the relatum column).

## 12. Register and question changes

Fifteen concepts are added, `C-135` to `C-149`, for a total of 149.

| Id | Term | Class | What it adds |
| --- | --- | --- | --- |
| `C-135` | Audit falsifier | `PROPOSAL` | A source relation that cannot be stated with the five |
| `C-136` | Primitive precondition | `INFERENCE` | A condition on relata, not a relation |
| `C-137` | Relational base | `INFERENCE` | The four relations that remain when the precondition is removed |
| `C-138` | Derivation verdict scale | `PROPOSAL` | Primitive, derived, conditional, partial, trivial |
| `C-139` | External relatum | `INFERENCE` | A relatum a type needs that the system does not contain |
| `C-140` | Representation gap | `INFERENCE` | A symbol standing for a state is not a morphism |
| `C-141` | Structural witness evaluation | `PROPOSAL` | Evaluate the structure, not the label |
| `C-142` | Probe witness | `PROPOSAL` | A witness built to break an entailment |
| `C-143` | Entailment class | `INFERENCE` | Tautological, definitional or substantive |
| `C-144` | Reading-dependent closure | `INFERENCE` | Closure that depends on which relation is meant |
| `C-145` | Observer-relative cell | `INFERENCE` | A profile cell whose relatum is outside the system |
| `C-146` | Primitive-count range | `INFERENCE` | The evidence supports four to six |
| `C-147` | Source primitive loss | `INFERENCE` | A source primitive translated into a derived type |
| `C-148` | Similarity measure | `INFERENCE` | The parameter that a similarity relation needs |
| `C-149` | Realizable entity correction | `INFERENCE` | BFO has three kinds; quality is separate |

Seven questions are added, `Q-67` to `Q-73`:

| Id | Question | Route |
| --- | --- | --- |
| `Q-67` | Is representation a primitive? | Try to define a record that stands for a state without adding a representation relation |
| `Q-68` | Does instantiation need a type layer that `P5` cannot supply? | Build a category in which types and instances are the same kind of object |
| `Q-69` | Is similarity a relation at all, or a measure? | Define similarity without a metric and test transitivity |
| `Q-70` | Is constitution derivable through location plus a modality, and which modality? | Derive `R15` from `R14` and one modal operator |
| `Q-71` | Does the count change under a process-first base? | Rebuild the base with becoming as primitive and compare |
| `Q-72` | Which reading of dependence does the owner intend, strict or generic? | One case where the two readings disagree |
| `Q-73` | Can a profile cell name its relatum? | Re-score one system with the relatum column filled |

Five hypotheses are added, `UF-H38` to `UF-H42`:

| Id | Hypothesis | Killed by |
| --- | --- | --- |
| `UF-H38` | The supported primitive count is four to six, not five | A proof that one of the reductions fails and representation is not primitive |
| `UF-H39` | Representation is the irreducible element in measurement | A definition of representation as a structure-preserving map |
| `UF-H40` | Three declared entailments are domain-limited | A set containment that implies connection, or a membership fact that implies a map |
| `UF-H41` | The witness family is structurally sound but the Phase Six test was a label check | A witness whose structure holds a type its label omits |
| `UF-H42` | Regulation, observation and verification each need more than one category | One of the four that fits exactly one category |

Agenda steps 30 to 34: test representation as a primitive; test the type layer; define similarity without a metric; rebuild the base process-first; re-score one system with the relatum named.

## 13. Limits

1. **The audit is internal.** It was done by the same agent that built Phase Six. It found errors because it rebuilt the derivations and evaluated the structures, but it shares the author's reading of the sources.
2. **The models are finite.** Thirty small structures. They test the definitions, not nature.
3. **The strict reading is one reading.** Another reviewer could set the obligations differently and get a different count. The audit reports both readings so the choice is visible.
4. **The source verification is a reading of seven documents.** The RO list, the BFO taxonomy, the mereology axioms and RCC's definition of parthood were checked at the source. The philosophical sources were read through their standard statements.
5. **The profile is still a judgment.** Eleven cells changed, and a second reviewer could change more.
6. **No physical experiment was run.** The audit is a check on a formal vocabulary.
7. **The count of four to six is a range, not an answer.** The audit does not establish which point in the range is correct. That needs `Q-67` and `Q-71`.

## 14. Checker guards

The checker now enforces:

1. The register has 149 rows, `C-01` to `C-149`.
2. `T-phase-six-audit.md` exists and states the supported range, the precondition, the representation gap and the reading-dependent closure.
3. `phase6-audit.csv` has 17 findings: 12 major and 5 minor.
4. `phase6-audit-inventories.csv` has 11 rows, each with a verified source and a recorded loss.
5. `phase6-audit-derivations.csv` has 21 rows; every depth equals the size of its audit primitive set; the verdict counts are 5 primitive-level, 5 derived, 7 conditional, 4 partial.
6. `phase6-audit-models.json` has 30 models: 23 family and 7 probes.
7. `phase6-audit-witnesses.csv` has 30 rows: 23 of 23 declared labels agree with the structure.
8. `phase6-audit-results.csv` reproduces 383 required separations, 383 covered under both readings, 0 family entailment violations, 4 probe violations, the entailment split 8/10/7 and the profile counts 85/15/0/47.
9. `phase6-audit-profile.csv` has 147 rows and 10 changes.
10. The audit record states `four to six`, not `five`, as the supported count.
11. The seven labs and the Phase Six record still pass.

The guards check the record, not the world.
