# NA-01 structural model

| Field | Value |
| --- | --- |
| Kind | Research record. A proposed representation of the verified numerical relationships. Not a chapter, not a definition. |
| Scope | The seven nodes 6, 7, 13, 42, 91, 365 and 4, the verified edges between them, and the layer structure that keeps edge types apart. |
| Status | **Proposal, revision 2.** Not approved. Recommendation in §7, claim register and questions in §8. |
| Branch | `framework/unintentional-consequences`. Not merged. `main` untouched. |
| Date | 12 December 2026. |
| Depends on | `research/numerical-geometry-foundations.md` and `research/na-01-relationship-architecture.md`, both preserved unchanged. |
| Who did what | Atlas designed and wrote this model. Ada checked the derivations. Hypatia checked the figures. Norma audited the model. Their findings are in §9. |
| What it does not do | It assigns no meaning. It decides nothing about 91, 365, the four or the one. It fills no matrix cell. It puts no candidate correspondence into the verified graph. |
| Revision | 2. Revision 1 claimed that 365 has two independent derivations. That claim was wrong, and §4.4 records why. |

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

The model is a formal object, so it needs rules before it needs a picture. These nine rules are the design. Every later table obeys them, and every test in §5 checks one.

| Rule | Statement | Why it exists |
| --- | --- | --- |
| **R1** | **One node per value.** A value appears once, whatever layer reads it. | Five separate graphs would duplicate every shared value and invite double counting. |
| **R2** | **Two node attributes: ELEMENT and DERIVED.** ELEMENT means the architecture names the value. DERIVED means an edge produces it. A node can carry both. | The architecture's own counts must not be confused with arithmetic output. |
| **R3** | **Only the arithmetic layer may produce a value.** | A figurate reading must never look like a derivation. |
| **R4** | **Representations are drawn undirected and produce nothing.** They say "this value can be drawn as this figure". | A directed arrow of the derivation type would claim the figure produces the number. It does not. |
| **R5** | **Geometric properties are annotations, not derivations.** | Otherwise "13 is not constructible" would become a step in a chain. |
| **R6** | **Calendar relations are conventions, and are annotations.** | A civil week is not a mathematical operation. |
| **R7** | **Candidate correspondences sit outside the graph, in the claim register (§8.1).** They become edges only on the architect's approval. | A candidate drawn as an edge would be indistinguishable from a proved relation. |
| **R8** | **Closure: both ends of every derivation edge are nodes.** An identity that needs a number outside the set is an external identity (§2.5), recorded and not drawn. | Without closure, 5·73 and 10²+11²+12² would flood the graph with paths through unnamed numbers. |
| **R9** | **Independence must survive re-expansion.** Before a route is called independent, it is expanded into the prime factors of the node set. Two routes with the same factor multiset are one identity, however differently they read. | This rule exists because revision 1 broke it. See §4.4. |

R9 is the rule the first draft needed and did not have. It is stated as a rule, not as a caution, because a caution would have been ignored in the same way.

## 1. The nodes

| Node | ELEMENT? | DERIVED? | Named as | In-edges | Out-edges | Readings |
| --- | --- | --- | --- | --- | --- | --- |
| **6** | Yes | Yes | Six foundational processes | 1 | 2 | T(3), H(2), both structural |
| **7** | Yes | No | Seven foundational dimensions | 0 | 4 | C₆(2), incidental |
| **13** | Yes | Yes | Thirteen principalities | 1 | 1 | C₄(3), star(2), both incidental |
| **42** | Yes | Yes | Forty-two intersections | 1 | 0 | P(6), structural |
| **4** | Yes | No | Four transformations | 0 | 1 | none above the trivial |
| **91** | No | Yes | Nothing. Described in `foundational-numbers.md`. | 1 | 1 | five: two structural, three incidental |
| **365** | No | Yes | Nothing. Described in `foundational-numbers.md`. | 1 | 0 | two, both structural |

What the table establishes, and what it corrects:

