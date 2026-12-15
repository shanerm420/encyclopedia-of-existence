# 03. The transformations, the mathematics, and the geometry

**Depends on:** `01-unified-model.md` §3–§6; `src/framework/architecture-working-map.md` §2;
`research/numerical-geometry-foundations.md`.
**Feeds:** `04-matrix-42.md` (cell operators), `05-knowledge-architecture.md` (concept coordinates),
`06-time-perspective-control.md` §2.

Every arithmetic statement below is recomputed by `integration/tools/check_numbers.py`. Run it and compare.

---

## 1. The four transformations

### 1.1 The owner's statements, verbatim

From `src/framework/architecture-working-map.md` §2, class `ORIGINATED`:

| Term | Statement |
| --- | --- |
| **Transformance** | "Potential or capacity becoming active expression." |
| **Transformation** | "Existing configurations changing through interaction, decomposition, combination, degradation, and reconstruction." |
| **Transcendence** | "The emergence of new capabilities, properties, relationships, or perspectives." |
| **Transalignment** | "Coordination, verification, integration, and reconnection." |

The record adds: the four are "not four isolated events"; they form a connected transformational sequence
that can operate repeatedly across the other structural levels (`INFERRED`, his inference). The order is the
order he wrote. It is not a numbering, and `T-01`…`T-04` are unassigned.

### 1.2 What each one does to a state

The statements are not definitions of conditions, so this section reads them as operations on a unit and
names what each operation changes and what it keeps. The formal type is `DERIVED` from the statement; the
table's last column is the test that would show it is wrong.

| Term | Type | Changes | Keeps | Test |
| --- | --- | --- | --- | --- |
| Transformance | **actualisation**: `P → A` | the mode of a capacity, from possible to expressed | the capacity itself | is there a capacity before, and an expression after? |
| Transformation | **reconfiguration**: `A → A'` | arrangement of parts, by interaction, decomposition, combination, degradation, reconstruction | some parts, and the fact of being actual | can the before and after be described in the same vocabulary? |
| Transcendence | **expansion**: `S → S'` | the space of description: new capabilities, properties, relations or perspectives | the unit, as the bearer | is the after **not** expressible as a rearrangement of the before? |
| Transalignment | **coordination**: `(R₁, R₂) → consistent` | the relation between records or parts | each record's content | do the two agree after the operation, with neither erased? |

The four types are mutually exclusive **as descriptions, not as events** (corrected in `11` §4.4). A compound
event can satisfy more than one test: a caterpillar becoming a butterfly is a reconfiguration of an existing
plan and also the appearance of new capabilities. The classification names the primary change and may name a
secondary one. A claimed Transcendence that passes only the Transformation test is a Transformation. A claimed
Transformance without a prior capacity is a description, not an event.

### 1.3 The sequence

`INFERRED` (the owner's own inference, given a mechanism here):

```text
   capacity (FD-05)
        |
   T1 Transformance  -> expression (FD-06)
        |
   T2 Transformation -> a better configuration of the same kind
        |
   T3 Transcendence  -> a configuration of a new kind
        |
   T4 Transalignment -> the new kind is reconciled with the record
        |
        +--> the reconciled record is the next cycle's capacity
```

Two properties make this a cycle rather than a ladder:

1. **T4 feeds T1.** Coordination produces a verified record; a verified record is a capacity for the next
   act. That is the regeneration link, and it is why the four can operate repeatedly.
2. **T3 changes the space in which T1 and T2 run.** After a Transcendence, a Transformance that was
   impossible becomes possible. The sequence is therefore not closed: each full turn can enlarge it.

`INFERRED`. The record says only that the four are connected and repeatable. The direction above is this
package's reading of the four statements in the order the owner wrote them.

### 1.4 The borrowed-capability question

The record's sharpest open question is whether a borrowed capability counts as Transcendence (decision
`D-23`; `src/framework/genie-model.md` §7 calls it moderate).

The test in §1.2 decides it, for the owner to accept or reject:

