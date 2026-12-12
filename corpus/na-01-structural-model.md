# NA-01 structural model

| Field | Value |
| --- | --- |
| Kind | Research record. A proposed representation of the verified numerical relationships. Not a chapter, not a definition. |
| Scope | The seven nodes 6, 7, 13, 42, 91, 365 and 4, the verified edges between them, and the layer structure that keeps edge types apart. |
| Status | **Proposal, revision 3.** Not approved. Recommendation in §7, claim register and questions in §8. |
| Branch | `framework/unintentional-consequences`. Not merged. `main` untouched. |
| Date | 12 December 2026. |
| Depends on | `research/numerical-geometry-foundations.md` and `research/na-01-relationship-architecture.md`, both preserved unchanged. |
| Who did what | Atlas designed and wrote this model. Ada, Hypatia and Norma checked revision 1, and audited revision 2 (`research/na-01-audit-revision-2.md`). Revision 3 applies their twelve findings. |
| What it does not do | It assigns no meaning. It decides nothing about 91, 365, the four or the one. It fills no matrix cell. It puts no candidate correspondence into the verified graph. |
| Revision | 3. Revision 2 overstated 365 as having "one underlying derivation", and mixed two senses of "named". Both are corrected. Revision 1's withdrawn claim is in §4.4. |

## Classification key

Same six classes as the two research records.

| Class | Meaning |
| --- | --- |
| **ORIGINATED** | A proposition stated by Shane Marshall. Quoted, never strengthened. |
| **INFERRED** | A conclusion drawn here from verified material. Not stated by the architect. |
| **MATHEMATICAL** | An established fact, theorem or computation, with no architecture content. |
| **METAPHYSICAL** | A claim about meaning, symbolism or significance. **None is made here.** |
| **UNRESOLVED SOURCE** | A claim whose source or derivation could not be verified. |
| **RESEARCH FINDING** | A result about how the model behaves under test: a rule of method, a failure, a correction. |

## 0. The rules of the model

The model is a formal object, so it needs rules before it needs a picture. These ten rules are the design. Every later table obeys them, and every test in §5 checks one.

| Rule | Statement | Why it exists |
| --- | --- | --- |
| **R1** | **One node per value.** A value appears once, whatever layer reads it. | Five separate graphs would duplicate every shared value and invite double counting. |
| **R2** | **Two node attributes.** `ARCHITECTURE ELEMENT` means the architecture names the value as one of its elements. `NAMED IN A RECORD` means a framework record states the value in the architect's words. A value can be either, both, or neither. | Revision 2 used one column for both facts, and a reader could take "not an element" to mean "no record names it". 91 and 365 are named and are not elements. |
| **R3** | **Only the arithmetic layer may produce a value.** | A figurate reading must never look like a derivation. |
| **R4** | **Representations are drawn undirected and produce nothing.** They say "this value can be drawn as this figure". | A directed arrow of the derivation type would claim the figure produces the number. It does not. |
| **R5** | **Geometric properties are annotations, not derivations.** | Otherwise "13 is not constructible" would become a step in a chain. |
| **R6** | **Calendar relations are conventions, and are annotations.** | A civil week is not a mathematical operation. |
| **R7** | **Candidate correspondences sit outside the graph, in the claim register (§8.1).** They become edges only on the architect's approval. | A candidate drawn as an edge would be indistinguishable from a proved relation. |
| **R8** | **Closure: both ends of every derivation edge are nodes.** An identity that needs a number outside the set is an external identity (§2.5), recorded and not drawn. | Without closure, 5·73 and 10²+11²+12² would flood the graph with paths through unnamed numbers. |
| **R9** | **Independence must survive re-expansion.** Before a route is called independent, it is expanded into the prime factors of the node set. Two routes with the same factor multiset are one identity. | This rule exists because revision 1 broke it. See §4.4. |
| **R10** | **L1 is a chosen set of explanatory identities, not all true identities.** An identity qualifies for L1 only if it is one of the architect's stated relations or an immediate consequence of them. Every other true identity is recorded in §2.7 as an alternative. | Expression search always finds more identities: `365 = 4 + (6+13)²` was found by an audit, not by arithmetic. Without R10, every search would rewrite the graph. |

