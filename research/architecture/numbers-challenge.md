# The numerical framework, attacked

**Purpose.** This file tries to break the numerical framework. It was written against the framework, not for it.
If a claim survives here, it survives an adversary who was paid to kill it.

**Scope.** The seven foundations, the thirteen books, and four arithmetic relations:

| # | Relation | Claim |
| --- | --- | --- |
| R1 | `13 = 6 + 7` | thirteen books follow from a six/seven split |
| R2 | `42 = 6 × 7` | the product is a meaningful number |
| R3 | `91 = 1 + 2 + … + 13 = 7 × 13` | the triangular sum equals the product |
| R4 | `365 = 4 × 91 + 1` | the calendar year follows from the structure |

**Classification used throughout.** `ESTABLISHED MATHEMATICS` means a proof or a triviality of arithmetic. `INFERENCE` means a conclusion drawn from those facts. `JUDGEMENT` means a decision that no computation can settle.

---

## 1. The central objection: R1, R2 and R3 are one fact, not three

Take any two consecutive integers, `a` and `b = a + 1`. Three things follow at once, for every `a`:

| Quantity | Value | Kind |
| --- | --- | --- |
| `a + b` | `2a + 1` | an odd number |
| `a × b` | `a(a+1)` | a **pronic** number, by definition |
| `b × (a + b)` | `(a+1)(2a+1)` | **exactly** `T(2a+1)`, the triangular number of index `2a+1` |

The third identity is exact, not approximate:

```text
T(2a+1) = (2a+1)(2a+2)/2 = (2a+1)(a+1) = b × (a+b)
```

**Verified computationally for `a = 3 … 11`, with zero exceptions:**

| a | b | sum | product | b × sum | equals T(sum)? |
| --- | --- | --- | --- | --- | --- |
| 3 | 4 | 7 | 12 | 28 | **yes** |
| 4 | 5 | 9 | 20 | 45 | **yes** |
| 5 | 6 | 11 | 30 | 66 | **yes** |
| **6** | **7** | **13** | **42** | **91** | **yes** |
| 7 | 8 | 15 | 56 | 120 | **yes** |
| 8 | 9 | 17 | 72 | 153 | **yes** |
| 9 | 10 | 19 | 90 | 190 | **yes** |
| 10 | 11 | 21 | 110 | 231 | **yes** |
| 11 | 12 | 23 | 132 | 276 | **yes** |

**Consequence.** The framework's first three relations are the case `a = 6` of an identity that holds for every consecutive pair.
The row for `a = 6` is not more special than the row for `a = 5` or `a = 8` in any way the arithmetic can detect.

**Verdict on R1–R3: one identity, instantiated once.** `ESTABLISHED MATHEMATICS`, and it is *not* evidence for the framework. It is evidence that consecutive integers multiply and add.

A second identity makes R3 weaker still. For every `m`:

```text
T(2m − 1) = (2m − 1)m
```

So `91 = 7 × 13` and `91 = T13` are **the same statement**, because `13` is odd. The framework presents them as two facts meeting at 91. They are one fact, written twice.

---

## 2. What survives: almost nothing, and it is the calendar

R4 is the only relation that touches a number the framework did not choose.

`365 = 4 × 91 + 1`. Solving for the foundation count `n`:

```text
4 · T(2n − 1) + 1 = 365
8n² − 4n − 364 = 0
2n² − n − 91 = 0
n = (1 + √729) / 4 = (1 + 27) / 4 = 7
```

`n = 7` is the **only** positive solution. That looks impressive until the circularity is noticed:

- `91` was *defined* as `7 × 13`.
- `13` was *defined* as `6 + 7`.
- So `4 × 91 + 1` already contains the 7 that the equation then "discovers".

The equation cannot fail to return 7. It is a restatement, not a prediction.

The non-circular part is different and older than the framework: `365 = 7 × 52 + 1`. That is the week-year relation, and it is astronomy plus convention, not architecture.

**Verdict on R4: `ESTABLISHED MATHEMATICS`, coincidence risk HIGH for the framework claim, LOW for the calendar fact.**

---

## 3. The base rate: how surprising is a cluster like this?

The honest question is not "do the numbers agree?" They do, by construction. The question is: **given the freedom to choose which numbers matter after seeing the arithmetic, how often does a cluster like this appear?**

Method: count how common the required properties are among small integers, then note how many degrees of freedom the framework used.

| Property | Count under 500 | Density |
| --- | --- | --- |
| Pronic (`n(n+1)`) | 22 | **4.4%** |
| Triangular | 31 | **6.2%** |
| Both pronic and triangular | 2 (`6`, `210`) | **0.4%** |

Degrees of freedom actually used by the framework:

1. Choose two consecutive integers (forced, once "6 and 7" is chosen).
2. Choose a foundation count that equals their sum (forced).
3. Choose a book count that equals that sum (forced).
4. Report the product (forced).
5. Report the product of one part and the sum (forced, and triangular for every pair).
6. Multiply by 4 and add 1 to reach the calendar (one free choice: the 4).

**Six reported relations, one free parameter.** A framework that reports six relations from one choice is not collecting six pieces of evidence. It is reporting one choice six times.

---

## 4. Counterexamples and near-misses

Each of these fits the same machinery with no more freedom, and each is equally "supported".

| # | Alternative | Relations it produces | Why it matters |
| --- | --- | --- | --- |
| C1 | Foundations split `5 + 6` | `11 = 5+6`, `30 = 5×6`, `66 = 6×11 = T11` | same structure, one step lower |
| C2 | Foundations split `7 + 8` | `15 = 7+8`, `56 = 7×8`, `120 = 8×15 = T15` | same structure, one step higher |
| C3 | Foundations split `8 + 9` | `17 = 8+9`, `72 = 8×9`, `153 = 9×17 = T17` | same structure |
| C4 | Eight foundations | `8 + 9 = 17`, `72`, `153`, `4×153+1 = 613` | a different count "works" until the calendar step |
| C5 | Six foundations | `6 + 7 = 13`, `4×91+1 = 365` — but only because 13 is still 6+7 | the cluster does not require 6 and 7 to be *foundations* |
| C6 | Lunar calendar | `12 × 29.5 = 354`, `12 × 30 = 360`, `13 × 28 = 364` | three rival years, all defensible |
| C7 | Week-year variants | `364 = 7×52`, `360 = 12×30`, `365.25` tropical | the "+1" is a choice among conventions |
| C8 | `42` alternatives | `6×8 = 48`, `7×8 = 56`, `6×14 = 84` | neighbouring products are equally round |

**C5 is the sharpest.** The relations do not require that six and seven be *foundations*. They require only that some pair of consecutive integers be chosen. Labelling them Subjectivity and Objectivity adds no arithmetic content.

---

## 5. Unfalsifiable claims, and what would repair them

| Claim as stated | Why it cannot fail | What would make it testable |
| --- | --- | --- |
| "The seven foundations close into a loop" | Any list can be read as circular | Predict a *derived* quantity the loop must match, before computing it |
| "The numbers recur across the architecture" | Any small number recurs somewhere in a large text | Pre-register the numbers, the domains, and a count of expected hits |
| "13 books because 13 = 6+7" | The book count was chosen after the split | Derive 13 from a constraint that existed before the split |
| "42 is meaningful" | Small integers carry many properties | Name the property in advance, and the threshold for significance |
| "365 = 4×91+1 proves the calendar follows" | The equation contains its own answer | Derive a *calendar* fact not used to build the equation, e.g. leap-year placement |

**The general repair is one rule:** state the prediction before the arithmetic, and state what result would count as failure.

---

## 6. Verdict table

| Relation | True arithmetic? | Independent evidence for the framework? | Coincidence risk |
| --- | --- | --- | --- |
| R1 `13 = 6 + 7` | yes, trivial | **no** — true of every consecutive pair | **high** |
| R2 `42 = 6 × 7` | yes, trivial | **no** — pronic by construction | **high** |
| R3 `91 = T13 = 7×13` | yes | **no** — identity `T(2m−1)=m(2m−1)`, and forced by R1 | **high** |
| R4 `365 = 4×91+1` | yes | **no** — circular; the 4 is free | **high** for the claim, **low** for `7×52+1` |
| Seven foundations | arithmetically free | **no arithmetic support** | — |
| Thirteen books | arithmetically free | **no arithmetic support** | — |
| Loop closure | not yet stated as a testable claim | **untested** | — |

---

## 7. The strongest objection, stated plainly

**The framework's numbers are not four findings. They are one choice — six and seven are consecutive — reported four times, with a calendar coincidence at the end.**

Every consecutive pair produces a pronic product, an odd sum, and a product-of-part-and-sum that is exactly triangular. The case `a = 6` is not distinguished by the mathematics. The only external number, 365, enters through an equation built from 91, which was built from 6 and 7, so it cannot corroborate them.

**What would change this verdict.** A prediction made before the arithmetic, in a domain where the framework could be wrong. For example: if the seven-stage cycle is `Geometry → Numbers → Data → Structures → Bodies → Beings → Time → Geometry`, then a *quantitative* relation between adjacent stages — one that fails for a six- or eight-stage cycle — would be evidence. None has been stated yet.

**What survives.** The framework is not disproved. It is **unsupported** by the arithmetic offered for it. That is a different and milder verdict, and it leaves the door open: the architecture may be justified by other means — pedagogy, coverage, conceptual completeness — but not by `6 × 7 = 42`.

**What the framework should stop claiming.** That these relations are independent discoveries. That `91` is doubly confirmed. That `365` follows from the structure. Each of those is arithmetic dressed as architecture.
