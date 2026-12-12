# NA-01 relationship architecture

| Field | Value |
| --- | --- |
| Kind | Research record. A formal description of relations among numbers. Not a chapter, not a definition. |
| Scope | The seven nodes 6, 7, 13, 42, 91, 365 and 4, and every verified relation between them. |
| Status | Research, not approved. The final section is a decision brief for Shane Marshall. |
| Branch | `framework/unintentional-consequences`. Not merged. `main` untouched. |
| Date | 12 December 2026. |
| Depends on | `research/numerical-geometry-foundations.md`, which is preserved unchanged. |
| Who did what | Atlas analysed, verified and wrote this file. Ada checked the arithmetic and the dependency claims. Hypatia checked the geometric correspondences. Norma audited this record; her findings and their corrections are in §6.4. |
| What it does not do | It assigns no meaning. It does not decide what 91 or 365 are for. It fills no matrix cell. It does not treat a shared count as a correspondence. |

## Classification key

The six classes are the same as in the research package, so that the two records read together.

| Class | Meaning |
| --- | --- |
| **ORIGINATED** | A proposition stated by Shane Marshall. Quoted, never strengthened. |
| **INFERRED** | A conclusion drawn here from verified material. Not stated by the architect. |
| **MATHEMATICAL** | An established fact, theorem or computation, with no architecture content. |
| **METAPHYSICAL** | A claim about meaning, symbolism or significance. **None is made here.** |
| **UNRESOLVED SOURCE** | A claim whose source or derivation could not be verified. |
| **RESEARCH FINDING** | A result about the state of the research: method, discrepancy, correction. |

A relation can be MATHEMATICAL and still be useless to NA-01. Class says what kind of claim it is, not how much it matters. Every claim of fact below carries one class. Tables that record status rather than class say so in their own heading.

## 1. The nodes

| Node | Role in the architecture as recorded | Architecture element? | Named in a held record? | Position in the graph |
| --- | --- | --- | --- | --- |
| **6** | Six foundational processes | Yes | Yes | Primitive under R1. Derived under R3 (§4.6). |
| **7** | Seven foundational dimensions | Yes | Yes | Primitive under R1. Derives 6, 13, 42. |
| **13** | Thirteen principalities | Yes | Yes | **Both named and derived**: 13 = 6 + 7. |
| **42** | Forty-two intersections | Yes | Yes | Derived: 42 = 6 × 7. |
| **4** | Four transformations | Yes | Yes | Primitive under R1. Derived only if 1 is a free constant. |
| **91** | Not an architecture element | No | **Yes**, as a held arithmetic statement | Derived: 7 × 13. Also a figurate double-index node. |
| **365** | Not an architecture element | No | **Yes**, as a held arithmetic statement | Derived: 4 × 91 + 1. Also a centred-square node. |

`framework/foundational-numbers.md` already holds the architect's own wording for the last two: 91 is "The relationship between seven and thirteen, expressed as 7 x 13", and 365 is "The fourfold relationship of 91 with an additional unit: 91 x 4 + 1". That record also leaves open "whether 91 and 365 belong to the architecture now, or are held for a later stage". So they are **described**, and they are **not elements**. The difference matters: a description is not a role.

Four observations from the table, all INFERRED and all relevant to §5:

1. **Four nodes are architecture elements** (6, 7, 13, 4) and **three are derived values** (42, 91, 365).
2. **13 is the only node that is both an element and a derived value.** That makes it the structural junction: a count the architecture chose, and a count arithmetic produces from 6 and 7.
3. **91 and 365 are held, described, and not placed.** Their status is already an open question in `foundational-numbers.md`. This record does not close it.
4. **42 is an element and a derived value too**, but its derivation uses only the two counts the architecture already names, with no figurate layer.

## 2. Relationships, by category

Every row states the equation, the inputs, the derived value, whether the relation reverses, its type, its proof, and its class.

### A. Arithmetic relationships

