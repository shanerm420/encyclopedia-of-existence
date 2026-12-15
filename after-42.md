# Numerical and geometric foundations of NA-01

| Field | Value |
| --- | --- |
| Kind | Research record. Not a chapter, not a framework record, not a definition. |
| Scope | The mathematics and geometry of 6, 7, 13, 42, 91 and 365, and of the figures associated with them. |
| Status | Research, not approved. Pending review by Shane Marshall. |
| Branch | `framework/unintentional-consequences`. Not merged. `main` untouched. |
| Date | 12 December 2026. |
| Who did what | Atlas coordinated, verified and wrote this file. Ada produced the mathematics report. Hypatia produced the geometric report. Norma checked this record independently. |
| What it does not do | It fills no cell of the 42-intersection matrix. It defines no principality, process or dimension. It assigns no meaning to 91 or 365. It changes no conceptual definition in the Master Architecture. |

## Classification key

Every finding carries one class.

| Class | Meaning |
| --- | --- |
| **ORIGINATED** | A proposition stated by Shane Marshall as part of the architecture. Quoted, never paraphrased into something stronger. |
| **INFERRED** | A conclusion drawn here from verified material. Not stated by the architect. |
| **MATHEMATICAL** | An established fact, theorem or computation, with no architecture content. |
| **METAPHYSICAL** | A claim about meaning, symbolism or significance. **No such claim is made in this record.** |
| **UNRESOLVED SOURCE** | A claim whose source or derivation could not be verified. |
| **RESEARCH FINDING** | A result about the state of the research: a rule of method, a discrepancy, a correction. |

Class and verification are different questions. A claim can be the architect's (ORIGINATED) and arithmetically true, or mathematically true and architecturally meaningless.

## 1. Mathematical properties

### 1.1 The four stated identities

| Statement | Class | Check |
| --- | --- | --- |
| 6 + 7 = 13 | ORIGINATED | Arithmetic check: 13. |
| 6 × 7 = 42 | ORIGINATED | Arithmetic check: 42. |
| 7 × 13 = 91 | ORIGINATED | Arithmetic check: 91. |
| 91 × 4 + 1 = 365 | ORIGINATED | Arithmetic check: 365. |

All four are true. None is an original mathematical discovery, and none is presented as one. Their interest, if any, lies in **which** arithmetic the architecture chose, not in the arithmetic itself.

### 1.2 Prime structure

| Number | Factorisation | Class | Note |
| --- | --- | --- | --- |
| 6 | 2 · 3 | MATHEMATICAL | Semiprime. First perfect number. |
| 7 | 7 | MATHEMATICAL | Prime. |
| 13 | 13 | MATHEMATICAL | Prime. |
| 42 | 2 · 3 · 7 | MATHEMATICAL | Sphenic: three distinct primes. |
| 91 | 7 · 13 | MATHEMATICAL | Semiprime. |
| 365 | 5 · 73 | MATHEMATICAL | Semiprime. |

All six are **squarefree**. gcd(42, 91) = 7. lcm(42, 91) = 546 = 6·7·13. gcd(91, 365) = 1. gcd(42, 365) = 1. So 42 and 91 share one prime factor only, and the "×4+1" step carries no shared factor forward.

### 1.3 Figurate membership, and the rule that stops it being abused

`P(s,n) = ((s−2)n² − (s−4)n)/2`; `C(s,n) = (s·n² − s·n + 2)/2`; `H(n) = n(2n−1)`; `T(n) = n(n+1)/2`; `star(n) = 6n(n−1)+1`; `pronic(n) = n(n+1)`. Search: sides 3–40, indices 1–30, plus centred, pronic and star families. All hits recomputed by Atlas.