1. **Five nodes are elements** (6, 7, 13, 42, 4). **Three are also derived** (6, 13, 42). **Two are derived only** (91, 365). Revision 1 said four elements; that miscounted, and the same slip appears in the summary sentence of the relationship record, which lists four and marks 42 as an element in its own table. The model uses five, and records the discrepancy rather than smoothing it.
2. **Two nodes have no in-edge: 7 and 4.** They are the structural primitives. That is a statement about the graph, not about generating power (§7.2).
3. **13 is the only element produced by addition.** 42 is the only element produced by multiplication. That is the real distinction between them; revision 1's "only node with both roles" was false, because 6 also carries both.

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

**The one product behind the chain.** Read together, the four derived values are products of the nodes the architecture names:

- 42 = 2·3·7 = 6·7
- 91 = 7·13
- 365 = 1 + 4·7·13

So the whole derivation is one factorisation, 4·7·13, plus a constant. That is not a discovery, and it is not presented as one; it is the plain shape of the arithmetic, and the model needs it stated because it governs §4.4.

### 2.2 Layer 2: figurate representations

Undirected. They produce nothing. **Weights** have two values:

- **Structural**: the reading is the same product drawn as a figure. It follows from the node set's own factors.
- **Incidental**: the reading follows from the divisor mechanism (m − 1 divisible by n(n−1)) or from a small index. It is true, and it is not connected to the architecture's arithmetic.

| Rep | Value | Function | Index | Weight | Source | Class |
| --- | --- | --- | --- | --- | --- | --- |
| R-1 | 6 | T(3) | 3 | Structural: 3·4/2 = 6 | B1 | MATHEMATICAL |
| R-2 | 6 | H(2) | 2 | Structural: 2·3 = 6 | numerical-geometry §1.3 | MATHEMATICAL |
| R-3 | 7 | C₆(2) | 2 | Incidental: small index | B6 | MATHEMATICAL |
| R-4 | 13 | C₄(3) | 3 | Incidental: divisor mechanism | B7 | MATHEMATICAL |
| R-5 | 13 | star(2) | 2 | Incidental: small index | B7 | MATHEMATICAL |
| R-6 | 42 | P(6) | 6 | Structural: 6·7 = 42 | B2 | MATHEMATICAL |
| R-7 | 91 | T(13) | 13 | Structural: 13·14/2 = 13·7 | B3 | MATHEMATICAL |
| R-8 | 91 | H(7) | 7 | Structural: 7·13 | B3 | MATHEMATICAL |
| R-9 | 91 | C₆(6) | 6 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-10 | 91 | C₉(5) | 5 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-11 | 91 | C₁₅(4) | 4 | Incidental: divisor mechanism | B8 | MATHEMATICAL |
| R-12 | 365 | C₄(14) | 14 | Structural: 1 + 4·(13·7) | B4 | MATHEMATICAL |
| R-13 | 365 | C₁₃(8) | 8 | Structural: 1 + 13·(4·7) | B5 | MATHEMATICAL |

R-7 and R-8 are one count drawn two ways, and they agree by the theorem T(2n−1) = H(n), which is the algebra of 13 = 2·7 − 1. R-12 and R-13 are also one count drawn two ways: R-12 groups the product as 4 × (7·13), and R-13 groups it as 13 × (4·7). **Both are structural, and neither is an independent route.** That distinction — one product, several groupings — is what revision 1 lost.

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

G8's ring count was stated wrongly in revision 1 as "14 rings". The 14 is the number of dots per side; there are 13 rings, holding 4k dots for k = 1…13, plus the centre. 1 + 4·91 = 365.

### 2.4 Layer 4: calendar conventions

| Annotation | Node | Statement | Exactness | Source | Class |
| --- | --- | --- | --- | --- | --- |
| K1 | 91 | 91 days = 13 weeks | Exact by the definition of a week | D1 | MATHEMATICAL, conventional |
| K2 | 91, 365 | 4 × 91 = 364 = 52 weeks | Exact | D2 | MATHEMATICAL, conventional |
| K3 | 365 | 365 days = 52 weeks + 1 day | Exact as a count of days | D3 | MATHEMATICAL, conventional |
| K4 | 365 | Gregorian mean year 146097/400 = 365.2425 days | Exact by the calendar rule | D4 | MATHEMATICAL |
| K5 | 365 | Tropical year ≈ 365.2422 days, decreasing | Approximate | D5 | MATHEMATICAL, approximate |

