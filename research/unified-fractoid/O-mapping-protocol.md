# O. Phase Four mapping protocol: physical system to mathematical representation

| Field | Value |
| --- | --- |
| Deliverable | The reusable procedure for Phase Four, and for any later physical mapping |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Class | `PROPOSAL`. The protocol is a method. It is not a finding about nature |
| Applied in | `N-phase-four.md` sections 3 to 5; `data/phase4-cases.csv` |

## 1. Why a protocol comes first

Phase Three added twenty external examples before it fixed the grading rules. The audit found that some verdicts rested on a mapping that had not been written down, and that the word "level" hid a difference between scale and organisation.

Phase Four therefore fixes the procedure before it adds a case. A mapping that cannot fill all ten fields is not graded. It is recorded as `INCOMPLETE`, and it does not count as a pass or a fail.

The protocol has one purpose: to make a physical claim checkable by someone who does not share the author's intuition.

## 2. Three different things called "scale"

The protocol separates three quantities that the earlier record sometimes used as synonyms. They are not equivalent, and no general map from one to another is assumed.

| Quantity | What it is | Example | How it is measured |
| --- | --- | --- | --- |
| **Physical scale** | A length, energy, time or other dimension in the system | Unit cell 0.36 nm; osteon 200–300 µm | A unit and a measurement |
| **Mathematical scale** | A parameter of a description, such as a cutoff, a lattice spacing in the model, or a level index | Supercell index `n`; momentum cutoff `Λ` | The model's own parameter |
| **Organisational level** | A rank in a whole–part or control hierarchy | Cell, tissue, organ; monomer, chain, network | A relation of composition or regulation, not a length |

Three consequences follow, and each one is a checkable rule.

1. **A refinement is a mathematical operation.** It is not automatically a physical process. The supercell is a change of description of the same crystal. The cell lineage is a physical process with no spatial scale parameter.
2. **A level is not a scale.** A tissue is not a larger cell in the way that a supercell is a larger unit cell. The transitions table in Phase Three mixed the two; Phase Four does not.
3. **A power law is not a refinement invariance.** `R_g ∝ N^ν` relates size to chain length. It is a scaling relation, not a lifting property. It is recorded as a scaling law, not as `S*`.

The three quantities can coincide. In bone, a lamella is both a physical scale (3–7 µm) and an organisational level (a rank in the material hierarchy). Coincidence is a finding to be shown, not an assumption to be used.

## 3. The ten fields

Every proposed mapping fills these ten fields. The order is the order of the argument, not the order of importance.

| Field | Question | What counts as an answer | What does not count |
| --- | --- | --- | --- |
| `F1` Physical system | What system is being mapped? | A named system with a state and a boundary | "A crystal-like system" |
| `F2` Constituents | What is it made of? | The actual constituents, with a source | The organisation, or the model's nodes |
| `F3` Organisation | How are the constituents arranged and related? | The structure, with its symmetries and defects | A list of parts |
| `F4` Process | What physical process is being examined? | Formation, growth, transformation, or steady operation | A static picture alone |
| `F5` Mathematical objects | What represents `F2`–`F4`? | A named object: lattice, monoid, graph, bundle, Markov chain | A resemblance |
| `F6` Refinement or coarse-graining | What operation changes the description? | A map, with its direction and its fibres. If there are several, `F6a` lists each map and `F6b` states their interaction | "Zooming in" |
| `F7` Properties that persist | What is preserved by `F6`? | A property, a law, or a quantity, with a test | "The structure" |
| `F8` Properties that change | What is lost or altered? | A named property, with the reason | "Details" |
| `F9` Evidence | What supports the correspondence? | A citation, a measurement, or a proof | The framework's own vocabulary |
| `F10` What the evidence cannot establish | What is left open? | A named limit | "Further research is needed" |

### 3.1 Several operations

A system can have more than one refinement operation. Bone is the example: self-assembly, mineralisation, lamellar apposition and osteonal remodelling. The protocol must not force these into one map.

If there is more than one operation, the mapping records:

- `F6a`: each map, with its domain, direction, fibres and the property it preserves.
- `F6b`: their interaction. Do the maps commute? Does one factor through another? Are they incompatible on an overlap?
- A verdict per operation, not one verdict for the system.

A system with four mechanisms is not one map with four labels. If the interaction cannot be stated, the mapping is `INCOMPLETE`; the system is not `not applicable`.

Two further fields are required for a verdict, but they are not part of the mapping itself. They are recorded in `data/phase4-invariances.csv`.

- The **transformation** `T` and the **property** `P` for each invariance. A verdict without both is underspecified.
- The **class** of the finding. The science is `ESTABLISHED`. The mapping and the verdict are `OBSERVATION`. A general claim beyond the case is `INFERENCE` or `HYPOTHESIS`.

## 4. The five gates

A mapping is graded only if it passes all five gates. A failure at any gate stops the grading; it does not become a negative verdict about the framework.

