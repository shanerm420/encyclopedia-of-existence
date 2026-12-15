# 05. The unified knowledge architecture

**Depends on:** `01-unified-model.md`; `02-registers.md`; `04-matrix-42.md`.
**Feeds:** `06-time-perspective-control.md` §3 (the perspective lesson is a record in this model);
`08-completion.md`.

Sources recovered in cycle 1 and reused here: `recovery/06-encyclopedia-architecture.md`,
`research/encyclopedia/miniature-01.md`, `research/architecture/story-game-integration.md`,
`corpus/educational-access.md`.

---

## 1. The concept record

One record per concept, shared by the Encyclopedia, the Story and the Game. This extends the schema in
`recovery/06` §4 with the architecture coordinates from this package. Nothing here is filled for a concept
that has no evidence.

| Field | Type | Purpose |
| --- | --- | --- |
| `concept_id` | string, never reused | stable identity |
| `claim` | one sentence at full precision | what is asserted |
| `status` | `ESTABLISHED` / `CONTESTED` / `PROPOSED` / `UNKNOWN` | evidentiary standing |
| `source` | citation or `OWNER` | where the claim comes from |
| `uncertainty` | string | what is not settled |
| `domain` | `D01`…`D18` | subject home |
| `cells` | list of `MX-42[...]` | which intersections it instantiates (may be empty) |
| `stage` | 0–13 or `none` | its position in the cycle, if it has one |
| `transformation` | `T1`…`T4` or `none` | the kind of change the claim describes |
| `levels` | `L1`…`L5` | five presentations of the same claim |
| `story` | episode and beat | where the narrative carries it |
| `game` | rule and mechanic | how a learner tests it |
| `reconstruct` | screen and step | where the learner rebuilds after failure |
| `depends_on` | list of ids | upstream concepts |
| `invalidates` | list of artefact ids | what must be re-checked if the claim changes |

The last field is what makes the system maintainable. A claim is not a paragraph; it is a node with
dependants, and changing it has a cost that can be listed.

`cells`, `stage`, `transformation` and `levels` are the integration with this package. An empty `cells` list
is allowed and common: most claims are not about the axes. A record that *forces* every claim into a cell
would be the premature integration the directive forbids.

## 2. The domain set

### 2.1 Recovered and proposed

`RECOVERED`: twelve domains, `D01`–`D12` (`research/encyclopedia/miniature-01.md`). Three are built; nine are
names.

`PROPOSED`: six more, because the directive's scope has areas the twelve do not cover. They are marked
`PROPOSED` and need the owner's ruling. They are not replacements.

| Id | Domain | Status | Coverage today |
| --- | --- | --- | --- |
| `D01` | Energy | recovered | 3 artefacts |
| `D02` | Matter | recovered | built |
| `D03` | Life | recovered | built |
| `D04` | Information | recovered | name only |
| `D05` | Mathematics | recovered | name only |
| `D06` | Earth and climate | recovered | name only |
| `D07` | Human body | recovered | name only |
| `D08` | Mind and behaviour | recovered | name only |
| `D09` | History | recovered | name only |
| `D10` | Engineering | recovered | name only |
| `D11` | Language and meaning | recovered | name only |
| `D12` | Practical craft | recovered | name only |
| `D13` | Philosophy and metaphysics | **proposed** | none |
| `D14` | Religion and mythology | **proposed** | none |
| `D15` | Art, creativity and expression | **proposed** | none |
| `D16` | Education and methods of learning | **proposed** | none |
| `D17` | Systems, relationships and transformations | **proposed** | the architecture itself |
| `D18` | Astronomy and cosmology | **proposed** | none |

### 2.2 Why six were added

The directive lists nineteen scope areas. Twelve recovered domains cover thirteen of them. The six that had
no home are exactly the six above. The mapping is explicit so that no area is silently dropped:

| Directive scope area | Domain |
| --- | --- |
| Mathematics, numerical systems | `D05` |
| Geometry and spatial structure | `D05` |
| Physics and energy | `D01` |
| Chemistry and materials | `D02` |
| Biology, genetics, DNA | `D03` |
| Astronomy and cosmology | `D18` |
| Time, space, dimensionality | `D05`, with `D13` for the metaphysical reading |
| Information and computing | `D04` |
| Technology and engineering | `D10` |
| Language and communication | `D11` |
| History and civilisation | `D09` |
| Geography and environment | `D06` |
| Philosophy and metaphysics | `D13` |
| Religion and mythology | `D14` |
| Psychology, perception, cognition | `D08` |
| Art, creativity, expression | `D15` |
| Practical knowledge | `D12` |
| Education and learning | `D16` |
| Systems, relationships, transformations | `D17` |