The calendar layer has **no edge**. K2 and K3 are the only place where 4 and 1 appear as a quartering and a remainder, and they derive nothing: the year is 365 days because a civil calendar rounds, and the quarter is 13 weeks because 91 = 13×7. **A reader who treats K2 as a derivation of 365 has confused a convention with an identity.**

### 2.5 The external-identity register (rule R8)

True identities that need numbers outside the seven-node set.

| Identity | Needs | Source | Why not an edge |
| --- | --- | --- | --- |
| 365 = 5 × 73 | 5, 73 | A9 | Neither is a node |
| 365 = 10² + 11² + 12² | 10, 11, 12 | B9 | None is a node |
| 42 = 2 × 3 × 7 | 2, 3 | A5 | Neither is a node |

### 2.6 Folded restatements

Identities that are the same statement as an existing edge, or as an existing representation, and are therefore not drawn twice. Recording them is how the model shows what it chose not to draw.

| Identity | Same as | Why folded |
| --- | --- | --- |
| 13 = 2·7 − 1 | E2, given E1 | Substituting 6 = 7 − 1 into 6 + 7 |
| 91 = 42 + 7² | E4 | 6·7 + 7·7 = 7(6+7) |
| 42 = 7² − 7 | E3 | 7·7 − 7 = 7·6 |
| 365 = 13² + 14² | E5, and R-12 | 4·T(13) + 1 = 13² + 14² for every n |
| 365 = 1 + 13·T(7) | E5, and R-13 | 13·T(7) = 13·4·7 = 4·91 |

The last row is the correction of §4.4 in table form. It is the same product, and it is listed as a restatement so that a later reader cannot mistake it for a second derivation.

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

- **In:** E2, from 6 and 7. **Out:** E4, to 91 (with 7). One out-edge. 365 is reached through 91, not directly, and the table in §1 counts edges, not paths.
- **What is unique about it:** it is the only element that arithmetic produces by **addition**. 42 is the only element produced by multiplication. 6 is produced by subtraction and is an element too, so "the only node with both roles" would be false — revision 1 said it and was corrected.
- **Why "junction" is fair:** 91 = 7·13 cannot be reached without 13, and 365 cannot be reached without 91. So 13 sits on a path nothing bypasses.
- **What it is not:** it is not a junction *between* six and seven in any semantic sense. It is their sum. The word describes position in the graph.

### 4.2 91 is a representation junction

- **In:** E4 only. **Out:** E5 only, and E5 needs the 4.
- **Readings:** five. Two are structural and are the same product, 13·7, drawn as a triangle and as a hexagon. Three are incidental.
- **What is unusual:** 91 is the only value **above 6** that inverts through two different figurate functions with two different indices, 13 and 7. The qualifier matters: 6 = T(3) = H(2) is the same phenomenon at n = 2, and revision 1's unqualified "only value" was wrong.
- **Node or junction:** both, in different senses. A node, because it has one identity and one derivation. A representation junction, because its identity can be drawn twice by theorem. It is **not** a derivation junction: its single out-edge needs the 4.

### 4.3 365 is a representation junction of the same kind

- **In:** E5 only. **Out:** none.
- **Readings:** two, both structural: the centred square (4 × 7·13 + 1) and the centred 13-gon (13 × 4·7 + 1). Same product, different grouping.
- **Why it is the same kind as 91:** one derivation, several drawings. The difference is that 91's drawings are solid figures and 365's are centred figures.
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
| 1 + 13 × 4 × 7 | 4 · 7 · 13 | No. Same factors, written out. |
| 10² + 11² + 12² | none of the node set | Yes, and external (§2.5) |
| 5 × 73 | none of the node set | Yes, and external (§2.5) |