| # | Equation | Inputs → derived | Reversible? | Type | Proof or source | Class |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | 6 = 7 − 1 | 7 → 6 | Yes, 7 = 6 + 1 | Identity | Arithmetic | MATHEMATICAL |
| A2 | 13 = 6 + 7 | 6, 7 → 13 | Yes, 6 = 13 − 7 | Identity | Arithmetic | MATHEMATICAL |
| A3 | 13 = 2·7 − 1 | 7 → 13 | Yes | Restatement of A1 with A2 | Substitute 6 = 7 − 1 | MATHEMATICAL |
| A4 | 42 = 6 × 7 | 6, 7 → 42 | Only by division, and only if the divisor is known | Identity | Arithmetic | MATHEMATICAL |
| A5 | 42 = 2 × 3 × 7 | 6, 7 → 42 | Yes | Factorisation, follows from A4 | 6 = 2 × 3 | MATHEMATICAL |
| A6 | 91 = 7 × 13 | 7, 13 → 91 | Only by division | Identity | Arithmetic | MATHEMATICAL |
| A7 | 91 = 42 + 7² | 42, 7 → 91 | Yes | Restatement of A6 | 6·7 + 7·7 = 7(6+7) | MATHEMATICAL |
| A8 | 365 = 4 × 91 + 1 | 4, 91 → 365 | Arithmetically yes: 4 = (365 − 1)/91 | Identity | Arithmetic | MATHEMATICAL |
| A9 | 365 = 5 × 73 | none → 365 | — | Factorisation | Arithmetic | MATHEMATICAL |
| A10 | gcd(42, 91) = 7; lcm = 546 = 6·7·13 | 42, 91 → 7, 546 | — | Derived | A4, A6 | MATHEMATICAL |
| A11 | 4 is primitive under the stated rules | — | — | Negative result | No stated relation produces 4. See §4.6. | MATHEMATICAL |

### B. Figurate relationships

| # | Equation | Inputs → derived | Reversible? | Type | Proof or source | Class |
| --- | --- | --- | --- | --- | --- | --- |
| B1 | 6 = T(3) | index 3 → 6 | Yes, index unique | Figurate identity | T(3) = 6 | MATHEMATICAL |
| B2 | 42 = P(6) = 2·T(6) | index 6 → 42 | Yes, index unique | Figurate identity | P(6) = 6·7 | MATHEMATICAL |
| B3 | 91 = T(13) = H(7) | 13 → 91 and 7 → 91 | Yes, **both** indices unique | Theorem | T(2n−1) = H(n), so 13 = 2·7 − 1 | MATHEMATICAL |
| B4 | 365 = 1 + 4·T(13) = C₄(14) | 13 → 365 | Yes, index unique | Centred-polygonal identity | Cₛ(n) = 1 + s·T(n−1) | MATHEMATICAL |
| B5 | 365 = 1 + 13·T(7) = C₁₃(8) | 7 → 365 | Yes, index unique | Centred-polygonal identity, independent of B4 | C₁₃(8) = 1 + 13·28 | MATHEMATICAL |
| B6 | 7 = C₆(2) = 1 + 6·T(1) | — | Yes | Centred-polygonal identity | 1 + 6 = 7 | MATHEMATICAL |
| B7 | 13 = star(2); 13 = C₄(3) | — | Yes | Figurate identities | 6·2·1 + 1 = 13; 1 + 4·3 = 13 | MATHEMATICAL |
| B8 | 91 = C₆(6); also C₉(5) and C₁₅(4) | — | Yes | Centred-polygonal identities | See the divisor mechanism, §4.4 | MATHEMATICAL |
| B9 | 365 = 10² + 11² + 12² | — | — | Sum of consecutive squares | Arithmetic | MATHEMATICAL |

**B3 is the bridge, and it is a theorem.** 91 is the only node where two different figurate functions invert with two different indices, 13 and 7. Both inverses are unique because both functions are strictly increasing. So the pair (13, 7) is recoverable from 91 and from nothing else in this graph.

**B4 and B5 are not the same fact.** B4 is the ring construction around the triangle 91. B5 is a ring construction around the triangle 28, with 13 sides. They agree only because 4·91 = 13·28 = 364, which holds because 91 = 13·7 and 28 = 4·7. That is arithmetic agreement, not one structure.

### C. Geometric relationships

