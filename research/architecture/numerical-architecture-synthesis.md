# Numerical architecture — synthesis

**Purpose.** One place that states what the numerical work has established, what it has
failed to establish, and what is still open. No new symbolism. No new number hunting
beyond what a listed test needs.

**Inputs read directly:** `numbers-challenge.md`, `prediction-score.md`.
**Inputs used as reported only:** `numbers-investigation.md`, `prediction-test.md`,
`numbers-integration.md`, `historical-layer.md`, `historical-number-42.md`. Their
conclusions are cited as `REPORTED`; nothing here rests on a figure taken only from them.

**Classification.** `PROVEN` — proof or trivial arithmetic. `COMPUTED` — verified by
script, output pasted. `FAILED PREDICTION` — a condition stated in advance that did not
hold. `HISTORICAL` — a documented human choice. `OPEN` — not settled.

---

## 1. Proven identities

| # | Identity | Class | Note |
| --- | --- | --- | --- |
| I1 | `13 = 6 + 7` | PROVEN | trivial |
| I2 | `42 = 6 × 7 = P(6)` | PROVEN | pronic |
| I3 | `42` is **not** triangular | PROVEN | `T(8) = 36`, `T(9) = 45` |
| I4 | `91 = 7 × 13 = T(13)` | PROVEN | see I6 |
| I5 | `364 = 4×91 = 7×52 = 13×28` | PROVEN | one number, three factorisations |
| I6 | `T(2m−1) = m(2m−1)` for every `m` | PROVEN | so `91 = 7×13` and `91 = T(13)` are **one fact** |
| I7 | `S = 2a+1`, `P = a(a+1)`, `Q = (a+1)(2a+1) = T(S)` | PROVEN | for every consecutive pair |
| I8 | `Q − P = (a+1)²` | PROVEN | `Q − P = (a+1)(2a+1) − a(a+1) = (a+1)(a+1)` |

Verification of I8 by hand:

```text
Q − P = (a+1)(2a+1) − a(a+1)
      = (a+1)[(2a+1) − a]
      = (a+1)(a+1) = (a+1)²
```

At `a = 6`: `91 − 42 = 49 = 7²`. **The 49 is the square of the larger term, not a
discovery about six and seven.** Checked at `a = 5, 6, 7, 12`: `36, 49, 64, 169`, all
equal to `(a+1)²`.

---

## 2. Non-unique patterns

**COMPUTED.** `S`, `P` and `Q` are defined for every consecutive pair. The identities
hold at every `a`; only the *values* differ.

| a | pair | S | P | Q | score /6 | properties |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 3–4 | 7 | 12 | 28 | 1 | P1 |
| 4 | 4–5 | 9 | 20 | 45 | 2 | P2, P6 |
| **5** | **5–6** | **11** | **30** | **66** | **2** | **P1, P4** |
| **6** | **6–7** | **13** | **42** | **91** | **1** | **P1** |
| 7 | 7–8 | 15 | 56 | 120 | 1 | P6 |
| 8 | 8–9 | 17 | 72 | 153 | 1 | P1 |
| 9 | 9–10 | 19 | 90 | 190 | 1 | P1 |
| 10 | 10–11 | 21 | 110 | 231 | 0 | — |
| 11 | 11–12 | 23 | 132 | 276 | 1 | P1 |
| **12** | **12–13** | **25** | **156** | **325** | **2** | **P2, P5** |
| 13 | 13–14 | 27 | 182 | 378 | 0 | — |
| 14 | 14–15 | 29 | 210 | 435 | 2 | P1, P3 |

**The pair below scores higher than the chosen pair.** `5–6` gives `Q = 66`, a repdigit;
`6–7` gives `91`, which is not. `12–13` gives `Q − 1 = 324 = 18²`.

Six scoring properties, fixed before computation: sum prime, sum square, product
triangular, `Q` repdigit, `Q−1` square, sum divides 360.

**Counterexamples to distinctiveness, same machinery, no extra freedom:**

| Alt | Relations | Note |
| --- | --- | --- |
| `5+6` | `11`, `30`, `66 = T(11)` | one step lower, scores higher |
| `7+8` | `15`, `56`, `120 = T(15)` | one step higher |
| `8+9` | `17`, `72`, `153 = T(17)` | same structure |
| six foundations | `6+7 = 13` still | the cluster does **not** require six and seven to be *foundations* |
| `13 × 28` | `364` | a rival year from the same 364 |

**REPORTED, not reproduced here:** an earlier test reported `a = 6` scoring 2 of 6 at
the 77.6th percentile. The reconstruction scored 1 of 6 at 76.1. The definitions differ,
so the numbers are not directly comparable. **The agreement of the percentiles is not
independent evidence** — two scoring systems can share the same selection bias. What it
does show is that the conclusion survives two different reasonable choices of property.

---

## 3. Failed predictions

### 3.1 The original six-property test — FAILED

**FAILED PREDICTION.** Stated in advance: `6, 7` is distinguished only if
`score(6) > score(a)` for every `a ∈ {5, 7, 8, 12}` **and** the percentile of
`score(6)` over `a = 2..200` is at least 90.

| Clause | Required | Actual | Pass |
| --- | --- | --- | --- |
| 1 | strictly highest among 5, 7, 8, 12 | 1, against 2, 1, 1, 2 | **No** |
| 2 | percentile ≥ 90 | 76.1 | **No** |

**What would have counted as success:** a score of 3 or more at `a = 6` with every
neighbour at 1 or less, and a percentile of 90 or above.

### 3.2 The reconstruction — FAILED

