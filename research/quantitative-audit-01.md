# Quantitative and information-integrity audit 01

| Field | Value |
| --- | --- |
| Kind | Audit. It re-computes claims already in the records and records each result with the correction protocol |
| Status | `PARTIAL — ARITHMETIC COMPLETE, PACKAGE NOT READ` |
| Origin | Shane Marshall's execution order of 12 December 2026, Workstream E |
| What it is not | Not a change to any approved conclusion. Not an assignment of meaning to any number. Not a full audit of the cannabis package |
| Identifiers | **None** |
| Revision | 1 |

## 1. Scope and what was actually opened

**Read in full, locally:** `framework/foundational-numbers.md` and `research/numerical-geometry-foundations.md`.

**Not opened:** the twelve files of `research/cannabis/`. This workstream had no GitHub connection and no credentials, and the repository is private. The local checkout holds an older import of the repository and does not contain that package.

**The consequence, stated plainly:** every cannabis figure below is audited against the execution order's description of it, not against the file. Those rows carry `RELAYED — NOT OPENED` and cannot support a correction. They are leads for the steward, who can open the files.

**Method.** Every arithmetic claim was recomputed from its definition in a separate program, not checked against memory: triangular `T(n) = n(n+1)/2`, hexagonal `H(n) = n(2n−1)`, polygonal `P(s,k) = ((s−2)k² − (s−4)k)/2`, centred polygonal `Cen(s,k) = s·k(k−1)/2 + 1`, Catalan `Cat(n) = binom(2n,n)/(n+1)`.

## 2. The twelve claims, recomputed

| # | Claim as given | Recomputed | Verdict |
| --- | --- | --- | --- |
| 1 | 6 + 7 = 13 | 13 | **True** |
| 2 | 6 · 7 = 42 | 42 | **True** |
| 3 | 7 · 13 = 91 | 91 | **True** |
| 4 | 4 · 91 + 1 = 365 | 365 | **True** |
| 5 | T(13) = 91 | 13·14/2 = 91 | **True** |
| 6 | H(7) = 91 | 7·13 = 91 | **True** |
| 7 | T(7) = 28 = 4 · 7 | 28 | **True** |
| 8 | 13 · 28 = 364 | 364 | **True** |
| 9 | 13² + 14² = 365 | 169 + 196 = 365 | **True** |
| 10 | 10² + 11² + 12² = 365 | 100 + 121 + 144 = 365 | **True** |
| 11 | 365 = 4 + 361 | 361 = 19², so 4 + 19² = 365 | **True** |
| 12 | 13 = C₄(3) | Catalan numbers are 1, 1, 2, 5, 14, 42, 132. The fourth is 14. **13 is not a Catalan number at all** | **False as written** |

**On claim 12.** No record in the repository makes this claim. The record says "42 = 5th Catalan number" (§6 of `numerical-geometry-foundations.md`), and that is true under 0-based indexing, because the sequence is 1, 1, 2, 5, 14, 42. The claim as given in the assignment appears to be a garbled rendering of the record's `C(4,3) = 13`, which is not a Catalan number but the **3rd centred square**, recomputed as 4·3·2/2 + 1 = 13. The error is in the assignment, not in the repository. It is recorded here because a false claim that circulates unchecked is exactly what this workstream exists to catch.

## 3. Findings from the arithmetic audit

### 3.1 A notation collision, high severity

The record writes centred polygonal numbers as `C(sides, index)`:

| Written | Intended | Correct value | Binomial reading |
| --- | --- | --- | --- |
| `C(4,3)` | 3rd centred square | 13 | 4 |
| `C(6,6)` | 6th centred hexagon | 91 | 1 |
| `C(9,5)` | 5th centred 9-gon | 91 | 126 |
| `C(4,14)` | 14th centred square | 365 | 0 |
| `C(13,8)` | 8th centred 13-gon | 365 | 1287 |

**Why this matters:** `C(n,k)` is the standard symbol for a binomial coefficient. Every one of these five entries reads as a false statement to a mathematician, and three of them read as zero or one. A record whose arithmetic is correct can still be rejected by a reader because its notation says something else.

**The correction, offered and not applied:** use a distinct symbol, for example `Cen(s,k)`, and state the formula once. This is a presentation change to an existing record, so it waits for the steward.

### 3.2 The record already guards against two traps, and this is a credit

| Guard | Where | Why it is right |
| --- | --- | --- |
| The degenerate-index test | §5 | "Every multiple of 3 is a third polygonal number" — so 42 = P(15,3) is forced and is not a finding. The record says so |
| 365 is a convention | §6 | 365 is an integer count of days; the year is about 365.2422 days. The record refuses to treat the integer as a physical constant |

**A third guard that is missing:** no entry states whether a match is *unique in a bounded search* or *one of many*. The record does this for 91 and 365 (§5) but the convention is not stated as a rule. It should be, because "91 is also…" has no weight without it.

### 3.3 The structural result is correct and is the strongest item

`T(2n−1) = H(n)` because `13 = 2·7 − 1`. Recomputed for n = 1…10. So 91 being both the 13th triangle and the 7th hexagon is forced by 6 and 7 being consecutive, not lucky. This is the one claim in the set that is a theorem rather than a coincidence, and the record says so.

## 4. Numeric claims from other records

Each row uses the correction protocol's fields. Where the file could not be opened, the row says so and claims nothing.

### 4.1 Potency, about 4% to about 16%

