# B. Fractoid comparative analysis

| Field | Value |
| --- | --- |
| Deliverable | B |
| Question | What are the established fractoid and fractal constructions, and how can they work with the owner's proposed Unified Fractoid Framework? |
| Status | `RESEARCH RECORD — NOT APPROVED` |
| Owner definition used | **None.** The repository holds no definition of Fractoid (`src/framework/fractoid.md`). |

## 1. The comparison is between four different kinds of object

The word "fractoid" names two unrelated published constructions. "Fractal" names a third. The owner's proposed framework is a fourth. They are not four versions of one idea, and the first job is to say what kind of object each one is.

| | Mandelbrot fractal | Shkuratov fractoid | Brey fractoid | Owner's proposed framework |
| --- | --- | --- | --- | --- |
| Kind of object | A set in a metric space | A model surface with a photometric function | An algebra with two monoids | A candidate foundational construct |
| Domain | Geometry, measure theory | Planetary photometry | Universal algebra | Architecture of existence |
| Peer reviewed | Yes | Yes | **No** (M.Sc. thesis) | Not applicable |
| Defines a dimension | Yes | Yes, and fixes it equal to the topological dimension | No | Not stated |
| Has a scale index | Yes, through the similarity ratios | Yes, explicitly infinite | **No** | Stated as a requirement, not a construction |
| Has a composition law | Yes, union of contracted copies | Yes, superposition of generating structures | Yes, two monoids plus a unary minus | Not stated |
| Empirical content | Mathematical; applied widely | Applied to light scattering by atmosphereless bodies | Pure algebra | None yet |

**First finding.** There is no single established notion for the owner's term to inherit. There are two narrow technical notions and one broad geometric one. Any unification is a new construction, and must be labelled as one.

## 2. Mandelbrot's fractal: the baseline definition

Mandelbrot's definition is a *dimension inequality*, not a shape:

> "A fractal is by definition a set for which the Hausdorff Besicovitch dimension strictly exceeds the topological dimension."
> — B. B. Mandelbrot, *The Fractal Geometry of Nature* (1982), p. 15.

The supporting facts are standard and they constrain every later proposal.

| Fact | Statement | Source |
| --- | --- | --- |
| Hausdorff dimension | `dim_H F = inf{s : H^s(F) = 0} = sup{s : H^s(F) = ∞}` | Falconer, *Fractal Geometry*, 2nd ed. (2003), §2.2 |
| Topological dimension | Integer-valued; 0 if totally disconnected, 1 if small neighbourhoods have 0-dimensional boundary, and so on | Hurewicz and Wallman, *Dimension Theory* (1941), ch. III–IV |
| Szpilrajn inequality | For **every** subset of a separable metric space, `dim_T ≤ dim_H` | Szpilrajn, *Fund. Math.* 28 (1937) 81–89, DOI 10.4064/fm-28-1-81-89 |
| Self-similar set | For contractions `S_1…S_N` there is a unique compact `K = ⋃ S_i(K)`; the similarity dimension solves `Σ r_i^D = 1` | Hutchinson, *Indiana Univ. Math. J.* 30(5) (1981) 713–747, DOI 10.1512/iumj.1981.30.30055 |
| Dimension formula | Under the open set condition, `dim_H K` equals the similarity dimension and `0 < H^s(K) < ∞` | Moran, *Proc. Cambridge Philos. Soc.* 42(1) (1946) 15–23, DOI 10.1017/S0305004100022684 |

**The load-bearing consequence.** The inequality is not a convention. It holds for every set in a separable metric space. So a construction that claims *equality* of the two dimensions is making a strong claim, and it must show how the equality is achieved.

## 3. Shkuratov's fractoid: self-similar across scales, dimension not raised

### 3.1 The source

Yu. G. Shkuratov, "Fractoids and photometry of solid surfaces of celestial bodies", *Solar System Research* **29**(6), 421–432 (December 1995). Bibcode `1995SoSyR..29..421S`. **No DOI exists**; the ADS record has none and Crossref returns no record. *Solar System Research* is the English translation of *Astronomicheskii Vestnik*. The Russian original's pagination was not verified.

### 3.2 The definition, from the abstract

> "Mathematical objects called fractoids are introduced for the sake of modeling the effect of the self-similarity. Fractoids are self-similar structures with an infinity of scales, but, as distinct from fractals, they keep the equality of topological and fractal dimensions."

Three clauses, and each matters:

1. **Infinitely many scales.** The scale index is explicit and unbounded.
2. **Self-similar.** The structure repeats under a change of scale.
3. **`D = D_T`.** It is defined as the *complement* of Mandelbrot's criterion, not as an instance of it.