| Number | Meaningful memberships | Trivial memberships | Class |
| --- | --- | --- | --- |
| 6 | T(3) = 6 (triangle, side 3); H(2) = 6 (hexagon, side 2) | P(6,2), C(5,2), pronic(2) | MATHEMATICAL |
| 7 | C(6,2) = 7 (2nd centred hexagonal) | P(7,2) | MATHEMATICAL |
| 13 | star(2) = 13 (smallest star above 1); C(4,3) = 13 (3rd centred square) | P(13,2), C(12,2) | MATHEMATICAL |
| 42 | pronic(6) = 6·7 | P(15,3) — forced | MATHEMATICAL |
| 91 | T(13) = 91; H(7) = 91; C(6,6) = 91; C(9,5) = 91; and others in the bounded search, e.g. C(15,4) | none | MATHEMATICAL |
| 365 | C(4,14) = 365 (14th centred square); C(13,8) = 365 (8th centred 13-gon) | P(38,5) — forced | MATHEMATICAL |

**The triviality rule — RESEARCH FINDING.** Low-index figurate membership is automatic and carries no information:

- `P(s,2) = s` for every s. Every number is the second s-gonal number for s equal to itself.
- `P(s,3) = 3s − 3`. Every multiple of 3 is a third polygonal number. This is why 42 = P(15,3).
- `P(s,5) = 10s − 15`. Every number ending in 5 is a fifth polygonal number. This is why 365 = P(38,5).

A figurate match means nothing unless the index is well above the degenerate ones. On that test, 42's polygonal match and 365's pentagonal match are **not findings**. 91's matches are, because its indices are 13, 7 and 6. 365's two centred matches are, because 14 and 8 are not fixed residues.

**7 is not a hexagonal number.** Hexagonal numbers are 1, 6, 15, 28, 45, 66, 91; the 2nd is 6, not 7. 7 is the 2nd **centred** hexagonal number, a different sequence. One specialist report got this wrong; §8.3 records the correction.

### 1.4 Named properties

| Number | Property | Class |
| --- | --- | --- |
| 6 | First perfect number: 1 + 2 + 3 = 6 | MATHEMATICAL |
| 6 | 3! = 6 | MATHEMATICAL |
| 42 | 5th Catalan number: 1, 1, 2, 5, 14, 42 | MATHEMATICAL |
| 42 | Primary pseudoperfect: 1/2 + 1/3 + 1/7 + 1/42 = 1 | MATHEMATICAL |
| 91 | Both triangular and hexagonal: T(13) = H(7) = 91 | MATHEMATICAL |
| 13 | A star number: 6·2·1 + 1 = 13 | MATHEMATICAL |
| 365 | 13² + 14² = 365; 10² + 11² + 12² = 365; 2² + 19² = 365 | MATHEMATICAL |

### 1.5 The year, kept separate from the number

| Claim | Value | Class | Status |
| --- | --- | --- | --- |
| Gregorian mean year | 146097/400 = 365.2425 days exactly | MATHEMATICAL | Recomputed: 97 leap days in 400 years. |
| Tropical year, 2000 | about 365.2421897 days, decreasing slowly | MATHEMATICAL | Reported by Ada from NASA, USNO and IERS. **Atlas did not open those pages.** |
| 365 as an approximation | short by about 0.2422 day | MATHEMATICAL | Arithmetic on the reported value. |

365 is an integer count of days. The year is not 365 days. Any architectural use of "365" uses the integer, and that integer is a calendrical convention, not a physical constant.

## 2. Numerical relationships

| # | Relation | Class | Proof or check |
| --- | --- | --- | --- |
| V1 | 91 = T(13) = H(7), and this follows from 13 = 2·7 − 1 | MATHEMATICAL | Theorem: T(2n−1) = (2n−1)(2n)/2 = n(2n−1) = H(n). Verified for n = 1…10. |
| V2 | 365 = 4·T(13) + 1 = 2·13·14 + 1, the 14th centred square | MATHEMATICAL | Centred square = 2n(n+1)+1, and 4·T(13) = 364 = 2·13·14. |
| V3 | 42 = 6·7 = 2·T(6), and 6 = T(3) | MATHEMATICAL | Recomputed. 42 is pronic. |
| V4 | 91 = 42 + 7² = 7(6 + 7) | MATHEMATICAL | 42 + 49 = 91; 7·13 = 7(6+7). |
| V5 | 13² = 6² + 7² + 2·6·7 | MATHEMATICAL | The expansion of (a+b)². True of every pair, so not a finding. |
| V6 | 91 days = 13 weeks; 4 × 91 = 364 days = 52 weeks | MATHEMATICAL, conventional | Arithmetic on a 7-day week. The week is a convention. |
| V7 | 365 = 13² + 14² | MATHEMATICAL | Recomputed. The decomposition inside V2. |
| V8 | lcm(42, 91) = 546 = 6·7·13 | MATHEMATICAL | Recomputed. |

