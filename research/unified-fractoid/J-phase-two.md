# J. Phase two: five tests

| Field | Value |
| --- | --- |
| Deliverable | Unification, composition, generation, transcendence, existence |
| Code | `lab/uff_lab.py`, experiments 5 to 9 |
| Data | `data/lab-results.csv` (162 rows) |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Limit | Every result is about a finite model. None is evidence about the world. |

## 1. Correction to experiment 1

The first run recorded case C, identifying composition, as an operational failure. **That was an artifact of the test, not a property of the object.**

The test compared `refine(A compose B)` with `refine(A) union refine(B)`. But the composition law in case C *identifies* two nodes. The refined law must identify the two corresponding cells. Comparing an identifying composition with a disjoint one tests two different laws, so the failure was guaranteed by the comparison, not by the structure.

With the matching law, the square commutes:

| Case | Structural | Operational | Generative |
| --- | --- | --- | --- |
| A free composition, same labels | pass | pass | pass |
| B scale-dependent labels | pass | pass | fail |
| C identifying composition, matching law | pass | pass | pass |
| D twisted ports | fail | fail | pass |

**Consequence.** Identification is natural under refinement. A framework that merges units *can* expect the merge to survive a scale change, provided the merge is applied to the cells too. The earlier sentence in `I` §2.2 said the opposite, and it is withdrawn.

The real operational failure is narrower and more useful: **a law that joins units at their interiors does not commute with refinement, because refinement moves every connection to the ports.** That is the 101 case in §2.

## 2. Unification: one record, all eight profiles

The record is `U = (graph, refiner, composition law, generator)`. The measurement is the projection `pi(U) = (S, O, G)`.

| Profile | Mechanism |
| --- | --- |
| 111 | plain cells, free composition, identity labels |
| 110 | the generator adds a mark at each level |
| 101 | the connector joins cores, not ports |
| 001 | the wiring is twisted |
| 010 | the core label gains a mark; the generator does not |
| 011 | a hub outside the cells |
| 100 | core connector plus scale-dependent labels |
| 000 | wiring reversed by global order |

**All eight profiles occur.** So `pi` is surjective onto `{0,1}^3`, and no component is a function of the other two. The three invariances can live in one object without collapsing.

**What this does not show.** Eight witnesses are not a theorem. They show non-implication for these constructions. They do not show that no cleverer construction forces one component from another. The claim is `ESTABLISHED` for the model, `HYPOTHESIS` in general.

**The design rule that follows.** The operational component depends on one thing only: whether the composition law refers to the ports or to the interior. A framework that wants scale-stable composition must state its connections at the boundary of a unit.

## 3. Composition of two valid fractoids

Two structures, each with profile 111, combined four ways:

| Law | Profile | What is lost |
| --- | --- | --- |
| disjoint union | 111 | nothing |
| connector between ports | 111 | nothing |
| connector between cores | 101 | operational |
| one node of each merged | 111 | nothing |

**The class is closed under every law that acts at the ports.** It is not closed under the interior connector, and the loss is exactly operational invariance.

**Mixed pair.** A sound part combined with a defective part does not repair the defect: the combined object does not match the two originals. Composition preserves what the parts have; it does not create it.

## 4. Generation: the exact condition for re-verification

The owner's requirement is `V_{n+1}(T(y_n))`: verify again after the carry-forward. The test asks when that is necessary.

Exhaustive over 64 six-bit states, with `T` = rotate left by one:

| Property | Valid states | One check fails | Unbounded runs | Longest finite run |
| --- | --- | --- | --- | --- |
| No two adjacent 1s | 21 | 3 | 18 | 1 |
| Even parity | 32 | 0 | 32 | 0 |

**The criterion.** Checking `P` once is sound for every cycle **iff** `P` is forward invariant under `T`: `P(x)` implies `P(Tx)`. The reverse implication is not needed. If `P` is not forward `T`-invariant, the check must run again on `T(y)`, and then the loop is sound. This is not a heuristic: the number of first-step false accepts is exactly the number of states where `P(y)` holds and `P(T(y))` fails.

For "no two adjacent 1s", 3 of 21 valid states break on the first rotation. A one-shot verifier accepts all 3. Re-verification rejects them at the step where they break, which is the correct verdict.

**Consequence for Generative Arithmetic.** Verification is not a property of an artifact. It is a property of an artifact *under a stated transformation*. The cycle must carry `(artifact, property, transformation)`, and it must re-check whenever the property is not invariant under the transformation.

## 5. Transcendence: where the hierarchy ends