R9 and R10 are the rules the first two drafts needed. They are stated as rules, not cautions, because a caution was ignored in the same way.

## 1. The nodes

| Node | Architecture element? | Named in a record? | Named as | In | Out | Structural readings | Incidental readings |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **6** | Yes | Yes | Six foundational processes | 1 | 2 | 0 | 2 |
| **7** | Yes | Yes | Seven foundational dimensions | 0 | 4 | 0 | 0 |
| **13** | Yes | Yes | Thirteen principalities | 1 | 1 | 0 | 2 |
| **42** | Yes | Yes | Forty-two intersections | 1 | 0 | 1 | 0 |
| **4** | Yes | Yes | Four transformations | 0 | 1 | 0 | 0 |
| **91** | No | **Yes.** `foundational-numbers.md` | Nothing. It is a held arithmetic statement. | 1 | 1 | 2 | 4 |
| **365** | No | **Yes.** `foundational-numbers.md` | Nothing. It is a held arithmetic statement. | 1 | 0 | 2 | 0 |

What the table establishes, and what it corrects:

1. **Five nodes are architecture elements** (6, 7, 13, 42, 4). **Three are also derived** (6, 13, 42). **Two are derived only** (91, 365).
2. **Two nodes are not elements but are named**: 91 and 365, in the architect's own words, as "the relationship between seven and thirteen, expressed as 7 x 13" and "the fourfold relationship of 91 with an additional unit". **Named is not the same as element.** That distinction was the defect in revision 2, and it is now two columns.
3. **Two nodes have no in-edge: 7 and 4.** They are the structural primitives. That is a statement about the graph, not about generating power (§7.2).
4. **13 is the only element produced by addition.** 42 is the only element produced by multiplication. 6 is produced by subtraction and is an element too.
5. **Naming is not correspondence.** The `Named as` column records what the architecture calls a count. It does not assert that the count corresponds to that element. §8.1 is the only place where a correspondence is asserted, and only as a candidate.

## 2. The edges, by layer

### 2.1 Layer 1: arithmetic derivations

Only these edges produce a value. Direction is input to derived, and the direction is not reversible in the explanatory sense.

| Edge | From | To | Identity | Source | Class |
| --- | --- | --- | --- | --- | --- |
| E1 | 7 | 6 | 6 = 7 − 1 | A1 | MATHEMATICAL |
| E2 | 6, 7 | 13 | 13 = 6 + 7 | A2 | MATHEMATICAL |
| E3 | 6, 7 | 42 | 42 = 6 × 7 | A4 | MATHEMATICAL |
| E4 | 7, 13 | 91 | 91 = 7 × 13 | A6 | MATHEMATICAL |
| E5 | 4, 91 | 365 | 365 = 4 × 91 + 1 | A8 | MATHEMATICAL |

**Five edges, and no sixth.** Revision 1 added `365 = 1 + 13·T(7)` as an independent sixth edge. It is not independent, and §4.4 sets out why. The identity still exists; it is recorded as a representation in §2.2, where it belongs.

**How the derived values sit in the arithmetic.** 91 = 7·13 and 365 = 1 + 4·7·13 both lie in the single product 4·7·13, with a constant. **42 does not:** it is 6·7 = 2·3·7. Revision 2 said "the whole derivation is one factorisation", which was wrong for 42; the audit found it (F8).

### 2.2 Layer 2: figurate representations

Undirected. They produce nothing.

**Inclusion rule.** A reading is included if the value can be drawn as the figure. One exclusion applies: the **index-2 readings of polygonal and centred-polygonal families are left out**, because `P(s,2) = s` and `C(s,2) = s+1` give one for every value, so such a reading is automatic and carries no information. This is why `7 = C₆(2)` and `13 = C₁₂(2)` are not listed. Revision 2 included the first and omitted the second, which was inconsistent; the audit found it (F4).

**Weights.**

- **Structural**: the reading redraws the product that the value's own derivation uses. 42's `6·7`; 91's `7·13`; 365's `4·7·13`.
- **Incidental**: the reading is true, and is not that product. It comes from the divisor mechanism or from a small index.

