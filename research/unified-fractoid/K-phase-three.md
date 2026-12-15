# K. Phase Three: external validation and falsification

| Field | Value |
| --- | --- |
| Deliverable | External validation, transition re-assessment, composition, generative condition, certification, definition audit |
| Code | `lab/phase3_lab.py` (experiments 10 to 13) |
| Data | `data/phase3-results.csv`, `data/validation-matrix.csv`, `data/transitions-v2.csv`, `data/definition-audit.csv` |
| Formal appendix | `L-formal-proofs.md` |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Limit | Every verdict about a physical or biological system is an interpretation. No experiment on nature was run. |

## 1. What Phase Three asked, and how it was answered

Phase Two built a finite graph model with three invariances. Phase Three asks whether those distinctions correspond to established knowledge, and whether they survive contact with systems that were not built to fit them.

The method has five steps.

1. **Translate.** For each example, write down the actual system, its levels, its refinement operation, its composition operation, and the property that is supposed to survive.
2. **Grade the mapping.** `direct` means the system has a literal refinement and a literal composition law. `analogical` means the mapping is a model of the system, not the system itself. `weak` means there is no clear composition law to test. A mapping that cannot be written down is excluded, not counted as a pass.
3. **Test three structural strengths.** `S_weak` (some quotient), `S*` (the refinement is a fibration, with unique lifting), and `S**` (the refinement is a covering, with a bijection on fibres). The phase-two criterion was `S_weak`.
4. **Use matched controls.** Pairs that differ in one feature: crystal and quasicrystal, linear polymer and cross-linked network, lossless and lossy decomposition, modular and shared-state programs, covering and branched cover.
5. **Classify the verdict.** The science is `ESTABLISHED`; the mapping and the verdict are `OBSERVATION`; a general claim that goes beyond the examples is `INFERENCE` or `HYPOTHESIS`.

No example was counted as a pass because it resembles a fractal, a hierarchy, or the model. Resemblance is not a test.

## 2. Results at a glance

| Test | Result |
| --- | --- |
| External examples | 20 assessed across 5 domains |
| Full profile under `S*`, `O`, `G` | 4 of 20 (crystal, lossless join, modular program, covering space) |
| Full profile under `S**`, `O`, `G` | 4 of 20 (the same four) |
| Transitions | 20 assessed: the 12 from Phase Two and 8 new ones |
| Transitions with the full profile | 3 of 20 (crystal, lossless schema, covering space) |
| Transitions passing `S_weak` | 19 of 20 |
| One-shot verification | 4,096 (map, property) pairs; sound if and only if forward invariant; 3,072 first-step false accepts |
| Conservative certificate transfer | 540 of 540 pairs |
| Radical certificate transfer | 1,498 of 5,940 pairs for the fixed rule set |
| Finite self-certification | 256 of 256 maps decided |
| Definition audit | 20 distinctions; 6 revised |

**The one-sentence result.** The three invariances are mathematically well defined and independent in the model, but their joint realization is rare outside systems with an exact composition or refinement law; the Phase Two transition result was inflated by a weak structural test.

## 3. External validation matrix

The full matrix is `data/validation-matrix.csv`. It has 20 rows. Each row records the system, its levels, the refinement, the composition, the mapping strength, the science class, the three structural verdicts, `O`, `G`, and a source. Every row also carries the required `class` label (`OBSERVATION` for the mapping verdict).

| Domain | Examples | Full profile | `S*` pass | `O` pass |
| --- | --- | --- | --- | --- |
| Physics | 4 | 0 | 0 | 1 |
| Chemistry | 5 | 1 | 1 | 2 |
| Biology | 2 | 0 | 0 | 1 |
| Information systems | 5 | 2 | 2 | 2 |
| Mathematics | 4 | 1 | 1 | 3 |
| **Total** | **20** | **4** | **4** | **9** |

`S_weak` passes 18 of 20, is partial in 1 and fails in 1. `S*` passes 4, is partial in 4 and fails in 12. `S**` passes 4 and fails 16. `O` passes 9, is partial in 3 and fails 8. `G` passes 12, is partial in 6 and fails 2.

### 3.1 Findings