**V1 is the strongest result here, and it is structural.** Because 6 and 7 are consecutive, 13 = 2·7 − 1, and that is exactly the relation that makes a triangular number hexagonal. So 91 being both the 13th triangle and the 7th hexagon is **forced**, not lucky. General form: for consecutive a, a+1, T(2a+1) = H(a+1).

V5 is included because it is *not* a finding: it is true of every pair. It is recorded so that no later reader mistakes algebraic identity for structure.

## 3. Geometric structures

### 3.1 The regular polygons

| n | Interior | Exterior | Diagonals | Shortest diagonal ÷ side | Exact | Chord lengths | Symmetry |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 120° | 60° | 9 | 1.732051 | √3 | 3 | D₆, order 12 |
| 7 | 128.571429° | 51.428571° | 14 | 1.801938 | 2cos(π/7) | 3 | D₇, order 14 |
| 13 | 152.307692° | 27.692308° | 65 | 1.941884 | 2cos(π/13) | 6 | D₁₃, order 26 |
| 42 | 171.428571° | 8.571429° | 819 | 1.994408 | 2cos(π/42) | 21 | D₄₂, order 84 |
| 91 | 176.043956° | 3.956044° | 4004 | 1.998808 | 2cos(π/91) | 45 | D₉₁, order 182 |
| 365 | 179.013699° | 0.986301° | 66065 | 1.999926 | 2cos(π/365) | 182 | D₃₆₅, order 730 |

All values recomputed. The ratio is `sin(2π/n)/sin(π/n) = 2cos(π/n)`. **Class: every row is MATHEMATICAL.**

Two cautions. As n grows the polygon approaches the circle: 91 and 365 sides look like a circle at small scale, though at large scale the 91-gon's sides remain visible, its exterior angle being nearly 4°. And the chord ratios for 7 and 13 are neither rational multiples of √5 nor φ (§4.3).

### 3.2 Figurate arrangements, and what each actually draws

| Number | Arrangement | Class |
| --- | --- | --- |
| 6 | Triangle of side 3; hexagon of side 2 | MATHEMATICAL |
| 7 | Centre plus one ring of six: the 2nd centred hexagon | MATHEMATICAL |
| 13 | Hexagram: 12 points plus a centre, the 2nd star number | MATHEMATICAL |
| 13 | 3rd centred square: 4·3 + 1 | MATHEMATICAL |
| 42 | A 6-by-7 rectangle: 42 cells in a grid | MATHEMATICAL |
| 91 | Hexagon of side 7: 7(2·7 − 1) dots | MATHEMATICAL |
| 91 | Triangle of side 13: 13·14/2 dots | MATHEMATICAL |
| 91 | 6th centred hexagon: 3·6·5 + 1 | MATHEMATICAL |
| 365 | 14th centred square: 1 + 4(1 + … + 13) = 13² + 14² | MATHEMATICAL |
| 365 | 8th centred 13-gon: (13·64 − 104 + 2)/2 | MATHEMATICAL |

Confirmed against OEIS A001844, which lists 365 and gives the sum-of-two-consecutive-squares reading. **Class: every row is MATHEMATICAL.**

Three readings are load-bearing:

- **91 has three exact readings** — hexagon of side 7, triangle of side 13, centred hexagon. Same count, different drawings. They are not interchangeable: the dot patterns carry different symmetries (D₆ for the hexagon, D₃ for the triangle, D₆ for the centred hexagon), and a reader of a diagram sees the figure, not the number.
- **365 has two exact centred readings.** First, the centred square: a centre dot, then 13 rings, ring k holding 4k dots, so 365 = 1 + 4(1 + … + 13) = 1 + 4·91 = 13² + 14². Second, the 8th centred 13-gon. The first is what the stated arithmetic produces; the second is an independent arithmetic fact. Neither is a meaning.
- **42 has no non-degenerate filled regular-polygon reading.** It is a rectangle, 6 by 7. It is not triangular (T(8) = 36, T(9) = 45) and not hexagonal (H(4) = 28, H(5) = 45).