The abstract continues: a general method gives photometric functions of fractoids by using the scale invariance of classical photometry problems; a random-relief generating structure yields Akimov's scattering law at certain parameter values; and a "degenerate fractoid" is formed by superposition of single-scaled generating structures.

### 3.3 The prefractal relation

Shkuratov, Petrov and Videen, "Classical photometry of prefractal surfaces", *J. Opt. Soc. Am. A* **20**(11) (2003) 2081–2092, DOI 10.1364/JOSAA.20.002081, states that the prefractal theory "includes our previous theory that considered fractoids" as a limiting case. A prefractal surface has a **finite** number of hierarchy levels; the fractoid is the **infinite-level limit**.

This is the cleanest structural statement in the whole literature on the term: **fractoid = limit of a prefractal hierarchy.**

### 3.4 The tension that must be recorded

`dim_T ≤ dim_H` holds for every set. A surface with interior in three-dimensional space has `dim_T = 2`. Exact self-similarity with `N` copies at ratio `r` normally gives `dim_H = log N / log(1/r) > 2`.

**Correction, 13 December 2026, from the computational test.** This section originally argued that `D = D_T` cannot hold for exact self-similarity, and must be a statistical description. **That inference was wrong, and `I` §3 shows why.**

The Takagi function `T(x) = sum 2^-n tri(2^n x)` is self-affine, nowhere differentiable, of infinite length, and its graph has Hausdorff dimension exactly **1**. Sources: Mauldin and Williams (1986), cited as Theorem 11.2 in arXiv:1112.4205v2; Lagarias, "The Takagi function: a survey", arXiv:1110.1691. The general Weierstrass-type family with ratio `λ` and base `b` has graph dimension `2 + log_b λ` (Ren and Shen, *Invent. Math.* 226 (2021) 1057–1100, DOI 10.1007/s00222-021-01060-2). At `λ = 1/2`, `b = 2`, that is exactly `1`. For a surface the same construction gives `3 + log_b λ`, so `D = 2` at the same critical ratio.

So the correct statement is: **`D = D_T` is attainable, but only at the critical ratio `r = 1/2`.** Above it, `D > D_T`. Below it, the function is `C¹` and `D = D_T` trivially. The fractoid regime is a **boundary case**, not a generic rough surface, and it is real. The measured exponent at the stated `H = 1` is `0.915`, giving `D = 1.085`, within the estimator's bias of the exact value.

**Class: `ESTABLISHED` for the Takagi and Weierstrass results; `INFERENCE` for applying them to Shkuratov.** The full text of Shkuratov 1995 is still not obtained, so the identification of his fractoid with this boundary case remains an inference. See `Q-28` in `G-open-questions.md`.

The consequence for the owner's term is unchanged in shape and stronger in content. If his Fractoid means "same pattern at every scale, without the dimension increase", then Shkuratov's is the nearest established relative, and a witness for that regime exists. If it means "a fractal-like unit", then it is closer to Mandelbrot. **The two readings are not the same, and the repository does not choose between them.**

## 4. Brey's fractoid: an algebraic structure with no scale at all

### 4.1 The source and its status

Khadija Brey, *Fractoids*, M.Sc. dissertation, Department of Mathematics and Applied Mathematics, University of Cape Town, 11 February 2022. Supervisor: Prof. George Janelidze. No DOI. Crossref and OpenAlex contain no journal version, so **this is not a peer-reviewed construction**. It is a supervised thesis, which is a real credential and not the same thing.

### 4.2 The definition, verbatim

> "a system (A, 0, +, −, 1, ·) is said to be a fractoid if (A, 0, +) and (A, 1, ·) are commutative monoids, − is a unary operation on A, and the following identities hold:
> 0·0 = 0, x(y + 0z) = xy + 0z, x(y + z)(1 + 0x) = xy + xz, x + (−x) = 0xx"

A *semifractoid* omits `−` and the last identity. The formal version (Def. 5.2.1) calls the first three axioms a **commutative 0-distributive dimonoid**.

| Feature | What it is | What it is not |
| --- | --- | --- |
| Carrier | One set `A` | Not a pair of sets |
| Two monoids | `(A,0,+)` and `(A,1,·)` on the same set | Not a ring: no additive inverses in the monoid sense |
| Distributivity | Modified: `x(y+z)(1+0x) = xy+xz` | Not unrestricted distributivity |
| Minus | A unary operation with `x+(−x) = 0xx` | Not an additive inverse |
| Role of `0` | `0·0 = 0` is required; `0x = 0` is **not** | The failure of `0x = 0` is the whole point |

