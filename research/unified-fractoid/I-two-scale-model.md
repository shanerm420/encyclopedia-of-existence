# I. The two-scale model: measured results

| Field | Value |
| --- | --- |
| Deliverable | Object layer, dimension test, process layer, meta layer |
| Code | `lab/uff_lab.py`. Standard library only. Deterministic. |
| Data | `data/lab-results.csv` (57 rows) |
| Command | `python3 research/unified-fractoid/lab/uff_lab.py` |
| Status | `RESEARCH RECORD — NOT APPROVED`. Every number below was produced by that command. |
| Limit | These are results about a **model**, not about the world. |

## 1. What the model is

A structure is a labelled directed graph. A coarse node `v` has a tag, and refinement replaces it with a three-node cell:

```text
(v,e) entry port  ->  (v,c) core, carrying the label of v  ->  (v,x) exit port
```

Each coarse edge `u -> v` becomes `(u,x) -> (v,e)`. Tags are flat tuples, so every comparison is exact. No isomorphism search is used, and none is needed.

The coarse object is a labelled four-cycle `a -> b -> c -> d -> a`. It is small on purpose: every difference is visible.

## 2. The three invariances, measured separately

| Case | Structural | Operational | Generative | What the case is |
| --- | --- | --- | --- | --- |
| A free composition, identity labels | pass | pass | pass | disjoint composition; the generator keeps labels |
| B free composition, scale-dependent labels | pass | pass | **fail** | the generator appends a mark at each level |
| C identifying composition | pass | pass | pass | two constituents are merged into one (corrected in `J` §1) |
| D twisted port wiring | **fail** | **fail** | pass | refinement connects the wrong coarse targets |

**How each one is defined, and why the definitions are different.**

- **Structural**: the quotient of the refined graph by its cells equals the coarse graph. This asks what remains recognisable.
- **Operational**: `refine(A composed with B)` equals `refine(A) composed with refine(B)`. This asks whether the same relation survives the scale change.
- **Generative**: one application of the generator equals one refinement. This asks whether the same construction logic produces both levels.

### 2.1 The independence result

From the four cases:

| Witness | Found? |
| --- | --- |
| Generative without operational | yes: D |
| Operational without generative | yes: B |
| Generative without structural | yes: D |
| Operational without structural | **none** |

So, in this model:

1. **Generative and operational are independent.** B and C separate them in opposite directions.
2. **Generative does not imply structural.** D is the witness: the rule reproduces at both levels, and the coarse pattern is still lost.
3. **Operational implies structural in every case tested.** No witness separates them in the other direction. This is a conjecture of the model, not a theorem.

**This is the answer to the owner's question about the three forms of invariance.** They are not equivalent, and the model shows exactly where they come apart. Structural invariance is the weakest of the three: it survives both a scale-dependent generator and an identifying composition. Operational invariance is stronger. Generative invariance is independent of both.

**Phase Three qualification.** The structural test in this section is the weak form, `S_weak`. Phase Three separates it from the strong form, `S*` (unique lifting), and under `S*` only 1 of the 12 transitions passes (`K` §3–§4).

### 2.2 What case C shows, and the correction

**Correction, phase two.** The first run recorded case C as an operational failure. That was an artifact of the test: it compared an identifying composition with a *disjoint* one. When the refined law identifies the two corresponding cells, the square commutes and case C passes all three. See `J` §1.

So identification is natural under refinement. A framework that merges units **can** expect the merge to survive a scale change, provided the merge is applied to the cells too. The earlier claim in this section said the opposite, and it is withdrawn.

The real operational failure is narrower: a law that joins units at their **interiors** does not commute with refinement, because refinement moves every connection to the ports. That is the 101 case in `J` §2.

## 3. The prefractal dimension test

### 3.1 The construction

`f_N(x) = sum_{n<N} r^n * triangle(2^n x)`, with `r = 2^-H`. This is a truncated self-affine series: the finite-level object is a prefractal, and the infinite-level limit is a self-affine function. Twelve levels, 16,385 samples.

Two measurements are reported, because they behave differently:

- **Structure function**: `E[(f(x+l) - f(x))^2] ~ l^(2H)`. This is the standard robust estimator, and it is used for the conclusion.
- **Box dimension**: boxes of side `2^-k` over `k = 4 … 10`. It is reported, and it is **biased high** at finite resolution. It is not used for the conclusion.

