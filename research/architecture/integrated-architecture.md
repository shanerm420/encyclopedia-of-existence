# Integrated architecture — mathematics, nature, history, learning

Status: **working synthesis.** Nothing here is committed to the canonical register.
Every row carries exactly one label:

`MATHEMATICAL FACT` · `SCIENTIFIC OBSERVATION` · `HISTORICAL EVIDENCE` ·
`FRAMEWORK INTERPRETATION` · `UNRESOLVED HYPOTHESIS`

The layers are never merged. A true identity is not evidence for an interpretation,
and a failed interpretation does not falsify the identity.

---

## 1. Mathematics

Let `a` and `a+1` be a consecutive pair, `S = a + (a+1) = 2a+1` the odd sum,
`P = a(a+1)` the pronic product, `T(n) = n(n+1)/2`, and `Q = (a+1)·S`.

| # | Identity | Label | Verification |
| --- | --- | --- | --- |
| I1 | `13 = 6 + 7` | MATHEMATICAL FACT | addition |
| I2 | `42 = 6 × 7 = P(6)`, and **42 is not triangular** | MATHEMATICAL FACT | `T(8) = 36`, `T(9) = 45` |
| I3 | `91 = 7 × 13 = T(13)` | MATHEMATICAL FACT | `13 × 14 / 2 = 91` |
| I4 | `Q = (a+1)(2a+1) = T(2a+1)` | MATHEMATICAL FACT | algebraic identity, holds for every `a` |
| I5 | `T(2m−1) = m(2m−1)` | MATHEMATICAL FACT | triangular numbers at odd index |
| I6 | `364 = 4 × 91 = 7 × 52 = 13 × 28` | MATHEMATICAL FACT | the divisors of 364 |
| I7 | `T − P = Q − P = (a+1)²` | MATHEMATICAL FACT | factorisation, checked at `a = 5, 6, 7, 12` |

**A correction to the source synthesis.** It lists eight identities, `I1–I8`. Two of them
— `T − P` and `Q − P` — are the same statement, because `T(2a+1) = Q` by I4.
**There are seven distinct identities, not eight.**

### The reduction

Because `13 = 6 + 7`, the product `7 × 13 = 7(6+7) = 42 + 49`.

So `13`, `42` and `91` are **one identity seen three ways**, not three confirmations.
`91` being triangular is not a separate find: `T(2m−1) = m(2m−1)` for odd `2m−1`,
and `13` is odd.

For every consecutive pair the same structure appears. I checked `a = 3…11`:

```
a=5  S=11  P=30  Q=66   T(2a+1)=66
a=6  S=13  P=42  Q=91   T(2a+1)=91
a=7  S=15  P=56  Q=120  T(2a+1)=120
```

**Nothing at `a = 6` is distinguished by these identities.** They hold everywhere.

### The calendar, stated as a test

`364 = 4 × 91` uses a `4`. If that `4` is structural rather than a calendar convention,
it implies a mean year of `365.25` days.

| Reference | Mean year | Error against 365.2422 |
| --- | --- | --- |
| Framework-derived | 365.2500 | +0.0078 d = **11.23 min** |
| Julian | 365.2500 | +0.0078 d |
| Gregorian | 365.2425 | +0.0003 d = 0.43 min |

| Statement | Label |
| --- | --- |
| `365 = 4 × 91 + 1` | MATHEMATICAL FACT |
| The extra day means a `365.25`-day year | FRAMEWORK INTERPRETATION |
| That year is 11.23 min/yr too long | SCIENTIFIC OBSERVATION |
| The construction predicts the Julian rate | **FAILED DERIVED PREDICTION** |

**The identity stands. Only its predictive reading failed.** The `+1` is a rounding
residue: the true year is 365.2422, which leaves 0.2422 unaccounted, and a leap year is
366, which neither expression describes.

---

## 2. Natural and scientific layer

**No established content.**

No numerical structure in this architecture has a documented occurrence in nature that
would support it as a law. Specifically:

- The calendar relations are **astronomical and cultural convention**, not facts about 6 and 7.
- The seven-day week has **no astronomical basis**; it is a cultural selection.
- The 12/13 month question is two roundings of 12.37 lunations; neither is forced.
- Figurate and pronic properties are properties of integers, not of organisms.

**Nothing in this layer is offered as evidence.** Listing suggestive coincidences here
would be the failure mode this document exists to prevent.

---

## 3. Historical and cultural layer

Thin by design. The detailed register is `historical-interpretation-register.md`.

| Item | Label |
| --- | --- |
| `42 = 6 × 7` | MATHEMATICAL FACT |
| Adams said he chose 42 for being ordinary, and cited divisibility by six and seven as a reason it was *unremarkable* | HISTORICAL EVIDENCE — **reported, not opened** |
| Adams rejected "base thirteen" as a reading, not the number 13 in general | HISTORICAL EVIDENCE — **reported** |
| 42 may carry structural significance in the Encyclopedia | FRAMEWORK INTERPRETATION |

### The base-13 correction, stated in the right direction

```
42 (base 13) = 54 (decimal)
42 (decimal) = 33 (base 13)
```

The fan joke is that `6 × 9 = 54`, and `54` in base 13 reads `42`. **A numeral's value and
its written form are not interchangeable**, and an earlier draft of the register had the
direction inverted.