| Rep | Value | Figure | Weight | Source | Class |
| --- | --- | --- | --- | --- | --- |
| R-1 | 6 | triangle, side 3 | Incidental: 6 = 7 − 1, not a product | B1 | MATHEMATICAL |
| R-2 | 6 | hexagon, 2 dots per side | Incidental: 6 = 2·3, outside the set | numerical-geometry §1.3 | MATHEMATICAL |
| R-3 | 13 | centred square, order 3 | Incidental: 13 = 6 + 7, not a product | B7 | MATHEMATICAL |
| R-4 | 13 | hexagram, 2nd star | Incidental: small index | B7 | MATHEMATICAL |
| R-5 | 42 | pronic rectangle, 6 by 7 | **Structural**: 6·7 | B2 | MATHEMATICAL |
| R-6 | 91 | triangle, side 13 | **Structural**: 13·7 | B3 | MATHEMATICAL |
| R-7 | 91 | hexagon, 7 dots per side | **Structural**: 7·13 | B3 | MATHEMATICAL |
| R-8 | 91 | centred hexagon, order 6 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-9 | 91 | centred 9-gon, order 5 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-10 | 91 | centred 15-gon, order 4 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-11 | 91 | centred 30-gon, order 3 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-12 | 365 | centred square, order 14 | **Structural**: 1 + 4·(13·7) | B4 | MATHEMATICAL |
| R-13 | 365 | centred 13-gon, order 8 | **Structural**: 1 + 13·(4·7) | B5 | MATHEMATICAL |

**Five structural readings, eight incidental.** R-6 and R-7 are one count drawn two ways, and they agree by the theorem `T(2n−1) = H(n)`, which is the algebra of 13 = 2·7 − 1. R-12 and R-13 are also one count drawn two ways: R-12 groups the product as 4 × (7·13), R-13 as 13 × (4·7). **Both are structural, and neither is an independent route.**

### 2.3 Layer 3: geometric properties

Annotations. They produce no value.

| Property | Node | Statement | Source | Class |
| --- | --- | --- | --- | --- |
| G1 | 6 | The regular hexagon tiles the plane | C6 | MATHEMATICAL |
| G2 | 4 | The 4-gon, the square, tiles the plane | C6 | MATHEMATICAL |
| G3 | 6 | Constructible with compass and straightedge | C7 | MATHEMATICAL |
| G4 | 4 | Constructible (the 4-gon) | C7 | MATHEMATICAL |
| G5 | 7, 13, 42, 91, 365 | **Not** constructible | C7 | MATHEMATICAL |
| G6 | 91 | Triangle: D₃, 13 rows. Hexagon: D₆, 7 dots per side. No rigid motion maps one dot set onto the other. | C4 | MATHEMATICAL |
| G7 | 42 | No filled regular-polygon figure. Its filled reading is the pronic rectangle 6×7. The two ring readings (hexagonal 8 per side, heptagonal 7 per side) are perimeters, not filled arrays. | C8, C9 | MATHEMATICAL |
| G8 | 365 | Centred square: 13 rings, side 14; four triangles of 91 plus one centre | C3 | MATHEMATICAL |
| G9 | 365 | Centred 13-gon: seven rings of 13j | C5 | MATHEMATICAL |
| G10 | 42 | The 6×7 grid has D₂ symmetry only | C10 | MATHEMATICAL |

The 14 in G8 is the number of dots per side; there are 13 rings, holding 4k dots for k = 1…13, plus the centre. 1 + 4·91 = 365.

### 2.4 Layer 4: calendar conventions

| Annotation | Node | Statement | Exactness | Source | Class |
| --- | --- | --- | --- | --- | --- |
| K1 | 91 | 91 days = 13 weeks | Exact by the definition of a week | D1 | MATHEMATICAL, conventional |
| K2 | 91, 365 | 4 × 91 = 364 = 52 weeks | Exact | D2 | MATHEMATICAL, conventional |
| K3 | 365 | 365 days = 52 weeks + 1 day | Exact as a count of days | D3 | MATHEMATICAL, conventional |
| K4 | 365 | Gregorian mean year 146097/400 = 365.2425 days | Exact by the calendar rule | D4 | MATHEMATICAL |
| K5 | 365 | Tropical year ≈ 365.2422 days, decreasing | Approximate | D5 | MATHEMATICAL, approximate |

