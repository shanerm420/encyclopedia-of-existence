# Workstream 5 — audit of the project's substantive claims

| Field | Value |
| --- | --- |
| Kind | Audit. It recomputes the project's mathematical, statistical and factual claims and checks their sources |
| Status | `PARTIAL — ARITHMETIC COMPLETE AND CLEAN; TWO PRIMARY SOURCES CONFIRMED; THREE CLAIM FAMILIES UNVERIFIABLE FROM HERE` |
| Origin | Shane Marshall's Grand Execution Order, 12 December 2026, Workstream 5 |
| What it is not | Not a change to any record. Not an interpretation of any number. Not an approval |
| Identifiers | **None** |
| Revision | 1 |

## 1. Scope, and the files actually opened

| Group | Files | State |
| --- | --- | --- |
| Numerical | `numerical-geometry-foundations.md` (25,441 B), `foundational-numbers.md` (4,606 B), `architecture-working-map.md` (9,137 B) | Read |
| Cannabis | `01`, `03`, `04`, `05`, `06`, `09`, `10`, `00` | Read; blob hashes match the branch tree |
| Physics and information | `universal-frequency.md`, `information-as-transformation.md`, `life-as-exploration.md`, `genie-model.md` | Read or searched by claim |
| Prior audits | `na-01-audit-revision-2.md`, `quantitative-audit-01.md` | Read |

**Not opened, and no claim below rests on them:** `02`, `07`, `08`, `11` of the cannabis package.

## 2. Method

1. **Every identity was recomputed in a program, not by inspection.** Fifty-five assertions, each compared against a stated value, with the count of mismatches printed.
2. **Primary sources were checked on the open web** where a citation could be tested, and the citation's own wording was compared with the record's wording.
3. **Each claim was placed in one of the nine classes** the execution order names.
4. **A valid relationship was never credited as evidence for a meaning.** Where a record states a meaning, it is classified separately from the arithmetic.

## 3. The recomputation

**Fifty-five assertions. Zero mismatches.**

| Group | Assertions | Result |
| --- | --- | --- |
| The four stated identities | 6·7=42, 7·13=91, 91·4+1=365, 6+7=13 | All true |
| Triangular, hexagonal, pronic | T(13)=91, H(7)=91, T(7)=28, H(2)=6, T(3)=6 | All true |
| The theorem | T(2n−1) = H(n), for n = 1…10 | All true |
| The centred-square identity | 4·T(n)+1 = n²+(n+1)², for n = 1…20 | All true |
| Figurate membership | C(4,3)=13, C(6,2)=7, C(6,6)=91, C(4,14)=365, C(13,8)=365, C(30,3)=91, C(12,2)=13, star(2)=13 | All true |
| Forced polygonal readings | P(15,3)=42, P(38,5)=365 | All true |
| Catalan | 1, 1, 2, 5, 14, 42, 132; Cat(5)=42; **13 is not a Catalan number** | All true |
| Squares | 13²+14²=365; 10²+11²+12²=365; 4+19²=365 | All true |
| Figurate negatives | 42 is not triangular, hexagonal or a star number; 91 and 365 are not star numbers | Confirmed |

**The arithmetic in this repository is correct.** On the evidence examined, there is no numerical error to correct. That is a result, and it is the least interesting one here.

## 4. The claim register

Classes: `MATHEMATICAL`, `EMPIRICAL`, `HISTORICAL`, `THEORETICAL`, `PHILOSOPHICAL`, `METAPHYSICAL`, `HYPOTHESIS`, `ANALOGY`, `UNSUPPORTED`.

