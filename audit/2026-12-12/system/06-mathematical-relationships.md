# Mathematical relationships — verification and structural reading

**Status:** audit document, 12 December 2026. Documentation only; the study is frozen.
**Method:** every equation below is computed by
`audit/2026-12-12/system/tools/numbers_check.py`; output in `numbers_check.out.txt`.
**Labels:** `IDENTITY` (true for the stated terms, or for every term in a family),
`COINCIDENCE` (a true arithmetic fact with no general necessity), `STRUCTURE` (a chosen
interpretation, `PROPOSED`). A true equation is never evidence of design intent.

---

## 1. The eight equations

| # | Equation | Computed | Classification |
| --- | --- | --- | --- |
| 1 | 3 × 3 = 9 | 9 | `IDENTITY` |
| 2 | 6 + 7 = 13 | 13 | `IDENTITY` |
| 3 | 6 × 7 = 42 | 42 | `IDENTITY` |
| 4 | 7 × 13 = 91 | 91 | `IDENTITY`, given 13 = 6 + 7 |
| 5 | 1 + 2 + … + 13 = 91 | 91 | `IDENTITY` (Gauss sum) |
| 6 | 13 × 14 / 2 = 91 | 91 | `IDENTITY`, same as 5 |
| 7 | 4 × 91 + 1 = 365 | 365 | `IDENTITY`, but 365 is a calendar convention |
| 8 | 7 × 52 + 1 = 365 | 365 | `IDENTITY`, same as 7 |

**All eight are true.** The tool prints each value and `TRUE`; that is all the arithmetic
establishes.

**Equations 4, 5 and 6 are one fact, not three.** Because `13 = 6 + 7`, the product is
`7 × 13 = 7(6 + 7) = 42 + 49`. Also `13 × 14 / 2 = 91` is the triangular-number formula. So
`91 = 7 × 13 = T(13)`, and those are three ways of writing one relation. The project's
`integrated-architecture.md` already states this: "13, 42 and 91 are one identity seen three
ways, not three confirmations." The audit agrees, by computation.

**Equations 7 and 8 are one fact, not two.** `4 × 91 = 364` and `7 × 52 = 364` and
`13 × 28 = 364`. Both equations are `364 + 1`. `historical-layer.md` §1 records this. The two
lines are not independent evidence for anything.

**Nothing at 6 is distinguished.** For every consecutive pair `a, a+1`, with `S = 2a+1`,
`P = a(a+1)` and `Q = (a+1)S`, the identity `Q = T(2a+1)` holds. At `a = 6` it gives 91; at
`a = 5` it gives 66; at `a = 7` it gives 120. The property is general. A framework that treats
the `a = 6` case as special is selecting one instance of a general identity.

---

## 2. What the arithmetic adds

Also true:

- `42` is **pronic** (`6 × 7`), the 5th Catalan number (`C5 = 42`), and the number of integer
  partitions of 10 (`p(10) = 42`). `42` is **not** triangular: `T(8) = 36`, `T(9) = 45`.
- `91` is `T(13)`, is `7 × 13`, is **not prime**, and is the 6th centered hexagonal number
  (`3k(k−1)+1` at `k = 6`).
- `365` is **not prime**: `365 = 5 × 73`. It is also `13² + 14²` and `10² + 11² + 12²`.
- `13` is prime, the 6th prime, `F7`, an emirp, and a **Wilson prime**
  (`12! ≡ −1 mod 13²`).

`COMPUTED`. Each of these is a real property. None of them implies that a designer chose the
number, and several of them are shared by numbers the framework does not use.

**A tool error, kept on the record.** The first `is_wilson_prime` compared the remainder to
`p − 1`, not `p² − 1`, and reported 13 as not a Wilson prime. The fix reports `True`. The wrong
result was in `numbers_check.out.txt` before the fix: a live example of why a passing test is
not a proof.

---

## 3. The 3 × 3 matrix

Three perspectives (factual, conceptual, metaphorical) × three domains (observer, system,
environment) gives nine cells:

| | factual | conceptual | metaphorical |
| --- | --- | --- | --- |
| **observer** | 1 | 2 | 3 |
| **system** | 4 | 5 | 6 |
| **environment** | 7 | 8 | 9 |

`IDENTITY`: the count is 9. The content of the nine cells is `PROPOSED` and, in the repository as
it stands, **empty**. The matrix is a prompt for nine questions. It is not nine findings, and no
document in the repository fills a cell with evidence. The count of cells is not evidence that
the partition is correct.