The calendar layer has **no edge**. K2 and K3 are the only place where 4 and 1 appear as a quartering and a remainder, and they derive nothing. **A reader who treats K2 as a derivation of 365 has confused a convention with an identity.**

### 2.5 The external-identity register (rule R8)

True identities that need numbers outside the seven-node set.

| Identity | Needs | Source | Why not an edge |
| --- | --- | --- | --- |
| 365 = 5 × 73 | 5, 73 | A9 | Neither is a node |
| 365 = 10² + 11² + 12² | 10, 11, 12 | B9 | None is a node |
| 365 = 2² + 19² | 2, 19 | numerical-geometry §1.4 | 2 is not a node |

### 2.6 Folded restatements

Identities that are the same statement as an existing edge, or as an existing representation, and are therefore not drawn twice.

| Identity | Same as | Why folded |
| --- | --- | --- |
| 13 = 2·7 − 1 | E2, given E1 | Substituting 6 = 7 − 1 into 6 + 7 |
| 91 = 42 + 7² | E4 | 6·7 + 7·7 = 7(6+7) |
| 42 = 7² − 7 | E3 | 7·7 − 7 = 7·6 |
| 42 = 2·3·7 | E3 | 6 = 2·3, so it is 6·7 restated |
| 365 = 13² + 14² | E5, and R-12 | 4·T(13) + 1 = 13² + 14² for every n |
| 365 = 1 + 13·T(7) | E5, and R-13 | 13·T(7) = 13·4·7 = 4·91 |

### 2.7 Alternative identities inside the node set (rule R10)

True identities built only from nodes, which are **not** in L1 and are **not** restatements of an edge. They are recorded so that nothing is lost, and kept out so that the graph is not rewritten by every search.

| Identity | Built from | Why not an edge |
| --- | --- | --- |
| 365 = 4 + (6 + 13)² = 4 + 361 | 4, 6, 13 | It is not one of the stated relations, and it is not a regrouping of 4·91 = 364. Found by Ada in the revision-2 audit (F2). |
| 365 = 4 + (6 + (6+7))² | 4, 6, 7 | The same identity with 13 expanded. Recorded to show that the expression is not a new route. |

**What this table is for.** Any number has many expressions in terms of others. `365 = 4 + 19²` is exact, and so are dozens of others. Without R10, a wider search would keep adding edges, and the model would grow without becoming more explanatory. The question "should this identity be an edge?" is for the architect (§8.2 Q4).

## 3. The layer structure

### 3.1 The three arrangements considered

| Arrangement | What it means | Verdict |
| --- | --- | --- |
| **Five separate graphs** | Each layer has its own nodes and edges | **Rejected.** Every value appears five times or is missing from four layers, and "91" in the calendar layer looks like a different object from "91" in the figurate layer. |
| **One flat edge set** | All relations in one undirected blob | **Rejected.** It lets a representation pose as a derivation and a convention pose as a theorem. That is the distortion this model exists to prevent. |
| **Interconnected layers over one node set** | One graph, one node per value, every edge typed by layer, and per-layer projections for reading | **Chosen.** R1 keeps the node set single, R3 to R6 keep the types apart, and a projection shows one layer without duplicating a node. |

### 3.2 What each layer is allowed to do

| Layer | Carries | Produces a value? | Direction |
| --- | --- | --- | --- |
| **L1 Arithmetic** | E1 to E5 | **Yes** | Input to derived |
| **L2 Figurate** | R-1 to R-13 | No | Undirected |
| **L3 Geometric** | G1 to G10 | No | Annotation |
| **L4 Calendar** | K1 to K5 | No | Annotation |
| **L5 Structural** | The claim register (§8.1) | No | Outside the graph |

Only L1 moves a value. That single rule is the model's safety property: a reader cannot travel from 13 to "thirteen principalities" through an edge, because that correspondence is not an edge. A reader can travel from 7 and 4 to 6, 13, 42, 91 and 365, and that is all.

### 3.3 Projections

| Projection | Nodes shown | Edges shown | What a reader sees |
| --- | --- | --- | --- |
| P1 Arithmetic | All 7 | E1 to E5 | The derivation, and the two structural primitives |
| P2 Figurate | All 7, plus figure labels | R-1 to R-13 | Which values are figurate, and how strongly |
| P3 Geometric | All 7 | G1 to G10 | Which figures exist, can be drawn, or tile |
| P4 Calendar | 91, 365 | K1 to K5 | The civil conventions, with exactness stated |
| P5 Structural | Not drawn | None | Candidate claims, awaiting approval |