| # | Statement | Inputs → consequence | Type | Proof or source | Class |
| --- | --- | --- | --- | --- | --- |
| C1 | A centred s-gon is one centre plus s copies of T(n−1): Cₛ(n) = 1 + s·T(n−1) | s, n → count | Theorem | Verified for s = 3…12, n = 1…12 | MATHEMATICAL |
| C2 | In C1 the coefficient **is** the side count and the **1** is the centre | figure → 4 and 1 | Theorem | A centred polygon has one centre and s sides. Neither is free. | MATHEMATICAL |
| C3 | 365 drawn as a centred square: cut along both diagonals, giving four triangles of 91 dots plus one centre | 4, 91 → 365 | Construction | Each quarter holds T(13) = 91 | MATHEMATICAL |
| C4 | 91 drawn as a triangle has 13 rows and symmetry D₃; drawn as a hexagon it has 7 dots per side and symmetry D₆ | 91 → two figures | Computed | No rotation or reflection maps one dot set onto the other | MATHEMATICAL |
| C5 | 365 drawn as a centred 13-gon has 7 rings of 13j dots | 7, 13 → 365 | Construction | 1 + 13·T(7) = 365 | MATHEMATICAL |
| C6 | Of the nodes, only 6 and 4 tile the plane (hexagon, square); 7, 13, 42, 91 and 365 do not | node → tiling | Computed | k = 2n/(n−2) is a whole number only at n = 3, 4, 6 | MATHEMATICAL |
| C7 | Only 4 and 6 are compass-and-straightedge constructible; 7, 13, 42, 91, 365 are not | node → constructible | Theorem | Gauss–Wantzel, with Fermat primes 3, 5, 17, 257, 65537 | MATHEMATICAL |
| C8 | 42 has no triangular, square, hexagonal or centred figure. Nearest: 41 (centred square), 43 (centred 7-gon), 45 (triangular and hexagonal). Its only solid figurate reading is pronic, P(6) = 42 (B2). | 42 → no filled polygon | Computed | Checked across the standard families | MATHEMATICAL |
| C9 | 42 has **ring** readings: a hexagonal ring of 8 dots per side (6·7) and a heptagonal ring of 7 dots per side (7·6) | 42 → two perimeters | Computed | Ring with k dots per side holds n(k−1) | MATHEMATICAL |
| C10 | The 6×7 grid has point symmetry only, D₂ of order 4 | 42 → D₂ | Computed | A 6×7 rectangle is not a square | MATHEMATICAL |

C9 is a caution, not a discovery: a ring counts **boundary** dots, so 42 as a hexagonal ring is not "the 42nd figurate number" of anything. The distinction matters, because a later reader could confuse the two kinds of claim.

### D. Calendar relationships

| # | Statement | Exactness | Type | Class |
| --- | --- | --- | --- | --- |
| D1 | 91 days = 13 weeks | Exact, by the definition of a week | Convention plus arithmetic | MATHEMATICAL, conventional |
| D2 | 364 days = 52 weeks = 4 × 91 | Exact | Convention plus arithmetic | MATHEMATICAL, conventional |
| D3 | 365 days = 52 weeks + 1 day | Exact, as a count of days | Convention | MATHEMATICAL, conventional |
| D4 | Gregorian mean year = 146097/400 = 365.2425 days | Exact, by the calendar rule | Definition | MATHEMATICAL |
| D5 | Tropical year ≈ 365.2422 days, decreasing slowly | **Approximate** and time-dependent | Measurement | MATHEMATICAL, approximate |
| D6 | 365 is not the length of the year | The year is longer, by about 0.2422 day | Negative result | MATHEMATICAL |

The calendar layer must not be read as an explanation of A8. The year is 365 days because a civil calendar rounds; the quarter is 13 weeks because 91 is 13×7. The two facts meet only in the coincidence that 4 quarters plus a leftover day is close to a year. **"91 × 4 + 1" is not how the calendar derives its year, and the calendar is not how the arithmetic derives 365.**

### E. Structural relationships: candidates and open questions

These are the relations that could matter to NA-01. **None is established.** Every one is INFERRED and marked "not established", because a shared count is not a correspondence.