**Consequence for the earlier record.** `research/na-01-relationship-architecture.md` §4.4 lists `365 = C₁₃(8)` as "independent of 91 and 4". By R9 that is wrong: the route contains 4·7. That file is preserved unchanged as instructed, so the correction is recorded here, in §4.4 and §9.4. **The model supersedes that single cell and nothing else in the earlier record.**

### 4.5 The junction taxonomy, corrected

| Node | Type | In | Out | Structural readings | What must not be inferred |
| --- | --- | --- | --- | --- | --- |
| 13 | Derivation junction | 1 | 1 | 0 of 2 | That 13 is a semantic bridge. It is a sum that happens to be named. |
| 91 | Representation junction | 1 | 1 | 2 of 5 | That 91 produces the 7/13 relation. It displays it. |
| 365 | Representation junction | 1 | 0 | 2 of 2 | That two drawings mean two derivations. They mean one product, grouped twice. |

Three types became two. That is the honest outcome of the check, and it is simpler than the draft.

## 5. Testing the representation

| # | Test | Result | Evidence | What would fail it |
| --- | --- | --- | --- | --- |
| T1 | **No false derivation path** | **Pass** | Every path from 7 or 4 follows E1 to E5, each a stated identity. L2 to L5 produce nothing (R3 to R6). No path reaches a candidate claim. | Any arrow into a figure, or any path that moves a value through a representation |
| T2 | **No duplicated identity** | **Pass** | Five restatements are folded into their parent edges (§2.6), including the "second route" of revision 1. The divisor readings appear once, as representations R-9 to R-11. | An identity drawn as two edges, or a representation drawn as an edge |
| T3 | **No unsupported relationship** | **Pass** | Every edge and annotation cites a research id: A1, A2, A4, A6, A8; B1 to B5, B7, B8; C3 to C10; D1 to D5. K-rows cite D ids (§2.4). §2.5 and §2.6 carry their own sources. | An edge whose source is "implied" |
| T4 | **No forced numerical-geometric equivalence** | **Pass** | Representations are typed R4: undirected, weighted, and read as "can be drawn as". The Function column names a function, not an equality claim. G6 states that the triangle and hexagon are different figures. | An equality arrow between number and figure, or a figure used to justify a numerical edge |
| T5 | **Every relationship traceable** | **Pass** | Edge table has a source column; annotations have one; folded and external identities are listed with their parents. | A relationship that exists only in prose |
| T6 | **One node per value** | **Pass** | Seven nodes, one each. Layers are edge types and projections, not separate graphs. | A second 91 in the calendar or figurate graph |
| T7 | **Independence survives re-expansion** | **Pass, after correction** | §4.4. The failing case was found and withdrawn; the rule R9 now enforces the test. | A route called independent whose factors are the same |

**The model still fails one thing, and it is not a test.** The ELEMENT attribute mixes two kinds of fact: "6 is an element" means the architecture names six processes; "91 is not an element" means no record names it as one. Both are true, and they are different kinds of statement. The model shows them in one column. That ambiguity is recorded here as a defect for the architect (§8.2, Q2), not hidden.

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

Round nodes are derived only. Square nodes are elements, including the three that are also derived.

### 6.2 The representation layer (L2), kept apart and undirected

```mermaid
graph LR
  N91(("91")) ---|"T of 13, structural"| F1["triangle, side 13, D3"]
  N91 ---|"H of 7, structural"| F2["hexagon, 7 dots per side, D6"]
  N91 ---|"centred hexagon, incidental"| F3["centred hexagon, order 6"]
  N365(("365")) ---|"centred square, structural"| F4["side 14, 13 rings, four 91 triangles plus centre"]
  N365 ---|"centred 13-gon, structural"| F5["seven rings of 13j"]
```

Undirected lines, no arrowheads. A representation carries no value and produces no derivation.

## 7. Recommendation

### 7.1 Recommended graph structure

1. **Seven nodes, one per value**, each with two attributes (element, derived) and its readings.
2. **Five derivation edges** in L1, directed, each with a source id.
3. **Thirteen representations** in L2, undirected, each weighted structural or incidental.
4. **Ten properties** in L3 and **five conventions** in L4, neither producing a value.
5. **A claim register** in L5, outside the graph, with nothing entering without approval.
6. **Two registers** for what is not drawn: external identities (§2.5) and folded restatements (§2.6).

