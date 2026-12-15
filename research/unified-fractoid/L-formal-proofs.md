# L. Formal appendix: statements, proofs and counterexamples

| Field | Value |
| --- | --- |
| Deliverable | Formal scope of the generative, compositional and certification results |
| Code | `lab/phase3_lab.py`, experiments 10 to 13 |
| Data | `data/phase3-results.csv` |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Limit | The theorems are about the stated models. They are not theorems about nature. |

## 1. Definitions

### 1.1 Refinement system

A refinement system is a tuple `(X, R, ∘, G)`:

- `X` is a class of structures. In the lab, a structure is a finite labelled directed graph.
- `R : X -> X` is a refinement. In the lab, `R` replaces each node by an entry port, a core and an exit port, and moves each edge to the ports.
- `∘` is a partial binary composition on `X`. In the lab, it is disjoint union, port connection, identification or interior connection.
- `G : X -> X` is a construction rule. In the lab, it is written separately from `R`.

A property is a predicate `P` on `X`. A measure is a map `m : X -> (A, <)` into a strict partial order.

### 1.2 The three invariances, with their parameters

The phase-two definitions did not name the refinement or the composition law. Phase Three adds them, because the external examples show that the verdict changes when either changes.

| Name | Definition | What it is relative to |
| --- | --- | --- |
| `S_weak` | There is a surjective graph map `q : R(X) -> X` that recovers the coarse labels and sends every refined edge to a coarse edge | `R` |
| `S*` (fibration) | `q` is a graph fibration: for every coarse edge `e` and every refined source `x` over its source, there is exactly one edge over `e` with source `x` | `R` |
| `S**` (covering) | `S*` holds and every refined target over a coarse target has exactly one preimage | `R` |
| `O` | `R(A ∘ B) ≅ R(A) ∘ R(B)` for the stated `∘` | `R` and `∘` |
| `G` | `G = R` on the generated class: one application of the rule is one refinement | `R` and `G` |

`S_weak` is the phase-two definition. `S*` and `S**` are the stronger criteria that Phase Three tests. A covering is a fibration with a bijection on fibres; a fibration need not be a covering, because two sheets may merge.

### 1.3 One-shot verification

Let `X` be a set, `T : X -> X` a map, and `P` a property. The one-shot verifier is

```text
V_P(y) = 1  iff  P(y).
```

`V_P` is sound for the orbit of `y` if `V_P(y) = 1` implies `P(T^n y)` for every `n >= 0`. It is sound for all orbits if this holds for every `y`.

Two properties must be distinguished:

- **Forward invariant:** for every `x`, `P(x)` implies `P(Tx)`.
- **Full invariant:** for every `x`, `P(x)` if and only if `P(Tx)`.

The theorem needs forward invariance only. Full invariance is stronger and sufficient, but not necessary. Example: `X = {0, 1}`, `T(0) = 1`, `T(1) = 1`, `P = {1}`. `P` is forward invariant, but not full invariant: `P(T(0))` holds and `P(0)` does not.

## 2. Theorem 1: the generative condition

**Theorem 1.** Let `X` be a set, `T : X -> X`, and `P` a property.

1. If `P` is forward `T`-invariant on `X` (for every `x`, `P(x)` implies `P(Tx)`), then one-shot verification is sound for every orbit.
2. If `P` is not forward `T`-invariant, there is a state `y` with `P(y)` and `not P(Ty)`. The one-shot verifier accepts `y`, and the orbit fails at the next state.
3. Therefore one-shot verification is sound for every orbit if and only if `P` is forward `T`-invariant.
4. On a finite `X`, the number of **first-step** false accepts is exactly `|{y : P(y) and not P(Ty)}|`. The number of states whose orbit fails at a later step can be larger; it is computed by following the orbit for at most `|X|` steps.

**Proof.**

(1) By induction on `n`. For `n = 0`, `P(y)` is the hypothesis. If `P(T^n y)` holds, forward invariance gives `P(T(T^n y)) = P(T^{n+1} y)`.