| # | Candidate | Evidence for | Evidence against | Class |
| --- | --- | --- | --- | --- |
| E1 | The node 6 corresponds to the six processes | The count matches | No record states it. A count is not a correspondence. | INFERRED, not established |
| E2 | 7 corresponds to dimensions | Count matches; 7 is the strongest generator of the set | Same | INFERRED, not established |
| E3 | 13 corresponds to principalities | Count matches, and 13 = 6 + 7 gives the arithmetic bridge | Same. Also 13 is not constructible, so no exact figure exists. | INFERRED, not established |
| E4 | 42 corresponds to intersections | Count matches, and 42 = 6×7 matches the registry's process-by-dimension cell format (C-07) | The cell format is a filing decision, not a claim about 42's meaning | INFERRED, not established |
| E5 | 4 corresponds to transformations | Count matches. In C2 the 4 is forced by the square. | If the figure forces the 4, reading it as "four transformations" describes squares, not the architecture | INFERRED, not established |
| E6 | 91 has a role, shown by B3 | 91 is the only double-index node. It joins 7 and 13 by theorem. It is described in `foundational-numbers.md` as the relationship between 7 and 13. | No element, cell or list uses it, and its status is explicitly open in that record. | INFERRED, not established |
| E7 | 365 has a role, shown by B4 | 365 is an exact centred square built from 4 copies of the 91-triangle plus a centre, and is described in `foundational-numbers.md` as the fourfold relationship of 91 with an additional unit | No element uses it, and B5 gives a second, unrelated reading. | INFERRED, not established |
| E8 | The bridge between 7 and 13 is real and mathematical | B3 is a theorem, not a coincidence: it follows from 6 = 7 − 1 | It links **counts**. It does not link the seven dimensions to the thirteen principalities as elements. | INFERRED, established as mathematics; unestablished as architecture |

E8 is the sharpest statement this record can make. The mathematics gives a theorem that ties the numbers 7 and 13 together. It does not, and cannot, say that therefore the seven dimensions and the thirteen principalities are related. That step is the architect's, and it is not taken here.

## 3. The four and the one

The equation 91 × 4 + 1 = 365 contains a four and a one. This section states what each term is mathematically, and what remains open.

### 3.1 What the four is

| Claim | Status | Evidence |
| --- | --- | --- |
| 4 is the side count of the figure in C3 | **Established** | In Cₛ(n) = 1 + s·T(n−1), the coefficient is s, the number of sides. A centred square has four. |
| 4 is forced, not chosen | **Established** | Changing 4 to 5 gives a centred pentagon, a different figure. A square ring with a fivefold coefficient is not a square. |
| 4 is primitive under the four stated relations | **Established** | No stated relation produces 4 (A11). |
| 4 is trivial if 1 is a free constant | **Established** | 4 = 1 + 1 + 1 + 1. This is why §4.6 has no unique answer. |
| 4 is not needed to reach 365 | **Established** | 365 = 13² + 14² = (6+7)² + (2·7)². The 4 appears only in the ring reading. |
| 4 means the four transformations | **Not established** | No record states it. See §5, Q4. |

### 3.2 What the one is

The "+1" has three different mathematical roles, and they must not be merged:

1. **The centre dot.** In C3 the 1 is the single dot at the centre of the square. This is the role C2 establishes.
2. **The increment of the side.** In 13² + 14² the same 1 is the step from 13 to 14: the ring turns a 13-triangle into a 14-sided square. Verified: 14 = 13 + 1 = 2·7.
3. **The leftover day.** In D3 the 1 is the day left over after 52 weeks. It is a calendar remainder, not a centre.

These are one symbol with three roles. A statement about "the one" in the architecture must say which role it means, or it is not a statement.

### 3.3 What is established overall

- The ring form 4·91 + 1 is a **construction identity** for a centred square, not a numerical coincidence (C1, C3).
- The 4 and the 1 inside that construction are **determined by the figure**.
- The value 365 does **not** depend on the 4. It depends on 13 and 7 through B4, or on 13 alone through 13² + 14².
- Nothing connects the 4 to the four transformations, or the 1 to any principality, except a shared count.

## 4. Dependency structure

### 4.1 The derivation graph

Edges point from input to derived value. Each edge names the relation that carries it.

