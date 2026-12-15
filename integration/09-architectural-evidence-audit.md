# 09. Architectural evidence audit

**Depends on:** `01-unified-model.md`; `02-registers.md`; `03-transformations-mathematics.md`;
`src/framework/architecture-working-map.md`; `src/framework/thirteenth-principality.md`;
`src/framework/registry.md`; `registry/principalities.json`.
**Feeds:** `10-model-investigations.md`; `11-mathematics-and-boundaries.md`; `13-unified-architecture.html`;
`14-unresolved-register.md`.

---

## 1. What this audit does

The previous cycle produced a model. This audit separates the model's statements by **what kind of thing each
one is**, so that no reader has to guess which parts the owner stated, which parts arithmetic proves, and which
parts this package reasoned out.

It does not accept a statement because it is elegant. It does not reject one because it is new. Each row gets a
class, a topic tag and a source.

## 2. The seven classes, and how they map to the package's vocabulary

The directive names seven classes. The package already used ten. Keeping both vocabularies would double every
table, so the directive's classes are the **headings** and the package's classes are the **values**, mapped
here once.

| Directive class | Package class(es) used below | What it means | Who can overturn it |
| --- | --- | --- | --- |
| OWNER-DEFINED | `ORIGINATED`, `OWNER-STATED`, `OWNER-INSTRUCTION` | the owner stated it, in a record or in an instruction | only the owner |
| RECOVERED | `RECOVERED` | a checked fact about the record itself, e.g. a searched absence | a new record |
| MATHEMATICALLY ESTABLISHED | `MATHEMATICAL` | arithmetic or combinatorics, recomputed by a script | nobody |
| INFERRED | `INFERRED`, `DERIVED` | a reading built here; `DERIVED` means the steps are written out and use only premises above | evidence, or the owner |
| EXPERIMENTALLY VERIFIED | (none at architecture level) | supported by a reproducible experiment on the architecture | a failed replication |
| UNRESOLVED | `UNKNOWN`, `UNRESOLVED`, `UNSUPPORTED`, `PROPOSED` | evidence is absent or insufficient | new evidence |
| CONTRADICTED | `CONTRADICTED` | conflicts with established evidence, including the owner's own labels | correction of the conflict |

**The empty class is the important one.** There is no EXPERIMENTALLY VERIFIED architectural statement in this
repository. The 76 screen tests verify software behaviour. They do not test the architecture. An architectural
experiment would need two independent coders applying, say, the four-transformation test to the same cases and
agreeing beyond chance. Nobody has run that. The class exists and is unused, and saying so is more useful than
filling it.

`OWNER-STATED` is narrower than `ORIGINATED`: it marks a statement the owner made in a cycle instruction, which
is not in the repository. It is the owner's, but a later reader cannot find it in a commit.

## 3. The register

Rows are grouped by class, strongest first. Ids are stable. A topic tag lets a reader find all rows on one
subject.

### 3.1 OWNER-DEFINED

| Id | Statement | Topic | Source |
| --- | --- | --- | --- |
| S-01 | Six, seven, thirteen, four and forty-two are five structural levels, not five unrelated lists. | levels | `architecture-working-map.md` §1 |
| S-02 | Six and seven culminate in thirteen; thirteen is the culmination and integration of the six and the seven. | thirteen | `architecture-working-map.md` §1 |
| S-03 | There are four transformations, and they describe how change occurs across the architecture. | operations | `architecture-working-map.md` §1 |
| S-04 | Six is associated with negative / bad. Seven is associated with positive / good. | polarity | `architecture-working-map.md` §1 |
| S-05 | The four terms are Transformance, Transformation, Transcendence, Transalignment, with the four one-line statements quoted in `03` §1.1. | operations | `architecture-working-map.md` §2 |
| S-06 | The forty-two intersections are individual relationships to investigate. | field | `architecture-working-map.md` §3 |
| S-07 | A cell is not automatically a law, principle or discovery; it is a location where two elements interact. | field | `architecture-working-map.md` §3 |
| S-08 | The Thirteenth connects the thirteen principalities. | thirteen | `architecture-working-map.md` §4 |
| S-09 | The Thirteenth must let the architecture examine, evaluate, correct and reconstruct its own relationships. | thirteen | `architecture-working-map.md` §4 |
| S-10 | The Thirteenth accounts for integration, recognition, evaluation, verification and recursive correction of consequences throughout the system. | thirteen | `thirteenth-principality.md` |
| S-11 | The Thirteenth is not the principle of unintended consequences. | thirteen | `thirteenth-principality.md` |
| S-12 | The nine-step chain, from intended through corrected or reconstructed. | thirteen | `thirteenth-principality.md` |
| S-13 | The ten consequence cases, including non-occurrence and late significance. | thirteen | `thirteenth-principality.md` rev 2 |
| S-14 | Three distinctions must remain intact: a failed intention is not an unintended consequence; an anticipated non-occurrence is not a failure; an unexpected consequence is not necessarily harmful. | thirteen | `thirteenth-principality.md` rev 2 |
| S-15 | No verified original definition of `P-01`–`P-12` has been recovered. | principalities | `architecture-working-map.md` §7 |
| S-16 | `P-13` is not the last of thirteen equals. | thirteen | `registry.md`; `registry/principalities.json` |
| S-17 | The twelve labels from UNITY to ORDERED MULTIPLICITY are owner labels, not repository names. | principalities | `registry/principalities.json` |
| S-18 | Zero is potential, not absence; infinity is continuation, not a finite successor; the cycle returns to zero. | cycle | cycle-1 instruction, `OWNER-STATED` |
| S-19 | The present is the point at which potential becomes actual. | time | cycle-1 instruction, `OWNER-STATED` |
| S-20 | The six-term method: decomposition, generation, verification, integration, completion, regeneration. | operations | this cycle's directive, `OWNER-INSTRUCTION` |
| S-21 | Form is function and function is form. | method | this cycle's directive, `OWNER-INSTRUCTION` |
| S-22 | Do not mistake missing documentation for missing ideas. | method | this cycle's directive, `OWNER-INSTRUCTION` |
| S-23 | Satan was the control in the experiment. | control | `recovery/05-satan-as-control.md`, `OWNER-STATED` proposition |

