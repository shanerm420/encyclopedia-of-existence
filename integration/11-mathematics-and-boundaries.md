# 11. Mathematics, the centred square, and the four transformations

**Depends on:** `03-transformations-mathematics.md`; `09-architectural-evidence-audit.md`;
`10-model-investigations.md`; `integration/tools/check_numbers.py`.
**Feeds:** `13-unified-architecture.html`; `14-unresolved-register.md`.

Every number in §1 and §2 is recomputed by `python3 integration/tools/check_numbers.py`. Run it and compare.

---

## 1. V1–V8, re-verified and re-framed

### 1.1 The checks

| # | Statement | Recomputed | Class | What it can support |
| --- | --- | --- | --- | --- |
| V1 | `91 = T(13) = H(7)` | T(13) = 91; H(7) = 91 | `MATHEMATICAL` | **nothing about design**: see §1.2 |
| V2 | `365 = 4·T(13) + 1 = 13² + 14²` | 364 + 1; 169 + 196 | `MATHEMATICAL` | a construction, §2 |
| V3 | `42 = 6·7 = 2·T(6)` | 42; T(6) = 21 | `MATHEMATICAL` | the field size, and nothing more: 42 is pronic by definition |
| V4 | `91 = 42 + 7² = 7(6 + 7)` | 42 + 49 | `MATHEMATICAL` | a counting statement, §1.3 |
| V5 | `13² = 6² + 7² + 2·6·7` | 36 + 49 + 84 | `MATHEMATICAL` | nothing: true of every pair, so it is the binomial identity |
| V6 | `91 days = 13 weeks; 4 × 91 = 364 = 52 weeks` | 13·7; 4·91 | `MATHEMATICAL`, conventional | the calendar convention, nothing more |
| V7 | `365 = 13² + 14²` | 169 + 196 | `MATHEMATICAL` | the decomposition inside V2 |
| V8 | `lcm(42, 91) = 546 = 6·7·13` | 2·3·7 and 7·13 | `MATHEMATICAL` | that 42 and 91 share the factor 7 and together need 6·7·13 |

### 1.2 The correction to V1

The previous document called V1 "the strongest result in the set". That was a statement about the identity, and
it is true. It is not a statement about evidence, and there the ranking inverts.

```text
T(2n−1) = (2n−1)(2n)/2 = n(2n−1) = H(n)
```

The identity holds for **every** n. With `n = 7` it gives `T(13) = H(7) = 91`. So the match is forced by
`13 = 2·7 − 1`, which is itself forced by 7 being an integer. Any odd number and its half satisfy it.

Therefore V1 carries **no information** about why 13 and 7 are in the architecture. It is a theorem that will be
true of any pair of that form. Presenting it as support would be the numerology the record already refuses.

V5 has the same problem for a different reason: it is the expansion of `(6+7)²`, true of every pair. V3 is the
definition of a pronic number. So of the eight, only V2, V4, V6 and V8 are more than restatements — and none of
them attaches a structure to 91 or 365.

### 1.3 What V4 does say

`91 = 42 + 49` has a counting reading that is exact:

```text
42 = 6 × 7   ordered pairs of (operation, aspect)
49 = 7 × 7   ordered pairs of (aspect, aspect)
91           ordered pairs that have an aspect on at least one side
```

This is a fact about pairs drawn from two sets of sizes 6 and 7. It does not name a structure. Whether the
architecture has a use for 49 aspect-pairs is `UNKNOWN`, and the record is explicit that no structure is named
with 91 (S-32).

## 2. The centred square

### 2.1 The identity, checked by counting

```text
One centre cell.
Thirteen rings around it. Ring k has 4k cells, k = 1 … 13.
Total = 1 + 4(1 + 2 + … + 13) = 1 + 4·91 = 365.
```

The standard formula agrees: `CS(n) = n² + (n−1)²`, and `CS(14) = 196 + 169 = 365`.

### 2.2 What the thirteen rings are, mathematically

Ring `k` is the set of cells at Chebyshev distance `k` from the centre: a square shell of side `2k + 1` minus a
square shell of side `2k − 1`, which is `4k` cells. The figure is a 14 × 14 square and a 13 × 13 square sharing
a centre.