1. **Weak structural invariance is nearly vacuous.** It passes 18 of 20 external examples and 19 of 20 transitions. Every containment hierarchy has a quotient. This confirms the warning in `J` §6: as defined, `S_weak` is necessary but does not discriminate.
2. **Strong structural invariance is rare.** `S*` passes 4 of 20. All four are `direct` systems with an exact composition or refinement law: the crystal (translation), the lossless database decomposition (projection and join), the modular program (function composition), and the covering space (path lifting). They are not four independent mechanisms: the lossless join and the modular program share the projection/interface mechanism, the crystal is a group action, and the covering is a topological fibration.
3. **`O` does not require `S*`.** Five examples pass `O` and do not pass `S*`: exact RG, linear polymerisation (partial `S*`), DNA replication (partial `S*`), the IFS attractor (partial `S*`), and the central limit. Their profile is `011` or `001`. This is not a defect of the model; it is the distinction the model was built to expose.
4. **`G` is the most permissive.** Twelve examples pass `G`, including systems that fail `S*`. A construction rule can repeat without the refinement being a fibration.
5. **Mapping strength predicts the result better than the domain does.** No `analogical` example passes all three (0 of 7). Four of 13 `direct` examples do. The successes are where the composition law is literal, not where the subject looks hierarchical.
6. **Matched controls work.** In every pair, one feature flips the verdict: translation versus inflation, port versus interior, lossless versus lossy, pure versus shared state, covering versus branched cover. The criteria track the feature, not the resemblance.
7. **Physics and biology did not produce a full-profile case.** The closest are exact RG (`011`) and DNA replication (`O` pass, `G` partial, `S*` partial). This is a negative result, and it is the most important one in the matrix.

### 3.2 What the matrix does not show

The verdicts are judgments made here. The CSV records the reason for each verdict, but another reviewer could grade a mapping differently. The science citations are established sources; the translation into the graph model is ours. A `pass` in this table means "this system, under this mapping, has the property"; it does not mean "this system is a fractoid".

## 4. The transitions, re-assessed

The 12 Phase Two transitions and 8 new ones are in `data/transitions-v2.csv`. The structural column is `S*`, not `S_weak`. Each row also records, in `undetermined`, which verdict rests on evidence that is not available.

### 4.1 The original twelve

| Id | Transition | Mapping | `S*` | `O` | `G` | All three |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | quantum field to particle | analogical | fail | fail | partial | no |
| T-02 | quark to hadron | analogical | fail | fail | partial | no |
| T-03 | nucleon to nucleus | analogical | fail | partial | fail | no |
| T-04 | atom to molecule | analogical | fail | partial | fail | no |
| T-05 | molecule to macromolecule | direct | partial | pass | pass | no |
| T-06 | macromolecule to organelle | analogical | fail | fail | fail | no |
| T-07 | organelle to cell | analogical | fail | fail | fail | no |
| T-08 | cell to tissue | analogical | fail | fail | fail | no |
| T-09 | organism to population | analogical | fail | fail | partial | no |
| T-10 | unit cell to crystal | direct | pass | pass | pass | **yes** |
| T-11 | star to galaxy | analogical | fail | fail | fail | no |
| T-12 | galaxy to cluster | analogical | fail | fail | fail | no |

| Count | Phase Two | Phase Three |
| --- | --- | --- |
| Structural pass | 12 of 12 (`S_weak`) | 1 of 12 (`S*`) |
| Operational pass | 2 of 12 strict, 6 of 12 loose | 2 of 12 |
| Generative pass | 3 of 12 | 2 of 12 |
| All three | 2 | 1 |

**The correction.** The Phase Two claim that all twelve transitions pass structural invariance was true only for `S_weak`. Under `S*`, only the crystal survives. Polymerisation, which passed all three in Phase Two, now has profile `011`: `O` and `G` pass, `S*` is partial because the chain has ends and termination. It is not a universal proof of the framework.

**Why this is a better result.** A test that passes everything measures nothing. The strong criterion separates the exact translation lattice from the other eleven transitions, and it does so for a reason that can be stated: among the twelve, only the crystal has a free group action that lifts uniquely from every unit.

### 4.2 The eight new transitions

| Id | Transition | Mapping | `S*` | `O` | `G` | All three |
| --- | --- | --- | --- | --- | --- | --- |
| T-13 | monomer to polymer | direct | partial | pass | pass | no |
| T-14 | record to normalized schema | direct | pass | pass | pass | **yes** |
| T-15 | sheet to covering space | direct | pass | pass | pass | **yes** |
| T-16 | tissue to organ | analogical | fail | fail | partial | no |
| T-17 | bare action to effective action | analogical | fail | pass | pass | no |
| T-18 | molecule to supramolecular assembly | direct | partial | pass | partial | no |
| T-19 | generator to semigroup orbit | analogical | fail | pass | pass | no |
| T-20 | cluster to quasicrystal tiling | direct | fail | fail | partial | no |

