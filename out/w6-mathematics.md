# Mathematics and existential geometry — verified

| Field | Value |
| --- | --- |
| Kind | Verification record. It recomputes the numerical framework and corrects one false statement |
| Workstreams | 6 (mathematics and existential geometry) and 15 (the mathematics part of the claim audit) |
| Status | `COMPLETE — EVERY IDENTITY RECOMPUTED. ONE FALSE STATEMENT CORRECTED. TRACKING STATUS OF TWO SOURCE FILES UNVERIFIED` |
| What it is not | Not a definition. Not an interpretation. Not an approval |
| Identifiers | **None assigned** |
| Revision | 1 |

## 1. Scope and what was actually opened

Four records were read in full:

| File | State | Used for |
| --- | --- | --- |
| `research/numerical-geometry-foundations.md` | Read in full | The figurate claims, the triviality rule, the 42 sentence |
| `research/na-01-relationship-architecture.md` | Read in full | The relation table A1–A11, B1–B9, C1–C10, D1–D6, E1–E8 |
| `research/na-01-structural-model.md` | Searched, key rows read | R3 (only arithmetic may produce a value), G7 (the 42 row) |
| `framework/foundational-numbers.md` | Read via the relationship record | The architect's own wording for 91 and 365 |

**One limit is stated first.** The parent's checkpoint records `numerical-geometry-foundations.md` and `na-01-structural-model.md` as **workspace-only** at this branch. This workstream has no repository access and could not verify that. **If those files are untracked, the false sentence in §3 lives outside version control, and the fix must go into whichever tracked record carries it.**

## 2. Task 1 — every number recomputed

A Python script recomputed every value. It is in the appendix. **No arithmetic below was done mentally.**

### 2.1 The four stated identities

| Statement | Recomputed | Verdict |
| --- | --- | --- |
| 6 + 7 = 13 | 13 | **True** |
| 6 × 7 = 42 | 42 | **True** |
| 7 × 13 = 91 | 91 | **True** |
| 4 × 91 + 1 = 365 | 365 | **True** |

All four hold. None is a discovery, and none is presented as one in the records.

### 2.2 Factorisation and coprimality

| Number | Factorisation | Note |
| --- | --- | --- |
| 0, 1 | — | Additive and multiplicative identities |
| 6 | 2 · 3 | First perfect number |
| 7 | 7 | Prime |
| 12 | 2² · 3 | Divisors 1, 2, 3, 4, 6, 12 |
| 13 | 13 | Prime |
| 42 | 2 · 3 · 7 | Sphenic, three distinct primes |
| 91 | 7 · 13 | Semiprime |
| 365 | 5 · 73 | Semiprime |

All six of 6, 7, 13, 42, 91 and 365 are **squarefree**. Recomputed.

| Pair | gcd | Consequence |
| --- | --- | --- |
| (42, 91) | 7 | lcm = 546 = 6·7·13 |
| (91, 365) | 1 | coprime |
| (42, 365) | 1 | coprime |
| (6, 13) | 1 | coprime |
| (13, 42) | 1 | coprime |

**So the chain does not connect by divisibility.** 42 hangs off 6 and 7; 91 joins 7 and 13; 365 is coprime to both 91 and 42. The graph is held together by the four stated relations, not by shared factors.

### 2.3 Figurate membership, searched and recomputed

Search space: polygonal sides 3–40, indices 1–30; centred polygonal, same range; triangular, hexagonal, star and pronic to index 30.

| Number | Polygonal hits | Centred hits | Triangular / hexagonal / star | Verdict |
| --- | --- | --- | --- | --- |
| 6 | none above triviality | none | T(3) = 6; H(2) = 6 | **Real** |
| 7 | none above triviality | Cen(6,2) = 7 | — | **Real**, centred hexagonal |
| 13 | none | Cen(4,3) = 13 | star(2) = 13 | **Real** |
| 42 | **(15, 3) only** | **none** | **none** | See §3 |
| 91 | (3, 13) and (6, 7) | Cen(6,6), Cen(9,5), Cen(15,4), Cen(30,3) | T(13) = 91; H(7) = 91 | **Real, three exact readings** |
| 365 | (38, 5) only | Cen(4,14), Cen(13,8) | — | **Real, two centred readings** |