### 7.2 The generating set, stated per operation set

This is the point the model can now make precisely: the answer is a property of the operations, and the model shows it rather than choosing.

| Operations permitted | Minimum generating set | Size | Which value forces it |
| --- | --- | --- | --- |
| **The model's five edges alone** | {4, 7} | **2** | Only 4 and 7 have no in-edge, and no edge derives either one |
| The four stated relations only (no constant 1, no subtraction) | {4, 6, 7} | 3 | 365 needs 4, and 6 and 7 cannot produce each other |
| Addition, multiplication, constant 1, triangular function, no subtraction | {4, 6, 7} | 3 | 6 cannot be derived without subtraction; 365 then comes from 1 + 13·T(7) |
| Free arithmetic with the constant 1 (subtraction allowed) | {7} | **1** | 6 = 7−1, 4 = 7−1−1−1, and the rest follows |
| Addition and multiplication only, no constant, no figurate function | **none** | — | 4 is unreachable, and 365 needs the constant 1 |

**The model's own minimum is 2: {4, 7}.** It falls to 1 as soon as subtraction and the constant are free, rises to 3 when the figurate function is available but subtraction is not, and disappears entirely when neither the constant nor subtraction is permitted. **There is no operation-free answer, and this table is the demonstration.** The relationship record could state the principle; the model can show it row by row.

### 7.3 Recommended layer structure

**Interconnected layers over one node set.** One graph, typed edges, five reading projections. Only L1 produces a value.

The decisive reason is T4. The moment a representation shares an edge type with a derivation, a reader can travel from "91 is a triangle" to "13 principalities", and the architecture has acquired a proof it does not have.

### 7.4 Advantages

- **The generating-set question becomes answerable, and conditional.** §7.2 shows the answer moving with the operations, which is the finding of the relationship record made concrete.
- **Junctions are typed.** 13 is a derivation junction; 91 and 365 are representation junctions; no node is claimed to be more than it is.
- **The boundary is mechanical.** "Do not assign meaning" is enforced by R3 and R7, not by intention.
- **Nothing is lost.** Folded restatements and external identities are recorded, so a reader can audit what the model did not draw.

### 7.5 Limitations

1. **The weights are a judgement.** "Structural" and "incidental" are my classification of verified facts. A reader may disagree about a member, and the model should survive reclassification.
2. **The ELEMENT attribute mixes two kinds of fact** (§5).
3. **The model cannot say why multiplicity matters**, or whether it does.
4. **No diagram was rendered** (§6).
5. **The model is silent on meaning, by design.** It makes the question testable; it does not answer it.
6. **Revision 2 was not re-audited by the three specialists.** Their checks were made on revision 1, and this revision incorporates them. §9 records what each found. A fresh audit of revision 2 has not been run.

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
| C1 | The node 6 corresponds to the six processes | Count matches | No record states it; a count is not a correspondence | Not established |
| C2 | 7 corresponds to the dimensions | Count matches; 7 is a strong generator | Same | Not established |
| C3 | 13 corresponds to the principalities | Count matches; 13 = 6 + 7 | Same; 13 is also not constructible | Not established |
| C4 | 42 corresponds to the intersections | Count matches; 42 = 6 × 7 matches the registry's process-by-dimension cell format | The cell format is a filing decision | Not established |
| C5 | 4 corresponds to the transformations | Count matches; the square forces the 4 | The square forces it, so the match may describe squares | Not established |
| C6 | 91 has a role, shown by its two structural readings | Only node above 6 with two indices; described in `foundational-numbers.md` | No element uses it; its status is explicitly open there | Not established |
| C7 | 365 has a role, shown by its two structural readings | Two readings of one identity, both exact | One product; no element uses it | Not established |
| C8 | The 7/13 relation is real and mathematical | T(2n−1) = H(n) is a theorem | It links **counts**, not the seven dimensions to the thirteen principalities | Mathematics established; correspondence not |