| Gate | Test | Failure label |
| --- | --- | --- |
| `G1` Literal constituents | `F2` names the actual constituents, not the model's parts | `CATEGORY ERROR` |
| `G2` Named operation | `F6` is a map with a stated direction, domain and fibres | `UNDERSPECIFIED` |
| `G2b` Several operations | If there is more than one, `F6b` states their interaction | `INCOMPLETE` |
| `G3` Named property | `F7` and the invariance table name the property and the transformation | `UNDERSPECIFIED` |
| `G4` Evidence and limit | `F9` cites a source, and `F10` names what the source cannot show | `EVIDENCE INFLATION` |
| `G5` Falsifier | The mapping states what observation would count against it | `UNFALSIFIABLE` |

A mapping that passes the gates can still fail the invariance test. That is a result. A mapping that fails a gate is not a result about the world; it is a defect in the argument.

### 4.1 The five outcomes

Every verdict uses one of five outcomes. The outcome is the verdict of the test. The failure type is the reason a test fails or is not applicable. The two axes are separate.

| Outcome | Meaning | What it is not |
| --- | --- | --- |
| **Pass** | The criterion is satisfied | Not a claim that the system is a fractoid |
| **Fail** | The criterion applies and is violated | Not a statement that the system is outside the framework |
| **Partial** | Some conditions are satisfied | Not a pass with a caveat |
| **Not applicable** | The required mathematical structure is absent | Not a fail; the criterion has no domain here |
| **Unknown** | The evidence is insufficient | Not a negative result |

A `fail` is evidence against a criterion. A `not applicable` says the criterion has no domain here. An `unknown` says the evidence is not enough. The three must never be collapsed.

## 5. Worked example: the crystal

| Field | Answer | Class |
| --- | --- | --- |
| `F1` | A monatomic crystal, for example copper, face-centred cubic, at fixed temperature and pressure | `ESTABLISHED` system |
| `F2` | Atoms (ions plus valence electrons). The lattice is not a constituent | `ESTABLISHED` |
| `F3` | A Bravais lattice with a basis; 14 Bravais lattices in three dimensions; 230 space groups; the translation group is free abelian of rank 3 | `ESTABLISHED` |
| `F4` | Nucleation and growth from a melt or solution; the ideal lattice is the equilibrium structure | `ESTABLISHED` |
| `F5` | The lattice `L ≅ Z^3`, the unit cell, the space group, the reciprocal lattice, the quotient `L/L'` for a supercell | `ESTABLISHED` mathematics |
| `F6` | A supercell is a sublattice `L'` of finite index. This is a change of description, not a physical process | `INFERENCE` |
| `F7` | Translation symmetry, bond geometry, diffraction pattern up to supercell reflections, space-group relations | `ESTABLISHED` |
| `F8` | The Brillouin zone folds; the band description changes; the surface and the defects are not described by the bulk lattice | `ESTABLISHED` |
| `F9` | Crystallography; the covering property is a theorem for a free abelian action | `ESTABLISHED` |
| `F10` | It does not show that formation is a refinement, that a real crystal is perfect, or that the sample's space group is the ideal one | `OBSERVATION` |

The mapping passes all five gates. It yields a strong structural pass for the ideal bulk and a partial generative verdict for formation. The protocol makes the difference visible: the pass belongs to the description, the partial verdict belongs to the process.

## 6. Six failure modes of a mapping

These are the errors the protocol is built to catch. Each one occurred, or nearly occurred, in the earlier record.

| Mode | What it looks like | Correction |
| --- | --- | --- |
| **Resemblance** | "The system is hierarchical, so it is a refinement" | Name the map and the fibres. If there is no map, there is no refinement |
| **Domain transfer** | A mathematical theorem is treated as a physical measurement | Separate the `ESTABLISHED` mathematics from the `OBSERVATION` mapping |
| **Quotient confusion** | Every coarse-graining is called a quotient | Distinguish quotient, lumpability, limit, fit and new law (`data/phase4-coarsegraining.csv`) |
| **Level–scale conflation** | A tissue is treated as a larger cell | State which of the three quantities in §2 is meant |
| **Single witness** | One example is presented as a general mechanism | Count the mechanisms, not the examples. Two examples can share one mechanism |
| **Evidence inflation** | A passing test is called a proof of the framework | The test confirms the model. The model is not nature (`S-01`, `C-73`) |

## 7. The checklist

Before a case is added:

- [ ] All ten fields are filled, or the case is marked `INCOMPLETE`.
- [ ] The physical scale, the mathematical scale and the organisational level are stated separately.
- [ ] The refinement has a direction, a domain and fibres.
- [ ] If there are several operations, each has a direction, a domain and fibres, and their interaction is stated.
- [ ] The verdict is one of the five outcomes: pass, fail, partial, not applicable, unknown.
- [ ] Every invariance verdict names its transformation and its property.
- [ ] Forward invariance is used where preservation is claimed.
- [ ] The evidence is cited, and its limit is stated.
- [ ] A falsifier is stated.
- [ ] The case is compared with at least one matched control, or the absence is explained.
- [ ] The verdict carries one of the six classes.
- [ ] The case does not overwrite an earlier table.

## 8. What the protocol does not do

It does not decide whether the framework is true. It does not replace the physics. It does not make a judgment mechanical: two reviewers can fill the same fields and grade the same mapping differently. What it does is force the disagreement into the open, at a named field, instead of leaving it inside the word "corresponds".

## 9. The one sentence to carry forward

A physical mapping is an argument with ten premises; the protocol checks the premises before it grades the conclusion.