## 4. Construction and symmetry

### 4.1 Compass and straightedge

**Gauss–Wantzel (theorem):** a regular n-gon is constructible with compass and straightedge if and only if n = 2^k times a product of **distinct** Fermat primes (3, 5, 17, 257, 65537). Opened and read by Atlas: Wikipedia, *Constructible polygon*, which states the rule, credits Wantzel 1837 for necessity, and lists 7, 13, 42 and 91 among the non-constructible values.

| n | Factorisation | Verdict | Reason | Class |
| --- | --- | --- | --- | --- |
| 3 | 3 | Constructible | 3 is a Fermat prime | MATHEMATICAL |
| 5 | 5 | Constructible | 5 is a Fermat prime | MATHEMATICAL |
| 6 | 2 · 3 | Constructible | 2¹ × one Fermat prime | MATHEMATICAL |
| 12 | 2² · 3 | Constructible | bisect the hexagon | MATHEMATICAL |
| 7 | 7 | **Not** | 7 − 1 = 6 is not a power of 2; 2cos(π/7) has degree 3 | MATHEMATICAL |
| 13 | 13 | **Not** | 13 − 1 = 12 is not a power of 2 | MATHEMATICAL |
| 42 | 2 · 3 · 7 | **Not** | contains the non-Fermat prime 7 | MATHEMATICAL |
| 91 | 7 · 13 | **Not** | contains 7 and 13 | MATHEMATICAL |
| 365 | 5 · 73 | **Not** | 73 is prime but not Fermat (73 − 1 = 72) | MATHEMATICAL |

**Consequence for any later diagram.** A heptagon or 13-gon drawn with compass and straightedge is approximate. Exact construction needs another instrument: an angle trisector covers some polygons (the Pierpont condition), a marked straightedge or neusis covers others. A diagram claiming an exact 7-gon or 13-gon must say which method it used. The 7-gon has no exact compass-and-straightedge construction at all.

### 4.2 Star polygons

A star {n/k} is true when gcd(k,n) = 1 and 1 < k < n/2. Each carries dihedral symmetry Dₙ, order 2n.

| n | k values | True stars | Class |
| --- | --- | --- | --- |
| 6 | none | **0** | MATHEMATICAL |
| 7 | 2, 3 | 2 | MATHEMATICAL |
| 13 | 2, 3, 4, 5, 6 | 5 | MATHEMATICAL |

**{6/2} is not a star polygon.** It is a compound of two equilateral triangles, the hexagram. Worth stating plainly, because the hexagram is the most-used "six" figure in symbolic traditions and it is a compound, not a 6-point star.

### 4.3 The golden ratio, and where it is not

φ = (1 + √5)/2 = 1.618034.

| Figure | φ exact here? | Basis | Class |
| --- | --- | --- | --- |
| Regular pentagon | **Yes** | diagonal ÷ side = 2cos 36° = φ | MATHEMATICAL |
| Regular decagon | **Yes** | circumradius ÷ side = φ | MATHEMATICAL |
| Regular hexagon | **No** | chord ratios are 2cos(kπ/6) ∈ {0, 1, √3, 2}; √3 is not in ℚ(√5) | MATHEMATICAL |
| Regular heptagon | **No** | 2cos(π/7) = 1.801938 has minimal polynomial x³ − x² − 2x + 1, degree 3. An odd-degree extension has no quadratic subfield, so φ cannot lie in it. | MATHEMATICAL |
| Regular 13-gon | **No** | 2cos(π/13) = 1.941884 has degree 6, with quadratic subfield ℚ(√13), not ℚ(√5) | MATHEMATICAL |