(2) The negation of forward invariance is `exists y, P(y) and not P(Ty)`. At that `y`, the verifier returns 1, and the orbit fails at `n = 1`.

(3) (1) gives sufficiency, (2) gives necessity.

(4) Each `y` with `P(y)` and `not P(Ty)` is a first-step false accept. A `y` with `P(Ty)` can still fail later; that is why the all-orbit count is larger and is computed by following the orbit. `∎`

**Corollaries.**

- **Partial maps.** If `T` is defined on a subset `D`, replace "every `n`" by "every `n` until the orbit leaves `D`". Forward invariance on `D` is sufficient.
- **Nondeterministic maps.** If `T : X -> P(X)`, forward invariance means `P(x)` implies `P(y)` for every `y` in `T(x)`. The same induction runs over all branches.
- **Local forward invariance.** If the property is forward invariant only on a subset `S`, one-shot verification is sound only for orbits that stay in `S`. The verification must carry the invariant set, not just the property.
- **Rejection is not completeness.** A one-shot check at `y` answers "does `P` hold at `y`", not "does `P` ever hold". Rejecting `y` does not show that the orbit never satisfies `P`.

**What the theorem does not show.** It does not show that a property is forward invariant. That is a separate proof, for each `(P, T)`. It does not show that one-shot verification is complete for liveness. It does not show that a physical property is forward invariant under a physical process.

The lab checks all 4,096 (map, property) pairs on four states. That is confirmation of the implementation, not a proof of the general statement. The induction is the proof.

**Counterexample when forward invariance fails.** Phase Two, experiment 7: on six-bit states with `T` = rotate left, the property "no two adjacent 1s" has 21 valid states, and 3 of them break on the first rotation. A one-shot verifier accepts all 3. The exact false-accept count is 3, which is the count of states where `P(y)` holds and `P(Ty)` fails.

**Counterexample for liveness.** Let `X = N`, `T(n) = n + 1`, and `P(n)` = "the orbit of `n` eventually reaches 0". `P(n)` is false at every `n`, but no finite one-shot check at `n` can establish the negative. A liveness claim needs a well-founded ranking function or a proof that the orbit is finite. Invariance in the safety sense is not enough.

## 3. Theorem 2: compositional verification

**Theorem 2 (product).** Let `X = X1 × X2` and `T(x1, x2) = (T1(x1), T2(x2))`. If `Pi` is forward `Ti`-invariant for `i = 1, 2`, then `P1 and P2` is forward `T`-invariant.

**Proof.** If `P1(x1)` and `P2(x2)`, then `P1(T1 x1)` and `P2(T2 x2)`. `∎`

**Port coupling.** Let `T(x1, x2) = (T1(x1, a2), T2(a1, x2))`, where `ai` is a read-only value supplied by the other component. If `Pi` is forward invariant for every value of the port input, then `P1 and P2` is forward invariant. The proof is the same, with the port value held fixed at each step.

**Counterexample when the assumption fails.** Let `A` have states `{0, 1}`, `T_A(a) = 1`, and `P_A = (a = 1)`. In the closed system, `P_A` is forward invariant. Let the open system read `b` and set `f(a, b) = 1` if `b = 0`, else `0`. At `(a, b) = (1, 1)`, `P_A` holds and the next `a` is `0`. The forward invariant fails. The environment violates the assumption `b = 0`.

**Interior coupling.** Let `A` write `B`'s state: `T(a, b) = (f(a, b), a)`. Let `B` have `T_B(b) = b` and `P_B = (b = 1)`. In the closed system, `P_B` is forward invariant. At `(a, b) = (0, 1)`, `P_B` holds and the next `b` is `0`. The forward invariant fails.

**Consequence.** Modular verification needs an assumption on the environment. This is the assume-guarantee form: each component guarantees its property under an assumption on the other. Circular assume-guarantee reasoning needs a well-founded order; without one, the reasoning is unsound. The port/interior boundary is the same boundary that decides `O` in §6.

## 4. Theorem 3: certificate transfer