```text
7 ──A1──▶ 6
7 ──A3──▶ 13        (13 = 2·7 − 1, by A1 with A2; same edge as 7 → 6 → 13)
6, 7 ──A2, A4──▶ 13, 42
6, 7 ──A4──▶ 42
7, 13 ──A6──▶ 91
4, 91 ──A8──▶ 365
```

Read plainly: 7 gives 6; 6 and 7 give 13 and 42; 7 and 13 give 91; 4 and 91 give 365. A3 is not a second route from 7 to 13 — it is A1 and A2 written as one line, and is shown that way. **B3 is not an edge.** It is a property of the value 91: it can be read as the 13th triangle or as the 7th hexagon. A property is not a derivation, and this record does not draw it as one.

### 4.2 Reversibility

| Relation | Reverses? | What reversal loses |
| --- | --- | --- |
| A1, A2, A3, A7 | Yes, exactly | Nothing |
| A4, A6 | Only by division, and only if the divisor is known | The **role** of the inputs: from 42 alone you cannot tell which factor was "processes" and which was "dimensions" |
| A8 | Arithmetically, as 4 = (365−1)/91 | The direction of explanation: 4 is not derived from 365 in the architecture's own order |
| B1, B2, B3, B4, B5, B6, B7, B8 | Yes: each figurate function is strictly increasing, so each index is unique | Nothing. Verified for n = 1…200. |

**B3 is the only place in the graph where one value inverts through two different functions.** That is what makes 91 the junction between 7 and 13, and it is why the bridge is a theorem rather than a pattern.

### 4.3 Same structure, different representation

| Group | Members | Same structure, or same number? |
| --- | --- | --- |
| 91 | T(13); H(7) | **Same structure.** One count, two figures, and they agree by theorem (T(2n−1) = H(n)). |
| 91 | C₆(6); C₉(5); C₁₅(4) | **Same number.** Further centred readings, all produced by the divisor mechanism (§4.4). The 6th centred hexagon is a third figure with the same count, not a third derivation of the bridge. |
| 365 | C₄(14) = 1 + 4·T(13); 13² + 14² | **Same structure.** Algebraic identity, proved for every n. |
| 365 | C₁₃(8) = 1 + 13·T(7) | **Same number.** Independent ring reading. Agrees only because 4·91 = 13·28. |
| 365 | 10² + 11² + 12² | **Same number.** A different identity, unrelated to the centred square. |
| 42 | 6×7; P(6); the 6×7 grid | **Same structure.** One product, one figure. |
| 42 | Hexagonal ring 8 per side; heptagonal ring 7 per side | **Same number.** Perimeters, not figurate numbers. |

### 4.4 Independent facts, and why multiplicity is not structure

**The divisor mechanism, RESEARCH FINDING.** A value m is a centred s-gon at index n exactly when n(n−1) divides 2(m−1), and then s = 2(m−1)/(n(n−1)). So the number of centred readings of m is a property of the divisors of m−1, not of the architecture.

- For 91: 2·90 = 180, and the valid indices are n = 3, 4, 5, 6 (giving s = 30, 15, 9, 6), plus the degenerate n = 2.
- For 365: 2·364 = 728, and the valid indices are n = 8 and 14 (giving s = 13 and 4), plus n = 2.

So 91 has four centred readings and 365 has two, and neither count means anything. A value with many readings is a value whose predecessor has many divisors.

Facts that are genuinely independent of the rest:

| Fact | Independent of | Why |
| --- | --- | --- |
| 365 = 5 × 73 | everything else | 365 shares no factor with 6, 7, 13, 42 or 91 |
| 365 = C₁₃(8) | 91 and 4 | follows from B5, not from A8 |
| 365 = 10² + 11² + 12² | 91 and 4 | a separate square identity |
| 42 = 2 × 3 × 7 | nothing | it follows from 42 = 6×7 and 6 = 2×3 |
| 91 = C₉(5), C₁₅(4) | 7 and 13 | produced by the divisor mechanism |

### 4.5 Linked only by a shared number

Pairs that share a factor: (6, 42) through 6; (7, 42) and (7, 91) through 7; (13, 91) through 13.