### 3.2 RECOVERED

| Id | Statement | Topic | Source |
| --- | --- | --- | --- |
| S-24 | No process name exists in any of the nine commits or the duplicate corpora. | operations | `02` §1.1; searched with `git grep` over `git rev-list --all` |
| S-25 | `FP-01`–`FP-06` occur only as reserved identifiers. | operations | `registry.md` |
| S-26 | The seven aspect names were supplied on 12 December 2026 and marked a working scaffold by the owner. | aspects | `integrated-architecture.md` §2.3 |
| S-27 | The record itself warns that whether each pair is a true complement is not established. | aspects | `integrated-architecture.md` §2.3 |
| S-28 | The earlier `foundational-numbers.md` recorded 6 and 7 as complementary symbolic groupings with no polarity; the polarity is an addition. | polarity | `foundational-numbers.md`; `architecture-working-map.md` §1 |
| S-29 | The four transformation names were developed in earlier project discussion; no earlier written record exists in the repository. | operations | `architecture-working-map.md` §2 |
| S-30 | `T-01`–`T-04` are not assigned to the four names. | operations | `registry.md` |
| S-31 | The 13 × 13 grid in the audit is an audit construct; the native matrix is 6 × 7. | field | `registry.md` rev 6 |
| S-32 | 91 and 365 had no named structural counterpart in the record. | mathematics | `architecture-working-map.md` §6 |
| S-33 | The record distinguishes demonstrable property, construction, symbolic interpretation and hypothesis, and forbids presenting one as another. | method | `foundational-numbers.md` |
| S-34 | The defect register holds 48 rows: 21 closed, 23 open, 3 partly, 1 info. | software | `audit/2026-12-12/system/10-defect-register.csv` |
| S-35 | 36 URLs appear in the corpus; 24 respond; 2 have content verified. | sources | `07` §4 |

### 3.3 MATHEMATICALLY ESTABLISHED

| Id | Statement | Topic | Source |
| --- | --- | --- | --- |
| S-36 | 6 + 7 = 13. | arithmetic | `check_numbers.py` |
| S-37 | 6 × 7 = 42. | arithmetic | `check_numbers.py` |
| S-38 | 42 is pronic and is not triangular, square, pentagonal, hexagonal, heptagonal or a centred square. | arithmetic | `check_numbers.py` |
| S-39 | 91 = T(13) = H(7), and this holds for every n as T(2n−1) = H(n), so it is a theorem, not a coincidence. | arithmetic | `check_numbers.py`; §4.1 below |
| S-40 | 91 = 42 + 49 = 7(6 + 7). | arithmetic | `check_numbers.py` |
| S-41 | 365 = 4·91 + 1 = 13² + 14², and 365 is the 14th centred square. | arithmetic | `check_numbers.py` |
| S-42 | 13² = 6² + 7² + 2·6·7. | arithmetic | `check_numbers.py` |
| S-43 | lcm(42, 91) = 546 = 6·7·13. | arithmetic | `check_numbers.py` |
| S-44 | 42 is not divisible by 13, and 42 / 12 = 3.5, so neither an equal thirteen-way nor an equal twelve-way partition of the field exists. | arithmetic | `check_numbers.py` |
| S-45 | The centred square of side 14 has exactly 13 rings, and this count is forced by the construction, not chosen. | geometry | `11` §2 |
| S-46 | A set of odd size has a fixed point under a reversal involution; a set of even size need not. | geometry | `11` §3.1; standard combinatorics |
| S-47 | Periodic crystals admit 2-, 3-, 4- and 6-fold rotational symmetry, and exclude 5- and 7-fold (crystallographic restriction). | physics | external, textbook; **not** verified against a source in this repository |
| S-48 | A single parity symbol is what an even-length message needs to carry a check on itself. | information | external, textbook; analogy only, see `10` §4.5 |