**Definitions.** Let `(A, <_A)` and `(B, <_B)` be strict partial orders. A map `f : A -> B` is strictly order-preserving if `x <_A y` implies `f(x) <_B f(y)`. A measure `m : S -> A` decreases on a rule set `R` if every rule either fixes a state or lowers its measure.

**Theorem 3 (transfer).** If `f` is strictly order-preserving and `m` decreases on `R`, then `f ∘ m` decreases on `R`.

**Proof.** For a non-fixed step `s -> r(s)`, `m(r(s)) <_A m(s)`. Apply `f`: `f(m(r(s))) <_B f(m(s))`. `∎`

**Converse for all rule sets, unrestricted maps.** Suppose transfer holds for every rule set that decreases under `m`, and the rule class contains every map on the state space. Take any `s, t` with `m(s) < m(t)`. Let `R = {r}`, where `r(t) = s` and `r(x) = x` for `x != t`. Then `m` decreases on `R`. Transfer gives `f(m(s)) < f(m(t))`. So `f` is order-preserving on the image of `m`. `∎`

**The fixed-rule-set case.** For a fixed `R`, transfer holds if and only if every rule that decreases `m` also decreases `f ∘ m`. This is weaker than order preservation. A rule set can avoid every comparison that `f` reverses. The phase-three lab finds 1,498 such radical transfers out of 5,940 radical pairs.

**Correction to Phase Two.** The sentence "a measure change inherits its certificate iff it refines the old order" is true for all rule sets and false for a fixed rule set. The correct statement is:

- Order refinement is sufficient for every rule set.
- Order refinement is necessary only if transfer must hold for every rule set.
- For one rule set, the local condition is the exact one.

**What the theorem does not show.** It does not show that the new measure is well-founded. It assumes both orders are well-founded if the certificate is to prove termination. It does not show that the certificate checker is correct.

## 5. Theorem 4: the self-certification boundary

**Theorem 4(a) (finite positive case).** If the state space is finite and the rule change is a decidable predicate, the system can decide the change by exhaustive checking.

**Proof.** Enumerate the finite state space and the finite set of rule changes. Each check terminates. `∎`

The phase-three lab checks 256 maps on four states and decides, for every map, whether it has no fixed point. All 256 are decided. So "a system cannot certify its own rule change" is false in general.

**Theorem 4(b) (expressive negative case).** Let `T` be a consistent, recursively axiomatizable theory that interprets Robinson arithmetic `Q`. Then:

1. `T` does not prove `Con(T)` (Gödel's second incompleteness theorem).
2. If `T` proves `□φ -> φ`, then `T` proves `φ` (Löb's theorem). A general self-trust schema is either trivial or unsound.
3. Every non-trivial semantic property of programs is undecidable (Rice's theorem). No verifier is sound, complete and total for such properties.

**Proof.** These are the cited theorems. Gödel 1931; Löb 1955; Rice 1953. The assumptions are the hypotheses. `∎`

**Consequence.** A rule change that requires a consistency proof cannot be certified inside `T`. A rule change that is decidable, or that is proved in a stronger theory, can be. The correct statement is conditional:

> Self-certification is possible for finite or decidable changes. It is not possible in general for expressive systems that require a consistency guarantee.

**The hierarchy.** `T` can certify a weaker theory `T'`. A stronger theory `T''` can certify `T`. The consistency-strength hierarchy `PA, PA + Con(PA), ...` has no finite top. So the tower is not forced for finite systems, and it is unbounded for expressive systems. This is a statement about proof strength, not about an actual infinite regress in a running system.

**What the theorem does not show.** It does not show that a particular physical system is expressive enough for Gödel's theorem. It does not show that the project's certification loop needs a meta-level in practice. It does not show that a consistency proof is needed for every rule change.

**Counterexample to the absolute claim.** The lab's finite self-check: 256 maps, 81 without a fixed point, every map decided. A finite system certifies its own rule change by exhaustion.

## 6. Theorem 5: gluing and refinement

**Setting.** Let `A` and `C` be graphs with a common boundary subgraph `B`. Let `A ∘_B C` be the pushout of the span `A <- B -> C`. Let `R` be a refinement functor.

**Proposition 5.** If `R` preserves the boundary inclusion and preserves the pushout, then

```text
R(A ∘_B C) ≅ R(A) ∘_{R(B)} R(C).
```

**Proof.** A functor that preserves pushouts sends the pushout square of `A <- B -> C` to a pushout square. If `R(B) = B` on the boundary, the two pushouts have the same span. `∎`

**The interior failure.** If `B` is an interior subgraph, `R(B)` is not `B`: refinement moves the connection to the ports. The pushout of the refined span is then not the refinement of the pushout. The lab's core-connector case is the witness: profile `101`, operational invariance lost.

**What the proposition does not show.** It does not show that a physical refinement is a left adjoint. It does not show that every physical interface is a boundary. Long-range forces and volumetric couplings are not port connections. The proposition is a theorem schema: the hypotheses are the content.

**Consequence for the definitions.** `O` is not a property of an object. It is a property of `(object, refinement, composition law)`. The same is true of `S` and `G`. Any use that omits the refinement or the law is underspecified.

## 7. Counterexamples and failed tests

| Id | Counterexample | What it shows |
| --- | --- | --- |
| `C-1` | Three of 21 "no adjacent 1s" states break on the first rotation | One-shot verification is unsound when the property is not forward invariant |
| `C-2` | `T(n) = n + 1`, "eventually 0" | Safety invariance does not establish liveness |
| `C-3` | 1,498 of 5,940 radical measure pairs transfer | Conservative is sufficient, not necessary, for a fixed rule set |
| `C-4` | 256 finite maps, 81 without a fixed point, all decided | Self-certification is possible for finite systems |
| `C-5` | Cross-link; shared mutable state | Interior gluing loses operational invariance |
| `C-6` | Branched cover | Unique lifting fails at the branch point |
| `C-7` | 19 of 20 transitions pass `S_weak`; 3 of 20 pass `S**` | The weak structural test is nearly vacuous |
| `C-8` | An analogical mapping passes all three in 0 of 7 cases | Resemblance is not validation |

## 8. What is proved, and what is not

| Result | Status |
| --- | --- |
| Theorem 1, one-shot condition | Proved for deterministic maps; extended to partial and nondeterministic maps; confirmed on 4,096 pairs |
| Theorem 2, product and port composition | Proved; interior counterexample |
| Theorem 3, certificate transfer | Proved; converse for all rule sets; fixed-set qualification |
| Theorem 4, self-certification | Finite positive case proved; expressive negative case cited under Gödel, Löb and Rice |
| Proposition 5, gluing | Proved as a schema under the pushout-preservation hypothesis |
| Physical application | **Not proved.** No theorem here says that a physical refinement is a fibration or that a physical transition is a composition |

## 9. Sources

- K. Gödel, "Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I", *Monatshefte für Mathematik und Physik* 38 (1931) 173–198. DOI 10.1007/BF01700692.
- M. H. Löb, "Solution of a problem of Leon Henkin", *Journal of Symbolic Logic* 20(2) (1955) 115–118. DOI 10.2307/2266895.
- H. G. Rice, "Classes of recursively enumerable sets and their decision problems", *Transactions of the American Mathematical Society* 74(2) (1953) 358–366. DOI 10.1090/S0002-9947-1953-0053041-6.
- R. W. Floyd, "Assigning meanings to programs", *Proceedings of Symposia in Applied Mathematics* 19 (1967) 19–32.
- C. A. R. Hoare, "An axiomatic basis for computer programming", *Communications of the ACM* 12(10) (1969) 576–580. DOI 10.1145/363235.363259.
- C. B. Jones, "Tentative steps toward a development method for interfering programs", *ACM Transactions on Programming Languages and Systems* 5(4) (1983) 596–619. DOI 10.1145/69575.69577.
- M. Abadi and L. Lamport, "Composing specifications", *ACM Transactions on Programming Languages and Systems* 15(1) (1993) 73–132.
- G. Winskel, *The Formal Semantics of Programming Languages* (MIT Press, 1993), for the denotational reading of composition.