This is the clearest negative result in the package. **No golden-ratio claim about 6, 7 or 13, or about the hexagon, heptagon or 13-gon, can be exactly true.** A near-miss can always be found by looking long enough; exactness is a different claim, and it fails here.

### 4.4 Tiling

A regular n-gon tiles the plane only if k·θ = 360° for whole k, giving k = 2n/(n−2).

| n | Interior | k = 2n/(n−2) | Tiles? | Class |
| --- | --- | --- | --- | --- |
| 3 | 60° | 6 | Yes | MATHEMATICAL |
| 4 | 90° | 4 | Yes | MATHEMATICAL |
| 6 | 120° | 3 | **Yes** | MATHEMATICAL |
| 5 | 108° | 3.333333 | No | MATHEMATICAL |
| 7 | 128.571429° | 2.8 | **No** | MATHEMATICAL |
| 13 | 152.307692° | 2.363636 | **No** | MATHEMATICAL |
| 42 | 171.428571° | 2.1 | No | MATHEMATICAL |

Only the triangle, square and hexagon tile regularly. Of the six numbers, only 6 has a regular tiling.

## 5. Verified connections

| # | Connection | Why it holds | Class |
| --- | --- | --- | --- |
| 1 | 91 is the 13th triangle and the 7th hexagon, because 13 = 2·7 − 1, because 6 and 7 are consecutive | T(2n−1) = H(n) | MATHEMATICAL |
| 2 | 365 = 4·91 + 1 is exactly a centred square, the 14th, because 91 is triangular | 4·T(n)+1 = 2n(n+1)+1 | MATHEMATICAL |
| 3 | 42 = 6·7 is exactly a 6-by-7 grid, and pronic | 42 = 2·T(6) | MATHEMATICAL |
| 4 | 365 = 1 + 4(1+…+13) = 13² + 14², the ring count and the two-square sum | centred square = 4·T(n)+1 = n²+(n+1)² | MATHEMATICAL |
| 5 | 42 and 91 share only the factor 7; their lcm is 6·7·13 | factorisation | MATHEMATICAL |
| 6 | 91 has three exact figurate readings | T(13) = H(7) = C(6,6) | MATHEMATICAL |
| 7 | 91 days is 13 weeks; 4 × 91 is exactly 52 weeks | 7-day week | MATHEMATICAL, conventional |
| 8 | 7 is the 2nd centred hexagon (1+6); 13 is the 2nd star (12+1) | C(6,2) = 7; star(2) = 13 | MATHEMATICAL |

The chain behaves as one structure in this record: items 1, 2 and 4 follow from each other and from the consecutiveness of 6 and 7. Item 3 stands beside them, not inside them. That is a statement about the arithmetic, not about significance.

## 6. Unverified or speculative connections

Each entry says what was claimed, why it is not accepted here, and what would settle it. **None of these is used anywhere in this record.**

| # | Claim | Class | Status | Why | What would settle it |
| --- | --- | --- | --- | --- | --- |
| U1 | The hexagon, heptagon or 13-gon encodes φ | MATHEMATICAL | **Refuted** | Field degrees 2, 3 and 6 over ℚ; φ has degree 2 and its own field. Exact equality is impossible. | Nothing: false as stated. An *approximate* resemblance is a different, weaker claim and must say so. |
| U2 | The 13-gon corresponds to the 13 principalities | INFERRED | **Not established** | A count equals a count; that is all. The 13-gon is not constructible either, so any figure of it is approximate. | A statement by the architect that the correspondence is intended, plus a definition of "corresponds". |
| U3 | The 42 intersections form a star or hexagram | INFERRED | **Not established, and unlikely** | 42 is not a star number and not hexagonal. {6/2} is a compound of two triangles, with 6 outer points, not 42. | A specific construction, drawn and counted. |
| U4 | 91 and 365 are calendar keys | INFERRED | **Not established** | 91 = 13 weeks and 365 days are conventional counts. The arithmetic is exact; the meaning is a convention. | An architectural statement, not a mathematical one. |
| U5 | A heptagon can be drawn exactly with compass and straightedge | MATHEMATICAL | **Refuted** | Wantzel's necessity proof. | Nothing: false. It can be approximated, and some non-compass constructions exist. |
| U6 | These six numbers are unusually rich in figurate properties | RESEARCH FINDING | **Not accepted** | The triviality rule (§1.3) makes low-index matches automatic. 42's polygonal match and 365's pentagonal match are residue artefacts. | A stated search over a defined family space, with trivial indices excluded in advance. Not done here. |
| U7 | 365.2422 is "365 and a quarter" | MATHEMATICAL | **Refuted** | 0.2422 is not 0.25. The Julian year drifts by about 11 minutes a year; the Gregorian mean is 365.2425. | Nothing. |
| U8 | 7 and 13 are special because they are prime | INFERRED | **Not established** | 7 and 13 are prime; so are 5, 11, 17, 19 and infinitely many others. Primality alone distinguishes nothing. | A property that singles them out. In this set, 7 is the centred hexagon and the index of the hexagon giving 91; 13 is 2·7 − 1 and the index of the triangle giving 91. |