So the thirteen rings are the thirteen **square shells**, and the centre is the fourteenth layer. The four
quadrants are not an interpretation: each ring splits into four equal sides by construction.

### 2.3 The count of rings is forced

This is the correction that matters. A centred square with 14 layers has exactly 13 rings. The ring count is not
a free choice, and it is not evidence for thirteen anything.

The only free input to the whole identity is `n = 14`, which is `13 + 1`. So:

| Claim | Status |
| --- | --- |
| `1 + 4·T(13) = 365` | `MATHEMATICAL` |
| the figure has 13 rings | forced by the construction, not a finding |
| the figure has 4 quadrants | forced by the ring decomposition, not a finding |
| the 13 rings are the 13 principalities | `UNSUPPORTED` |
| the 4 quadrants are the 4 transformations | `UNSUPPORTED`; the record forbids it |

### 2.4 What the construction does show

It shows that the arithmetic can be **built**: there is a figure whose ring structure produces 91 and 365 at the
same time. That is more than the record had, which named geometry and constructed none.

It also shows why the 4 cannot be used as evidence for the transformations. The 4 of `4·91 + 1` already has a
geometric home in the quadrants, and a calendar home in the four seasons. A number with three homes is not
evidence for any one of them.

### 2.5 A fifth centred square

`365` is the 14th centred square, and the tropical year is about 365.2422 days. The identity is exact; the
calendar is not. `365` therefore belongs to the architecture as an integer convention, and `14 = 13 + 1` belongs
to it as the base of the figure. Neither is a finding about the principalities.

## 3. The arithmetic reconciliation

### 3.1 What each number supports