### 3.2 The measured table

| H stated | H measured | D = 2 − H | D box |
| --- | --- | --- | --- |
| 0.2 | 0.282 | 1.718 | 1.603 |
| 0.4 | 0.463 | 1.537 | 1.459 |
| 0.6 | 0.638 | 1.362 | 1.305 |
| 0.8 | 0.798 | 1.202 | 1.156 |
| 1.0 | 0.915 | 1.085 | 1.076 |

Controls: a straight line gives `D box = 1.000` and `H = 1.000`; a fine sawtooth gives `D box = 1.975`.

### 3.3 Truncation: the prefractal approaches the fractoid

At `H = 0.5`, with `N` levels:

| Levels | H measured | D = 2 − H |
| --- | --- | --- |
| 6 | 0.803 | 1.197 |
| 8 | 0.642 | 1.358 |
| 10 | 0.529 | 1.471 |
| 12 | 0.512 | 1.488 |

The estimate converges to the infinite-level value as the number of levels grows. That is the prefractal-to-fractoid limit measured, not assumed. The level-6 value is far off; a six-level prefractal is not a good stand-in for the limit.

### 3.4 The correction: `D = D_T` is attainable

`B` §3.4 previously argued that a self-similar structure with `D = D_T` could not be exact self-similarity, and must be statistical. **That inference was wrong, and this test is why.**

At `r = 1/2`, the series is the Takagi function. It is self-affine, nowhere differentiable, and of infinite length. Its graph has Hausdorff dimension exactly **1** — Mauldin and Williams (1986), cited as Theorem 11.2 in arXiv:1112.4205v2, and in Lagarias, "The Takagi function: a survey", arXiv:1110.1691.

The general Weierstrass-type family with ratio `λ` and base `b` has graph dimension `2 + log_b λ` (Ren and Shen, *Invent. Math.* 226 (2021) 1057–1100, DOI 10.1007/s00222-021-01060-2). At `λ = 1/2`, `b = 2`, that is `2 - 1 = 1`. For a surface the same construction gives `3 + log_b λ`, so `D = 2` at the same critical ratio.

So the correct statement is:

> `D = D_T` **is** attainable by an exactly self-affine structure. It happens at the critical ratio `r = 1/2`. Above that ratio, `D > D_T`. Below it, the function is `C¹` and `D = D_T` trivially. The fractoid regime is a **boundary case**, and it is real.

The measurement agrees: at the stated `H = 1` the structure function gives `H = 0.915` and `D = 1.085`, which is within the estimator's bias of the exact value 1.

**What this means for the project.** Shkuratov's claim is coherent. A scale-self-similar structure with no dimension increase exists, and the Takagi function is an explicit witness. The project can use the `D = D_T` case without treating it as a metaphor.

**What this does not mean.** It does not show that Shkuratov's photometric surfaces are Takagi functions. That identification is an `INFERENCE` and the 1995 full text is still not obtained.

## 4. The process layer

`DECOMPOSE -> GENERATE -> VERIFY` on the space of five-bit strings. Decomposition lists the positions that may change; generation flips one allowed bit; verification checks the result exactly.

| Run | Result | Steps |
| --- | --- | --- |
| Sound decomposition, target `10110` | found `10110` | 39 |
| Unsound decomposition (first half only) | **not found** | 8 |
| Cycle 2 from cycle 1, target `01100` | found `01100`, does not preserve cycle 1 | 34 |
| Cycle 2 with cycle 1 enforced | **no artifact** | 20 |

### 4.1 Three findings

1. **Decomposition soundness is load-bearing.** The unsound run examines 8 candidates and reports failure while a solution exists 3 bits away. No amount of verification recovers what decomposition dropped. This is the failure mode predicted in `C` §6.5, now observed.
2. **Reuse does not carry properties.** The verified output of cycle 1 becomes the input of cycle 2, and cycle 2's answer drops cycle 1's verified property. "Verified output as input" is not "verified properties preserved". The cycle is not monotone.
3. **Enforcing reuse can make the next cycle infeasible.** With cycle 1's property enforced, cycle 2 has no artifact. The two requirements are jointly unsatisfiable. A framework that carries the record forward must say what happens when the record blocks the next step.

## 5. The meta layer

Three string-rewrite rules, and a measure `m0 = (length, inversions)` ordered lexicographically.