Rows S-47 and S-48 are mathematics and physics that this package uses as **comparisons**, not as evidence for
the architecture. They carry an external-knowledge mark and are not counted as support.

### 3.4 INFERRED and DERIVED

| Id | Statement | Class | Topic | Source |
| --- | --- | --- | --- | --- |
| S-49 | The five levels fill five distinct roles: two generators, their sum, their product, one operator set. | `DERIVED` | levels | `01` §6 |
| S-50 | The seven aspects read as three pairs and one medium. | `INFERRED` | aspects | `01` §3 |
| S-51 | The six operations pair, giving six pairs plus a medium for thirteen. | `DERIVED` from S-50 + S-20 | aspects | `01` §7.1 |
| S-52 | Thirteen is the size of the union of the two axes, because no operation is an aspect. | `DERIVED` | thirteen | `10` §1.2 |
| S-53 | Two readings of `P-13` survive: a medium that carries the record, and an integrator that operates on the twelve. The owner's verbs fit the second better. | `INFERRED` | thirteen | `10` §1.4 |
| S-54 | The cycle is a spiral that carries a record. | `INFERRED` | cycle | `01` §7.3 |
| S-55 | The twelve principalities are profiles over the field rather than a partition. | `INFERRED`, now **downgraded** | principalities | `10` §3.4 |
| S-56 | The twelve labels match the twelve ordinals one to twelve, with the thirteenth as the integrator. | `INFERRED` | principalities | `10` §3.5 |
| S-57 | If the six pair as three pairs, the 42 field is 21 mirrored cell-pairs. | `DERIVED` | field | `10` §6.3 |
| S-58 | The polarity, read structurally, is acentric versus centred, and that is the same distinction as no-medium versus medium. | `DERIVED` from S-46 + S-50 | polarity | `10` §4.3 |
| S-59 | The four transformations are four kinds of change, and they can co-occur in one event; exclusivity holds for a chosen *description*, not for an event. | `INFERRED` | operations | `11` §4 |
| S-60 | A borrowed capability is Transformance, not Transcendence. | `INFERRED` | operations | `11` §4.6 |
| S-61 | The six are procedures and the four are outcomes; the mapping is many-to-many, which is why the two levels do not duplicate. | `INFERRED` | levels | `10` §5.3 |
| S-62 | The event coordinates describe a situation, not an event ontology; they do not carry relations, norms or second-order observation. | `INFERRED` | time | `10` §7.4 |
| S-63 | The perspective page's both-view composition is correct: x preserved, z reversed. | `DERIVED` from measurement | software | `12` §2 |
| S-64 | The `longestRun` comment states the search contract correctly; only the test name implied a value cap. | `DERIVED` from code and tests | software | `12` §3.1 |

### 3.5 CANDIDATE

| Id | Statement | Topic | Source |
| --- | --- | --- | --- |
| S-65 | Six is the number of the process axis. | levels | `architecture-working-map.md` §1, the owner's own working hypothesis |
| S-66 | Seven is the number of the aspect axis. | levels | same |
| S-67 | 42 is the intersection matrix, six rows by seven columns. | field | same, his proposed interpretation |
| S-68 | `H-01`: the six-term method is the six processes, in order. | operations | `02` §1.3 |
| S-69 | `P-1`: the six processes are three complementary pairs. | operations | `01` §9 |
| S-70 | `P-2`: the six process-pairs line up with the six aspect-pairs. | aspects | `01` §9 |
| S-71 | The Thirteenth is the medium at principality level. | thirteen | `01` §7.1, prediction P-3 |

### 3.6 UNRESOLVED