| Field | Content |
| --- | --- |
| Original values | A rise from about 4% to about 16%; and about +0.29 percentage points per year |
| Source | `research/cannabis/03-chemistry-and-pharmacology.md`, per the execution order. `RELAYED — NOT OPENED` |
| What is measured | The percentage of THC by dry weight in seized or sampled product, averaged per year |
| Units | Percentage points of THC by mass. Not a relative percentage |
| Independent check | Arithmetic only: 16 − 4 = 12 percentage points; 12 ÷ 0.29 ≈ **41.4 years**; the same rise is **4×**, or **+300% relative** |
| Verified result | **The two statements are consistent only if the period is about 41 years.** If the package attributes the rise to a shorter period, one of the three numbers is wrong |
| Was the original wrong | Unknown. The internal arithmetic is checkable; the period is not stated here |
| How the discrepancy would enter | The classic case: "rose 300%" and "rose 12 points" describe the same data and are not interchangeable |
| Dependent conclusions | Any statement that potency "tripled" or "quadrupled" depends on which denominator is used. Any claim that a 4× rise occurred over two decades is arithmetically impossible at +0.29 points per year |

**A concrete next check for the steward:** open the file and confirm the period. If the package says 1995–2016, that is 21 years, and 12 ÷ 21 ≈ 0.57 points per year — about double the quoted 0.29. One of the numbers is then wrong by a factor of two, and this is exactly the error class the workstream was created to find.

### 4.2 A "63%" change where the numbers show 63-fold

| Field | Content |
| --- | --- |
| Original value | "63%" in a review's abstract |
| Source | Recorded in `research/method-trial-01.md` §7 and the cannabis package. `RELAYED — NOT OPENED` for the review itself |
| What is measured | A ratio between two groups, not a percentage of a whole |
| Independent check | Arithmetic only: a 63-fold change is +6,200% relative. The two statements differ by a factor of 100 |
| Verified result | **Either the abstract is defective or it used a different quantity.** The record's decision to use the absolute values is correct |
| Was the original wrong | The record says the abstract contradicted its own numbers. That is a defect in the source, not in the transcription |
| How it entered | A percentage sign attached to a ratio |
| Dependent conclusions | None, because the record already refuses the figure. This is a **good** case: the defect was caught at the source |

### 4.3 Water use, 22.7 litres per plant per day

| Field | Content |
| --- | --- |
| Original value | 22.7 litres per plant per day |
| Source | A draft county ordinance, per the cannabis package. `RELAYED — NOT OPENED` |
| What is measured | Irrigation volume per plant per day, assumed for a season |
| Units | Litres per plant per day |
| Independent check | Arithmetic: 22.7 × 365 = **8,285.5 litres per plant per year**; × 1,000 plants = 8.29 million litres |
| Verified result | **The arithmetic is sound. The provenance is not a measurement.** A draft ordinance is a regulatory assumption |
| Was the original wrong | Not arithmetically. **Categorically:** a planning assumption was repeated as a measured quantity |
| How it entered | A document that reads like a source but is not an observation |
| Dependent conclusions | Any environmental claim built on it is a claim about an assumption. It must be marked as such or replaced by a metered study |

### 4.4 The Yanghai burial date

| Field | Content |
| --- | --- |
| Original values | About 2700 BCE, and about 700 BCE |
| Source | Cannabis package, file 06. `RELAYED — NOT OPENED` |
| What is measured | The age of the burial associated with the oldest cannabis finds |
| Units | Years BCE, calibrated radiocarbon |
| Independent check | None performed here. The two values differ by about 2,000 years |
| Verified result | **Both cannot be right.** One is an error of citation or of calibration |
| Was the original wrong | Unknown from here. The package records the correction to about 700 BCE |
| How it entered | Probably a secondary source quoting a date for a different site or a different phase |
| Dependent conclusions | Any claim that cannabis use is 4,700 years old rather than 2,700 rests on this date alone |

### 4.5 Two claims that cannot be audited from here

| Claim | State |
| --- | --- |
| NNT 11–20 for pain | `NOT OPENED`. A number needs its condition, its comparator, its endpoint and its time frame. Without those, the range is not a measurement |
| 99.6% genetic identity | `NOT OPENED` for the source. Arithmetic only: 0.4% difference is **1 differing position in 250**; over about 3 billion base pairs that is roughly 12 million differences. "Identical" is not "the same", and this is an identity claim wearing a percentage |

## 5. Severity-ranked findings

| # | Finding | Severity | Disposition |
| --- | --- | --- | --- |
| 1 | Notation collision: `C(s,k)` for centred numbers reads as a binomial coefficient in every instance | **High** | Presentation fix proposed; waits for the steward |
| 2 | Potency: +0.29 points per year and a 12-point rise are consistent only over about 41 years | **High** | Steward must open the file and check the period |
| 3 | Water: a draft ordinance repeated as a measured figure | **High** | Already marked contested in the package. Keep it marked |
| 4 | Yanghai: two dates 2,000 years apart | **Medium** | Already corrected in the package. Confirm the surviving value has a source |
| 5 | NNT 11–20 stated without condition, comparator or time frame | **Medium** | Add the qualifiers or drop the range |
| 6 | "99.6% identical" used as an identity claim | **Medium** | Restate as a measured difference, not a sameness |
| 7 | A false claim in circulation: 13 = C₄(3) | **Low** | Not in the repository. Recorded so it stays out |
| 8 | No stated rule that a figurate match must be non-degenerate and bounded | **Low** | Add one sentence to the record |

## 6. What this audit does not do

- It changes no approved conclusion. Every claim found true stays true.
- It assigns no meaning to 6, 7, 13, 42, 91 or 365.
- It does not audit the cannabis package, because it could not open it. Six of the eight findings above are therefore leads, not corrections.
- It does not claim the arithmetic audit is complete. It covers the claims it was given.
- It does not treat a correct number as evidence for an interpretation.

## 7. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First audit: twelve identities recomputed, one false claim traced to the assignment rather than the repository, one notation collision, one internal-consistency test for the potency figures, and eight severity-ranked findings. |