Two honest notes. This column is longer than the verified column, which is the normal state of a first research pass. And nothing in it is *needed* by the architecture as it stands: the verified column already supports every figure the record presently uses.

## 7. Implications for NA-01

**Everything here is INFERRED. Nothing is a decision, a definition or a meaning.** The conceptual mapping stays with Shane Marshall, with Axiom's integration.

### 7.1 What the mathematics constrains

1. **The chain cannot be treated as four independent facts.** Because 6 and 7 are consecutive, 13 = 2·7 − 1, so 91 = T(13) = H(7) is forced. A later statement that separates "6 + 7 = 13" from "7 × 13 = 91" describes one relation twice.
2. **The "+1" in 365 has an exact reading.** 4·91 + 1 is the centred square formula with n = 14: a centre dot plus 13 rings, ring k holding 4k. The same figure is 13² + 14².
3. **91 has three exact figures, and a choice must be made between them.** Hexagon side 7, triangle side 13, centred hexagon. Same count, different symmetries, different diagrams.
4. **42 has no non-degenerate filled regular-polygon figure.** Its only exact arrangement in the standard families is a 6-by-7 grid.
5. **7 and 13 cannot be drawn exactly with compass and straightedge.** Any geometric claim about the heptagon or 13-gon rests on an approximation or on another construction method, and must say which.
6. **No golden-ratio content exists in 6, 7 or 13.** φ belongs to the pentagon and decagon. A claim involving φ needs those figures, not these.
7. **Of the six numbers, only 6 tiles the plane.** A tiling argument can use the hexagon; it cannot use the heptagon or the 13-gon.

### 7.2 What the mathematics cannot supply

- It cannot say what 91 or 365 **mean**. The arithmetic is complete without them, and no equation assigns a role.
- It cannot fill a cell of the 42-intersection matrix. A cell pairs a process with a dimension; neither group of names exists.
- It cannot define, order or name the principalities. Counts are not definitions.
- It cannot establish that any relation is *why* the architecture uses these numbers. That is a statement about intention, and only its author can make it.

### 7.3 Questions left open for Axiom

Questions, not proposals. Atlas does not answer them.

1. Is 91 used as a **count**, a **shape**, or neither? If a shape, which of the three exact readings?
2. Is 365 a count of days, the centred square, or a round number for the year? Those are three different objects.
3. Is 42 a grid in the architecture, or only an arithmetic product? The grid is the only exact figure available.
4. Does the architecture want the 7↔13 relation as arithmetic (13 = 2·7 − 1) or as counting (a triangular array of 13 dots per side holds the same number as a hexagonal array of 7 dots per side)? Both are true, and the second is about counts, not lengths.
5. If the reference ever includes diagrams, are approximate figures of the heptagon and 13-gon acceptable, and how will the approximation be marked?

## 8. Sources and verification record

### 8.1 Sources