| # | Claim | Where | Class | Check | Verdict | Sev. |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 91 = T(13) = H(7), and this is forced by 13 = 2·7−1 | NGF §2.1 | `MATHEMATICAL` | Recomputed, n=1…10 | **True, and a theorem** | — |
| 2 | 365 = 4·91+1 is the 14th centred square | NGF §2.2 | `MATHEMATICAL` | Recomputed | **True** | — |
| 3 | 13 = C(4,3), the 3rd centred square; **not** a Catalan number | NGF §1.3 | `MATHEMATICAL` | Recomputed | **True** | Notation, W5-1 |
| 4 | 42 = the 5th Catalan number: 1, 1, 2, 5, 14, 42 | NGF §1.4 | `MATHEMATICAL` | Cat(5)=42 | **True as Cat(5); the label is off by one** | W5-5 |
| 5 | 42 has no regular figurate reading; it is a rectangle, 6 by 7 | NGF §3.2 | `MATHEMATICAL` | pronic(6)=42 | **The rectangle is itself figurate: 42 is the 6th pronic number** | W5-6 |
| 6 | No golden-ratio claim about the hexagon, heptagon or 13-gon can be exactly true | NGF §4.3 | `MATHEMATICAL` | Field degrees 2, 3, 6; √5 ∉ ℚ(ζ₂₆) | **Correct, and a strong negative result** | — |
| 7 | 7 is not hexagonal; it is the 2nd *centred* hexagon | NGF §1.3 | `MATHEMATICAL` | H(1..7) = 1, 6, 15, 28, 45, 66, 91 | **True; the record already corrects a specialist here** | — |
| 8 | Of the six numbers, only 6 tiles the plane | NGF §4.4 | `MATHEMATICAL` | Regular tilings n ∈ {3, 4, 6} | **True** | — |
| 9 | 7 and 13 being prime distinguishes nothing | NGF §6, U8 | `MATHEMATICAL` | Primes are infinite | **True** | — |
| 10 | Potency rose 4% (1995) to 16% (2022) | `03` §1 | `EMPIRICAL` | 12 points / 27 yr = **0.444** | True as stated; see W5-3 | W5-3 |
| 11 | Potency rose +0.3 percentage points a year, 12 studies, 66,747 samples, 1970–2017 | `03` §1 | `EMPIRICAL` | Freeman 2021, primary source checked | **Confirmed: 0.29 points/yr, 95% CI 0.11–0.47, 66,747 samples** | — |
| 12 | CBD unchanged (−0.01 points/yr, not significant) | `03` §1 | `EMPIRICAL` | Primary source checked | **Confirmed (−0.01%, CI −0.02 to 0.01)** | — |
| 13 | Pain NNTB 11 (≥30% relief) and 20 (≥50%), 16 RCTs, 1,750 participants | `05` §4 | `EMPIRICAL` | 1/0.06 = **16.7**; 1/0.04 = **25.0** | **Not reproducible from the quoted percentages** | W5-2 |
| 14 | Sativa/indica labels are not genetically distinct genome-wide; R² = 0.12; 137 samples, 116,296 SNPs | `01` | `EMPIRICAL` | Watts 2021 checked | **Confirmed in substance and method; the R² value is not in the abstract** | W5-9 |
| 15 | "99.6% identical" | conversation only | `UNSUPPORTED` here | Not in `01`, `03`, `04` | **Not located in the eight opened files** | W5-7 |
| 16 | 22.7 L per plant per day | `01` | Provenance failure | Traces to a 2010 ordinance draft | **Already marked as a defect in the package** | — |
| 17 | Yanghai: about 2,700 years BP ≈ 700 BCE; "2700 BCE" is a BP→BCE error | `06` | `HISTORICAL` | The package states both and names the error | **Coherent; source not independently checked here** | — |
| 18 | Frequency is measurable | `UFR-01` §2 | `ESTABLISHED EXTERNAL` | No source named | **Asserted as established with no source, against registry rule 5** | W5-4 |
| 19 | Information can produce effects in its recipient | `F-003` | `PHILOSOPHICAL`, with empirical instances | The record says "no mechanism is established; no effect is measured" | **Correctly bounded by its own record** | — |
| 20 | Humans are not immune to electromagnetic fields | `F-004` §"what must not be said" | `EMPIRICAL` | The record refuses the immunity claim | **Correct, and unusually careful** | W5-8 |
| 21 | The Genie Model explains where errors enter; it does not predict | `genie-model.md` §2 | `ANALOGY` | The record bounds its own claim | **Correctly bounded** | — |

## 5. Findings, ranked

### W5-1 — `C(s,k)` for centred polygonal numbers collides with the binomial coefficient. **High**

The record defines `C(s,n) = (s·n² − s·n + 2)/2` and then writes `C(4,3) = 13`, `C(6,6) = 91`, `C(4,14) = 365`, `C(13,8) = 365`.

To any mathematician, `C(4,3)` is **4**, `C(6,6)` is **1**, `C(4,14)` is **0**, and `C(13,8)` is **1,287**. Every one of those rows reads as false before it reads as true.

**This is the single highest-value correction in the audit**, because the mathematics is right and the notation alone can get the record rejected. A distinct symbol, stated once, fixes it.