`D17` is unusual and deliberate: the architecture is itself a subject, and the encyclopedia should be able to
describe its own structure as a domain. That is the "encyclopedia of the encyclopedia" requirement in
practice, not in metaphor.

### 2.3 The 16 content folders are not the 18 domains

`RECOVERED`: `content/` has 16 folders, all with `.gitkeep`. They are not a mapping onto the domains.
`consciousness`, `mythology` and `principalities` have no recovered domain; `D07 Human body` has no folder.
Any mapping is `PROPOSED`. This package does not equate them.

## 3. Traceability across subjects

### 3.1 The rule

> The same word does not mean the same concept in two disciplines.

So a cross-reference is not a link between words. It is a link between **concepts** with a stated relation
type:

| Relation | Meaning | Example |
| --- | --- | --- |
| `same` | one concept, two names | "transformation" in the architecture and "change of configuration" in chemistry, **only if** both satisfy the test in `03` §1.2 |
| `analogous` | the structures correspond; the entities do not | a cell's differentiation and a concept's specialisation |
| `contrasted` | the two are defined against each other | reversible and irreversible processes |
| `distinct` | the words match; the concepts do not | "energy" in physics and "energy" in a wellness advertisement |
| `depends` | one cannot be stated without the other | a claim about a genome depends on a claim about a cell |

`distinct` is a real relation and must be recorded. A knowledge system that only records connections becomes
a system of false friends.

### 3.2 What "traceable across subjects" means here

A concept that involves transformation should be findable in mathematics, biology, physics, technology,
language and philosophy. That is a query over `transformation` and `relation`, not a merged article. The
Encyclopedia shows:

1. the concept's own record;
2. every record with a `same` or `analogous` relation, with the relation type;
3. every record with a `distinct` relation, so the reader sees where the word misleads.

## 4. Progressive access

`RECOVERED`: five access levels, `L1` first contact, `L2` story, `L3` explanation, `L4` full record, `L5`
working record (`corpus/educational-access.md`). The invariant is exact:

> the same claim, the same source, the same uncertainty at every level; only the route changes.

The fidelity test: an `L1` reader and an `L5` reader must not disagree about what is true. No content is
removed for a younger reader; the route changes.

This is why `levels` is a field with five entries and not a difficulty dial. If `L1` and `L5` disagree, one of
them is wrong and the record is broken.

## 5. The three forms

| Form | Supplies | Cannot supply |
| --- | --- | --- |
| **The Encyclopedia of Existence** | the structured record: claims, sources, status, cross-references | motivation, sequence, felt stakes |
| **The Story of Life** | sequence, character, consequence, memory | precision, citation, testability |
| **The Game of Life** | action, feedback, failure that is safe to make | truth; a game can teach a false rule perfectly |

### 5.1 The connection rule

`RECOVERED`, and it is the strongest rule in the educational record:

> every claim in the Game must be traceable to a claim in the Story, and every claim in the Story must be
> expressible as a rule in the Game.

Where a claim cannot become a rule, that is a finding about the claim. It is not a reason to add a rule.

### 5.2 The missing stage, and where it is now

`RECOVERED`: the educational record has Observe, Distinguish, Model, Test, Evaluate and partly Correct — and
**Reconstruct is absent** (`research/architecture/story-game-integration.md` §3).

The reconstruction screens are the project's first implementation of that stage: a learner commits an
explanation, meets evidence that contradicts it, names the assumption that failed, states what survived,
revises, predicts again, and states a refutation condition. That is Reconstruct, in software, with the
learner's own text as the object.

So the three forms now have a joint:

```text
Encyclopedia  supplies the claim and its status
Story         supplies the sequence in which the claim is met
Game          supplies the rule that lets the claim be tested
Reconstruct   supplies the repair after the rule fails  <- the screens
```

### 5.3 The shared-record fields that make the joint work

