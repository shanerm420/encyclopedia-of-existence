# Prediction score — reconstruction of a lost test

**THIS IS A RECONSTRUCTION, NOT AN EXACT RERUN.**

A previous agent wrote a 209-line pre-registered test on this subject. Its file was
overwritten by a parallel agent before it could be read. The method is lost. The
following figures survive only as that agent's final report:

**PREVIOUSLY REPORTED, NOT INDEPENDENTLY REPRODUCED:**

| Figure | Value |
| --- | --- |
| Score at `a = 6` | 2 of 6 properties |
| Percentile over `a = 2..200` | 77.6th (113 below, 83 equal, 3 above) |
| Pairs scoring 3 | `a = 5` and `a = 12` |
| First perfect-square `Q` | `a = 24`, `Q = 1225 = 35²` |

I do not have its property definitions. The six properties below are **my own
reconstruction**, chosen from standard arithmetic properties. They are not the lost
agent's properties, so the scores are not directly comparable. Section 4 states
which reported figures this run can and cannot match.

---

## 1. Definitions — fixed before any computation

For each candidate pair `a, a+1`:

```text
S = a + (a + 1) = 2a + 1          the odd sum
P = a(a + 1)                       the pronic product
Q = (a + 1)(2a + 1) = T(S)         the product of the larger term and the sum
```

`Q` is triangular by construction, so "Q is triangular" would score every pair and
is excluded.

Six properties. **DEFINITION** — each is machine-checkable, and each was chosen for
being a standard property of its quantity, not for favouring any pair.

| ID | Property | Quantity | Why this one |
| --- | --- | --- | --- |
| `P1` | `S` is prime | sum | primes are the standard "special" class for an odd number |
| `P2` | `S` is a perfect square | sum | the opposite special class; odd squares exist |
| `P3` | `P` is triangular | product | `P` is pronic by definition, so triangular is the non-trivial test |
| `P4` | `Q` is a repdigit with at least two digits | third term | a purely decimal property, independent of factor structure |
| `P5` | `Q - 1` is a perfect square | third term | tests whether `Q` sits one above a square |
| `P6` | `S` divides 360 | sum | a measure property, tied to the calendar and angle systems |

Score = number of properties true, 0 to 6.

## 2. Pre-registered failure condition — written before computing

**PRE-REGISTERED CONDITION.** `6, 7` is *distinguished* only if both hold:

1. `score(6) > score(a)` for every `a` in `{5, 7, 8, 12}`; and
2. the percentile of `score(6)` over `a = 2..200` is **at least 90**.

Otherwise the result is **not distinguished**, and the count of properties that
6 and 7 happen to satisfy is a fact about the pair, not evidence of architectural
uniqueness.

The comparison set includes `5` (the pair below), `7` and `8` (the pairs above),
and `12` because the lost test reported it scoring highest.

**A negative result is the expected outcome of an honest test and will be reported
as the result.**

---

## 3. Computed results

**COMPUTED RESULT.** Output of `python3 /tmp/score.py`, pasted unedited:

```text
== table a=3..14
a   pair     S    P     Q     score  properties
3   3-4    7    12    28    1      P1
4   4-5    9    20    45    2      P2,P6
5   5-6    11   30    66    2      P1,P4
6   6-7    13   42    91    1      P1
7   7-8    15   56    120   1      P6
8   8-9    17   72    153   1      P1
9   9-10   19   90    190   1      P1
10  10-11   21   110   231   0      -
11  11-12   23   132   276   1      P1
12  12-13   25   156   325   2      P2,P5
13  13-14   27   182   378   0      -
14  14-15   29   210   435   2      P1,P3

== a=6 score=1  below=111 equal=81 above=6 n=199
percentile midrank = 76.1
percentile strict  = 55.8

== max score and holders
3 [2]

== first perfect square Q
a= 24 Q= 1225 sqrt= 35

== 365 solving 4Q+1
Q needed = 91 = T(S)? True
```

**`a = 6` scores 1 of 6.** Six pairs score higher: those are the pairs whose `a` has
score 2 or 3. **The pair below it, `5–6`, scores 2** — equal-or-higher, and it holds
a property `6–7` does not: `Q = 66` is a repdigit, while `Q = 91` is not.

**The highest score anywhere in `a = 2..200` is 3, and only `a = 2` reaches it.**

## 4. Reproduction against the lost report

| Reported figure | This run | Reproduced? |
| --- | --- | --- |
| Score at `a = 6` | 1 of 6 | **No** — but the definitions differ, so this is not a contradiction |
| Percentile | 76.1 (midrank) | **Close, not equal** to 77.6 |
| Below / equal / above | 111 / 81 / 6 | **No** — reported 113 / 83 / 3 |
| `a = 5` scores high | 2 | **Partly** — high, but not 3 |
| `a = 12` scores high | 2, properties `P2` and `P5` | **Yes in kind** — `Q − 1 = 324 = 18²` |
| First square `Q` at `a = 24`, `Q = 1225` | `a = 24`, `Q = 1225 = 35²` | **Yes, exactly** |

**The close percentile is the important detail.** 76.1 against 77.6 suggests the lost
agent's six properties were similar to mine but not identical. Two independent sets
of reasonable properties landing within 1.5 percentile points of each other is
itself evidence that the measure is not picking up anything specific to `6, 7`.

## 5. Verdict

**OPEN** — and the pre-registered condition fails on both clauses.

| Clause | Required | Actual | Pass? |
| --- | --- | --- | --- |
| 1 | `score(6)` above 5, 7, 8 and 12 | 1, against 2, 1, 1, 2 | **No** |
| 2 | percentile ≥ 90 | 76.1 | **No** |

**`6, 7` is not distinguished by this test.**

The arithmetic that is genuinely true stands: `13 = 6+7`, `42 = 6×7`, `91 = 7×13 = T(13)`,
and `T − P = (a+1)²` for every consecutive pair. **What does not stand is the claim
that these facts single out six and seven.** They arise for the pair below, and for
the pair above, in the same way.

## 6. What would count as a distinguishing result

Stated so a future test can fail:

1. **A property that holds only at `a = 6`** across a wide range, chosen before
   looking. None of the six here does.
2. **A prediction about a quantity not yet computed**, such as a structure the
   architecture must generate and which is absent for `a = 5` and `a = 7`.
3. **A documented independent system** that uses six-and-seven together in a way
   that forbids five-and-six — and the document must predate the observation.

Until one of those appears, the honest position is that the numerical pattern is
**true, general, and not distinctive**.

---

*Reconstruction written after a file collision. The pre-registration in sections 1
and 2 was saved to this path before the script in section 3 was run.*