## 4. The junction problem

### 4.1 13 is a derivation junction

- **In:** E2, from 6 and 7. **Out:** E4, to 91 (with 7). One out-edge; 365 is reached through 91, not directly. Degrees count edges, not paths.
- **What is unique about it:** it is the only element that arithmetic produces by **addition**. 42 is the only element produced by multiplication. 6 is produced by subtraction and is an element too.
- **Why "junction" is fair:** 91 = 7·13 cannot be reached without 13, and 365 cannot be reached without 91. So 13 sits on a path nothing bypasses.
- **What it is not:** it is not a junction *between* six and seven in any semantic sense. It is their sum. The word describes position in the graph.

### 4.2 91 is a representation junction

- **In:** E4 only. **Out:** E5 only, and E5 needs the 4.
- **Readings:** six. Two are structural and are the same product, 13·7, drawn as a triangle and as a hexagon. Four are incidental.
- **What is unusual about it:** 91 is the only value whose two **structural** indices, 13 and 7, are themselves nodes of the set. That is narrower than revision 2's claim, which was false: 13 = C₄(3) = star(2) and 365 = C₄(14) = C₁₃(8) also invert through two functions.
- **Node or junction:** both, in different senses. A node, because it has one identity and one derivation. A representation junction, because its identity can be drawn twice by theorem. It is **not** a derivation junction: its single out-edge needs the 4.

### 4.3 365 is a representation junction of the same kind

- **In:** E5 only. **Out:** none.
- **Readings:** two, both structural: the centred square (4 × 7·13 + 1) and the centred 13-gon (13 × 4·7 + 1). Same product, different grouping.
- **One derivation inside L1.** The model has one derivation for 365, not two. That is a statement about L1's five edges. It is **not** a statement that the node set has one identity: `365 = 4 + (6+13)²` is a different identity, recorded in §2.7. Revision 2 overstated this, and the audit found it (F2).
- **What revision 1 said, and why it was wrong:** that 365 is a "convergence node" where "two independent chains arrive". See §4.4.

### 4.4 The claim that failed, and the rule it produced

Revision 1 of this model drew a sixth derivation edge, `365 = 1 + 13·T(7)`, and called it independent of `365 = 4·91 + 1` because it "uses 7 and 13 and never touches 4 or 91". Ada checked it and refuted it:

```text
T(7) = 28 = 4 × 7
13 × T(7) = 13 × 4 × 7 = 4 × 91
therefore 1 + 13·T(7) = 1 + 4·91
```

The 4 is present inside T(7), and the 91 is present as 13·7. Both identities are the single product 4·7·13 plus 1. The edge was not a second route; it was the same route re-associated. **Revision 1's headline structural claim — a convergence node — was a consequence of that error, and is withdrawn.**

The failure produced rule R9: expand a route into the node set's prime factors before calling it independent. Applied to the rest of the model:

| Route | Factors | Independent? |
| --- | --- | --- |
| 4 × 91 + 1 | 4 · 7 · 13 | — the reference route |
| 1 + 13 × T(7) | 4 · 7 · 13 | **No.** Same factors. |
| 4 + (6+13)² | none of the product; 361 + 4 | **Yes, and a different identity.** Not a regrouping (§2.7). |
| 10² + 11² + 12² | none of the node set | Yes, and external (§2.5) |
| 5 × 73 | none of the node set | Yes, and external (§2.5) |