Twenty ordered pairs of distinct measures, three rewrite rules, one certified source measure.

| Quantity | Value |
| --- | --- |
| Ordered pairs of distinct measures | 20 |
| Conservative changes (the new measure refines the old order) | 1 |
| Certificates transferred for conservative changes | 1 of 1 |
| Radical changes that still certify the rules | 11 |

**The boundary.** A measure change `m -> m'` is conservative when `m(s) < m(t)` implies `m'(s) < m'(t)` for all states. Then every rule that decreases `m` also decreases `m'`, the certificate transfers, and **no new level is needed**. For a radical change the old certificate says nothing. The change can still be checked at level 1, and 11 of them are, but the *measure itself* has no certificate at its own level.

**This answers the owner's alternative.** Invariants and independently checkable certificates do avoid an endless tower for conservative changes. For all rule sets, the certificate transfers if and only if the change is order-refining. For one fixed rule set, the condition is weaker: every rule that decreases the old measure need only decrease the new one. Phase Three finds 1,498 of 5,940 radical pairs that transfer for the fixed rule set (`K` §7). The tower is not finite in general.

## 6. Existence: twelve transitions

| Transition | Profile | Note |
| --- | --- | --- |
| quantum field → particle | 100 | the particle is an excitation |
| quark → hadron | 100 | confinement |
| nucleon → nucleus | 100 | residual strong force |
| atom → molecule | 100 | electromagnetism |
| molecule → macromolecule | **111** | the same bond, repeated |
| macromolecule → organelle | 100 | assembly, not a repeat |
| organelle → cell | 100 | membrane and machinery differ |
| cell → tissue | 100 | adhesion is not metabolism |
| organism → population | 101 | reproduction generates |
| unit cell → crystal | **111** | the same translation, repeated |
| star → galaxy | 100 | fusion is not orbital dynamics |
| galaxy → cluster | 100 | gravity, different regime |

| Count | Strict reading | Loose reading |
| --- | --- | --- |
| Weak structural | 12 of 12 | 12 of 12 |
| Operational | 2 of 12 | 6 of 12 |
| Generative | 3 of 12 | 3 of 12 |
| All three | 2 | 2 |

**Two findings.**

1. **Weak structural invariance does not discriminate.** It passes for all twelve transitions, because every containment hierarchy has a quotient. As defined, it is necessary but nearly vacuous. Phase Three applies the stronger criterion: `S*` passes 1 of 12 (`K` §4).
2. **The conjunction is stable, the margin is not.** Changing the operational criterion from strict to loose moves its count from 2 to 6, and the all-three set stays at 2. The two survivors are polymerisation and crystallisation. That stability is the only reason to trust the result.

**The owner's caution is correct.** These twelve examples do not establish a law. They establish that two transitions pass the current criteria, and that the criteria themselves are the weak point.

**The wider boundary is fixed.** The programme builds a model of how things work. It does not assume that a mechanism invented in the model is how nature works. Nature and established science are the tests (`S-01`, `C-73`). These twelve transitions are test cases for the criteria, not evidence about the world.

## 7. What changed in the theory

| Change | From | To |
| --- | --- | --- |
| Case C operational failure | identification breaks composition | withdrawn; identification is natural |
| Location of the operational failure | any identifying law | laws that act on the interior |
| Generative condition | "re-verify each cycle" | exact: necessary iff `P` is not forward `T`-invariant |
| Transcendence boundary | "the certificate comes from one level up" | exact: inheritance iff the change is order-refining, for all rule sets |
| Structural invariance | a test | nearly vacuous as defined; needs strengthening |

## 8. Limits

| Limit | Consequence |
| --- | --- |
| Eight profiles are witnesses | Non-implication, not a theorem |
| One rotation map, one property family | The criterion is general; the counts are not |
| Twenty measure pairs | The conservative case occurs once, so its transfer is checked once |
| Twelve transitions are an assessment | No controls, and the criteria are unvalidated |
| The model is a graph model | Nothing here is about physical constituents |
| The model is not nature | No mechanism invented here is assumed to be how nature works; nature and established science are the tests (`S-01`) |

## 9. Next

1. Strengthen structural invariance: require the quotient to be unique, or the refinement to be a fibration, and re-run the twelve transitions. Done in `K` §4: `S*` passes 1 of 12.
2. Test the generative criterion on a transformation that is not a permutation, where runs can be infinite and the property can fail after many steps.
3. Test a conservative measure change on a larger rule set, where the transfer is not a single case.
4. Test the claim in §5 on a chain of radical measure changes: does it terminate, or does each change need a new level? One conservative case does not settle this.
