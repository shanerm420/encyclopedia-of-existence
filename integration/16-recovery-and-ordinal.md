# 16. The polarity, the ordinal sequence, the Thirteenth, and the final recovery

**Depends on:** `09-architectural-evidence-audit.md`; `10-model-investigations.md`;
`src/framework/architecture-working-map.md`; `src/framework/thirteenth-principality.md`;
`src/framework/open-architecture-decisions.md`; `registry/principalities.json`.
**Feeds:** `17-field-coordinates-transform.md`; `19-owner-recovery-package.md`; `20-completion.md`.

---

## 1. The polarity: the ruling, the operation, and its limits

### 1.1 The ruling

`OWNER-DEFINED`, received with this cycle's directive: **structural first.** The 6/7 polarity is structural at
its foundation. Symbolic and moral readings are expressions of that structure, not its definition. The question
is closed, and this package does not ask it again.

### 1.2 The operation, stated exactly

On a sequence of `n` positions numbered `1 … n`, **reversal** is the map

```text
r(i) = n + 1 − i
```

It is an involution: `r(r(i)) = i`. Its fixed points are the positions that reversal does not move:

```text
i = n + 1 − i   ⇔   i = (n + 1) / 2
```

That is an integer exactly when `n` is odd. So:

| Count | Fixed points | Pairs | Structure |
| --- | --- | --- | --- |
| 6 | none | (1,6), (2,5), (3,4) | three pairs, nothing left |
| 7 | position 4 | (1,7), (2,6), (3,5) | three pairs, one centre |

`MATHEMATICAL`, and now computed for `n = 1 … 13` by `check_numbers.py` (17 checks).

The structural difference between six and seven is therefore **exactly one element**: a position that pairs with
itself. Six has none. Seven has one, and it is the middle.

### 1.3 The consequence for the polarity

| Statement | Class |
| --- | --- |
| An even count can be partitioned into pairs with nothing left over; an odd count cannot | `MATHEMATICAL` (parity) |
| Under reversal, the one unpaired position of an odd sequence is its centre | `MATHEMATICAL` |
| Six is therefore **acentric** and seven is **centred** | `DERIVED` from the two rows above |
| "Negative" and "positive", read structurally, mean "without a centre" and "with one" | `INFERRED` reading of the owner's words |

**The limit, and it is a real one.** The parity fact is about counts. The centring fact needs an *arrangement* —
a sequence. The owner gave the seven aspects as a **list of names**, and he has not said the list is a sequence
whose middle is significant. So the safe statement is:

> Six has no unpaired member. Seven has exactly one. If the seven are read as a reversed sequence, that member
> is the centre.

The conditional must stay. Without it, the model would claim more than the record holds.

### 1.4 A correction to the previous cycle, and what it reveals

The previous cycle wrote "six has no fixed point under reversal; seven has one" without checking it against the
owner's written order of the seven names:

```text
1 Subjectivity   2 Objectivity   3 Inside   4 Outside   5 Potentiality   6 Actuality   7 Time
```

Reversal on **that** sequence pairs `(Subjectivity, Time)`, `(Objectivity, Actuality)` and
`(Inside, Potentiality)`, and its centre is position 4, **Outside**. That is not the pairing the model uses
(Subjectivity/Objectivity, Inside/Outside, Potentiality/Actuality, with Time unpaired).

So two structures are in play and they are not the same:

| Structure | Pairs | Unpaired member | Is it a centre? |
| --- | --- | --- | --- |
| **adjacent pairing** (the model's) | (1,2), (3,4), (5,6) | position 7, Time | no: it is at the end |
| **reversal** | (1,7), (2,6), (3,5) | position 4, Outside | yes |

They agree on the **count** (three pairs plus one unpaired member) and disagree on **which member** is unpaired.
The previous cycle's sentence was therefore true of the count and false of the list.

**What survives:** the count. An odd set has one unpaired member; an even set can have none. That fact does not
depend on which pairing is chosen, and it is enough to give the owner's polarity a structural reading.

**What does not survive:** the claim that the seven-aspect list has a centre. It has an unpaired member, at the
end of the written order. Whether it has a centre is `UNRESOLVED`.

### 1.5 A consequence that does follow, on the thirteen

If the principalities are the positions `1 … 13` (the hypothesis tested in §2), then reversal on thirteen
positions has its fixed point at position **7**:

```text
(13 + 1) / 2 = 7
```

So the seven-count sits at the centre of the thirteen-position sequence, and `P-07` is
`FOUNDATIONAL DIMENSIONS`. That is a coherent structural statement, and it is conditional twice: on the ordinal
reading, and on reading the sequence as reversed. `INFERRED`. It is recorded because it is the first thing the
reversal model explains that the pairing model does not, and it is cheap to test with one owner sentence.

### 1.6 What the structural reading does not say

- It does not say six is worse. Six is complete under pairing; it lacks a centre, not a member.
- It does not supply values, ranks or degrees.
- It does not transfer to the six operations unless they are arranged as a sequence.
- It does not license a moral claim. That needs an agent, a norm and a consequence (the test in `10` §4.6).
- It is not unique to 6 and 7: every even/odd pair has it. What makes it *the* reading here is the owner's
  words, not the arithmetic.

## 2. The ordinal hypothesis, position by position

### 2.1 The claim under test

> The twelve owner labels are the characters of the counts one to twelve, and the thirteenth is the thirteenth.

Status before this cycle: leading candidate (`10` §3). Status after: the same, with a position-by-position
record and one new piece of support from §1.5.

### 2.2 The table

`LABEL` is the owner's, unchanged. `READING` is the character of the count. `POSITION-LOCKED` asks whether the
label could sit at another position without losing its sense.

| Pos | Owner label | Reading | Position-locked? | Why | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | UNITY | the undivided | yes | "one" is the only count that is not a plurality | **strong** |
| 2 | DUALITY | the pair | yes | two is the first count that can be a pair | **strong** |
| 3 | TRIAD | the three-term relation | yes | three is the first count with a relation inside it | **strong** |
| 4 | STRUCTURE | the first stable arrangement | no | a structure can be argued at 3 (a triangle) or 5; 4 is the first solid (tetrahedron) and the classical tetrad | **plausible** |
| 5 | HUMAN SCALE / UNRESOLVED ROLE | the human count (hand, senses) | no | fits a tradition, not an arithmetic property; the owner's own label says the role is unresolved | **weak** |
| 6 | RELATIONSHIP / PERFECT NUMBER | 6 = 1 + 2 + 3, the first perfect number | yes | names its number; no other position is the first perfect number | **strong** |
| 7 | FOUNDATIONAL DIMENSIONS | the seven dimensions of this architecture | yes | names the aspect count | **strong** |
| 8 | RECURRENCE / BALANCE | the first cube, 2³; the octave | no | recurrence fits 8 (a doubling closes) but also 6 or 12 | **plausible** |
| 9 | THREEFOLD COMPLETION | 9 = 3 × 3 | yes | names its arithmetic; no other small count is a square of a triad | **strong** |
| 10 | DECAD / DECIMAL COMPLETION | 1 + 2 + 3 + 4 | yes | the decad; names its sum | **strong** |
| 11 | BEYOND TEN | the first count past ten | yes | names its position | **strong** |
| 12 | ORDERED MULTIPLICITY | 12 = 3 × 4, six divisors | yes | the first count with that many divisors; orderable in halves, thirds, quarters | **strong** |

**Nine strong, two plausible, one weak.** That is the same count as the earlier audit, now with the reason for
each row and with the weak rows named rather than averaged away.

### 2.3 The nine questions

| # | Question | Answer | Class |
| --- | --- | --- | --- |
| 1 | Are all twelve genuinely ordinal? | nine are position-locked, two are plausible, one is weak. The hypothesis is supported, not established | `INFERRED` |
| 2 | Is there a consistent organizing rule? | yes for the nine: the label names the arithmetic or structural character of the count. The three exceptions are the ones with no arithmetic hook | `DERIVED` from the table |
| 3 | Does each position have a distinct function? | each names a distinct character, but a character is **descriptive**, not an operation. No position does a job that another could not | `INFERRED` |
| 4 | Stages, positions, domains, functions or relations? | **positions with characters.** Not stages: no record says they succeed one another. Not domains: no partition. Not functions: no operation. Not relations: only `P-06` says RELATIONSHIP, and it says it of 6, not of the twelve | `INFERRED` |
| 5 | Does the sequence have internal dependencies? | yes, arithmetic ones: `2` needs `1`; `3 = 1 + 2`; `6 = 1 + 2 + 3`; `9 = 3 × 3`; `10 = 1 + 2 + 3 + 4`; `12` is divisible by `1, 2, 3, 4`. `5`, `7`, `8`, `11` have no such dependency on earlier positions | `MATHEMATICAL` for the sums; `INFERRED` as a reading |
| 6 | Is the order necessary or presentational? | **partly necessary.** For the nine position-locked labels the order is forced. For 4, 5 and 8 it is presentational: they could be moved without losing their sense | `DERIVED` |
| 7 | Does it connect to the six and the seven? | yes, and this is its strongest link: `P-06` and `P-07` **are** the two axes' counts. The sequence contains its own generators | `INFERRED`, and the labels are `OWNER-DEFINED` |
| 8 | Does it connect to the thirteen-part cycle? | yes: the cycle is `0, 1 … 13, ∞`, and the ordinals occupy `1 … 13`. `0` and `∞` are the two positions the ordinals do not contain. Under §1.5 the centre of `1 … 13` is `7` | `DERIVED` for the numbering; the centre is conditional |
| 9 | Does it explain the terminology better than the alternatives? | yes. M2 (profiles), M3 (domains) and M5 (relations) explain **none** of the nine position-locked labels. M6 explains all nine, and leaves three rows open | `DERIVED` from `10` §3.2 |

### 2.4 What the hypothesis does not do

It does not give a definition of any principality. It says what kind of thing a principality probably is. A
definition still has to state a function, a case and a counter-case (`02` K-1′ to K-5′).

It also does not make the three weak rows disappear. If the owner says `P-05` is not a human-scale count, the
hypothesis loses one row and survives. If he says `P-04` and `P-08` are also wrong, it loses three and weakens
badly.

### 2.5 What would settle it

One sentence from the owner: *"Yes, each position is the character of its count"* or *"No, the labels are
[what they are]"*. That is the first question in `19`.

## 3. The Thirteenth as an integrator

### 3.1 What is recovered, and what is proposed

| Content | Class | Source |
| --- | --- | --- |
| integration, recognition, evaluation, verification, recursive correction | `OWNER-DEFINED` verbs | `thirteenth-principality.md` |
| the nine-step chain, intention to reconstruction | `OWNER-DEFINED` | same |
| the ten consequence cases | `OWNER-DEFINED` | same, revision 2 |
| "not the last of thirteen equals" | `OWNER-DEFINED` | `registry.md` |
| the label **UNIVERSAL RECONNECTION** | `OWNER-DEFINED` label | `registry/principalities.json`, id 13 |
| that the Thirteenth is an **integrator** | `INFERRED` | this package, `10` §1.4 |

The distinction is kept: the verbs and the label are the owner's; the words "integrator" and "consequence
management" are this package's summaries of them. Where the label and the summary differ, the label governs.

### 3.2 The six tests

| Test | Question | Result |
| --- | --- | --- |
| T1 receives | does it take in the preceding structure? | yes: the nine-step chain starts at intention and ends at reconstruction, so it takes in the whole act |
| T2 recognises | does it find a relation or a discrepancy? | yes: "what was intended" against "what happened" is a comparison the chain makes explicit |
| T3 evaluates | does it judge the resulting state? | yes: "recognition, evaluation" are stated verbs |
| T4 corrects | does it adjust the system? | yes: "recursive correction" is a stated verb |
| T5 completes | does it enable completion or regeneration? | partly: it enables the *next* cycle, not a finishing state. The chain ends in "must be corrected or reconstructed", which is a new input |
| T6 connects | does it join the cycle to the rest? | yes by definition: it is the only member that is not an element of either axis |

Five of six pass; T5 passes only in the regenerative sense.

### 3.3 The mechanism the verbs describe

Read in order, the verbs are a **control loop**:

```text
intention ──► action ──► outcome
                 ▲            │
                 │            ▼
            correction ◄── evaluation ◄── recognition
                 │
                 └──► the corrected record is the next intention
```

That is a loop with four stages and one output. It is not "integration" in the sense of joining parts; it is
**consequence management**: compare what was meant with what happened, and feed the difference back.

So the answer to the directive's question — is integration the principal function or part of a broader one — is:
**part of a broader one.** The broader function is consequence management. Integration is what the loop produces
at the end, not what it does at every step.

### 3.4 The first worked instance

The record says `P-13` has no worked instance (`audit/2026-12-12/closure/G-principality-definitions.md` §3). This
cycle supplies one from the project itself. It is an instance of the **chain**, not evidence that `P-13` is an
entity.

The `longestRun` defect, closed in cycle 2:

| Chain step | What happened |
| --- | --- |
| 1 intended | finish the screen quickly on a large paste |
| 2 specified | "index the search and stop early" |
| 3 understood | the implementer read it as a cap on the reported value |
| 4 executed | an indexed search with a 25-word early stop |
| 5 happened | the search stopped; the value was not capped |
| 6 happened indirectly | the report said "25-word cutoff" |
| 7 emerged unexpectedly | a contract sentence that the tests could contradict |
| 8 discovered afterward | the boundary tests reported 26 for a 26-word run |
| 9 must be corrected | the report, the test name and the comment were corrected; the behaviour was already right |

Eight of the nine steps are recorded in files. The step that makes this an instance rather than an illustration
is 7: nobody intended the wrong sentence; it emerged from a correct implementation described in the wrong words.

`RECOVERED` for each step, with paths in `12` §3.1 and `07` §2.2.

### 3.5 What integration is not

- It is not the principle of unintended consequences (`OWNER-DEFINED` distinction, unchanged).
- It is not a thirteenth region. The owner says it is not the last of thirteen equals.
- It is not "the medium". The medium reading survives only as a description of the unpaired role, and the verbs
  fit an operator better.
- It does not repair everything: a parity check detects but does not correct (`10` §4.5).

## 4. The final recovery search

### 4.1 What was searched this time, and why it is new

Previous cycles searched identifiers and phrases. This cycle searched **sources that had not been enumerated**:

| Method | Result |
| --- | --- |
| `git branch -a` | two branches: `freebuff-base` and the working branch. No development branch with extra commits |
| `git log --all` | 11 commits, all reachable from the working branch. `thirteenth-principality.md` says "recorded on the development branch"; no such branch exists here |
| `git stash list` | empty |
| `git fsck --unreachable` | 76 unreachable trees and 16 unreachable blobs. All 16 blobs were extracted and read. They are earlier drafts of known records: the integrated architecture, the master architecture, NA-01, the registry, the decisions record. **None contains a six-name list.** One earlier registry marked `FP-01`–`FP-06` **NAME ONLY**, which is the wording later corrected to `UNKNOWN` because no name was ever recorded |
| `git count-objects` | 652 loose objects, no pack. Nothing hidden in a pack |
| corpus section headings | `corpus/master-architecture-of-existence.md` has "§4 Six foundational processes" and "§5 Seven foundational dimensions". Both say **AWAITING CONCEPTUAL DEVELOPMENT** and contain no names |
| semantic variants | `potentiality|subjectivity` in `src/` returns only the aspect names and the genie mapping. No synonyms for the six |
| the decision record | `open-architecture-decisions.md` D-01 and D-19 name a **"collaborator's six working names"** |

### 4.2 The six processes: what is actually established

| Finding | Class | Source |
| --- | --- | --- |
| The count is six, as the owner's working hypothesis | `ORIGINATED` count, `WORKING HYPOTHESIS` | `architecture-working-map.md` §1 |
| No name and no statement for any of the six exists in any commit | `RECOVERED` | nine commits searched, plus corpora |
| Six **working names** exist in project history, attributed to a collaborator | `RECOVERED` as a record of a claim | `open-architecture-decisions.md` §1, §2.1 |
| Those names reached the record through an intermediary and are **relayed, not verified** | `RECOVERED` | same, provenance table |
| The names are **not in this repository** | `RECOVERED` | D-01 option (b) and D-19 refer to them; no list exists |
| Using them as if recovered was a recorded error | `RECOVERED` | `anti-loop-protocol.md` line 103 |

That last row matters. The project has already made the mistake of treating the six working names as recovered.
This package will not repeat it. The names are a **known unknown**: the record knows they exist and does not hold
them.

### 4.3 The seven aspects: what is actually established

| Finding | Class |
| --- | --- |
| Seven names were supplied on 12 December 2026 | `ORIGINATED` |
| The owner marked them a working scaffold | `ORIGINATED` |
| Operational definitions **do** exist, for all seven, each with a boundary case | `RECOVERED` from `research/architecture/seven-foundations-review.md` §1; marked as instruments, not final |
| The seventh-returns-to-the-first loop is a user-originated hypothesis | `RECOVERED` from `numbers-investigation.md` §6 |
| `Potentiality` has a gloss ("what may become possible under changed conditions") | `ORIGINATED` gloss |
| The pairing is written but not established as complementarity | `RECOVERED` warning in the record |
| The three-pairs-plus-one reading is this package's | `INFERRED` |

So the seven are **owner-named, owner-scaffolded, and provisionally defined in a research file**. The package
must not call them owner-approved, and does not. An earlier draft of this cycle said no definition existed for
any of the seven; that was wrong, and the search that found the review file is the reason it is corrected here.

### 4.4 A six-item candidate that is not the six processes

`genie-model.md` §3 records six **from→to pairs** (Imagination→Implementation, Desire→Specification,
Intention→Action, Knowledge→Application, Potentiality→Actuality, Individual→Collaborative capability). They are
`RELAYED FRAMING`, author uncertain, and they describe an intermediary, not the architecture.

They are recorded here as `H-02`, a candidate **only** for the shape of a six-part list, and they are rejected as
the process axis for three reasons: they are transitions, not operations; they overlap the four transformations;
and their provenance is explicitly uncertain. `H-01` remains the only candidate for the six.

### 4.5 What remains missing

- the six names and one sentence each;
- the twelve definitions;
- the definition of a dimension, and of a principality;
- whether the seven names are final;
- whether the six working names may be adopted as a labelled working model.

Every one of those is a question for the owner, and `19` asks them in the smallest possible form.

## 5. Verdict for this document

The polarity is ruled and now correctly limited: the parity fact survives, the centred-list claim does not, and
the previous cycle's sentence is corrected. The ordinal hypothesis is stronger on the labels and unchanged in
status: leading, not established. The Thirteenth is better described as consequence management than as
integration, and it now has a worked instance from this project. The six processes are a known unknown, not an
unknown to be guessed.