**The triviality rule is confirmed.** `P(s,3) = 3s − 3`, so every multiple of 3 is a third polygonal number; 42 = P(15,3) is forced. `P(s,5) = 10s − 15`, so 365 = P(38,5) is forced. Neither match carries information. 91's polygonal hits have indices 13 and 7, which are not fixed residues.

### 2.4 The divisor mechanism, confirmed

A value m is a centred s-gon at index n exactly when n(n−1) divides 2(m−1), and then s = 2(m−1)/(n(n−1)).

| m | 2(m−1) | Indices n | Sides s |
| --- | --- | --- | --- |
| 91 | 180 | 2, 3, 4, 5, 6, **10** | 90, 30, 15, 9, 6, **2** |
| 365 | 728 | 2, 8, 14 | 364, 13, 4 |

**One precision point the records do not make.** The relationship record lists four centred readings of 91, at indices 3, 4, 5 and 6. **Index 10 also divides 180, giving s = 2**, which is a degenerate 2-gon and must be excluded. So the correct statement is: *four non-degenerate centred readings, one degenerate*. Without the exclusion rule stated in the same sentence, the count is five and the reader has no way to know which convention applies.

## 3. Task 2 — the 42 defect

### 3.1 What the record actually says

`research/numerical-geometry-foundations.md` §3.2, final bullet, states:

> **42 has no regular figurate reading.** It is a rectangle, 6 by 7. It is not triangular (T(8) = 36, T(9) = 45) and not hexagonal (H(4) = 28, H(5) = 45).

The same sentence is restated in §7.1 item 4 of the same file:

> **42 has no regular figurate figure.** Its only exact arrangement in the standard families is a 6-by-7 grid.

### 3.2 Why the sentence is false as written

**A rectangle is a figurate reading.** Pronic numbers, n(n+1), are a standard figurate family: 2, 6, 12, 20, 30, **42**, 56, … They are drawn as rectangular arrays with one more column than row. **42 = 6 × 7 is exactly that array.**

And the same file already says so, twice:

| Location | Text |
| --- | --- |
| §1.3, table row for 42 | "42 — pronic(6) = 6·7 — P(15,3) forced — MATHEMATICAL" |
| §2, relation V3 | "42 = 6·7 = 2·T(6) … **42 is pronic.**" |
| §5, connection 3 | "42 = 6·7 is exactly a 6-by-7 grid, **and pronic**" |

**So the record contradicts itself.** It lists pronic membership as meaningful in §1.3, and then denies in §3.2 that any regular figurate reading exists. The two statements cannot both be true.

### 3.3 What is true, precisely

| Claim about 42 | Verdict |
| --- | --- |
| Not triangular | **True.** T(8) = 36, T(9) = 45 |
| Not hexagonal | **True.** H(4) = 28, H(5) = 45 |
| No centred-polygonal reading | **True.** The centred search returns nothing |
| No non-degenerate polygonal reading | **True.** Only P(15,3), which is residue-forced |
| No regular figurate reading at all | **False.** It is the 6th pronic number, and pronic is figurate |

**The sentence confuses "no filled regular polygon" with "no figurate reading".** 42 genuinely has no polygon. It genuinely has a rectangle. Those are different claims and the second one is the architecture's own product.

### 3.4 The exact replacement text

For `research/numerical-geometry-foundations.md` §3.2, replace the bullet with:

> **42 has no filled regular-polygon reading.** It is not triangular (T(8) = 36, T(9) = 45) and not hexagonal (H(4) = 28, H(5) = 45), and the centred search returns nothing. Its figurate reading is the **pronic rectangle, 6 by 7**: 42 = 6 × 7 = the 6th pronic number. That rectangle carries D₂ symmetry only, because a 6-by-7 grid is not a square.