The new examples add two exact cases (database normalisation and covering spaces), three clear `011` cases (T-13, T-17, T-19), two cases with `S*` fail and `O` fail (T-16, T-20; `G` partial), and one mixed case (T-18). They do not add a physical case.

### 4.3 What the transition table cannot settle

| Question | Status |
| --- | --- |
| Is the refinement unique for a physical transition? | `OPEN QUESTION` |
| Is a level of organization always a scale? | `OPEN QUESTION`; the audit says no |
| Is the stated composition law the physical one? | `OPEN QUESTION` for every analogical row |
| Does a `pass` mean the system is a fractoid? | No. It means the mapped system has the property |

## 5. Composition rules beyond the graph

### 5.1 Five laws, five verdicts

| Law | External instance | `S*` | `O` | `G` | Condition |
| --- | --- | --- | --- | --- | --- |
| Disjoint | two independent subsystems; two modules with no shared state | pass | pass | pass | properties are componentwise or additive |
| Port | peptide bond; function composition; lossless join; epitaxial interface | pass | pass | pass | the law reads only the boundary |
| Identification | quotient by symmetry; database key merge; gauge identification | pass | pass | pass | the identification is applied to the refined cells too |
| Interior | cross-link; shared mutable state; interior C-H activation | fail | fail | partial | the law reads the interior |
| Incompatible | protocol mismatch; valence mismatch; type mismatch | pass | fail | fail | no common interface; composition is undefined or forced |

The `S*` column is inferred from the construction for the first three rows. The lab measures the interior failure (`V-05`); the external matrix records the evidence for each case.

### 5.2 The condition

The lab result and the external cases agree on one condition: **operational invariance holds when the gluing is along the boundary and the refinement preserves the gluing.** In the graph model this is Proposition 5 in `L` §6: if the refinement preserves the boundary inclusion and the pushout, then it commutes with composition. An interior gluing moves the connection to the ports, so the square fails.

This is a theorem schema, not a theorem about nature. The hypotheses are the content: a refinement that is a left adjoint, and a gluing that is a boundary pushout. Long-range forces, volumetric couplings and gravitational binding are not port connections. The port model is not universal.

### 5.3 Incompatible structures

Composition of incompatible structures is undefined in a typed setting. A forced composition can be written down, but it does not preserve the laws: a protocol mismatch loses messages, a valence mismatch does not bond, a type mismatch does not compile. This is a failure of the composition, not a failure of the invariances. The matrix records it as a separate row (`V-20`).

## 6. The generative condition

### 6.1 The theorem

**Theorem 1** (`L` §2). Let `T : X -> X` and let `P` be a property. One-shot verification is sound for every orbit if and only if `P` is **forward** `T`-invariant: `P(x)` implies `P(Tx)` for every reachable state. Full invariance (`P(x)` if and only if `P(Tx)`) is stronger and is not needed. On a finite `X`, the number of first-step false accepts is exactly the number of states where `P` holds and `P(Tx)` fails. The all-orbit count can be larger; it is found by following each orbit.

The proof is induction. The "only if" direction is the state that breaks at the next step.

### 6.2 The exhaustive check

The lab enumerates every map on four states (256) and every property (16): 4,096 pairs.

| Quantity | Value |
| --- | --- |
| Invariant pairs | 1,584 |
| Non-invariant pairs | 2,512 |
| One-shot first-step false accepts | 3,072 |
| Sound if and only if forward invariant | `True` |

The non-permutation case (`0 -> 1 -> 2 -> 3 -> 3`) has one first-step false accept. The orbit from 0 fails at step 3. A linear example with a larger state space can fail after any finite number of steps; the theorem is not limited to short orbits.

The 4,096 checks confirm the implementation on four states. They are not the proof. The induction in `L` §2 is the proof.

### 6.3 Counterexamples when assumptions are relaxed

| Assumption relaxed | What fails | What is needed |
| --- | --- | --- |
| Determinism | A one-shot check on one branch does not cover the others | Forward invariance for every successor |
| Safety versus liveness | "Eventually 0" is not a safety property; no finite check establishes it | A well-founded ranking function, or a finite orbit |
| Exact property | An approximate or statistical property is not preserved by a per-state check | Measure preservation, ergodicity, or a statistical test |
| Total map | Orbits can stop | Forward invariance on the domain |
| Fixed transformation | A property can be invariant for one `T` and not another | State `(P, T)` together |

### 6.4 Modular verification

