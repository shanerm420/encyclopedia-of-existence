# C. Recursive mathematics architecture

| Field | Value |
| --- | --- |
| Deliverable | C |
| Question | What is the exact relation between algebra, algorithms, recursive algebra, recursive algorithms and the owner's Generative Arithmetic? |
| Status | `RESEARCH RECORD — NOT APPROVED` |

## 1. Five objects, kept apart

The five terms are often used as if they were points on one line. They are not. They differ in *what kind of thing they are* before they differ in power.

| | Algebra | Algorithm | Recursive algebra | Recursive algorithm | Generative Arithmetic (`GA-01`) |
| --- | --- | --- | --- | --- | --- |
| What it is | A carrier set with operations of given arity | A finite effective procedure | An algebra whose carrier is closed under a construction, or is the least fixed point of a functor | A procedure that invokes itself, or consumes its own output | An owner-stated three-stage cycle |
| Formal object | `(A, F)` — signature plus operations | A step relation on states, or an abstract state machine | Initial algebra `μF` of an endofunctor | A partial recursive function, or a program with a call graph | Not formalized in the repository |
| Composition | Operation application | Sequential composition, control flow | Unique homomorphism out of `μF` | Substitution, or a fixed-point combinator | Not stated |
| Notion of step | None | Essential | None (it is a structure) | Essential | Named: three stages |
| Termination | Not applicable | Required by Knuth's definition | Total by construction | Not guaranteed in general | Not stated |
| Equality | Equational theory | Extensional: same input-output | Initiality up to isomorphism | Extensional, plus intensional identity of program | Not stated |

**The first correction.** Identities are not part of an algebra. In the standard definition an algebra is a signature plus a carrier plus operations; the identities belong to the *theory* the algebra satisfies (`C-38`). A "fractoid" in Brey's sense is an algebra *of a signature*, and its four identities define the class. This matters whenever a document says "the algebra's rules".

## 2. Algebra and algorithm differ in kind, not in strength

An algebra is a **static** model: a set and operations, with no notion of a step. An algorithm is a **process**: a step relation, with an intensional identity.

The intensional point is load-bearing. The Church–Turing thesis identifies the **computable functions**, not the algorithms. Many algorithms compute the same function and are not the same algorithm. Gurevich's argument is exactly this: "the thesis clarifies the notion of computable function. And there is more, much more to an algorithm than the function it computes" (`C-38`, Gurevich, SOFSEM 2012).

**Consequence for the architecture.** A claim of the form "this process is the same as that process because they produce the same result" is not established by the result. The processes must be compared as procedures, or the claim must be weakened to "same output on these cases".

## 3. Recursive algebra

### 3.1 The precise notion

A recursive algebra is the **initial algebra** of an endofunctor `F`: an object `μF` with a structure map `in : F(μF) → μF`, such that for every algebra `alg : F(A) → A` there is exactly one homomorphism `h : μF → A` with `h ∘ in = alg ∘ F(h)`.

That unique `h` is the **catamorphism**, written `cata alg`. The dual is the **final coalgebra** `νF`, whose unique map is the **anamorphism**, `ana coalg`. A composition of the two is a **hylomorphism**.

| Scheme | Type | Universal property | Limit |
| --- | --- | --- | --- |
| `cata` | `(F a → a) → μF → a` | Unique homomorphism out of `μF` | Requires an initial algebra; total |
| `ana` | `(c → F c) → c → νF` | Unique homomorphism into `νF` | Requires a final coalgebra; productive |
| `hylo` | `(F b → b) → (a → F a) → a → b` | **None** | Can diverge even when both parts are total |
| `para` | `(F (μF, a) → a) → μF → a` | Access to the original substructure | Interdefinable with `cata` by tupling |

Sources: Hagino (1987) for initial algebras and final coalgebras; Meijer, Fokkinga and Paterson (1991) for the schemes and the universal properties; Meertens (1992) for paramorphisms; Bird and de Moor (1997) for the algebra of programming.

### 3.2 What "recursive algebra" buys the architecture

- **Termination for free.** A `cata` over a finite structure is total. If `GA-01`'s artifact space is an initial algebra and generation is structural, the loop terminates by construction.
- **A definition of "the same construction at every level".** The functor `F` is the level-invariant part. This is the closest established analogue of a cross-scale pattern: one functor, many instantiations.
- **A hard limit.** `cata` cannot express general recursion. If the artifact space is not an initial algebra, the guarantee is gone.