`story`, `game` and `reconstruct` are required in the schema of §1 for any concept that appears in more than
one form. A concept that appears in the Encyclopedia only may leave them empty. A concept that appears in the
Game must have all three, because the connection rule runs through them.

## 6. One vertical slice

The directive asks for a working slice, not more domains. Here is one, using material that exists.

### 6.1 The concept

| Field | Value |
| --- | --- |
| `concept_id` | `C-ENERGY-CEILING-001` (assigned by this package) |
| `claim` | For a heat engine between reservoirs at 800 K and 300 K, no cycle converts more than `1 − 300/800 = 0.625` of the absorbed heat into work. |
| `status` | `ESTABLISHED` in physics; **not verified in this project** (source register, `07` §3) |
| `source` | textbook thermodynamics, not cited in the repository; the scenario is in `prototype/reconstruction.html` |
| `uncertainty` | the exact statement needs a reversible-cycle condition and a definition of "absorbed heat" |
| `domain` | `D01` Energy |
| `cells` | `MX-42[FP-03|FD-02]`, `MX-42[FP-02|FD-06]`, `MX-42[FP-01|FD-03]` (`INSTANCE` only) |
| `stage` | `none` — the claim is not a stage of the cycle |
| `transformation` | `T2` Transformation (energy changes configuration; the ceiling limits how much) |
| `depends_on` | a claim about conservation of energy; a claim about reversible processes |
| `invalidates` | `reconstruction.html` scenario text; the prediction check; any episode or game rule that uses the number 0.625 |

### 6.2 The five access levels, one claim

| Level | Route | Text |
| --- | --- | --- |
| `L1` | first contact | A engine cannot turn all of its heat into work. Some must go to the cold side. |
| `L2` | story | The engineer raised the hot side and expected more power. The cold side had not moved, and the gain was smaller than the estimate. |
| `L3` | explanation | The best possible fraction is one minus the cold temperature over the hot temperature. With 300 K and 800 K that is 0.625. |
| `L4` | full record | The claim, its conditions, its source status, its uncertainty, and the three cells it instantiates. |
| `L5` | working record | The derivation, the definitions of reversible and absorbed heat, and the assumptions that would change the number. |

Same claim, same uncertainty, five routes. An `L1` reader who says "no engine is perfect" and an `L5` reader
who says "the Carnot bound is 0.625 here" do not disagree.

### 6.3 The Game rule, and the Reconstruct step

| Element | Content |
| --- | --- |
| Rule | A prediction above `1 − Tc/Th` is rejected, and the rejection states the bound. |
| Mechanic | raise the hot reservoir, predict the new ceiling, commit before seeing the check |
| Reconstruct | the screen's sequence: commit, meet the contradiction, name the failed assumption, state what survived, revise, predict again, state a refutation |
| Story beat | `PROPOSED`; no episode exists for this concept in the record |

The Game rule exists in code today (`prototype/reconstruction.html`, steps `s1`–`s7`). The Story beat does
not. That is the slice's honest status: 2 of 3 forms, 5 of 5 levels written, 0 of 1 episodes.

## 7. What "in the encyclopedia" requires

A concept may enter the Encyclopedia when it has:

1. a one-sentence claim at full precision;
2. a status from the four allowed values;
3. a source, or the word `OWNER`, or the word `UNSOURCED`;
4. a stated uncertainty — which may be "none known", but must be written;
5. a domain;
6. five presentations that pass the fidelity test.

It may enter the Story only with a sequence. It may enter the Game only with a rule. It may enter
Reconstruct only with a check that can fail.

A concept that fails 3 or 4 is not excluded from investigation. It is excluded from **assertion**. The
directive requires the knowledge universe to stay open; this rule keeps it open without letting unlabelled
claims travel.

## 8. Coverage, measured

| Measure | Value | Source |
| --- | --- | --- |
| Recovered domains with any artefact | 3 of 12 | `recovery/06` §2 |
| Domains total, after proposal | 18 | this document |
| Access levels defined | 5 of 5 | `educational-access.md` |
| Access levels applied to a full slice | 1 (this section) | this document |
| Story/Game/Encyclopedia joints specified | 1 | §6 |
| Concepts in the shared record | 1 (`C-ENERGY-CEILING-001`) | this document |

One slice is a system in miniature. Eighteen empty domains are a plan. The next cycle should build the second
slice, not the tenth domain.