> If the capability ends when the supporting relation is removed, the space of the person's possible
> descriptions did not expand. Something was **expressed through** them. By the test, that is Transformance
> (a capacity — the helper's — becoming active expression), not Transcendence.

`INFERRED`, and it agrees with the record's own "moderate" rating without using it as evidence. The
consequence for teaching is concrete: a lesson that rents a capability must not be recorded as one that
produced a new capability. That is a rule the Story and the Game can enforce (`05` §5).

### 1.5 What is not claimed

- The four are not four stages that every process must pass.
- They are not ranked; T3 is not "higher" than T1.
- The 4 is not proven to be the same 4 as any other 4 in the record. See §5.4, where a geometric 4 turns up
  and is *not* the transformations.

## 2. V1–V8, recomputed

| # | Statement | Check | Class | Note |
| --- | --- | --- | --- | --- |
| V1 | `91 = T(13) = H(7)` | T(13) = 13·14/2 = 91; H(7) = 7·13 = 91 | `MATHEMATICAL` | holds for every n as `T(2n−1) = H(n)`, so it is **forced** and carries no design information. See `11` §1.2 |
| V2 | `365 = 4·T(13) + 1 = 13² + 14²` | 4·91 + 1 = 365; 169 + 196 = 365 | `MATHEMATICAL` | 365 is the 14th centred square |
| V3 | `42 = 6·7 = 2·T(6)` | 42; T(6) = 21 | `MATHEMATICAL` | 42 is pronic; it is **not** triangular |
| V4 | `91 = 42 + 7² = 7(6 + 7)` | 42 + 49 = 91 | `MATHEMATICAL` | see §3 for a counting reading |
| V5 | `13² = 6² + 7² + 2·6·7` | 36 + 49 + 84 = 169 | `MATHEMATICAL` | true of every pair; not a finding |
| V6 | `91 days = 13 weeks; 4 × 91 = 364 = 52 weeks` | 13·7 = 91; 4·91 = 364 | `MATHEMATICAL`, conventional | depends on the 7-day week |
| V7 | `365 = 13² + 14²` | 169 + 196 | `MATHEMATICAL` | the decomposition inside V2 |
| V8 | `lcm(42, 91) = 546 = 6·7·13` | 42 = 2·3·7; 91 = 7·13 | `MATHEMATICAL` | 42 and 91 both divide 546 |

Corrections that stay in force: 7 is the 2nd **centred** hexagonal number, not a hexagonal number; the
tropical year is about 365.2422 days, so 365 is an integer convention; 4 × 91 and 7 × 52 are one identity
written twice, because 4 × 13 = 52 (`recovery/03`).

## 3. Two readings that are new in this package

### 3.1 `91` counts the field plus the dimension self-pairs

`DERIVED` from V4, as a counting statement:

```text
42 = 6 × 7   ordered pairs (operation, aspect)
49 = 7 × 7   ordered pairs (aspect, aspect)
91 = 42 + 49 ordered pairs from the two axes that include at least one aspect
```

This does not give 91 a structure. It shows that V4 is not only algebra: `7(6+7)` is also
"every pair that has an aspect on at least one side". Whether the architecture has a use for the 49 is
`UNKNOWN`. The record is explicit that no structure is named with 91
(`master-architecture-source-inventory.md` §5), and this reading does not name one.

### 3.2 One expression generates every number the record holds

`MATHEMATICAL`:

```text
365 = 4 · 7 · (6 + 7) + 1
```

Reading it inside out: `6 + 7 = 13`; `7 · 13 = 91`; `4 · 91 = 364`; `+ 1 = 365`. So all five numbers in the
record — 13, 42, 91, 364, 365 — are terms in one expression over `{6, 7, 4, 1}`.

**What this does and does not show.** It shows the numerical register is small and exact: four inputs, one
expression, five outputs, no leftovers. It does **not** show design. Any four numbers generate many
expressions. The interest is that the record's numbers need no other inputs, not that no other expression
exists. Claiming more would be the numerology the record already refuses.

## 4. The triviality rule, applied

Low-index figurate membership is automatic: `P(s,2) = s`, `P(s,3) = 3s − 3`, `P(s,5) = 10s − 15`. So
`42 = P(15,3)` and `365 = P(38,5)` are properties of the formula, not findings. The rule is kept and now
computed (`tools/check_numbers.py`), so a later reader can see which matches are forced.

The matches that survive the rule:

| Number | Survives | Because |
| --- | --- | --- |
| 91 | triangular at 13, hexagonal at 7 | the indices 13 and 7 are not forced by a low-index formula |
| 365 | centred square at 14 | the centred-square index is not forced |
| 42 | pronic at 6 | 42 = 6 × 7 is the definition of a pronic number; this is V3 restated, not a second fact |

42 is **not** triangular, square, pentagonal, hexagonal, heptagonal or a centred square. Its only figurate
home is the pronic row, and that row is `6 × 7` written in another notation. So the field size adds nothing
to the figurate register. The richest number is 91, and 91 is the one with no structure attached.

## 5. Geometry: one construction, where there were none

The record names eight geometric items and states that nothing is constructed: circles, triangles, squares;
regular polygons and intersections; symmetry, proportion and dimensions; the golden ratio; thirteen-point
structures; seven- and thirteen-part relationships; recursive and boundary figures
(`recovery/03` §5). Four kinds of statement must be kept apart: demonstrable property, construction,
symbolic interpretation, hypothesis.

### 5.1 G-1, the thirteen-ring centred square

`CONSTRUCTION`, and it is checkable by counting:

```text
One centre cell.
Thirteen rings around it.
Ring k has 4k cells (k = 1 … 13).
Total = 1 + 4(1 + 2 + … + 13) = 1 + 4·91 = 365.
```

Each of the four quadrants of the figure is a staircase of `1 + 2 + … + 13 = 91` cells. So the same figure
shows both identities at once:

- `91 = T(13)`, as one quadrant's staircase;
- `365 = 4·T(13) + 1`, as the whole figure.

This is the standard centred-square construction. It is not invented: `n² + (n−1)²` counts exactly this
figure, and `CS(14) = 365` (`tools/check_numbers.py` verifies both).

**The ring count is forced.** A centred square with 14 layers has exactly 13 rings, and its four quadrants are
forced by the ring decomposition. So neither the 13 nor the 4 in this figure is a finding, and neither can be
used as evidence for the principalities or the transformations (`11` §2.3).

### 5.2 The same 91 is a hexagon

`H(7) = 7(2·7 − 1) = 91` is the 7th hexagonal number: a centred dot with six sides of 7. So 91 is:

- a 13-step staircase (`T(13)`), and
- a 7-ring hexagon (`H(7)`).

Two different figures, one count, and the identity between them is forced by `13 = 2·7 − 1`. That is what
the record means by V1 being the strongest result. It is a fact about figures. It is not a fact about the
principalities.

### 5.3 What the construction does not show

It does not show that the architecture is a centred square, that thirteen principalities are thirteen rings,
or that the four quadrants are the four transformations. The figure is a demonstration that the arithmetic
*can* be built, not that the architecture *is* the build. The record's warning stands.

### 5.4 The 4 is over-determined, which is a warning

`365 = 4·91 + 1` now has at least three readings of its 4:

| Reading of 4 | Status |
| --- | --- |
| the four transformations | `UNSUPPORTED`; explicitly forbidden by `integrated-architecture.md` §2.2 |
| the four quadrants of the centred square | `CONSTRUCTED` (§5.1) |
| the four seasons in the 364 + 1 calendar | `CONVENTIONAL`, not derived |

So the 4 is **not evidence for the transformations**, because it already has a geometric home. Any argument
of the form "there are four transformations because 365 = 4·91 + 1" fails on this table. That is the useful
result of building the figure.

### 5.5 What remains unbuilt

| Item | Status |
| --- | --- |
| 42 as a figure | a 6 × 7 rectangle. Nothing further is claimed |
| the golden ratio | named only. No ratio, no construction, no measurement |
| thirteen-point structures | named only. G-1 is a centred square, not a 13-point figure |
| seven- and thirteen-part relations | named only |
| recursive and boundary figures | named only |
| the slope | `UNRESOLVED`. See §7 |

## 6. Correspondences considered and rejected

| Tempting correspondence | Why it is not used |
| --- | --- |
| `42 = 3 × 14`, so three cells per cycle position | arithmetic permissiveness; no cell is assigned to a position |
| `4 × 42 = 168`, the hours in a week | no unit, no source, no function |
| 13 lunations in a year | not exact (12.37); the record does not use it |
| 4 seasons × 13 weeks = 52 weeks | true, and already covered by V6 as a convention |
| 42 months = 3.5 years | no link to the field |
| 6 and 7 as dice faces or days | no link; a count is not a correspondence |

They are listed so that a later reader does not have to rediscover why they were refused.

## 7. The slope

The handover says "the referenced slope was steeper than 2:1". The claim is not in the repository. The two
nearest quantities are a pooled slope of 0.444 points/year described as "about 1.5 times" a reference
(`out/w5-claim-audit.md:108`) and a 12:1 water ratio marked `UNRESOLVED COMPARISON`
(`research/architecture/numbers-integration.md:167`). They compare different things.

**Status: `UNRESOLVED`.** No ratio is assigned. To settle it, the owner must name the two quantities and the
axis order. Until then this package does not cite a slope.

## 8. Verdict for this document

The four transformations now have mutually exclusive tests, which is what a definition needs to be usable.
The arithmetic is correct and the triviality rule is enforced by a script. One geometric construction exists
where the record had none, and it removes the 4 of `4·91 + 1` as evidence for anything. The golden ratio, the
thirteen-point figures and the slope remain open, and none is needed for the architecture to operate.