### 3.3 What it does not buy

It does not model a process that changes its own signature. `F` is fixed. That is the subject of deliverable D.

## 4. Recursive algorithms, and the recursion/iteration distinction

### 4.1 The distinction is about the process, not the syntax

A **recursive process** is "characterised by a chain of deferred operations"; carrying it out requires the interpreter to keep track of work to be done later. An **iterative process** has a state summarised by a fixed number of variables with a fixed update rule (Abelson, Sussman and Sussman, *SICP* §1.2.1).

A procedure can be written recursively and generate an iterative process. That is what tail recursion means. So "recursive" in the source text and "recursive" in the process are two different claims.

### 4.2 The exact equivalence, and the exact gap

| Claim | Status | Source |
| --- | --- | --- |
| Bounded iteration computes exactly the primitive recursive functions | **Theorem** | Meyer and Ritchie, "The complexity of loop programs", ACM 1967, Theorem 7, DOI 10.1145/800196.806014 |
| Primitive recursion is strictly weaker than general recursion | **Theorem** | Ackermann (1928); the Ackermann function is total and not primitive recursive |
| Every recursive process can be run iteratively with an explicit stack | **Construction** | Standard; the stack is the deferred-operation chain |
| Tail recursion runs in constant space only under a tail-call-optimising implementation | **Fact** | *SICP* §1.2.1 |
| `while`-programs are Turing-complete; `LOOP` programs are not | **Theorem** | Meyer and Ritchie (1967) |

**The finding.** Recursion and iteration are inter-convertible as *computable functions*, and not inter-convertible in **space** or in **definable total functions**. A document that says "recursion and iteration are the same" is true only at the extensional level, and false at the level of resources and termination.

### 4.3 The fixed-point view

A recursive definition is a fixed point. Two theorems cover the two useful cases:

| Theorem | Hypotheses | Gives |
| --- | --- | --- |
| Knaster–Tarski (1955) | Complete lattice; monotone map | Least and greatest fixed points exist, as `⊔{x : f(x) ≥ x}` and `⊓{x : f(x) ≤ x}` |
| Kleene | ω-cpo with bottom; ω-continuous map | `lfp f = ⊔ₙ fⁿ(⊥)`, a computable approximation |

**Why this matters for `GA-01`.** The loop "verify, then feed the output back" is a fixed-point iteration. Whether it converges is a question about the operator, not about effort. §6 makes this exact.

## 5. Rewriting: the other formal home for "rules applied to structures"

A term rewriting system is a set of rules `l → r` over a signature. Two properties matter:

| Property | Definition | Consequence |
| --- | --- | --- |
| Termination | No infinite reduction sequence | A normal form is reachable if one exists |
| Confluence | Diverging reductions rejoin | The normal form is unique |
| Convergence | Termination plus confluence | The word problem is decidable by reducing both sides |

Newman's lemma: a terminating relation that is locally confluent is confluent (Newman 1942, DOI 10.2307/2269299). Knuth–Bendix completion orients equations into rules and adds critical pairs; it is a **semi-decision** procedure (Knuth and Bendix 1970, DOI 10.1016/B978-0-08-012975-4.50028-X; correctness in Huet 1981).

**Why this matters.** A rule-changing architecture is a rewriting system at the meta-level. Termination of the object-level rules does not imply termination of the meta-level completion. Knuth–Bendix can diverge, and no general test decides whether it will.

## 6. Generative Arithmetic, formalized

### 6.1 The owner's statement

`DECOMPOSITION → GENERATION → VERIFICATION`. The owner adds that the verified output may become an input for a subsequent cycle (`C-05`). This is the only three-stage owner cycle in the record, and it is not to be merged with the thirteen principles.

### 6.2 A candidate formalization

**Class: `PROPOSAL`.** Not the owner's definition.

Let `X` be a set of artifacts. Let `P(X)` be its powerset.

```text
d : X → P(X)                 decomposition: an artifact to a set of parts
g : P(X) → P(X)              generation: parts to candidate artifacts
v : X → {accept, reject, ?}  verification: sound, not complete
```

One cycle, with `⊥` as "no artifact yet":

```text
x₀ = ⊥
x_{n+1} = g(d(x_n))       if v(x_n) = reject
x_{n+1} = x_n             if v(x_n) = accept
stop                      if v(x_n) = ?
```

The "verified output becomes the next input" clause is the transition `x_n → x_{n+1}` on `accept`, with `d` applied to the accepted artifact.