**A caution the matrix invites.** A factual claim can be checked against evidence; a
metaphorical reading can only be judged for usefulness. One grid suggests they carry the same
warrant. They do not.

---

## 4. The 6 + 1 + 6 architecture

`6 + 1 + 6 = 13`. `COMPUTED`.

This matches the construction in `thirteen-position-loop.md`: six foundations in two modes
(condition and product) plus Time as the junction. That document is explicit that the count is a
**result of its rule (M)**, not an input, and it reports that (M) passes clearly for **two** of
the six foundations, weakly for three, and not at all for one. Its own conclusion is:
"Thirteen is constructible. It is not thereby established."

So `6 + 1 + 6` is arithmetically true and structurally **conditional**. The middle `1` is the
weakest element: the same document says position 13 earns its place only if the transition
relation has a property that no position has, and it marks both candidate properties `OPEN`.

A presentational centre would make `6 + 1 + 6` the same thirteen as `6 × 2 + 1`. Reordering is
not a second finding.

---

## 5. Six processes and seven foundations — candidate mappings

The repository does not define "the six processes" in one canonical place.
`na-01-relationship-architecture.md` line 124 marks "the node 6 corresponds to the six processes"
as **INFERRED, not established**: "A count is not a correspondence."
`numerical-architecture-synthesis.md` line 78 says the cluster "does not require six and seven to
be *foundations*". The mapping is open.

Three candidates follow. **All three are `PROPOSED`. None is approved, and none should be
reported as confirmed.**

**M1 — Ordered.** Principality 1 (Potential) ↔ Subjectivity, 2 (Activation) ↔ Objectivity,
3 (Expression) ↔ Inside, 4 (Interaction) ↔ Outside, 5 (Deconstruction) ↔ Potentiality,
6 (Reconstruction) ↔ Actuality; Time is the seventh foundation and the junction.
*Advantage:* six processes map to six foundations, and Time stays the junction.
*Contradiction:* this is 6 + 1, not 6 + 7. The equation then describes the loop's two modes, not
six processes plus seven foundations. Both readings reach 13; they are not the same structure.

**M2 — Semantic.** Potential ↔ Potentiality, Activation ↔ Subjectivity, Expression ↔ Objectivity,
Interaction ↔ Outside, Deconstruction ↔ Inside, Reconstruction ↔ Actuality; Filter ↔ Time.
*Advantage:* the first pairing is nearly a tautology and the last pair is defensible: filtering is
what a time-step does. *Contradiction:* Filter is principality 7, not one of the six processes.
Mapping it to a foundation makes the seventh foundation a process, which crosses the categories
the mapping is supposed to relate.

**M3 — Transitional.** The six processes are the six transitions in the loop, not
principalities 1–6.
*Advantage:* matches the loop's twelve positions exactly. *Contradiction:* the project would have
two unrelated sixes, and `6 × 7 = 42` would multiply transitions by foundations, which has no
stated meaning.

**What the arithmetic can and cannot do here.** All three candidates satisfy `6 + 7 = 13`. The
equation therefore **cannot choose between them**, and it cannot confirm any of them. A mapping
needs a semantic test: for each pair, name a phenomenon that the process explains and the
foundation does not, and the reverse. Until that test exists, the mapping is a proposal.

---

## 6. Twelve differentiated components and the thirteenth

`12 + 1 = 13`. `COMPUTED`.

Twelve is `6 × 2` in the loop construction; the thirteenth is Time. That is §4 counted
differently. The load-bearing question is distinctness: the loop document tests it and finds that
four of the six foundation pairs do not clearly pass its own rule. The twelve are **twelve
positions on paper**, not twelve demonstrated components.

---

## 7. Verdict on the numerical architecture

1. Every listed equation is true. `COMPUTED`.
2. They reduce to two facts, not eight: the identity around 6, 7, 13, 42, 91, and the calendar
   fact 364 + 1. Neither is evidence of intent.
3. `13 = 6 + 7` fits at least three non-equivalent partitions. The arithmetic underdetermines
   the architecture.
4. The project's own documents already state points 1–3; this audit confirms them by computation
   and finds no arithmetic contradiction in the files searched.
5. The risk is a reader treating a true equation as confirmation of a chosen structure. The
   label for that is `PROPOSED`, and it must stay attached wherever the numbers appear.