| Number | Supports | Does not support |
| --- | --- | --- |
| 6 | the size of the operation axis (the count is the owner's) | anything about what the six do |
| 7 | the size of the aspect axis | anything about the seven names beyond the scaffold |
| 13 | the union of the two axes; the cycle's length | a mechanism for `P-13` |
| 42 | the field size, one cell per pair | that any cell has content |
| 91 | the pair-count in §1.3 | any structure; the record names none |
| 365 | the centred-square construction | any structure |
| 546 | that 42 and 91 share the factor 7 | any structure |

### 3.2 One expression, and what it is worth

```text
365 = 4 · 7 · (6 + 7) + 1
```

Inside out: `6 + 7 = 13`; `7 · 13 = 91`; `4 · 91 = 364`; `+ 1 = 365`. So the record's numbers need no input
outside `{6, 7, 4, 1}`.

That is a real property of the set: it is closed and small. It is not evidence of design, because any four
numbers generate many expressions. The honest statement is: *the record's numbers are mutually consistent and
need no extra inputs*, not *the numbers were chosen to fit*.

### 3.3 The triviality rule, applied

Low-index figurate membership is automatic. `42 = P(15, 3)` and `365 = P(38, 5)` are properties of the formula.
The matches that survive the rule are 91 (triangular at 13, hexagonal at 7, and forced, §1.2) and 365 (centred
square at 14). Neither attaches a structure.

42 is pronic and is **not** triangular, square, pentagonal, hexagonal, heptagonal or a centred square. Its only
figurate home is the pronic row, which is `6 × 7` in another notation.

### 3.4 The 71 checks

`check_numbers.py` recomputes 71 claims: the eight identities, the figurate reports, the triviality rule, the
divisibility facts, the geometric counts, and the calendar conventions. All 71 pass.

What that establishes: **the arithmetic in this package is correct.**
What it does not establish: that any number means anything in the architecture. A checker can confirm that
`4·91 + 1 = 365`; it cannot confirm that 365 is a structural object, and it does not try.

## 4. The four transformations: definitions and boundaries

### 4.1 The four statements, as the owner wrote them

| Term | Statement |
| --- | --- |
| Transformance | potential or capacity becoming active expression |
| Transformation | existing configurations changing through interaction, decomposition, combination, degradation, reconstruction |
| Transcendence | the emergence of new capabilities, properties, relationships, or perspectives |
| Transalignment | coordination, verification, integration, reconnection |

### 4.2 The four tests

| Term | Type | Test question | Passes when |
| --- | --- | --- | --- |
| Transformance | actualisation `P → A` | was there a capacity before, and an expression of it after? | both exist, and the capacity is the same one |
| Transformation | reconfiguration `A → A′` | can the after be described in the before's vocabulary? | yes, and the parts are recognisable |
| Transcendence | expansion `S → S′` | does the after need vocabulary the before did not have? | yes, and the new vocabulary is used |
| Transalignment | coordination `(R₁, R₂) → consistent` | do two records agree afterwards, with neither erased? | yes |

### 4.3 Ten boundary cases

| # | Case | Primary type | Secondary type | Why |
| --- | --- | --- | --- | --- |
| 1 | a person learns to swim | T1 | — | a capacity that existed becomes expressed |
| 2 | water freezes | T2 | — | same substance, different arrangement |
| 3 | caterpillar becomes butterfly | T2 | **T3** | the plan was already in the organism, so it is a rearrangement; but new capabilities appear, so T3 also applies |
| 4 | a telescope makes a new question askable | T3 | — | the space of askable questions expanded |
| 5 | a helper does the task for you | T1 | T4 | the helper's capacity is expressed through you; your relation to the helper is coordinated. Your own space did not expand |
| 6 | two departments adopt one definition | T4 | — | two records reconciled, neither erased |
| 7 | a word's meaning drifts over a century | T2 | T3 | usage is reconfigured; new distinctions become sayable |
| 8 | a record is corrected after an error surfaces | T4 | — | the record is brought into agreement with what happened |
| 9 | surgery adds a capability that stays | T3 | T1 | the space of possible actions expanded; the new capacity is then expressed |
| 10 | a person uses a calculator | T1 | — | the capacity is expressed through an instrument, and ends with it |

### 4.4 Why exclusivity had to be weakened

The previous document said the four types are "mutually exclusive by their tests". Cases 3, 5, 7 and 9 show
that an event can satisfy more than one test.

The correction: **the four types are mutually exclusive as descriptions, not as events.** A classification names
the *primary* change. A compound event gets a primary type and, optionally, named secondary types. The purpose
of the classification is clarity about what changed most, not a claim that nothing else changed.

This is not a weakening of the definitions. It is what the definitions actually do. Forcing one label onto a
compound event would lose information, which is the opposite of the classification's purpose.

### 4.5 The decision procedure

Apply in this order and stop at the first that passes:

1. Is the change between **two records**, with neither erased? → **T4**.
2. Does the after need **vocabulary the before did not have**? → **T3**.
3. Is a **capacity expressed** that existed before? → **T1**.
4. Can the after be described in the **before's vocabulary**? → **T2**.

Order matters. T4 first, because it is about a different object (the relation), not the unit. T3 before T1,
because expansion is the stronger claim and subsumes the expression of a new capacity. T1 before T2, because an
expressed capacity is a mode change, not a rearrangement.

If none passes, the case is not a transformation at all: it is a description, or an event with no change.

### 4.6 The borrowed-capability case

The record's open question `D-23` asks whether a borrowed capability is Transcendence.

The tests give a clear answer for the **user**: no. If the capability ends when the supporting relation is
removed, the user's space of possible descriptions did not expand. Something was expressed through them. That is
T1 — a capacity becoming expression — where the capacity belongs to the helper.

The precise description of the whole event is compound:

```text
helper:  T1  the helper's capacity is expressed
user:    T4  the user's record is coordinated with the helper's
user:    no T3  the user's space did not expand
```

`INFERRED`, and it is offered for the owner's ruling. Its teaching consequence is concrete: a lesson that rents
a capability must not be recorded as one that produced a new capability. A test can enforce it: remove the
support, and see whether the capability remains.

### 4.7 What is not claimed

- The four are not four stages every process must pass.
- They are not ranked; T3 is not higher than T1.
- The 4 is not the 4 of the centred square, the seasons, or any other 4 (`03` §5.4).
- Their order in the sequence is the order the owner wrote, not a demonstrated chronology.

## 5. Verdict

The mathematics is correct and now correctly framed. Two claims were overstated and are corrected: V1 carries
no design information because it is a theorem, and the four transformations are not mutually exclusive as
events. One construction exists where the record had none, and it shows that the 4 of `4·91 + 1` cannot be used
as evidence for anything.

Nothing in this document fills a cell, names a process, or defines a principality. It removes support that was
never there, which is the useful direction.