Pairs linked by a relation but **not** by a factor: (91, 365) through A8; (4, 365) through A8; (42, 91) share the factor 7 but no direct relation beyond it.

Pairs that do **not** share a factor: 13 and 42 (13 does not divide 42); 42 and 365 (coprime); 91 and 365 (coprime); 6 and 13 (coprime).

So the graph is not one connected block under arithmetic. It is a chain 6–7–13–91–365 with 42 hanging off 6 and 7, and 4 attached only at 365.

### 4.6 Is there a minimal generating set?

**This question has three answers, and the answer depends on the rule set, not on the numbers.** That is the finding.

| Rule set | Smallest set of primitives | Size | Proof |
| --- | --- | --- | --- |
| R1: the four stated relations only (13 = 6+7, 42 = 6×7, 91 = 7×13, 365 = 4·91+1) | {4, 6, 7} | **3, unique** | All 128 subsets tested. No 2-element subset works: no rule produces 4, 6 or 7, and 13 needs both 6 and 7. |
| R2: addition, multiplication, and the constant 1 | the empty set | **0** | 6 = six ones, 4 = four ones, and the stated relations follow. The question degenerates. |
| R3: addition, multiplication, subtraction, constant 1 | one node, e.g. {7} | **1** | 6 = 7−1, 13 = 2·7−1, 42 = 7²−7, 91 = 2·7²−7, 365 = 8·7²−27. Verified. |

**The answer to "is it six and seven?" is no, and this is demonstrable.** Under the stated relations the minimum is {4, 6, 7}: 42 and 91 come from 6 and 7, but 365 needs the 4, because the only stated route to 365 is A8. Under a richer arithmetic, 365 is reachable without the 4, because 365 = (6+7)² + (2·7)².

So a generating set is not a property of the numbers. It is a property of the operations you permit. **NA-01 must fix the permitted operations before a generating set can be asserted**, and that is a decision for the architect, not a result of this research.

What survives regardless of the rule set is a weaker and more useful statement: **four nodes are architecture elements and three are derived values, and 13 is the only one of the seven that is both.**

## 5. Questions Requiring Principal Architect Approval

Each question gives the evidence, the alternatives and what each alternative would commit the architecture to. **No answer is given here.**

### Q1. What is the role of 91?

**Evidence.** 91 = 7 × 13 exactly, and `foundational-numbers.md` already records the architect's description of it as "the relationship between seven and thirteen, expressed as 7 x 13". It is the only node with two independent figurate indices, 13 and 7, and the two coincide by theorem (B3). It is also 91 days = 13 weeks (D1), and the 6th centred hexagon.

**Alternatives.**

1. **No role.** 91 is an intermediate value in the arithmetic, nothing more. Commits to: the graph is derivational only, and B3 is a curiosity.
2. **A count of days.** 91 is one quarter, 13 weeks. Commits to: a calendar reading, and to explaining why a civil convention belongs in the architecture.
3. **A figure: triangle of side 13.** Commits to: the 13-side figure as a representation, with the consequence that its figure is not compass-constructible (C7).
4. **A figure: hexagon of 7 dots per side.** Commits to: the 7-side figure, and to saying that the 7 counts dots per side, not sides (C4).
5. **A bridge.** 91 is the theorem that joins the 7-count and the 13-count. Commits to: the strongest claim available, namely that the relation between these two structures is mathematical and forced, not analogical.

**What would settle it.** A statement from the architect that 91 is one of these. The mathematics cannot choose.

### Q2. What is the role of 365?

**Evidence.** 365 = 4·91 + 1 exactly, which is a centred square (B4, C3). `foundational-numbers.md` records the architect's description of it as "the fourfold relationship of 91 with an additional unit: 91 x 4 + 1". It is also the 8th centred 13-gon (B5), independent of that reading; 52 weeks + 1 day (D3); and not the year (D6).

**Alternatives.**

1. **A round number for the year.** Commits to: the number as a convenience, with the known error of about a quarter day per year.
2. **A centred square.** Commits to: the ring construction, and to the 4 and 1 being figure-artefacts (C2), not symbols.
3. **A count of days in a year.** Commits to: the calendar reading, with the error stated.
4. **Independent of 91.** Commits to: B5 as the dominant reading, which removes the "4 copies of 91" structure.