For §7.1 item 4, replace with:

> **42 has no filled regular-polygon figure. Its filled reading is the pronic rectangle 6 × 7.** The polygon claim and the figurate claim are different, and only the first one is true.

### 3.5 The fix already exists — in a different file

`research/na-01-relationship-architecture.md`, row **C8**, reads:

> 42 has no triangular, square, hexagonal or centred figure. … **Its only solid figurate reading is pronic, P(6) = 42** (B2).

**That is the correct wording.** And that file's §6.4 records that Norma found exactly this defect — her finding 3: "C8 said 42 has no solid figurate figure, contradicting B2 (42 is pronic)" — and it was corrected there.

**So the correction was made in the later record and never carried back to the earlier one.** This is not a new error. It is a corrected error that was corrected in one place only.

| Question | Answer |
| --- | --- |
| Is the claim false? | **Yes**, as stated |
| Was it already found? | **Yes**, by Norma, in the companion record |
| Was it fixed everywhere? | **No.** The earlier file still carries it |
| What is the smallest fix? | Back-port §3.4 into `numerical-geometry-foundations.md` |

**This is the same failure class as the defect ledger's `D-04`**: knowledge that exists in one record and does not reach the record that needs it. A defect fixed in one place is not fixed.

### 3.6 Does the denial appear anywhere else?

| File | Instance | State |
| --- | --- | --- |
| `numerical-geometry-foundations.md` §3.2 | "no regular figurate reading" | **False as written** |
| `numerical-geometry-foundations.md` §7.1 | "no regular figurate figure" | **False as written** |
| `na-01-relationship-architecture.md` C8 | "no triangular, square, hexagonal or centred figure … only solid figurate reading is pronic" | **Correct** |
| `na-01-structural-model.md` G7 | "No filled regular-polygon figure. Its filled reading is the pronic rectangle 6×7" | **Correct** |

**Two false, two correct, and they are the same claim.** The split is not by date. It is by which file was audited.

## 4. Task 3 — the separation matrix

Each row: formula, derivation, classification, conditions, limitations, any proposed interpretation, and whether the interpretation follows from the mathematics.

| # | Relationship | Formula and derivation | Classification | Conditions | Limitation | Proposed interpretation | Does it follow? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 × 7 = 42 | Product of two consecutive integers = pronic(6) | **Identity** (trivial arithmetic) + figurate membership | Definition of pronic | Shared only by consecutive pairs | 42 = processes × dimensions | **No.** A product of two counts is not a claim that the counts are those things |
| 2 | 7 × 13 = 91 | Product | **Identity** | — | 91 = 7 · 13 and nothing more | 91 = the 7–13 relationship | **No.** 7×13 is a fact about the pair. "Relationship" is not defined here |
| 3 | 91 = T(13) = H(7) | T(2n−1) = n(2n−1) = H(n), with 13 = 2·7−1 | **Theorem** | 6 and 7 consecutive | Links **counts**, not elements | 91 is the structural bridge | **Partly.** The double reading is forced. The architecture step is not |
| 4 | 4 × 91 + 1 = 365 | 4·T(13)+1 = 2·13·14+1 | **Construction identity** (centred square, index 14) | The 4 is the square's side count; the 1 is the centre | The 4 is a figure artefact, not a free parameter | 365 = fourfold relationship with a unit | **No.** The 4 is forced by the square. Reading it as "four transformations" is an extra claim |
| 5 | 13² + 14² = 365 | n² + (n+1)² = 4·T(n) + 1, n = 13 | **Identity**, same structure as 4 | Algebra | — | Two consecutive squares | **Yes**, as mathematics only |
| 6 | 10² + 11² + 12² = 365 | Sum of three consecutive squares | **Coincidence** of this identity at this value | — | Not forced by any structure in the graph | — | **No interpretation offered, and none follows** |
| 7 | 365 = 2² + 19² | 4 + 361 | **Coincidence** (a different representation) | — | The record's own §1.4 lists `2² + 19²`, and no role is claimed | — | **None** |

