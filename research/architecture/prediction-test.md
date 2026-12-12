# The predictive test — a rule stated before the numbers were computed

**Purpose.** The four supplied relations are true and are one identity (§ see
`numbers-challenge.md`). A true identity that was noticed after the numbers were chosen
cannot support a framework. This file states a rule **and a failure condition first**, then
computes.

**Classification:** ESTABLISHED MATHEMATICS, INFERENCE, or RESULT. No interpretation is
offered.

---

## 1. The rule (stated before computation)

For a consecutive pair `(a, a+1)`:

```
S = a + (a+1) = 2a + 1        the odd sum
P = a(a+1)                    the pronic product
T = T(2a+1) = (2a+1)(a+1)     the triangular number of S
```

The framework uses `a = 6`: `S = 13`, `P = 42`, `T = 91`.

**Prediction P1 (derived, then tested):** `T − P = (a+1)²`.

Derivation: `T − P = (2a+1)(a+1) − a(a+1) = (a+1)(a+1)`. So the gap between the triangular
number and the pronic product is **the square of the larger member**.

At `a = 6`: `91 − 42 = 49 = 7²`.

**RESULT:** verified for `a = 2…15`. **True for every pair.** This is an identity, not a
property of six and seven.

---

## 2. The prediction that can fail

**Stated before computing:** if the pair `(6, 7)` is architecturally distinctive rather
than merely convenient, then at least one arithmetic property should hold at `(6, 7)` and
**fail at its neighbours** `(5, 6)` and `(7, 8)`.

**Failure condition:** if every property tested also holds for other pairs, the pair is not
distinguished, and the arithmetic cannot be evidence for choosing six and seven.

### Properties tested

| Property | True at `a = 2…15` | Unique to 6? |
| --- | --- | --- |
| `S` is prime | 2, 3, 5, **6**, 8, 9, 11, 14, 15 | No |
| `P` divisible by 6 | 2, 3, 5, **6**, 8, 9, 11, 12, 14, 15 | No |
| `P` has exactly three distinct prime factors | 5, **6**, 9, 10, 11, 12, 13, 15 | No |
| `S` divides `T` | every pair 2–15 | No |
| `T − P` is a perfect square | every pair 2–15 | No |
| `P + 1` is prime | 2, 3, 5, **6**, 8, 12, 14, 15 | No |
| `T` is pronic | none | No |
| `4T + 1` is a perfect square | none | No |

**RESULT: zero properties are unique to `(6, 7)`.** The prediction failed.

**This is the useful outcome.** It is the negative result the challenge report predicted,
now computed rather than asserted.

---

## 3. The calendar relation, stated correctly

```
91  = 13 × 7
365 = 4 × 91 + 1 = 364 + 1
364 = 52 × 7 = 13 × 28 = 4 × 91
```

**364 is the number that factors four ways under the framework's numbers.** The year is
364 + 1.

Two descriptions of the same approximation:

| Description | Expression | What the 4 is |
| --- | --- | --- |
| Four 13-week quarters | `4 × 91 + 1` | the number of 13-week periods in a year |
| Fifty-two weeks | `52 × 7 + 1` | implied by `52 = 4 × 13` |

**Neither is 365 by arithmetic.** Both are 364 plus one, and a leap year is **366**, which
neither expression describes. The `+1` is not a mathematical consequence — it is a
correction for the Earth's actual period.

**INFERENCE:** `365 = 4×91+1` is a calendar convention expressed in the framework's
numbers, not a discovery about them. It is also older than the framework: 52 weeks of
7 days is a convention the framework inherited.

---

## 4. What a genuine prediction would look like

A prediction that could support the framework must meet four conditions. The three
relations fail the second condition; the test below is an attempt that might pass.

| Condition | Met by `42 = 6×7`? |
| --- | --- |
| Follows from an explicit rule | yes, but trivially |
| Not a rearrangement of `S`, `P`, `T` | **no** |
| Interpretable in an independently documented system | **not established** |
| Can fail | **no — it is an identity** |

### Candidate: the residual-count prediction

**Rule:** if seven categories arise from a 6 + 1 split, then in any correct seven-fold
scheme **exactly one member is unpaired**.

**Prediction, stated before checking:** the proposed foundations have exactly one unpaired
member (Time); the corpus seven should show a different count, because it is a checklist,
not a taxonomy.

**Test result on the proposed seven:** three pairs, one residual. **Holds — but it holds by
construction**, because the list was presented as three pairs plus Time. The prediction is
confirmed and worthless, and it is recorded as a warning, not a success.

**What would make it bite:** apply the rule to a seven-fold scheme the framework did not
design, and predict the residual *before* reading it. If the scheme has two residuals, the
rule fails.

---

## 5. Conclusion

| Statement | Class | Result |
| --- | --- | --- |
| `T − P = (a+1)²` for every consecutive pair | ESTABLISHED | true, all pairs |
| A property distinguishes `(6, 7)` | — | **false, 0 of 8** |
| `42`, `91`, `13` are independent findings | — | **false — one identity** |
| `365 = 4×91+1` describes the year | — | true as a convention, false as arithmetic |
| The framework's numbers are evidence for the framework | — | **not supported** |

**The negative result is the deliverable.** The framework may still be right as
architecture — `seven-foundations.md` tests that separately, on grounds that do not use
arithmetic. What is now closed is the claim that the numbers support it.

---

## 6. A note on the arithmetic in this file

The first version of the test script computed `T` as `S·P/2` instead of `S·(a+1)`. That
gave `T = 273` at `a = 6` instead of `91`, and produced a table in which several properties
appeared rare. **The error was caught before anything was written to a document.** Every
number in this file comes from the corrected script, and the identity in §1 was re-derived
by hand as a cross-check.

**A test that has never failed has not been tested.** This one failed twice: once as a
script bug, once as a prediction.