The lab's composition experiment gives four results:

| Case | Invariant |
| --- | --- |
| Closed component `A` | `True` |
| Port coupling, unconstrained environment | `False` (counterexample `(a=1, b=1)`) |
| Port coupling, assumption `b=0` | `True` |
| Interior coupling, `A` writes `B` | `False` (counterexample `(a=0, b=1)`) |
| Disjoint product | `True` |

So verification is modular when the coupling is at a port and the environment satisfies the assumption. It is not modular when a component writes another component's interior. This is the assume-guarantee form, and it is the same boundary that decides `O` in §5.

## 7. Transcendence and certification

### 7.1 What transfers

**Theorem 3** (`L` §4). If a measure change is strictly order-preserving, every termination certificate for the old measure transfers to the new one.

The lab checks 81 measures, 24 rules and 6,480 ordered pairs. 540 pairs are conservative, and all 540 transfer. So the sufficient direction is exact.

**The correction.** 1,498 of the 5,940 radical pairs also transfer, for this fixed rule set. Order refinement is sufficient for every rule set, but it is not necessary for one rule set. The Phase Two sentence "inherits its certificate iff it refines the old order" must be read as "iff it refines the old order for all rule sets". For a single rule set, the exact condition is local: every rule that decreases the old measure must decrease the new one.

### 7.2 Independent verification

A certificate is data. A checker is a program. The de Bruijn criterion says that proof generation and proof checking should be independent, and that the checker should be small enough to trust. Proof-carrying code makes the same move: the producer supplies the proof, the host runs a small checker against a fixed policy.

This establishes trust only relative to the checker kernel. The kernel is either trusted or verified at a lower level. The chain is finite in practice. It is not infinite, and it is not self-supporting.

### 7.3 Can a system validate a change to its own rules?

| Case | Answer | Reason |
| --- | --- | --- |
| Finite state, decidable property | Yes | Exhaustive check; the lab decides 256 of 256 maps |
| Expressive theory, consistency-preserving change | Not in general | Gödel II: the theory cannot prove its own consistency |
| Any expressive theory, arbitrary semantic property | Not in general | Rice: no sound, complete, total verifier |
| Self-trust schema "if I prove it, it is true" | Trivial or unsound | Löb: `□φ -> φ` implies `φ` |
| A weaker theory | Yes | A stronger theory certifies it |
| A stronger theory | Yes, by an even stronger theory | The hierarchy continues upward |

**The corrected statement.** Self-certification is possible for finite or decidable changes. It is not possible in general for expressive systems that require a consistency guarantee. The absolute claim "a system cannot validate its own rules" is false; the finite case is a counterexample.

### 7.4 Is the boundary a general result?

| Claim | Status |
| --- | --- |
| Conservative transfer is sufficient | `ESTABLISHED` (theorem) |
| Conservative transfer is necessary for all rule sets when the rule class is unrestricted | `ESTABLISHED` (theorem) |
| Conservative transfer is necessary for one rule set | `FALSE` (1,498 counterexamples in the lab) |
| Self-certification is impossible in general | `FALSE` (finite counterexample) |
| Self-certification is impossible for expressive consistent theories that need a consistency proof | `ESTABLISHED` under Gödel, Löb and Rice |
| The tower is guaranteed finite when the change is order-refining; it can also be finite for a fixed rule set without order refinement | `OBSERVATION` for the lab; `INFERENCE` in general |

## 8. Definition audit

The full audit is `data/definition-audit.csv`: 20 rows, 13 upheld, 6 revised, 1 historical. No concepts were merged.

### 8.1 The six revisions

| Id | Distinction | Revision |
| --- | --- | --- |
| A-12 | Invariance versus symmetry | Every use of `S`, `O`, `G` must name the refinement and the composition law |
| A-13 | Weak versus strong structural invariance | Report `S_weak` and `S*` separately; they are different tests |
| A-14 | Level versus scale | A level is a rank in an organization; a scale is a parameter of refinement. The transitions mix them |
| A-15 | Composition versus aggregation | A composition needs a law and an interface; a collection does not |
| A-17 | Verification versus certification | A certificate is an artifact; verification is the act of checking it |
| A-19 | Self-certification versus meta-certification | Self-certification is conditional, not impossible |

### 8.2 The distinctions that held

The audit upheld the separation of the nine concept families: Mandelbrot's fractal, Shkuratov's fractoid, Brey's algebraic fractoid, the Unified Fractoid synthesis, recursive algebra, recursive algorithms, Generative Arithmetic, transcendent algebra, and the four transformations. It also upheld the separation of Framework A from Framework B, and of the canonical field from the historical matrix.

