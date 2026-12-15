# 06. Encyclopedia knowledge architecture, and Story/Game integration

**Recovered, not invented.** Sources: `research/encyclopedia/miniature-01.md`,
`research/architecture/story-game-integration.md`, `corpus/educational-access.md`,
`research/architecture/thirteen-books-justification.md`, `out/w6-education.md`, `out/w11-story-game.md`.

## 1. Three structures that already exist, and are not the same

| Structure | What it is | Count | Status |
| --- | --- | --- | --- |
| Content folders | `content/` subject areas | 16 | exist as empty folders with `.gitkeep` |
| Domains | `D01`–`D12` in `miniature-01` | 12 | 3 built, 9 named only |
| Presentation levels | `L1`–`L5` in `educational-access.md` | 5 | defined, not applied |

They are **not** a mapping. The 16 folders are not the 12 domains: `consciousness`, `mythology` and
`principalities` have no domain, and `D07 Human body` has no folder. Any mapping is PROPOSED and needs the
owner. Do not silently equate them.

## 2. The twelve domains

Energy (`D01`), Matter (`D02`), Life (`D03`), Information (`D04`), Mathematics (`D05`), Earth and climate
(`D06`), Human body (`D07`), Mind and behaviour (`D08`), History (`D09`), Engineering (`D10`), Language and
meaning (`D11`), Practical craft (`D12`).

Coverage today: **3 of 12 domains, 7 artefacts.** `D01` carries three. `D04`–`D12` have no episode and no
game. `D01`–`D03` are built; `D04`–`D12` are names.

## 3. The connection rule, already established

From `educational-access.md` §5:

> every claim in the Game must be traceable to a claim in the Story, and every claim in the Story must be
> expressible as a rule in the Game.

Where a claim cannot become a rule, that is a finding about the claim. This rule is the strongest thing in
the educational record, because it stops a game from teaching a consequence nobody established.

The five levels (L1 first contact, L2 story, L3 explanation, L4 full record, L5 working record) carry an
invariant: **the same claim, the same source, the same uncertainty at every level; only the route changes.**
The fidelity test is that an L1 reader and an L5 reader would not disagree about what is true.

## 4. One shared record, PROPOSED

To keep the three forms synchronised, one concept record should carry all of them. Schema only; no record is
filled here.

| Field | Purpose |
| --- | --- |
| `concept_id` | stable, never reused |
| `claim` | one sentence, at L5 precision |
| `status` | ESTABLISHED / CONTESTED / PROPOSED / UNKNOWN |
| `source` | a citation, or `OWNER` |
| `uncertainty` | what is not settled |
| `L1`–`L5` | five presentations of the same claim |
| `story` | the episode and beat where it appears |
| `game` | the rule and mechanic that lets a learner test it |
| `domain` | `D01`–`D12` |
| `depends_on` | other concept ids |
| `invalidates` | artefacts to re-check if the claim changes |

The last two fields are what make the system maintainable. `story-game-integration.md` §6 already shows why:
if `C-ENERGY-006` changes, episode 01, game 01 and game 04 must be revalidated.

## 5. The missing middle

The record shows a specific hole: **no artefact asks a learner to rebuild a model after it fails.**
Observe, Distinguish, Model and Test are shown; Evaluate is practised; Correct is partly practised;
**Reconstruct is absent** (`story-game-integration.md` §3).

The reconstruction screens are the project's first attempt at that missing stage. That is the real link
between the software and the educational architecture: the screens are not a separate product. They are the
Reconstruct step the Story and the Game lack.

## 6. Age and access

- No age band in the corpus is evidenced. Any band is PROPOSED (`story-game-integration.md` §4).
- No content is removed for age. The presentation changes (`educational-access.md` §1).
- Reading level is not measured. No instrument is chosen.
- Accessibility — screen reader, contrast, plain language — is **open** and is also open in the software.

## 7. What the next real step is

Not more domains. One complete vertical slice: take `D01`, give it all five levels, one story beat, one game
rule, and the `Reconstruct` step that is missing. If that slice cannot be built, the architecture is a plan;
if it can, it is a system.

## 8. Verdict

The educational architecture is **recovered and coherent**: 12 domains, 5 levels, a fidelity test and a
connection rule. It is **3/12 implemented**, and the three forms are not yet synchronised by a shared record.
The schema in §4 is the smallest thing that would synchronise them.