### 6.3 What can be proved, and under what conditions

| Claim | Condition | Status |
| --- | --- | --- |
| The loop terminates | The lattice of artifacts has finite height and the operator is monotone | `ESTABLISHED` (Knaster–Tarski plus finiteness) |
| The output is correct | `v` is sound, and an accepted artifact is in the specification | `ESTABLISHED` |
| The loop finds an artifact if one exists | `v` is complete, or the search is exhaustive over a finite space | `ESTABLISHED`, but completeness is exactly what Rice's theorem forbids in general |
| The loop terminates on all inputs | Undecidable for a Turing-complete `g` | `ESTABLISHED` (halting problem) |

**The sharp result.** No verifier can be sound, complete and total for a non-trivial semantic property (Rice 1953, DOI 10.1090/S0002-9947-1953-0053041-6). So `GA-01` must give up one of the three. The repository does not say which. That is `Q-11` in `G-open-questions.md`.

### 6.4 The three stages against six established frameworks

This is the comparison the directive asks for. Each row states the mapping and the exact place where it fails.

| Framework | DECOMPOSITION | GENERATION | VERIFICATION | Where the mapping fails |
| --- | --- | --- | --- | --- |
| Generate-and-test (Newell and Simon 1976) | **absent** | the generator | the test | There is no decomposition stage. The generator is a black box over the whole space |
| CEGAR (Clarke et al. 2000) | build the finite abstraction | the model checker's counterexample | concrete validation of the trace | The order is abstract → verify → generate. The loop iterates over **abstractions**, not over artifacts |
| Proof-carrying code (Necula 1997) | generate verification conditions | producer emits code plus proof | the small trusted checker | No search loop and no reuse of the verified artifact as new input |
| Certified compilation (Leroy 2009) | source semantics | the compiler emits assembly | one machine-checked theorem for the compiler | Verification is done once for the compiler, not per output; no loop |
| Supercompilation (Turchin 1986) | symbolic driving into a configuration tree | residualisation into a new program | the whistle and folding check | Correctness comes from the transformation rules, not from an independent verifier; termination is heuristic |
| Evolutionary loop (Holland 1975) | **absent** | variation | fitness, a scalar | No decomposition, and the "verification" is not a decision procedure; no monotone information gain |

**What the table shows.** `GA-01` is closest to **generate-and-test with a sound front-end**. The front-end — decomposition — is what distinguishes it from plain guessing, and it is the stage that every established framework either lacks or performs in the opposite order.

That is a real architectural contribution, and it is the owner's. It should be recorded as such: not "the same as CEGAR", but "a three-stage cycle whose middle stage is a sound reduction of the search space, with the reduction placed first".

### 6.5 The failure mode that the record should watch

If `d` is not sound — if decomposition drops a part that generation needs — then no amount of verification recovers the lost artifact. The loop will terminate on a correct-looking wrong answer.

**This is the exact analogue of the seven-foundations failure already recorded**: `Inside` fails its own membrane case (`R-05` in `integration/21-owner-recovery-log.md`). A definition can be well formed and still be defeated by its hardest case. `GA-01` needs a named hardest case of the same kind.

## 7. Summary table

| Question | Answer | Class |
| --- | --- | --- |
| Is an algebra an algorithm? | No. Static structure versus step process | `ESTABLISHED` |
| Is "recursive algebra" a kind of algebra? | Yes: the initial algebra of an endofunctor | `ESTABLISHED` |
| Is a recursive algorithm the same as a recursive algebra? | No. One is a procedure, one is a structure | `ESTABLISHED` |
| Are recursion and iteration the same? | Extensional yes up to space; intensional and total-function no | `ESTABLISHED` |
| Is `GA-01` one of the established frameworks? | No. It is closest to generate-and-test with a sound front-end, and the stage order differs from CEGAR | `INFERENCE` |
| Can `GA-01` be total, sound and complete? | No, for non-trivial properties | `ESTABLISHED` |
| Does `GA-01` have a written formalization? | No | `UNKNOWN` |

## 8. What this deliverable adds

1. A five-object table that stops the terms collapsing into one another.
2. The exact recursion/iteration equivalence and its two gaps.
3. A candidate formalization of `GA-01` with its termination and correctness conditions.
4. A six-framework comparison that shows what is new in `GA-01` and what is not.
5. A named failure mode, taken from the project's own record, that the next test should attack.