**Consequences for the earlier record.** The model supersedes **two** cells of `research/na-01-relationship-architecture.md`: the independence of `365 = C₁₃(8)` (that file's §4.4), and the element count in its summary sentence, which lists four elements and marks 42 as an element in its own table. That file is preserved unchanged as instructed, so both corrections live here.

### 4.5 The junction taxonomy

| Node | Type | In | Out | Structural readings | What must not be inferred |
| --- | --- | --- | --- | --- | --- |
| 13 | Derivation junction | 1 | 1 | 0 of 2 | That 13 is a semantic bridge. It is a sum that happens to be named. |
| 91 | Representation junction | 1 | 1 | 2 of 6 | That 91 produces the 7/13 relation. It displays it. |
| 365 | Representation junction | 1 | 0 | 2 of 2 | That two drawings mean two derivations. They mean one product, grouped twice. |

## 5. Testing the representation

| # | Test | Result | Evidence | What would fail it |
| --- | --- | --- | --- | --- |
| T1 | **No false derivation path** | **Pass** | Every path from 7 or 4 follows E1 to E5, each a stated identity. L2 to L5 produce nothing (R3 to R6). No path reaches a candidate claim. | Any arrow into a figure, or any path that moves a value through a representation |
| T2 | **No duplicated identity** | **Pass** | Six restatements are folded into their parent edges (§2.6), including the "second route" of revision 1 and `42 = 2·3·7`. The divisor readings appear once, as representations R-8 to R-11. | An identity drawn as two edges, or a representation drawn as an edge |
| T3 | **No unsupported relationship** | **Pass** | Every edge and annotation cites a research id or a named section: A1, A2, A4, A6, A8; B1 to B5, B7, B8; C3 to C10; D1 to D5. K-rows cite D ids. §2.5, §2.6 and §2.7 carry their own sources. | An edge whose source is "implied" |
| T4 | **No forced numerical-geometric equivalence** | **Pass** | Representations are typed R4: undirected, weighted, and read as "can be drawn as". The Figure column names a shape, not an equality. G6 states that the triangle and hexagon are different figures. | An equality arrow between number and figure, or a figure used to justify a numerical edge |
| T5 | **Every relationship traceable** | **Pass** | Edge table has a source column; annotations have one; folded, external and alternative identities are listed with their parents or reasons. | A relationship that exists only in prose |
| T6 | **One node per value** | **Pass** | Seven nodes, one each. Layers are edge types and projections, not separate graphs. | A second 91 in the calendar or figurate graph |
| T7 | **Independence survives re-expansion** | **Pass, after correction** | §4.4. The failing case was found and withdrawn; R9 now enforces the test. | A route called independent whose factors are the same |
| T8 | **No identity is lost or silently promoted** | **Pass** | Every true identity in the records sits in exactly one of five places: an edge (L1), a reading (L2), an external identity (§2.5), a folded restatement (§2.6), or an alternative (§2.7). | A true identity that appears nowhere, or an alternative that becomes an edge without approval |

**The attribute ambiguity is resolved, and one decision remains.** The `Architecture element?` and `Named in a record?` columns are now separate. The remaining question is whether a record's naming should ever confer element status (§8.2 Q2).

## 6. Diagrams

**Not rendered here.** No Markdown or Mermaid renderer was available in this session. The syntax is plain Mermaid and the node names are unique, but I did not see the output. The diagrams are text so they can be edited or replaced.

**Convention.** A two-input edge is drawn as two arrows, one from each input. The degree counts in §1 count **edges**, not arrows, so an edge with two inputs adds 1 to each input's out-degree and 1 to the target's in-degree.

### 6.1 The verified derivation graph (L1 only)

```mermaid
graph LR
  N7["7 dimensions"] -->|"E1"| N6["6 processes"]
  N7 -->|"E2"| N13["13 principalities"]
  N6 -->|"E2"| N13
  N6 -->|"E3"| N42["42 intersections"]
  N7 -->|"E3"| N42
  N7 -->|"E4"| N91(("91"))
  N13 -->|"E4"| N91
  N91 -->|"E5"| N365(("365"))
  N4["4 transformations"] -->|"E5"| N365
```

Round nodes are derived only. Square nodes are architecture elements, including the three that are also derived.

### 6.2 The representation layer (L2), structural readings only

**This diagram shows five of the thirteen readings.** The other eight are incidental and are in §2.2; drawing all thirteen would make the figure unreadable. **F-nodes are figure objects, not members of the seven-value set**, and they are drawn square only for legibility.

```mermaid
graph LR
  N42(("42")) ---|"pronic 6x7, structural"| F0["rectangle 6 by 7"]
  N91(("91")) ---|"T of 13, structural"| F1["triangle, side 13, D3"]
  N91 ---|"H of 7, structural"| F2["hexagon, 7 dots per side, D6"]
  N365(("365")) ---|"centred square, structural"| F3["side 14, 13 rings, four 91 triangles plus centre"]
  N365 ---|"centred 13-gon, structural"| F4["seven rings of 13j"]
```

Undirected lines, no arrowheads. A representation carries no value and produces no derivation.

## 7. Recommendation

### 7.1 Recommended graph structure

1. **Seven nodes, one per value**, each with two attributes and its readings.
2. **Five derivation edges** in L1, directed, each with a source id.
3. **Thirteen representations** in L2 (five structural, eight incidental), undirected.
4. **Ten properties** in L3 and **five conventions** in L4, neither producing a value.
5. **A claim register** in L5, outside the graph.
6. **Three registers** for what is not drawn: external identities (§2.5), folded restatements (§2.6), alternative identities (§2.7).

### 7.2 The generating set, stated per permission set

**Definition.** The *literal 1* means a numeral that may be added to any construction. It is not the same as the constant in E1 or E5, which appears inside a stated identity. Once the literal 1 is permitted, every value is a sum of ones, so no value is a primitive.

| Permission set | Minimum generating set | Size | Witness or obstruction |
| --- | --- | --- | --- |
| **The model's five edges alone** | {4, 7} | **2** | Only 4 and 7 have no in-edge; no edge derives either one |
| The four stated relations, no literal 1 | {4, 6, 7} | 3 | 365 needs 4; 6 and 7 cannot produce each other |
| Addition and multiplication, no literal 1 | {4, 6, 7} | 3 | `365 = 4 + (6+13)² = 4 + 361`; reachable, so not "none" |
| Addition, multiplication, triangular function, no literal 1 | {4, 6, 7} | 3 | 6 cannot be derived without subtraction; 365 comes from the 19² route, since `1 + 13·T(7)` needs the literal |
| Addition with the literal 1 | none | **0** | 6 = six ones, 7 = seven ones, 4 = four ones, and the edges follow |

The model's own minimum is **2, {4, 7}**. It is 3 without the literal 1, and **0** once the literal is admitted. **There is no operation-free answer, and this table is the demonstration.** Revision 2 gave 1 and "none" for two rows; the audit found both (F1).

### 7.3 Recommended layer structure

**Interconnected layers over one node set.** One graph, typed edges, five reading projections. Only L1 produces a value.

The decisive reason is T4. The moment a representation shares an edge type with a derivation, a reader can travel from "91 is a triangle" to "13 principalities", and the architecture has acquired a proof it does not have.

### 7.4 Advantages

- **The generating-set question becomes answerable, and conditional.** §7.2 shows the answer moving with the permitted operations.
- **Junctions are typed.** 13 is a derivation junction; 91 and 365 are representation junctions.
- **The boundary is mechanical.** "Do not assign meaning" is enforced by R3 and R7, not by intention.
- **Nothing is lost.** Folded restatements, external identities and alternatives are all recorded.
- **The model cannot be rewritten by a search.** R10 fixes the explanatory set, and §2.7 absorbs what a search finds.

### 7.5 Limitations

1. **The weights are a judgement.** "Structural" and "incidental" are a classification of verified facts, and a reader may disagree about a member.
2. **The literal-1 permission is a definition, not a discovery.** §7.2 depends on it.
3. **Which identities count as explanatory is a choice** (R10), not a theorem.
4. **No diagram was rendered** (§6).
5. **The model is silent on meaning, by design.**
6. **Revision 3 has not been re-audited.** Revision 2 was, and its findings are applied.

### 7.6 Alternative representations considered

| Alternative | Would accommodate | Would obscure | Why not recommended |
| --- | --- | --- | --- |
| **A flat chain** 6 → 7 → 13 → 42 → 91 → 365 | The main derivation | The primitives, and every representation | It asserts a sequence the arithmetic does not have |
| **Five separate graphs** | Clean reading of one layer | The identity of values across layers; invites double counting | Shared values would be duplicated |
| **A matrix** | The 42 cells | 91 and 365, which have no cell, and the derivation itself | No cell content exists yet |
| **A tree** | The derivation | That 13 and 365 have more than one reading | A tree forbids multiple drawings of one count |
| **A hypergraph** | 42 = 6 × 7 as one n-ary edge | Little beyond typed edges | Extra machinery for one edge type; can be added later |

## 8. The claim register, and questions requiring approval

### 8.1 The claim register (L5): candidates, not edges

These are the correspondences that might matter. **None is established.** They are kept outside the graph by R7, and no derivation in this model passes through them.

| # | Candidate | Evidence for | Evidence against | Status |
| --- | --- | --- | --- | --- |
| C1 | 6 corresponds to the six processes | Count matches | No record states it; a count is not a correspondence | Not established |
| C2 | 7 corresponds to the dimensions | Count matches; 7 is a strong generator | Same | Not established |
| C3 | 13 corresponds to the principalities | Count matches; 13 = 6 + 7 | Same; 13 is also not constructible | Not established |
| C4 | 42 corresponds to the intersections | Count matches; 42 = 6 × 7 matches the registry's process-by-dimension cell format | The cell format is a filing decision | Not established |
| C5 | 4 corresponds to the transformations | Count matches; the square forces the 4 | The square forces it, so the match may describe squares | Not established |
| C6 | 91 has a role, shown by its two structural readings | Only node whose structural indices are nodes; named in `foundational-numbers.md` | Not an element; its status is explicitly open there | Not established |
| C7 | 365 has a role, shown by its two structural readings | Two readings of one identity, both exact | One product; not an element | Not established |
| C8 | The 7/13 relation is real and mathematical | T(2n−1) = H(n) is a theorem | It links **counts**, not the seven dimensions to the thirteen principalities | Mathematics established; correspondence not |

### 8.2 Questions requiring approval

1. **May the model state its own permission set?** §7.2 shows the minimum moving from 0 to 3, including whether the literal 1 is allowed. Approval would fix one row as the architectural claim.
2. **Should a record's naming confer element status?** 91 and 365 are named in `foundational-numbers.md` and are not elements. This decides whether that naming is ever enough.
3. **Is 91 a node, a representation junction, or both?** This model says both, in different senses.
4. **Should `365 = 4 + (6+13)²` become an edge?** It is exact and built from nodes, and it is not in L1 (§2.7). If yes, L1 stops being the architect's stated relations and becomes a search result.
5. **Does the calendar layer belong in the model at all?** It is convention and could be moved out.
6. **May a claim in §8.1 ever become an edge?** If yes, the approval process should be named, because R7 is the only barrier.
7. **Should this model be the reference's representation of NA-01, or a research instrument only?** The Master Architecture's numerical sections are still empty. This model could fill the representation, not the meaning.

## 9. Verification

### 9.1 Revision 1: Ada, Hypatia, Norma

The first draft's withdrawn sixth edge, its wrong degrees, its "14 rings", its four-element count and its placeholder §9 are all recorded in `research/na-01-audit-revision-2.md` §2, and corrected in revision 2. The principal corrections were: E5 alone as the derivation of 365; {4, 7} as the primitives; five elements; thirteen rings; the claim register built.

### 9.2 Revision 2: the audit

Twelve findings, all accepted and applied here. The audit is `research/na-01-audit-revision-2.md`, blob `e46a18c`. The three that changed a conclusion:

| # | Finding | Correction here |
| --- | --- | --- |
| F1 | Three rows of the generating-set table were wrong (1 and "none") | §7.2 rebuilt with the literal-1 definition; sizes 2, 3, 3, 3, 0 |
| F2 | "One underlying derivation" overstated: `365 = 4 + (6+13)²` is distinct | §4.3 limited to L1; §2.7 records the alternative |
| F3 | The ELEMENT attribute mixed two facts | Two columns, and R2 defines both |

The other nine findings (F4 to F12) are reported in that audit and corrected in §2.2, §2.6, §4.2, §4.4, §5, §6.2 and §7.2 of this revision.

### 9.3 Limits

1. No renderer, so no diagram was seen (§6).
2. **Revision 3 has not been re-audited.** Revision 2 was, and every finding is applied; a fresh audit of this text would be a separate pass.
3. The weights are a classification (§2.2), the literal-1 rule is a definition (§7.2), and the explanatory set is a choice (R10).
4. The model corrects two cells of the relationship record and says so (§4.4). Both files remain otherwise unchanged.
5. `main` untouched at `a66395a`, pull request open and unmerged, nothing published.