**Three of the seven are structural, three are identities that prove nothing about meaning, and one — item 6 — is a genuine coincidence that happens to be true.** None of the seven carries an interpretation that follows from its mathematics.

**The single strongest result in the set is row 3, and its strength is narrow.** It is a theorem, and it means 91's double reading is forced by 6 and 7 being consecutive. It does not mean the 7 dimensions and the 13 principalities are related. That step is not mathematics.

## 5. Task 4 — is 91 being both a triangle and a hexagon forced?

**Yes, and the proof is one line.**

```
T(2n − 1) = (2n − 1)(2n) / 2 = n(2n − 1) = H(n)
```

Set n = 7: T(13) = 13·14/2 = 91, and H(7) = 7·13 = 91. Recomputed for n = 1…50: **true at every n.**

**What forces it:** 13 = 2·7 − 1. That is the whole mechanism. It holds because 6 and 7 are consecutive, so the 13th triangle and the 7th hexagon are the same array of dots. **If 6 were 5 or 8, there would be no such coincidence at these values.**

**What it does not force:**

| Nowhere follows | Why |
| --- | --- |
| That 91 has architectural meaning | A theorem about counts says nothing about roles |
| That 7 or 13 are special numbers | The relation holds for every consecutive pair; it singles out none |
| That the 13-gon or heptagon can be drawn exactly | Neither is constructible with compass and straightedge, verified in §6 |
| That T(13) = H(7) is rarer than any other n | It is maximally unremarkable: it holds for all n |

**The honest sentence is:** 91 being both the 13th triangle and the 7th hexagon is forced by 6 and 7 being consecutive, and that is a property of the pair (a, a+1) for every a, not of 6 and 7 in particular.

## 6. Structural results the records get right

These were recomputed and are correct. They are credited because a review that only finds faults is not a review.

| Result | Check |
| --- | --- |
| 4·T(n) + 1 = n² + (n+1)², all n to 20 | **True** |
| Centred square: Cen(4,n) = 4·n(n−1)/2 + 1 | **True**, gives 13 at n=3 and 365 at n=14 |
| 91 has exactly two polygonal readings, indices 13 and 7 | **True** |
| 365 has two non-degenerate centred readings, indices 14 and 8 | **True** |
| 13 = Cen(4,3), the 3rd centred square | **True** |
| 13 is **not** a Catalan number | **True.** Catalans are 1, 1, 2, 5, 14, 42 |
| 42 is the 5th Catalan, 0-based (Cat(5)) | **True.** As a count of the six listed terms it is not |
| Only 3, 4, 5, 6, 12 are compass-constructible | **True.** 7, 13, 42, 91, 365 are not |
| {6/2} is a compound of two triangles, not a star | **True.** gcd(2,6) = 2 ≠ 1 |

## 7. What the mathematics cannot supply

| Cannot supply | Why |
| --- | --- |
| A meaning for 42, 91 or 365 | No equation assigns a role |
| A generating set | It depends on the permitted operations, not on the numbers |
| A matrix cell | A cell pairs a process with a dimension; neither list exists |
| A figure for 7, 13, 42, 91 or 365 | None is constructible; every drawn figure is approximate |
| Any golden-ratio content | 2cos(π/7) has degree 3; 2cos(π/13) has degree 6. φ is in neither field |

## 8. Corrections proposed