| Test | Result |
| --- | --- |
| Level 0 certificate under `m0` | **accepted** |
| Normal form of `aabbaa` | `ab`, in 5 steps |
| Candidate rule `ab -> ba` under `m0` | **rejected** (inversions increase) |
| The old rules under a new measure `m1 = (length)` | **rejected**: the length-preserving rule fails |
| The old rules under a proposed measure `m2 = (0)` | **rejected**: all 3 fail |
| Self-certification of a measure change at the same level | **impossible** |

### 5.1 What this establishes

1. **A rule change can be certified.** A local decrease of a well-founded measure proves termination of the rule set.
2. **The certificate is relative to the measure.** Change the measure, and either the old rules or the new ones fail. The measure is part of the certificate, not a neutral observer.
3. **No self-certification.** There is no measure above `m0` in the model. A change to the measure itself needs a certificate from outside. That is the stratification ceiling of `D` §4, made concrete.

The step from level 0 to level 1 is real. The step from level 1 to level 2 is not available in the model, and the program does not pretend that it is.

## 6. The existence reconstruction: an assessment, not a test

Eight level transitions, assessed against the three invariances. This table is `ASSESSMENT`, not measurement.

| Transition | Structural | Operational | Generative | Reason |
| --- | --- | --- | --- | --- |
| Quantum field → particle | pass | fail | fail | the particle is an excitation, not a sub-unit |
| Quark → hadron | pass | fail | fail | confinement; colour-singlet composition is not the same law |
| Atom → molecule | pass | fail | fail | bonding is not nuclear binding |
| Molecule → macromolecule | pass | **pass** | **pass** | the same covalent bond, repeated |
| Cell → tissue | pass | fail | fail | adhesion and signalling are not metabolism |
| Organism → population | pass | fail | **pass** | reproduction generates; interaction differs |
| Unit cell → crystal | **pass** | **pass** | **pass** | the same translation and bond, repeated |
| Star → galaxy | pass | fail | fail | fusion is not orbital dynamics |

**The result is a narrowing, not a confirmation.** Only two transitions pass all three: polymerisation and crystallisation. Both are repetitive organisations with one composition law and one generator. The grand hierarchy does not.

That is useful. It tells the project where the construct applies and where it does not. A framework that claimed all eight would be claiming more than the table shows.

## 7. What the Unified Fractoid actually does

This is the direct answer to the requirement that the tests establish behaviour, not resemblance.

1. **It relates two scales by a quotient.** The coarse pattern is recoverable from the fine one, by construction.
2. **It composes freely.** Refinement commutes with disjoint composition. Case A.
3. **It does not compose by identification.** Merging two constituents into one breaks the commutation. Case C, three nodes of difference.
4. **It generates.** One application of the cell rule equals one refinement. Case A.
5. **Its generative invariance is independent of the other two.** A scale-dependent label rule keeps structure and composition and loses generation (B). Identification loses composition and keeps generation (C).
6. **It spans dimensions `1` to `2`.** As the roughness exponent falls from 1 to 0, `D` rises from 1 toward 2. `D = D_T` occurs at the critical ratio `r = 1/2`, and there it is exact.
7. **Its process depends on decomposition.** An unsound decomposition produces a false negative, not a wrong answer, and the verification cannot see the loss.
8. **Its reuse is not monotone.** A verified output can lose its verified properties when it becomes the next input.
9. **Its meta step is certified one level up.** A rule change is checked against a measure; the measure is not checked by itself.

## 8. Limits

| Limit | Consequence |
| --- | --- |
| The model is a graph model | It says nothing about physical constituents |
| The dimension test is one family | Other self-affine families exist with different corrections |
| Box counting is biased at this resolution | Only the structure function is used for the conclusion |
| The process test is a 32-state space | The findings are about the shape of the loop, not its performance |
| The meta test is one rewrite system | The stratification result is general; the numbers are not |
| `S` §6 is an assessment | Not a measurement, and it has no controls |

## 9. What to do next

1. Test the model on a three-scale chain, to see whether the invariance results compose.
2. Replace the toy rewrite system with a rule set whose normal forms matter, and check the certificate against a second, independent measure.
3. Take one real photometric surface and ask whether a `D = D_T` prefractal fits it better than a `D > D_T` fractal. That is the test that would connect the Takagi boundary case to Shkuratov's data.