**What would settle it.** A statement of what 365 counts. The evidence supports alternatives 1 to 4, and forbids presenting the tropical year as exactly 365.

### Q3. What is the relation between 42 and the six-by-seven structure?

**Evidence.** 42 = 6 × 7 exactly, and it is the only node whose derivation uses both named counts as factors. It is not a filled figurate figure (C8). It has ring readings (C9). The registry already writes a matrix cell as a pair of a process and a dimension (C-07), which is the same shape as 42 = 6 × 7.

**Alternatives.**

1. **42 is the product of the two counts.** Commits to: the intersections being generated by processes × dimensions, which the registry's cell format already assumes.
2. **42 is a grid.** Commits to: a figure with 42 cells, and to the consequence that the grid is not a regular polygon (C10).
3. **42 is independent.** Commits to: dropping the product reading, which would leave the 42-count unexplained in arithmetic terms.

**What would settle it.** Whether the 42 intersections are meant to be pairs of the other two groups. The arithmetic cannot say; the registry's cell format is a filing convention only.

### Q4. What is the significance, if any, of the four and the additional one?

**Evidence.** In the ring construction the 4 is the side count and the 1 is the centre, and both are forced (C2). The value 365 does not need the 4 (13² + 14²). The 1 has three distinct roles (§3.2).

**Alternatives.**

1. **Figure artefacts.** The 4 and 1 are what a centred square must have. Commits to: no symbolic reading, and to the four and the one being unavailable as evidence for anything.
2. **The four transformations and one further unit.** Commits to: a correspondence that no record states, and to explaining why a square's side count should equal a transformations count.
3. **A quartering and a remainder.** 4 quarters of 91 days plus a day. Commits to: the calendar reading of D2 and D3.
4. **Decline to read them.** Commits to: leaving A8 as arithmetic, and postponing the question.

**What would settle it.** An explicit statement of what the 4 and the 1 stand for, or a decision to read neither.

### Q5. Should the numerical architecture be a chain, a graph, a matrix or a layered structure?

**Evidence for each, from this record.**

| Form | Accommodates | Obscures | Evidence in this record |
| --- | --- | --- | --- |
| **Chain** | The linear derivation 7 → 6 → 13 → 42, 91 → 365 | The independent readings (B5, B9), and the fact that 42 hangs off two nodes | §4.1 is a chain plus two branches |
| **Graph** | Every verified relation, including independent ones and the double index of 91 | Priority: a graph shows connection, not importance | §4.5 shows the graph is not one connected block |
| **Matrix** | The 42 intersections, as process-by-dimension cells | The numbers 91 and 365 have no cell, and the matrix has no content yet | The registry's cell format is a matrix, empty |
| **Layered** | Separating arithmetic, figurate, calendar and architectural claims | Nothing structural: layers can hide a bridge that crosses them | B3 crosses arithmetic and figurate layers |

These four are not exclusive in principle. **The evidence narrows the choice to graph or layered, and does not choose between them.** A chain alone is insufficient, because three verified relations (B5, B9, A9) sit outside any chain. A matrix alone is insufficient, because 91 and 365 have no cell. Neither exclusion is a decision for Atlas.

## 6. Verification record

### 6.1 Ada: arithmetic and dependency

| Check | Result |
| --- | --- |
| Minimum under R1, all 128 subsets tested | {4, 6, 7}, size 3, unique. No 2-element subset works. |
| R2 and R3 | Degenerate: 0 and 1. 365 reachable from 6 and 7 as (6+7)² + (2·7)². |
| Reversibility of the figurate functions | All strictly increasing, all inverses unique, verified to n = 200. |
| Independence of the six listed facts | Confirmed, with the divisor mechanism explaining the centred readings. |
| Relations not found elsewhere | 365 = (6+7)² + (2·7)²; every node a polynomial in 7. The 4 is a leaf, not a hub. |

### 6.2 Hypatia: geometry