### 4.3 Why the construction exists

The thesis states its motivating case: `A = R × S`, where `R` is a commutative ring with 1 and `S` is a submonoid of its multiplicative monoid, with

```text
(r₁,s₁) + (r₂,s₂) = (r₁s₂ + r₂s₁, s₁s₂)
(r₁,s₁) · (r₂,s₂) = (r₁r₂, s₁s₂)
−(r,s)           = (−r,s)
```

and the quotient `RS⁻¹ = R × S / ∼` is the fraction ring. The axioms are exactly what `R × S` must satisfy for that quotient to be a commutative ring. Hence the name: a fractoid is a **presentation of a localization**.

Key results, as reported in the thesis:

| Result | Statement |
| --- | --- |
| Prop. 5.1.5–5.1.6 | The algebra is a semiring or ring **iff** `0x = 0` for all `x` |
| Cor. 5.4.2–5.4.3 | `R(A) = {a : 0a = 0}` is a subalgebra and a ring; the smallest subalgebra of any fractoid is a ring |
| Cor. 5.4.4 | Initial semifractoid = `ℕ` as a semiring; initial fractoid = `ℤ` as a ring |
| Cor. 5.4.5 | `A ↦ R(A)` is right adjoint to the inclusion of semirings into semifractoids |
| Example 5.2.5 | A *wheel* (Carlström 2004) is a semifractoid with a unary `/` satisfying five identities |
| Open Question 5.3.2 | The author expects axiom (b) not to follow from (a) and (c), but has no example |

**What it does not have.** No scale index, no geometry, no dimension, no dynamics, no information. It is a compositional device for building rings.

## 5. The shared-property grid

This is the answer to "how can they work together". The grid shows that the three established notions supply **three different components**, not three rival totalities.

| Property | Mandelbrot | Shkuratov | Brey | Owner needs it? |
| --- | --- | --- | --- | --- |
| Scale index | yes (ratios) | yes (infinite) | **no** | stated |
| Generator | yes (IFS) | yes (generating structure) | yes (signature) | stated |
| Limit object | yes (attractor) | yes (infinite-level limit) | yes (initial algebra) | implied |
| Composition law | union | superposition | two monoids | stated |
| Numeric invariant | `dim_H` | `dim_H = dim_T` | ring reflection `R(A)` | not stated |
| Empirical application | broad | photometry | none | not stated |
| Information content | via coding dimension | slope statistics | none | proposed |

**The three components.**

1. **Scale** comes from Shkuratov (and from fractal geometry generally): a hierarchy indexed by scale, with a finite-level approximation and an infinite-level limit.
2. **Dimension** comes from Mandelbrot: a numeric invariant that says whether the limit is rougher than its topological dimension. Shkuratov's contribution is the *negative* case, `D = D_T`, which is a legitimate and distinct regime.
3. **Composition** comes from Brey: an equational presentation of how elements combine when the result must be a ring-like object, with a reflection that removes the pathological elements.

No one of them supplies all three. That is the comparative result.

## 6. Candidate formalization of the working definition

### 6.0 The owner's working definition, received 13 December 2026

> "The Unified Fractoid is an integrated conceptual and mathematical construct that incorporates established fractal, fractoid, and algebraic principles with recursive algebra, recursive algorithms, and the broader processes of decomposition, composition, generation, and reconstruction. It is intended to provide a framework for understanding constituent structures and their relationships across levels of existence."

> "This is a working synthesis, not a claim that all underlying mathematical disciplines have already been unified or experimentally validated."

Class: `USER CONCEPT / SYNTHESIS`. The mathematical formalization is in progress. Three consequences follow, and each one rules something out.

| Consequence | What it rules out |
| --- | --- |
| The established notions are **constituent foundations**, not rivals | Treating Mandelbrot, Shkuratov and Brey as competing definitions |
| The definition includes recursion and transcendent work | A purely geometric model, such as `UFF-1` alone |
| The construct is for **structures and their relations across levels** | A model with no unit, no composition law and no scale index |

**What follows for this section.** `UFF-1` is the **object layer** of the definition. It formalizes scale, composition and invariant. It does not formalize the recursive or the transcendent parts; §6.5 does.

### 6.1 The construction

Let `(S, ≤)` be a poset of scales, with a refinement relation `s ≤ t` meaning "`t` is finer than `s`". Let `C` be a category of structures. A **fractoid** is a functor

```text
F : (S, ≤) → C
```

together with, for each scale-change `σ : S → S`, a natural isomorphism `F ∘ σ ≅ F`, and an invariant `I : C → V` that is constant on each such orbit.