Two findings are worth stating separately.

- **The word "invariance" was overloaded.** In mathematics it usually means invariance under a group action. Here it means preservation under a refinement. The two are different, and the register now says so.
- **"Level" and "scale" were used as synonyms.** They are not. A cell lineage is a level hierarchy, not a spatial scale hierarchy. The transition table conflated them, and the audit separates them.

## 9. What survived, what changed, what remains unknown

### 9.1 Survived

- The three invariances are independent in the model. All eight profiles occur (`J` §2).
- The generative criterion is correct, and it is now a theorem, not a test result.
- Conservative certificate transfer is a theorem.
- Composition is closed under boundary gluing, not interior gluing. This is now a proposition schema.
- The model-nature boundary (`S-01`, `C-73`) held: no external result was promoted to a physical claim.

### 9.2 Changed

| Change | From | To |
| --- | --- | --- |
| Structural criterion | `S_weak`, 12 of 12 transitions | `S*`, 1 of 12 transitions; 4 of 20 external examples |
| Polymerisation | 111, a universal proof | 011 with partial `S*`; not a proof |
| All-three transitions | 2 of 12 | 3 of 20, two of them non-physical |
| Certificate transfer | "iff order-refining" | sufficient for all rule sets; local for a fixed set; 1,498 radical transfers |
| Self-certification | impossible at the same level | impossible in general only for expressive systems that need a consistency proof |
| Invariance definitions | absolute | relative to a refinement and a composition law |
| Level talk | levels treated as scales | levels and scales separated |

### 9.3 Unknown

| Question | Why it matters |
| --- | --- |
| Is any physical scale change a fibration? | `S*` is the discriminating test; no physics-domain coarse-graining passes it yet. The one physical case is the ideal crystal, a translation lattice |
| Are levels of organization refinements? | If not, the transition matrix needs a different structural criterion |
| Is the graph model the right model for physical composition? | The mapping is analogical for physics and biology |
| Is `S*` the right strong criterion, or is `S**`? | The crystal, lossless join, modular program and covering pass both; nothing separates them yet |
| Does a physical system ever need the Gödel barrier? | The self-certification limit is conditional on expressive power |
| Are the four transformations stages? | `UF-H12` is still open; the audit keeps them as descriptions |

## 10. Limits

1. **Twenty examples are a selected sample.** They were chosen to cover five domains and to include matched controls. They are not a census.
2. **The verdicts are judgments.** The reasons are recorded, but the grading is not mechanical.
3. **No physical experiment was run.** The science is cited; the mapping is ours.
4. **The lab is a finite graph model.** The theorems are about that model, not about fields, cells or galaxies.
5. **The external matrix mixes direct and analogical mappings.** The counts are not weighted; a direct case and an analogical case count as one each.
6. **No claim about particles follows.** The fracton is still a quasiparticle in fracton topological order; the fractoid is still not a particle.
7. **The correction of the 12 transitions does not erase Phase Two.** Phase Two measured `S_weak` correctly. Phase Three shows that `S_weak` was the wrong test for the claim that was made with it.

## 11. Files and reproduction

New in Phase Three:

| File | Contents |
| --- | --- |
| `K-phase-three.md` | This record |
| `L-formal-proofs.md` | Definitions, Theorems 1 to 4, Proposition 5, counterexamples |
| `data/validation-matrix.csv` | 20 external examples, 5 domains, matched controls |
| `data/transitions-v2.csv` | 20 transitions, the 12 original and 8 new |
| `data/definition-audit.csv` | 20 distinctions, 6 revised |
| `lab/phase3_lab.py` | Experiments 10 to 13 |
| `data/phase3-results.csv` | 64 measured rows |

Run from the repository root:

```text
python3 research/unified-fractoid/lab/phase3_lab.py
python3 research/unified-fractoid/tools/check_unified_fractoid.py
```

The first command rewrites `data/phase3-results.csv`. The second checks the old record and the new one. The Phase Three lab is deterministic and uses only the standard library.

## 12. The one sentence to carry forward

The framework's mathematics survived: the three invariances are independent in the model, the generative condition is a theorem, and conservative transfer is a theorem. Its external reach did not: under a strong structural criterion, four of twenty examples and three of twenty transitions have the full profile, and none of the physics-domain or biology-domain transitions does. The one physical survivor is the ideal crystal. That is the finding, not a failure to be explained away.
