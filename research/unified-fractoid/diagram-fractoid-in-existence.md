# Diagram: where the fractoid could participate

| Field | Value |
| --- | --- |
| Deliverable | E, item 4; updated 13 December 2026 |
| Status | `PROPOSAL`. Solid arrows are established or owner-confirmed. Dashed arrows are proposed. |
| Note | ASCII is primary. The repository has no Mermaid renderer (`integrated-architecture.md` §1), so the Mermaid block is optional and is not relied on. |

## 1. The whole picture

```text
                    OWNER FRAMEWORKS (both canonical, Q-05)
        ┌───────────────────────────────┬───────────────────────────────┐
        │  Framework A: Cosmic Cycle    │  Framework B: 13 Principles   │
        │  6 foundations + 7 processes  │  Potential ... Universal      │
        │  Space Time Matter Energy     │  Reconnection                 │
        │  Information Waves            │                               │
        └───────────────┬───────────────┴───────────────┬───────────────┘
                        │                               │
          canonical (Q-03)                              │ separate
                        ▼                               ▼
        ┌───────────────────────────────┐   ┌───────────────────────────┐
        │ CANONICAL FIELD  6 x 7 = 42   │   │ FR-7  N x N = 169         │
        │ data/field-42.csv             │   │ numeric register          │
        │ 36 I / 6 Q / 0 tested         │   │ 0 supported               │
        └───────────────┬───────────────┘   └───────────────────────────┘
                        │
                        │  locations, not laws
                        ▼
        ╔══════════════════════════════════════════════╗
        ║  UNIFIED FRACTOID (Q-01)                     ║
        ║  working definition, USER CONCEPT / SYNTHESIS ║
        ║                                              ║
        ║  L-A  object   : UFF-1  scale + composition  ║
        ║  L-B  process  : UFF-2  recursive structure  ║
        ║  L-C  meta     : TD-1 / TD-2  rule change    ║
        ╚═══════╤═══════════════════════╤══════════════╝
                │                       │
     constituent foundations       constituent foundations
                │                       │
        ┌───────┴────────┐      ┌───────┴──────────┐
        │ fractal geom.  │      │ recursive algebra│
        │ Shkuratov D=D_T│      │ recursive algos  │
        │ Brey monoids   │      │ transcendent     │
        └────────────────┘      └──────────────────┘

                        │
                        │  a description layer, not a constituent
                        ▼
   ┌──────────────────────────────────────────────────────────┐
   │  EXISTENCE GRAPH (E)                                     │
   │  fields → particles → hadrons → nuclei → atoms →         │
   │  molecules → macromolecules → cells → tissues → organs → │
   │  organisms → populations → ecosystems → planets →        │
   │  stars → galaxies → clusters → web → observable universe │
   │                                                          │
   │  cycles: stars → elements → stars                        │
   │          life → atmosphere → rock                        │
   │  two descriptions of one level: field / particle         │
   │  kinds, not levels: element, compound                    │
   └──────────────────────────────────────────────────────────┘

   PRESERVED, NOT CANONICAL (Q-03)
   ┌──────────────────────────────────────────────────────────┐
   │  integration/04-matrix-42.csv                            │
   │  6 process slots x 7 aspects (Subjectivity ... Time)     │
   │  4 tool tests / 38 questions / 0 answers                 │
   │  0 cells transfer to the canonical field                 │
   └──────────────────────────────────────────────────────────┘
```

## 2. The generative loop, and the level above it

```text
        ┌─────────────────────────────────────────────┐
        │  TD-2  certified transformer (PROPOSAL)     │
        │  (P, R) ⇀ (P', R', C)   with check(C)       │
        │  sound + terminating + not self-certifying  │
        └──────────────────┬──────────────────────────┘
                           │  changes the rules
                           ▼
        ┌─────────────────────────────────────────────┐
        │  UFF-2 / GA-01  (USER CONCEPT + PROPOSAL)   │
        │                                             │
        │   DECOMPOSE ──► GENERATE ──► VERIFY         │
        │       ▲                        │            │
        │       │      reject            │ accept     │
        │       └────────────────────────┘            │
        │                    │                        │
        │                    ▼                        │
        │            verified output is the           │
        │            next cycle's input               │
        └─────────────────────────────────────────────┘
```

**The arrow that is not drawn.** There is no edge from `GA-01` back into `TD-2` that certifies the rule change. That edge would need an external certificate. The diagram leaves the gap visible on purpose.

## 3. The three places the fractoid is not

| Place | Why not |
| --- | --- |
| Inside a quark | No evidence, and the directive forbids the claim |
| As a fifth force or a new field | No measurement, no Lagrangian, no prediction |
| As the axis of a field cell | The field's axes are foundations and processes. A fractoid would be a cell's *content*, not its axis |

## 4. What the diagram asserts, in one line each

1. Framework A and Framework B are both canonical. They are separate.
2. The canonical 42-cell field is `6 × 7` on the Cosmic Cycle axes, with 36 inferences and 6 questions.
3. The committed matrix is preserved as historical. No cell transfers.
4. The Unified Fractoid has a working definition with three proposed layers.
5. The object layer takes scale from Shkuratov and composition from Brey.
6. The existence graph is an established scientific map, with cycles and feedback.
7. The fractoid enters the existence graph, if at all, as a **description** at a named level with a measurable invariant.
8. `TD-2` sits above `UFF-2` and changes its rules. It cannot certify that change from inside.

## 5. Optional Mermaid source

```mermaid
graph TD
  A["Framework A: Cosmic Cycle 6+7"] --> C["Canonical field 6x7 = 42"]
  B["Framework B: 13 Principles"] --> D["13x13 = 169"]
  C --> E["Unified Fractoid: 3 layers"]
  F["Shkuratov: scale, D = D_T"] --> E
  G["Brey: composition, monoids"] --> E
  H["Recursive algebra / algorithms"] --> E
  E -.-> I["Existence graph: description layer only"]
  J["TD-2 certified transformer"] --> K["UFF-2 / GA-01 loop"]
  K --> K
  L["Committed matrix: historical"] -.-> C
```

Not rendered here.