| Check | Result |
| --- | --- |
| Cₛ(n) = 1 + s·T(n−1) | Theorem, verified s = 3…12, n = 1…12. |
| The 4 and the 1 in the ring | Forced by the figure, not free parameters. |
| 91's figures | Triangle (D₃, 13 rows) and hexagon (D₆, 7 dots per side) are genuinely different figures with the same count. No rigid motion maps one onto the other. |
| 365 as centred 13-gon | Independent of the 91-triangle: different figure, different symmetry, agreement only through 4·91 = 13·28. |
| 42 | No filled figurate figure; two ring readings, at higher symmetry than the 6×7 grid. |

### 6.3 Atlas: independent recomputation

Every value in this record was recomputed: the four identities, the seven factorisations, the gcd and lcm pairs, the thirteen figurate readings, the eight figurate inverses, the divisor mechanism for 91 and 365, the centred-polygon formula for s = 4 and s = 13, the ring counts for 42, the tiling ratios and the constructibility verdicts. No discrepancy with the specialist reports survived except the two wording points in §6.5.

### 6.4 Norma's audit, and the twelve defects it found

Norma audited this file before it was committed. All twelve findings were accepted and corrected here. None was disputed.

| # | Finding | Correction |
| --- | --- | --- |
| 1 | An unescaped pipe in the E4 cell broke the table | Written as "process-by-dimension" |
| 2 | The claim that 91 and 365 are "not named anywhere" was false: `framework/foundational-numbers.md` holds the architect's wording for both | §1 now quotes both lines and distinguishes a description from a role |
| 3 | C8 said 42 has no solid figurate figure, contradicting B2 (42 is pronic) | C8 now says: no filled polygon, pronic is its one solid reading |
| 4 | §4.5 listed (91, 365) as a shared-factor pair and then called them coprime | Moved to a separate line: linked by A8, not by a factor |
| 5 | The §4.1 diagram drew A3 as a second route from 7 to 365, and treated B3 as an edge | Diagram redrawn; the text now states that B3 is a property, not a derivation |
| 6 | §4.3 called C₆(6) the "same structure" while §4.4 treated every centred reading as the divisor mechanism | C₆(6) moved to the "same number" group |
| 7 | §6.3 miscounted the figurate readings (12 for 13) and the inverses (5 for 8) | Corrected to 13 and 8 |
| 8 | E1 read "6 nodes of the graph", which suggests six nodes | Rewritten as "the node 6" |
| 9 | The classification key claimed every finding carries a class, which the status tables do not | Narrowed to every claim of fact |
| 10 | Q5 said the evidence picks nothing, then ruled out chain and matrix | Now says the evidence narrows to graph or layered, and does not choose |
| 11 | The header credited Norma before her check existed | Header points to this section |
| 12 | The node table mixed rule sets: "derived from 7 by subtraction" under R1 | Corrected to R3 |

Her audit also confirmed independently: all 31 equations, the uniqueness of {4, 6, 7} under R1 (all 128 subsets brute-forced), the R3 polynomials, the divisor mechanism for both 91 and 365, the theorem T(2n−1) = H(n) to n = 50, both wording points below, and a clean boundary scan.

### 6.5 Two wording points, recorded here and not back-ported

The research package is preserved unchanged, as instructed. Two points are recorded in this file instead:

1. **The centred-square index depends on the convention.** With C(n) = 2n(n+1) + 1, the value 365 is C(13). With C₄(n) = 1 + 4·T(n−1), it is C₄(14). Both are correct; the index differs. This record uses C₄(14) and says so.
2. **"Hexagon of side 7" is ambiguous.** 91 is the hexagonal number with **7 dots per side**. A *centred* hexagon with 7 dots on its side has 13 rows and 127 dots, not 91. The research package's figure is numerically right; the phrase "dots per side" is the precise one, and is used here.

### 6.6 Limits

1. No proof assistant. Theorems are standard results plus exact computation.
2. The expression search in §4.6 was bounded to the stated rule sets, two- and three-term expressions over {+, −, ×, square}. A wider search finds restatements, not new structure.
3. No diagrams. Every geometric statement is a count, a symmetry order or a construction description.
4. The calendar layer uses conventions, which are not mathematics. They are labelled.
5. **Nothing here assigns meaning.** 91 and 365 remain undescribed as architecture elements, and §5 is a question list, not an answer.
6. `main` untouched, pull request open and unmerged, nothing published.