Plain reading: a fractoid is **a family of structures indexed by scale, which looks the same after a change of scale, plus a number that does not change.**

### 6.2 How each established notion sits inside it

| Notion | `S` | `C` | `σ` | `I` |
| --- | --- | --- | --- | --- |
| Mandelbrot | `{r^n}` | Compact metric spaces | Dilation by `1/r` | `dim_H` |
| Shkuratov | `ℕ` (hierarchy levels) | Surfaces with slope statistics | Dilation of roughness scale | `(dim_T, dim_H)`, with equality |
| Brey | Terminal category (one scale) | Algebras of the fractoid signature | Identity (vacuous) | `R(A)`, the ring reflection |

**The Brey column is the honest test of the proposal.** With one scale, the scale condition is vacuous, and the construction reduces to a single algebra. That is exactly what Brey's fractoid is. So `UFF-1` does not compete with Brey; it contains Brey as the degenerate one-scale case, in the same way that Shkuratov's prefractal contains the single-scale surface.

### 6.3 What the proposal buys

- It makes "self-similar across scales" a precise condition: invariance under a scale-change functor, not a resemblance between pictures.
- It separates the **structure** from the **invariant**. The owner's framework needs both, and the literature conflates them.
- It gives six candidate roles a place to sit (see §7) without asserting that they are the same role.
- It is falsifiable: a proposed fractoid that fails to give a natural isomorphism, or whose invariant is not constant, is not a fractoid under `UFF-1`.

### 6.4 What the proposal does not buy

- It does not say what the owner's Fractoid **is**. The owner has now supplied a working definition, and `UFF-1` is only its object layer.
- It does not supply an information measure. `I` is any invariant; "information" would need its own definition.
- It does not make the fractoid a physical constituent. A functor is not a particle.
- It says nothing about existence. It is a mathematical form that a claim about existence could use, and no more.
- It does not formalize recursion or rule change. Those are `UFF-2` and `TD-1`/`TD-2`.

### 6.5 The three layers of the working definition

The definition names six sources. They split cleanly into three layers, and a one-layer model would have to pretend that a composition law and a rule change are the same kind of thing.

| Layer | What it holds | Candidate | Sources |
| --- | --- | --- | --- |
| **L-A Object** | a unit, a scale index, a composition law, an invariant | `UFF-1` | fractal geometry, Shkuratov, Brey |
| **L-B Process** | repeated structural operation, and repeated procedure over L-A | `UFF-2` | recursive algebra, recursive algorithms |
| **L-C Meta** | transformation of the rules of L-A and L-B | `TD-1`, `TD-2` (`D`) | transcendent algebra and algorithms |

**`UFF-2`, stated.** Let `F : (S, ≤) → C` be a `UFF-1` model, and let `G` be an endofunctor on the total category of the family. A recursive structure is an initial algebra `μG`; its unique homomorphism `cata` is the structural operation. A recursive algorithm is the evaluation of `cata`, or the loop of `C` §6 when no initial algebra is available. The owner's `GA-01` is that loop: `d`, `g`, `v`, with a decreasing measure.

**The condition that must be checked.** `μG` exists only if `G` has an initial algebra. Not every endofunctor does. So `UFF-2` does not follow automatically from `UFF-1`; it is a further condition, and `Q-21` names it.

| Owner's source | What it contributes | Layer |
| --- | --- | --- |
| Fractal geometry | self-similarity, scale relations | L-A |
| Shkuratov's fractoid | scale-self-similarity with `D = D_T`; the prefractal limit | L-A |
| Algebraic fractoids | a composition law, with a reflection to a ring | L-A |
| Recursive algebra | repeated structural operation | L-B |
| Recursive algorithms | repeated computational procedure | L-B |
| Transcendent algebra and algorithms | transformation of the governing structures | L-C |

**What is still a proposal.** Every row of this table. The owner has fixed the definition; the three layers are this programme's reading of it. If a layer is wrong, the definition stands and the formalization changes.

**Why three layers, and not two.** With two layers, the process layer would have to contain the rule change. Then `GA-01` and `TD-2` would be one thing, and the record already shows they are not: `GA-01` is a loop inside fixed rules, and `TD-2` changes the rules. The separation is the formal content of the definition's last clause.

## 7. The six proposed roles, tested one by one

The directive asks whether the roles are separate properties, levels of description, or alternative interpretations. The answer is: **they are separate, and the two established relatives support different ones.**