| Id | Statement | Topic | What is missing |
| --- | --- | --- | --- |
| S-72 | The name and function of each of the six processes. | operations | one list from the owner |
| S-73 | The definition of each of `P-01`–`P-12`. | principalities | the owner states none is recovered |
| S-74 | Whether the twelve are ordinals, regions, domains, functions or another kind. | principalities | one owner sentence; S-56 is the leading candidate |
| S-75 | Whether the polarity is symbolic, structural or moral. | polarity | the owner's ruling; this package proceeds on the structural reading and says so |
| S-76 | The mechanism by which `P-13` integrates. | thirteen | no worked instance |
| S-77 | What the 49 aspect self-pairs would be for. | mathematics | no structure named in the record |
| S-78 | The slope: which two quantities, in which axis order. | mathematics | the claim is not in the repository |
| S-79 | Whether a fifth event coordinate is needed for relations. | time | proposed in `10` §7.5, not adopted |
| S-80 | The content of all 42 cells. | field | both axes |
| S-81 | `D-03` and `D-14`–`D-17`, ethics; the written ethics decision. | release | an ethics body |

### 3.7 CONTRADICTED

| Id | Statement | What contradicts it | Consequence |
| --- | --- | --- | --- |
| S-82 | A principality cannot be a synonym of one of the seven aspects (constraint K-5 in `02` §3.3). | The owner's own label `P-07` is `FOUNDATIONAL DIMENSIONS`, which is the name of the aspect axis. | K-5 is withdrawn. Any constraint that forbids the owner's own label is a constraint on the wrong object. |
| S-83 | The twelve principalities are regions or profiles of the 42-cell field (constraint K-1). | K-1 rests on 42 not dividing by 12, and divisibility is not a structural requirement. A structure need not divide into another to relate to it. | K-1 is withdrawn as a *proof*. The profile model survives only as one candidate (`10` §3.4). |
| S-84 | The seven-aspect model fills the 13-part cycle. | The cycle has positions 0 and ∞, which the seven do not contain. | The claim narrows to positions 1–13. |

## 4. Three findings from the audit itself

### 4.1 `91 = T(13) = H(7)` cannot support the architecture

The identity is true for **every** n: `T(2n−1) = (2n−1)(2n)/2 = n(2n−1) = H(n)`.

So `13 = 2·7 − 1` and `91 = T(13) = H(7)` are two views of one algebraic identity. The previous document called
this "the strongest result in the set". Mathematically it is the strongest identity. As **evidence for the
architecture it is the weakest**, because it holds whatever numbers were chosen, as long as one is twice the
other minus one. It cannot show that 13 and 7 belong together. It only shows that if they do, this identity
follows.

Correction applied in `03` §2 and `11` §1.

### 4.2 The polarity and the pairing model are the same claim

The owner's polarity says 6 is negative and 7 positive. The pairing model says the seven are three pairs plus
an unpaired medium, and the six are three pairs with nothing left over.

Combine them with S-46: a set of seven can have a fixed point under reversal; a set of six cannot. Then
"negative" and "positive" are **acentric** and **centred** — the same distinction as "no medium" and "medium".

This is the best result of the audit, and it is `DERIVED` from two premises, one of which (`P-1`) is a
prediction. It is not established. It is also the only reading found that explains the owner's polarity without
giving it moral content, which is what this cycle's directive asked for.

### 4.3 The principalities may not be field structures at all

The twelve labels are ordinal-specific. `PERFECT NUMBER` belongs at 6. `FOUNDATIONAL DIMENSIONS` belongs at 7,
because there are seven dimensions. `THREEFOLD COMPLETION` belongs at 9. `DECAD` at 10. `BEYOND TEN` at 11.
`ORDERED MULTIPLICITY` at 12.

The simplest reading is that the labels name the **character of each count from one to twelve**. Under that
reading the principalities are not regions, profiles or domains of the 42-cell field, and the whole
divisibility argument becomes irrelevant — which is what the directive said about it.

`10` §3 tests this reading against five alternatives and keeps it as a candidate, not a definition.

## 5. What follows for the package

| Consequence | Where applied |
| --- | --- |
| K-1 and K-5 are withdrawn; the constraints are rebuilt around function, not shape | `02` §3.3 |
| The profile model is one candidate, not the leading one | `01` §7.2; `10` §3 |
| `P-13`'s medium reading is one of two survivors | `01` §7.1; `10` §1 |
| 13 is first of all the union count of the two axes | `10` §1.2 |
| V1 is a theorem and carries no design information | `03` §2; `11` §1 |
| The four transformations are not mutually exclusive as events | `03` §1.2; `11` §4 |
| The polarity is structural at its foundation | `02` §4; `10` §4 |

No row in this register was invented to fill a gap. Eight rows are UNRESOLVED because the evidence is absent,
and one whole class is empty because no architectural experiment has been run.