| Source | Used for | Opened by Atlas |
| --- | --- | --- |
| Wikipedia, *Constructible polygon*, https://en.wikipedia.org/wiki/Constructible_polygon | Gauss–Wantzel rule; non-constructibility of 7, 13, 42, 91 | **Yes.** States the rule, credits Wantzel 1837, lists 7, 13, 42 and 91 as non-constructible. |
| OEIS A001844, https://oeis.org/A001844 | Centred squares; "sums of two consecutive squares" | **Yes.** Contains 1, 5, 13, 25, 41, …, 365 and gives the reading used in V2 and V7. |
| OEIS A000217 (triangular), A000384 (hexagonal), A003215 (centred hexagonal), A003154 (star), A002378 (pronic), A000108 (Catalan), A054377 (primary pseudoperfect) | Sequence identity | No. Identities verified by formula and computation. A-numbers supplied by the specialists, recorded not asserted. |
| MathWorld, *Constructible Polygon*, https://mathworld.wolfram.com/ConstructiblePolygon.html | Cross-check on Gauss–Wantzel | No. |
| Wikipedia, *Golden ratio*; MathWorld, *Regular Decagon* | Pentagon and decagon relation to φ | No. The field-degree argument is standard and was checked against theory. |
| NASA GSFC, *Calendars*; USNO, *Leap Years*; IERS, *Useful constants* | Tropical year value | No. Values reported by Ada. The Gregorian 146097/400 was recomputed. |

### 8.2 What was recomputed

A script recomputed the arithmetic and geometry below. Three statements are arguments rather than script output, and they are named: the Julian drift (a subtraction), the D₃ symmetry of the dot triangle (a reading of the figure), and the ring description of 365 (an interpretation of the centred-square formula).

Checks: the four identities; six factorisations and primality; squarefreeness of all six; four gcd/lcm pairs; a figurate search over sides 3–40 and indices 1–30 with the centred, pronic and star families; ten named properties, including exact fraction work for 42; eight algebraic identities; six polygon rows (angles, diagonals, chord ratios, symmetry orders); nine constructibility verdicts; three star counts; seven tiling ratios; five golden-ratio comparisons; three year values. Every value in this record was recomputed and matches.

### 8.3 Discrepancies found between the specialist reports and this record

| # | Who | What was said | What is correct | Class |
| --- | --- | --- | --- | --- |
| 1 | Hypatia | "7 is the 2nd hexagonal number, H₂ = 7" | The 2nd hexagonal number is 6. 7 is the 2nd **centred** hexagonal number, a different sequence. | RESEARCH FINDING |
| 2 | Ada | Relation R3 was written and then partly restated in the same cell, leaving an unclear line | Restated cleanly as V4: 91 = 42 + 7² = 7(6+7) | RESEARCH FINDING |
| 3 | Hypatia | 42 and 365 were given polygonal memberships with no triviality warning | Only Hypatia omitted the warning. Ada flagged both as forced by a residue rule, and her caution is the basis of §1.3. | RESEARCH FINDING |
| 4 | Norma | The draft gave 365 "one exact regular reading" and put C(13,8) in the trivial column | 365 has two centred readings, and C(13,8) is not forced, so it is not trivial. Both corrected. | RESEARCH FINDING |
| 5 | Norma | The draft's chord-length cell for n = 6 read "2 (side, √3, diameter 2)" | Three distinct chord lengths: side, √3, diameter. Corrected to 3. | RESEARCH FINDING |

Neither specialist's error reached a conclusion in this record. Norma's five findings were corrected before this file was committed. No mathematical fact here is attributed to Shane Marshall as a discovery; his authorship is of the propositions in §1.1 and of the architecture itself.

### 8.4 Limits of this record

1. **No proof assistant was used.** Theorems are standard results plus exact computation, not machine-checked proofs.
2. **Not every cited page was opened.** §8.1 says which were.
3. **The tropical year value changes slowly** and was not independently re-measured.
4. **No aesthetic or symbolic judgement is offered.** Where such a claim exists in the field, it is in §6 and left unresolved.
5. **The 42 intersections, the 13 principalities, the 6 processes, the 7 dimensions and the 4 transformations are untouched.** This record supplies arithmetic and geometry for later use. It supplies no meaning.
6. **The search was bounded.** Sides 3–40, indices 1–30. A wider search finds more matches; §1.3 explains why more matches would not mean more structure.