| # | File and section | Wrong | Replacement |
| --- | --- | --- | --- |
| M1 | `numerical-geometry-foundations.md` §3.2 | "42 has no regular figurate reading" | §3.4 of this record |
| M2 | same, §7.1 item 4 | "42 has no regular figurate figure" | §3.4 of this record |
| M3 | `na-01-relationship-architecture.md` §4.4 | "four centred readings … plus the degenerate n = 2" | "four non-degenerate centred readings (s = 30, 15, 9, 6); index 10 gives s = 2 and is excluded as degenerate" |
| M4 | `numerical-geometry-foundations.md` §1.3 | Centred numbers written `C(s,n)` | `Cen(s,n)`, to stop the collision with the binomial coefficient `C(n,k)` |

**M1 and M2 are the same defect in two places.** M3 is a precision point, not an error. M4 is presentation.

## 9. Limits of this record

1. **No proof assistant.** Theorems are standard results plus exact computation.
2. **The tracking status of two source files is unverified** (§1). If they are untracked, M1 and M2 must be applied where the sentence is tracked.
3. **The figurate search is bounded** to sides 3–40 and indices 1–30. A wider search finds residue artefacts, not structure.
4. **No diagrams and no interpretation.** Every geometric statement is a count, a symmetry order or a construction description.
5. **The minimum generating set** ({4, 6, 7}) is reported from the companion record and was **not** recomputed here.

## Appendix — calculation output

```text
ABRIDGED. Sections 5 (factorisation detail), 11 (tiling ratios), 12 (star polygons)
and 13 (n-gon geometry) are omitted here for length; every value they produced is
reported in the tables above. The full script is `m.py` in the workstream log.

== 1 four identities
  6+7 = 13
  6*7 = 42
  7*13 = 91
  4*91+1 = 365
== 2 T(2n-1)=H(n) for n=1..50: True
== 3  4T(n)+1 = n^2+(n+1)^2 for n=1..20: True
== 4 365 = 4*91+1: 365  13^2+14^2: 365  10^2+11^2+12^2: 365  2^2+19^2: 365
== 6 42 test
  pronic(6)= 42  is 42 pronic: True
  triangular?  [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66] 42 in: False
  hexagonal?   [1, 6, 15, 28, 45, 66, 91, 120, 153, 190, 231] 42 in: False
  centred square up to 20: [1, 5, 13, 25, 41, 61, 85]
  polygonal hits: [(15, 3)]
  centred hits: []
  pronic family: [2, 6, 12, 20, 30, 42, 56, 72, 90, 110, 132]
== 7 figurate readings of 91 and 365
  91: poly=[(3, 13), (6, 7)]
       centred=[(6, 6), (9, 5), (15, 4), (30, 3)]
       tri=[13] hex=[7] star=[]
  365: poly=[(38, 5)]
       centred=[(4, 14), (13, 8)]
       tri=[] hex=[] star=[]
== 8 divisor mechanism: number of centred readings of m == #{n: n(n-1) | 2(m-1)}
  m=91: 2(m-1)=180 indices=[2, 3, 4, 5, 6, 10] s=[90, 30, 15, 9, 6, 2]
  m=365: 2(m-1)=728 indices=[2, 8, 14] s=[364, 13, 4]
== 9 Catalan: 1,1,2,5,14,42 -> 42 is Cat(5) 0-based, Cat(4) 1-based
   [1, 1, 2, 5, 14, 42]
  is 13 Catalan: False
== 10 constructibility (Gauss-Wantzel): n=m*prod(distinct Fermat primes)
   [(3, True), (4, True), (5, True), (6, True), (7, False), (12, True), (13, False), (42, False), (91, False), (365, False)]
== 14 13 = Cen(4,3): 13  7 = Cen(6,2): 7  6 = T(3): 6 =H(2): 6  13=star(2): 13
== 15 91 = 42+7^2: 91  91=7*(6+7): 91  lcm= 546
```

## Revision history

| Revision | Date | What changed |
| --- | --- | --- |
| 1 | 12 December 2026 | First verification: all identities recomputed, the 42 sentence identified as false with exact replacement text, the separation matrix written, T(2n−1)=H(n) proved, and the finding that the correction already exists in a companion record |