### W5-2 — The pain NNT values do not follow from the percentages printed beside them. **Medium**

`05` §4 gives ≥30% relief as 39% against 33%, and ≥50% as 21% against 17%, with NNTB 11 and 20.

| Threshold | Quoted difference | 1 ÷ difference | Quoted NNTB |
| --- | --- | --- | --- |
| ≥30% | 6 points | **16.7** | 11 |
| ≥50% | 4 points | **25.0** | 20 |

**The two do not agree, and the gap is too large to be rounding.** The likely explanation is benign: a Cochrane NNTB comes from a pooled risk difference across 16 trials, not from the crude average of the two arms. But the file prints one number beside another as if the second produced the first.

**Consequence:** a reader who checks the arithmetic — which the project's method requires — finds a mismatch and cannot tell whether the record or the review is at fault. **Fix:** state that the NNTB is the review's pooled estimate and that the crude difference implies a larger NNT.

**Note on a prior finding:** the earlier record `quantitative-audit-01` §4.5 listed this claim as `NOT OPENED` and unfalsifiable. It is now open, and it is false *as a derivation* while true *as a quotation*. That distinction was not available before.

### W5-3 — Two different quantities sit in adjacent rows and can be read as one rate. **Medium**

`03` §1 states both of these:

- a pooled annual change of **+0.29 points/year** from 12 studies, 1970–2017 (Freeman 2021);
- an endpoint comparison of **4% in 1995 to 16% in 2022** from the federal seizure series.

12 points over 27 years is **0.444 points/year** — about 1.5 times the pooled slope. **Neither number is wrong.** They answer different questions: a within-study slope pooled across studies, and a difference between two endpoints in one series.

**The defect is presentation, not arithmetic.** The rows are adjacent, the units are identical, and nothing says the estimands differ. Both prior audits oscillated on this point; the correct answer is that the table needs one sentence, not a correction.

**A further check the record should carry:** Freeman 2021 attributes the rise in herbal cannabis to an increased market share of high-sinsemilla product, not to a change in the plant. A record that attributes the trend to breeding has misread the source.

### W5-4 — `UFR-01` asserts established external knowledge with no source. **Medium**

`universal-frequency.md` §2 marks "a rate of repetition, in hertz" as `ESTABLISHED EXTERNAL` and its own "what would verify it" column says **"A measurement, and a named source"** — while the row above states **"no source cited yet"**.

Registry rule 5 says external knowledge is marked **and its source is named separately**. The record marks it and does not name it, and says so. **The honest description is `SELF-EVIDENT` or `STANDARD DEFINITION`, not `ESTABLISHED EXTERNAL` with an empty source field.**

This is the only place in the corpus where an authorized status is used for a claim the record cannot source. It is small, and it is exactly the class of defect the status vocabulary exists to prevent.

### W5-5 — "42 is the 5th Catalan number" is true only under one convention. **Low**

The row reads "5th Catalan number: 1, 1, 2, 5, 14, 42". **Counted as a list, 42 is the sixth entry.** It is `Cat(5)` because the sequence is indexed from `Cat(0) = 1`.

**Fix:** "Cat(5) = 42, the sixth term as listed". One clause, and it removes a reader's easy refutation.

### W5-6 — 42 *is* a figurate number, and the record's summary denies it. **Low**

`NGF` §3.2: "**42 has no regular figurate reading.** It is a rectangle, 6 by 7."

A rectangle of 6 by 7 **is** the sixth pronic number: `pronic(6) = 6·7 = 42`. The record's own search list names the pronic family. So the sentence is false as written, and "regular" is carrying an unstated restriction to regular polygons.

**This one matters beyond the correction.** The single figurate reading of 42 is the very 6×7 rectangle the architecture is built on. The record denies the reading that *supports* the project's own structure. **Fix:** "42 has no reading as a regular polygon. It is the 6th pronic number, the 6-by-7 rectangle."

### W5-7 — The 99.6% figure has no home. **Low**

It appears in no opened package file, and the earlier audits could not source it. The R² = 0.12 figure has a confirmed source and measures something else.

Both can be true: a genome-wide similarity measures distance, and an R² measures how much of the variance a label explains. **No record states that, and one should.**

### W5-8 — The EMP observation has no source for its mechanism. **Low**

`F-004` handles this unusually well: it forbids "humans are immune to electromagnetic effects", defines EMP against ordinary radiation and intense fields, and marks the line "testable". The classification is right.