### 8.2 Questions requiring approval

1. **May the model state its own operation set?** §7.2 shows the minimum moving from 1 to 3 with the operations. Approval would fix one row as the architectural claim.
2. **Is the ELEMENT attribute a fact about the architecture or about the repository?** The model mixes the two (§5), and this decides how a future element is added.
3. **Is 91 a node, a representation junction, or both?** This model says both, in different senses.
4. **Is 365 one derivation with two drawings, or should one drawing be dropped?** Revision 2 says one derivation. If the architect wants a single figure, R-13 or R-12 must be demoted.
5. **Does the calendar layer belong in the model at all?** It is convention. It could be moved entirely out.
6. **May a claim in §8.1 ever become an edge?** If yes, the approval process should be named, because R7 is the only barrier.
7. **Should this model be the reference's representation of NA-01, or a research instrument only?** The Master Architecture's numerical sections are still empty. This model could fill the representation, not the meaning.

## 9. Verification

### 9.1 Ada: derivations

| Finding | Result |
| --- | --- |
| E5 and the claimed E6 | **Refuted.** 13·T(7) = 13·4·7 = 4·91, so the two are one identity. The sixth edge was withdrawn. |
| Node degrees | Revision 1 had wrong counts for 6, 7 and 13. Corrected in §1. |
| "365 has two independent derivations" | **Withdrawn.** One derivation, two drawings (§4.3). |
| "91 is the only value with two indices" | **Refuted as written.** 6 = T(3) = H(2) too. Qualified to "above 6". |
| "6 and 7 reach everything" | **Refuted.** 4 has no in-edge. §7.2 replaces it with a table. |
| Weights | The "incidental" definition did not cover its members. Two weights now defined by mechanism (§2.2). |
| 13² + 14² | Missing from the registers. Added to §2.6 as a restatement of E5. |

### 9.2 Hypatia: figures

| Finding | Result |
| --- | --- |
| "14 rings" for the centred square | **Wrong.** 13 rings, side 14, plus the centre. Corrected in G8 and §6.2. |
| R-365b labelled "independent" | **Wrong.** Same product. Now structural (§2.2). |
| One identity drawn as both an edge and a representation | **Confirmed.** The edge was withdrawn; the identity lives once, as R-13. |
| "Incidental" did not cover non-centred readings | **Confirmed.** Definition rewritten around the divisor mechanism. |
| G7 said 42 has no filled figure | **Wrong.** The pronic rectangle 6×7 is filled. Corrected. |

### 9.3 Norma: audit

| Finding | Result |
| --- | --- |
| Role counts | **Wrong** in revision 1. Now five elements, three also derived, two derived only. |
| Claim register promised but absent | **Confirmed.** §8.1 now exists, and it is the only place a candidate appears. |
| T2, T3, T5 rested on evidence not in the tables | **Confirmed.** §2.6 and the K-row sources were added. |
| "Only node with both roles" | **Wrong.** 6 also has both. Replaced with the addition/multiplication distinction. |
| R4's rationale inverted | **Confirmed.** Representations are now undirected, and the rule says why. |
| R3 broken by the figurate edge | **Confirmed.** The edge was withdrawn; L1 is arithmetic only. |
| §2.5 mixed two categories | **Split** into §2.5 external and §2.6 folded. |
| §9 was placeholder text | **Replaced** by this section. |
| The corrected `foundational-numbers.md` was not in her mirror | Not a defect. The correction is committed as `1454b1a`, blob `779108f`, and the mirror was stale. |

### 9.4 Limits

1. No renderer, so no diagram was seen (§6).
2. **Revision 2 has not been re-audited** by Ada, Hypatia or Norma. Their findings on revision 1 are recorded above and applied here; a new audit would be a separate pass.
3. The weights in §2.2 are a classification, not a computation.
4. §4.4 corrects one cell of `na-01-relationship-architecture.md` — the independence of C₁₃(8). That file is preserved unchanged, so the correction lives here only.
5. `main` untouched at `a66395a`, pull request open and unmerged, nothing published.