| Role | What it would require | Supported by | Verdict |
| --- | --- | --- | --- |
| 1. Constituent or structural unit | An element of a carrier set with operations | Brey only (a term of the initial algebra) | `PROPOSAL`. Algebraic, not physical |
| 2. Informational distinction | A defined information content per element, and a rule for combining it | Neither. Shkuratov has slope statistics, not information | `HYPOTHESIS`. Needs a measure |
| 3. Relational structure | A typed relation, not a thing | Brey (operations), Shkuratov (photometric function) | `INFERENCE`, and two different senses |
| 4. Compositional element | A closed composition law | Both, strongly | `ESTABLISHED` for the relatives; `PROPOSAL` for the framework |
| 5. Generative construct | A generator whose limit is the object | Both (IFS; generating structure) | `ESTABLISHED` for the relatives; the generator is not the object |
| 6. Cross-scale participation | An explicit scale index | Shkuratov only; Brey has none | `ESTABLISHED` for Shkuratov |

**The finding.** Roles 1 and 6 are not the same property and cannot both be inherited from one source. A construct that is a *unit* is algebraic; a construct that is *cross-scale* is geometric. `UFF-1` is the only candidate here that holds both, and it does so by pairing a functor (scale) with a carrier (unit). That pairing is the proposal's whole content.

## 8. What must not be claimed

| Claim | Status | Why |
| --- | --- | --- |
| "Fractoids are particles" | **False as stated** | No such particle exists in the literature. The near word is *fracton*, a quasiparticle in fracton topological order (`Rev. Mod. Phys.` 96, 011001 (2024), DOI 10.1103/RevModPhys.96.011001) |
| "Quarks are composed of fractoids" | **No evidence** | The directive forbids it. Nothing in the standard model supports it |
| "Shkuratov proved that self-similarity does not raise dimension" | **Overstated** | He defined a class with that property. The general inequality still holds for every set |
| "Brey's fractoid is a published algebraic structure" | **False** | It is an unpublished M.Sc. thesis. The mathematics may be correct; the status is not peer reviewed |
| "The owner's Fractoid is Shkuratov's fractoid" | **Not supported** | The repository has no definition. The resemblance is a hypothesis |
| "Fractal geometry already contains the owner's idea" | **False** | Fractal geometry contains scale and dimension. It does not contain composition, information, or an architecture of existence |

## 9. Three tests that could settle the comparison

| # | Test | Passes if | What it settles |
| --- | --- | --- | --- |
| T-B1 | Build a two-dimensional prefractal hierarchy with `N` levels and compute `dim_H` at each level | `dim_H → 2` as `N → ∞` while the slope statistics stay scale-invariant | Whether Shkuratov's `D = D_T` regime is constructible as stated |
| T-B2 | Instantiate `UFF-1` with Brey's signature and the terminal scale category | The functor is constant and `R(A)` is the ring reflection | Whether `UFF-1` really contains Brey's case |
| T-B3 | Take the owner's own example of a Fractoid, when one exists | It satisfies the natural isomorphism and has a constant invariant | Whether `UFF-1` is his concept or only a neighbour |

`T-B1` is the only one that can be run now. It is listed in `G-open-questions.md` as `H-02`, with the expected outcome and the failure condition.

## 10. Verdict

The three established notions are compatible, and they are not interchangeable. They supply scale, dimension and composition respectively. A unified framework is possible at the level of a scale-indexed functor with an invariant. That framework is a **proposal**, it has one degenerate case that reproduces Brey, one geometric case that reproduces Shkuratov's limit, and one classical case that reproduces Mandelbrot's inequality.

## 11. Verdict after the owner's decision

The definition was received on 13 December 2026 and fixed as the working definition of the Unified Fractoid (`Q-01`). It is broader than any single established notion, and it is explicit that the notions are constituent foundations rather than rivals.

That changes the verdict in one respect and leaves it intact in another.

| | Before the decision | After the decision |
| --- | --- | --- |
| The owner's concept | Undefined; only a name | A working definition, class `USER CONCEPT / SYNTHESIS` |
| The three established notions | Three possible neighbours | Three **constituent foundations** of a synthesis |
| `UFF-1` | A candidate total formalization | The **object layer** of a three-layer formalization |
| Recursion and rule change | Not in scope of `B` | `UFF-2` and `TD-1`/`TD-2`, in `C` and `D` |
| What the comparison can claim | That a neighbour might fit | That the layers and their sources are now assignable, and that each layer is a proposal |

**What is still not claimed.** No experiment, no measurement, and no unification of the mathematical fields. The definition says so in its own second sentence, and this record keeps that sentence beside every formalization.

The three established notions are compatible and not interchangeable. They supply scale, dimension and composition. The owner's definition adds recursion and rule change on top of them. The formalization of that addition is the work of `C` and `D`, and it is in progress.