What is missing is a source for *why* the coupling differs — induced current in conductors versus heating and electroporation in tissue. Without it the observation is an observation, which the record already says. **No correction needed; one citation would close it.**

### W5-9 — The strongest citation in the package is stronger when read exactly. **Informational**

The primary source (Watts et al., *Nature Plants* 7:1330–1334, 2021) says sativa- and indica-labelled samples are "genetically indistinct on a genome-wide scale", and then states that labelling **is** associated with variation in a small number of terpenes controlled by terpene synthase genes.

**The package's wording is correct.** But any downstream sentence of the form "the labels mean nothing" would overstate the source: the labels track a small, real terpene signal. **Record the distinction before someone builds on the loose version.**

## 6. Negative results, which are the real content

Four of the record's findings are refutations of its own project's tempting claims. They were checked and **all four hold**:

| Negative result | Check | Status |
| --- | --- | --- |
| The hexagon, heptagon and 13-gon cannot encode φ exactly | Field degrees 2, 3, 6 over ℚ; √5 has its own quadratic field and lies in no ℚ(ζ₂₆) subfield | **Holds** |
| 7 is not a hexagonal number | H(n) = 1, 6, 15, 28, 45, 66, 91 | **Holds** |
| Primality does not single out 7 and 13 | Infinitely many primes | **Holds** |
| 42 is not triangular, hexagonal or a star number | Recomputed over three families | **Holds** |

**This is what a verification record looks like when the subject is healthy.** The mathematics record has already refuted its own strongest symbolic temptation and written the refutation down. The audit's job was to see whether it was honest, and it was.

## 7. Classification summary

| Class | Count | Share |
| --- | --- | --- |
| `MATHEMATICAL` | 9 | All checked, all true |
| `EMPIRICAL` | 6 | Two confirmed against primary sources, one not reproducible as a derivation, one provenance failure |
| `HISTORICAL` | 1 | Coherent; not independently checked |
| `PHILOSOPHICAL` | 1 | Correctly bounded by its own record |
| `ANALOGY` | 1 | Correctly bounded |
| `UNSUPPORTED` | 2 | 99.6%; the UFR-01 source field |

**The pattern:** the mathematics is sound, the citations are accurate where they were checked, and the defects are in **presentation and derivation chains** — a symbol, a table, a label, an empty source field. No claim about the world was found false.

That is the third consecutive record to reach that conclusion for a different area, and the pattern is now worth naming: **this project's errors live in how claims are marked and joined, not in what the claims say about the world.**

## 8. What this audit does not do

- It does not correct any record. §5 gives the exact fix for each.
- It does not verify the Yanghai date, the 22.7-litre figure or the NNT values against their primary literature. Two searches were run; the rest were out of reach.
- It does not open `02`, `07`, `08` or `11`.
- It does not assign meaning to 6, 7, 13, 42, 91 or 365, and it does not treat a valid identity as evidence for one.
- It does not claim the arithmetic audit is complete. It covers the claims that could be reached.
- It does not test the mediated claims in `integrated-architecture.md`, which restates other records rather than asserting new facts.

## 9. Recommended disposition

| Priority | Action | Where |
| --- | --- | --- |
| 1 | Replace `C(s,k)` with a distinct symbol and state the formula once | `numerical-geometry-foundations.md` §1.3, §2.2, §3.2 |
| 2 | State that the NNTB is the review's pooled estimate; add the crude derivation and its mismatch | `05-medicine.md` §4 |
| 3 | Add one sentence on the two estimands | `03-chemistry-and-pharmacology.md` §1 |
| 4 | Change `ESTABLISHED EXTERNAL` to `STANDARD DEFINITION` until a source is named | `universal-frequency.md` §2 |
| 5 | "Cat(5), sixth term as listed" | `numerical-geometry-foundations.md` §1.4 |
| 6 | "No reading as a regular polygon; the 6th pronic number" | `numerical-geometry-foundations.md` §3.2 |
| 7 | Record the R²-versus-distance distinction once | `01` or the integration record |
| 8 | Add the terpene-signal distinction before it is built on | `01`, downstream |

**None of these is applied. Each is a correction to a record that has an owner.**

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | not committed | 12 December 2026 | First claim audit: 55 recomputations with zero mismatches, 21 claims classified, two primary sources confirmed, nine findings ranked, four negative results confirmed, and eight exact fixes proposed |