**No primary source has been opened.** The 1985 script footnote is a scan-verified
transcription; the 1993 Usenet message was read across three agreeing pages but not from
its original server. **Nothing in this layer is `VERIFIED`.**

---

## 4. Encyclopedia architecture

### The seven foundations

Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time.

| Finding | Label |
| --- | --- |
| The three pairs are distinct axes: access, boundary, realization | FRAMEWORK INTERPRETATION |
| Inside/Outside is not subjectivity in spatial words; all four combinations occur | FRAMEWORK INTERPRETATION |
| Time is not reducible to realization — a system at equilibrium undergoes no transition and time still passes | FRAMEWORK INTERPRETATION |
| Time is a **peer whose role is medium** | FRAMEWORK INTERPRETATION |
| **Boundary is a cross-cutting structural condition, not an eighth foundation** — it is an operator, not a category, and logical thresholds have no interior | FRAMEWORK INTERPRETATION |
| The taxonomy may have a gap: a membrane is neither inside nor outside yet makes both true | UNRESOLVED HYPOTHESIS |

**Time is left undefined in the classification instrument on purpose.** Defining it there
would settle the peer-versus-medium question by accident.

The validation test has **not been run**. The instrument (`foundations-instrument.md`,
12 cases, pre-set scoring method) is ready, but no two blinded readers exist in this
workspace. Any agreement figure produced here would be a rehearsal and gets no kappa.

### The thirteen-part organisation

| Statement | Label |
| --- | --- |
| A thirteen-book structure exists | **UNRESOLVED HYPOTHESIS** |
| It has corpus coverage | **No.** `13`, `91`, `365`, the seven foundations and the thirteen-part structure are absent from all six corpus files |
| A `C-MATH` claim series exists | **No.** The register has `C-ENERGY`, `C-CHEM`, `C-DATA`, `C-REL`, `C-REC` and no mathematics series |

### Two different sevens

`miniature-01.md:250–262` contains a seven-row table: Relation as Unit, Continuity,
Information as an Agent, Unintentional Consequences, Thirteenth Principality,
Fractoid/Fulcrumoid, Universal Frequency.

**That is not the foundations.** It is a different seven, sharing only a count. Three of
its rows are refused claims. `miniature-01.md:258` explicitly records "No link invented"
for the Thirteenth Principality. **A thirteen-part architecture must answer that committed
refusal, not step around it.**

### What a numeric change would break

| Artifact | Dependency |
| --- | --- |
| Game 01, "Two Reservoirs" | reservoir temperatures, tied to `C-ENERGY-006` |
| Game 04 | six weighted dimensions |
| `audit-01.md` §2 | the Carnot arithmetic rows |
| `miniature-01.md` §3.3 | the worked Carnot check |

If `C-ENERGY-006` changes, all four need revalidation. Episodes carry no figures.

---

## 5. The usefulness question

**If a numerical relationship is mathematically true but its interpretation as a model of
nature fails, what remains?**

Four uses are established now, and the list is not closed. Further organisational and educational uses are proposed and still require evaluation: as a mnemonic or indexing structure, as an ordering for educational progression, as a generator of mathematical questions, as a proposed symbolic framework linking subjects, and as a demonstration of pattern discovery and rejection. None of these establishes that the numbers govern nature, and none may be presented as established. The established four:

1. **Pure mathematics.** The identity is true and can be proved. It does not need nature.
2. **A teaching example.** This is the strongest use of the calendar case: an identity that
   survives while its reading fails is the clearest possible lesson in the difference
   between the two.
3. **A historical artifact.** How people selected numbers, and why, is a real subject.
   `42` is a better case study *because* the reason was a joke.
4. **A demonstration of the limits of pattern recognition.** A structure found everywhere
   among consecutive integers, presented as unique to one pair, is a worked example of a
   base-rate error.

**It cannot be presented as a successful model of nature.** That sentence is the rule.

---

## 6. Correction loop — this workstream's own record

The document teaches method only if it keeps its own errors.

| # | What was claimed | What was wrong | Fixed by |
| --- | --- | --- | --- |
| 1 | `42 = T(8)` | `T(8) = 36`. 42 is pronic, not triangular | a subagent, by computation |
| 2 | "42 in base 13 is 54" | direction inverted; `42₁₃ = 54₁₀`, and `42₁₀ = 33₁₃` | computation, then the row rewritten |
| 3 | "The boundary of a boundary is empty" | true only for the chain-complex operator, `∂² = 0`. For general topological boundary the rule is **idempotence**: for the unit circle, `∂S = S` and `∂(∂S) = S` | a subagent, against my brief |
| 4 | A 209-line pre-registered prediction test | overwritten by a second writer; unrecoverable | rebuilt as `prediction-score.md`, labelled a **reconstruction** |
| 5 | Parallel agents sharing an assignment | last-writer-wins lost a file | **one artifact, one owner, one authorised path** |

Manufactured mistakes are not included. **Every row above is a real failure**, and each
one produced either a new number or a new rule.

**The rule this produces:** a correction counts only if it changes the artifact or the
process. Repeating a review without changing either is a stalemate.

---

## 7. What this document does not establish

- That the seven foundations are correct, complete, or mutually exclusive.
- That the thirteen-part structure is real.
- That any number governs anything.
- That the numerical architecture explains the Encyclopedia's organisation.

**What it does establish:** the arithmetic is closed and reduces to one identity; the
calendar reading fails as a prediction of the year; the foundations have a named gap; and
the corpus contains none of the architecture yet.