**FAILED PREDICTION.** The reconstruction repeated the test with different properties
and reached the same conclusion: `a = 6` scores 1, `a = 5` scores 2. Success would have
required the pair at `a = 6` to hold a property neither 5 nor 7 nor 12 held.

**Computed, both runs:** the highest score anywhere in `a = 2..200` is 3, and it occurs
at `a = 2` — the arithmetic pair `2, 3`, which no one has proposed as foundations.

---

## 4. One identity, not three

A reader must not re-derive three confirmations from one choice:

```text
choose a  →  S = 2a+1 (odd), P = a(a+1) (pronic), Q = (a+1)(2a+1) = T(S)
```

- `13 = 6+7` is the choice.
- `42 = 6×7` follows from it. Pronic by definition, not by discovery.
- `91 = 7×13` follows from both: `7(6+7) = 42+49`.
- `91 = T(13)` adds nothing: `T(2m−1) = m(2m−1)` for odd `2m−1`.

**Three reports, one identity.** Reporting them separately multiplies the appearance of
evidence by three while the information content stays at one.

---

## 5. Genuinely open

These are open questions, not numerology. Each has a test and a failure condition.

### O1 — Can the structure generate a prediction not guaranteed by its own construction?

**The central open question.** A prediction counts only if it names a quantity that the
identity does **not** already contain, and states in advance what absence would mean.

### O2 — Leap-day rate (number theory × calendar)

The construction `365 = 4×91+1` uses a `4`. **Test:** treat that `4` as a prediction of
the correction rate — one extra day in four years, mean year `365.25`.

```
mean year implied by the 4 = 365 + 1/4 = 365.2500
tropical year                        = 365.2422
error                                = 0.0078 d/yr = 11.2 min/yr
Gregorian rate 97/400                = 0.2425
error vs tropical                    = 0.0003 d/yr
```

**Failure condition:** if the `4` is not a prediction but a free parameter, the
architecture predicts the Julian rate, and the Julian rate is wrong by about 11 minutes a
year. **This test fails as computed.** The `4` is a chosen number, not a derived one.
Either the framework stops claiming the calendar, or it derives 97/400 without using it.

### O3 — Sequence property, pre-registered (number theory)

**Test:** before computing, name one property of the sequence `a(n) = T(2n+1)` or of the
triple `(2a+1, a(a+1), (a+1)(2a+1))` that is claimed to hold at `a = 6` and nowhere else
in `a = 2..1000`. Then scan and count.
**Failure condition:** any second `a` satisfying it, or none within 1000.
**Status of this question: OPEN.** No such property has been stated yet by anyone.

### O4 — Figurate and polygonal numbers (mathematics)

`42` is pronic; `91` is triangular. Both classes are common: below 500 there are 22
pronic and 31 triangular numbers, and only two both (`6`, `210`).
**Test:** state which figurate class the architecture predicts for a *not yet named*
quantity — for example a centroid or polygonal index tied to the seven-stage cycle — and
compute it.
**Failure condition:** the class is so common that a random small integer has a better
than 10% chance of belonging to it. At 4.4% and 6.2% density, most single hits mean
nothing.

### O5 — Geometric constructions (mathematics)

Six is the face count of the cube; seven is the vertex count of no Platonic solid.
**Test:** if six and seven are structural, name a solid or construction that requires
both, and show that its counterpart at `5+6` does not exist.
**Failure condition:** an Archimedean or Johnson solid with the same feature exists at a
neighbouring pair. Several do, so this test is likely to fail. **Status: OPEN, expected
negative.**

### O6 — Modular arithmetic and cycles (mathematics)

`364 ≡ 0 (mod 7)` and `365 ≡ 1 (mod 7)`. That is the week-drift fact, and it predates the
framework.
**Test:** derive a modulus that the architecture requires and that is *not* 7 — for
example a cycle length implied by the seven-stage loop returning to its start.
**Failure condition:** the only modulus produced is 7, which is the input.

### O7 — Independent physical or biological occurrence (natural science)

**Test:** pre-register a class of periodic phenomena (circadian, tidal, menstrual, cell
cycle, population) and a criterion — for instance "the median period is within 5% of a
whole number of days equal to 7".
**Failure condition:** the observed clustering is at the chance rate.
**Status: OPEN.** Documented biology gives ~24 h and ~29.5 d; the 7-day week has no
astronomical basis, which is itself the historical finding, not a failure of nature.

---

## 6. What this does not establish

- **It does not refute the framework.** Arithmetic never tested it. It decorated it.
- **It does not show the numbers are meaningless.** They are true and they are ordinary.
- **It does not close the seven foundations question.** That is an architectural
  question and is being handled separately.
- **It does not settle the history.** `HISTORICAL`: Adams named divisibility by six and
  seven as a reason the number was *unremarkable*, and rejected 13 among the readings
  (`REPORTED`; the 1985 script footnote is transcribed, not held).
- **It does not make 42 triangular.** `T(8) = 36`, `T(9) = 45`. `42` is pronic.

---

## 7. What the next test must be

One sentence: **name the quantity, name the comparison pair, name the failure, then
compute** — in that order, in a file, before the script runs.

Anything that cannot be written in that form is not yet a claim. It is a design choice.

| Question | State |
| --- | --- |
| Are the identities true? | **Yes, all of them** |
| Do they single out six and seven? | **No — two pre-registered tests failed** |
| Does the calendar follow from the structure? | **No — the 4 is free, and its rate is wrong** |
| Is there a non-guaranteed prediction? | **Not yet stated** |
| Is the framework refuted? | **No — unsupported by this arithmetic, not disproved** |
