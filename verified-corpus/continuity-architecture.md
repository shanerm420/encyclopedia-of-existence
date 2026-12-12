# Continuity architecture

| Field | Value |
| --- | --- |
| Kind | Operational record. It states how meaning, work and roles survive across separate conversations and separate participants. |
| Identifier | `CONT-01`, **proposed**. Not entered in `registry.md`. |
| Status | `PROVISIONAL — WORKING PROTOCOL`. In force for this branch from the date below. |
| Origin | Shane Marshall. The three kinds of continuity are his. |
| Formulation | Relay. The surrounding structure and the tests are Atlas's. |
| Date | 12 December 2026. |
| Companion records | `framework/anti-loop-protocol.md`; `framework/roles-and-authorship.md`; `framework/open-architecture-decisions.md`; `framework/concept-cross-reference.md`. |
| Revision | 1. |

## 0. Why this record exists

Three separate failures happened in one exchange on 12 December 2026. They are recorded because a protocol that does not name its cause will not be used.

| # | Event | What was lost |
| --- | --- | --- |
| 1 | A briefing described Atlas as working elsewhere, and was addressed **to** Atlas | Relational continuity: who is present |
| 2 | An observation was attributed to Atlas that Atlas never made, and which appears in no file | Conceptual continuity: who said what |
| 3 | A quotation reached a record through a relay, with no transcript | Provenance: whether the words are his |

**None of the three was a storage failure.** Each was a failure to mark **who**, **when** and **how it arrived**. Storage was working.

## 1. The three continuities

| Kind | What must survive | Where it lives | Failure mode | How to detect it |
| --- | --- | --- | --- | --- |
| **Conceptual** | Original meaning, authorship, definitions, provenance | The records; the class labels; `corrections.md`; the origin / formulation / file-text rule | An idea loses its author, or an inference becomes a fact | A sentence with a claim and no class, or a definition with no source |
| **Operational** | Task status, file locations, commits, dependencies, verified completion | Commit history; `concept-cross-reference.md` §7; `open-architecture-decisions.md` §5 | Work is repeated, or a finished item is treated as open | Two records of the same task; a question already answered |
| **Relational** | Participant identities, responsibilities, authority, availability | `roles-and-authorship.md`; §3 of this record | A participant is credited with work it did not do, or is assumed absent | A briefing addressed to the party it describes as elsewhere |

**The three are not interchangeable.** Conceptual continuity without provenance is a rumour. Operational continuity without relational clarity assigns work to nobody.

## 2. The live participant protocol

Every participant has a **state**, and every state has an **as-of** point. A state without a date is a memory, not a status.

| Participant | Role | Authority | State on 12 December 2026 |
| --- | --- | --- | --- |
| **Shane Marshall** | Principal Architect; originating creator | Final conceptual authority. Approves, rejects, redefines | Present. Source of the instruction |
| **Axiom** | Conceptual integration, synthesis, inference, architecture | Proposes structure; may change a conceptual framing; writes no file | Present, by relay |
| **Atlas** | Repository stewardship, implementation, coordination, records | Writes files and commits; may refuse an unclear instruction; authors no architecture | **Present. This record's author** |
| Ada, Hypatia, Vera, Tessa, Ivo, Norma | Specialists | Check one thing; no authority; no commit path | Not running |

**The rule that item 1 produced:**

> Never assume that the recipient of a briefing is the participant described as working elsewhere.

A briefing that says "while Atlas works" must state whether Atlas is the recipient. If it does not, the recipient checks §2 and corrects the record before acting.

**A second rule, from item 2:**

> An observation with no author is not a contribution until its author is named.

## 3. Information flows in every direction. Authority does not.

| Action | Shane | Axiom | Atlas |
| --- | --- | --- | --- |
| Originate an intention | **Yes** | No | No |
| Formulate an architecture | With Axiom | **Yes**, as proposal | No |
| Approve a decision | **Yes, alone** | No | No |
| Write a file and commit | No | No | **Yes** |
| Refuse an unclear instruction | — | — | **Yes**, with the reason recorded |
| Rename a role or an element | **Yes** | Proposal only | No |
| Merge or publish | **Yes, alone** | No | No |
| Correct a record | **Yes** | Proposal only | **Append-only**, with a correction entry |

**The table's purpose is to stop one specific error: a bidirectional exchange read as equal standing.** Information may move in both directions. Only one column approves.

**No participant may silently assume another's role.** If Atlas reasons that a definition is needed and supplies one, that is a boundary breach, even if the definition is good. The correct act is to record the gap and ask.

## 4. Redundancy without fragmentation

Redundancy is required, because information is lost between conversations. It is also dangerous, because two copies drift.

| Mechanism | Rule | Test |
| --- | --- | --- |
| **One canonical record per concept** | A concept has exactly one place where it is defined | If two records define it, one is wrong or one is a pointer |
| **Cross-references** | The architecture and the index point to the canonical record; they do not restate its definition | A restated definition is a defect, and a pointer is not |
| **Shared summary** | A view, not a source. It names the records it summarises | If the summary and its source disagree, the summary is wrong |
| **Provenance and revision history** | Every record carries origin, formulation, file text, and an append-only history | A record without a revision row is not usable |
| **Dependency and completion markers** | `AWAITING`, `BLOCKED`, `DONE`, and the commit that shows it | A claim of completion without a hash is a claim only |

**The repetition rule, stated once here and pointed to elsewhere:**

> The same rule may appear in many places. A **definition** may appear in one place only.

A rule repeated for operational necessity is a restatement with a pointer. A definition repeated is a second source of truth, and it will drift.

## 5. The rule of assumption

A participant may assume **only** three things without checking:

1. **Files at a named commit.** A file read at commit `X` is that file at `X`, nothing more.
2. **The numbering of this project's records.** Decisions are `A-`, `D-`, `M-`, `P-`; findings are `R-`; refusals are `N-`; gaps are `G-` or `U-`.
3. **Nothing about another conversation's content.** A conversation that was not read is not known.

**Everything else is checked, or marked `UNVERIFIED`.** That rule is what item 3 of §0 broke: a quotation was treated as known because it was quoted.

## 6. The shared status summary

**No new file is created for this.** A second summary would become a competitor to the records it summarises.

The canonical views already exist, and each has one job:

| Question | Canonical view |
| --- | --- |
| What is settled, open, missing, proposed? | `framework/open-architecture-decisions.md` |
| What can proceed now, and what is blocked? | The same record, §5 |
| Where is a concept defined? | `framework/concept-cross-reference.md` §2 and the ledger |
| What changed, and by whom? | Commit history, and each record's revision table |
| What was corrected? | `framework/corrections.md` |

**The update rule:** a record that changes a status updates the canonical view **in the same commit**. A status changed in prose only is not changed.

## 7. The absence protocol

A participant can be **present**, **absent**, or **stale**. Each state permits different work.

| State | Meaning | What may proceed | What must wait |
| --- | --- | --- | --- |
| **Present** | The participant is in this exchange | Anything within its authority | Nothing |
| **Absent** | The participant is not in this exchange | Work that does not need its authority; gaps recorded | Approval, definition, renaming |
| **Stale** | The participant last acted at an earlier point | Work that cites the commit it read | Anything that depends on later decisions |

**The rule that follows:** an absent participant's **authority does not transfer**. If Shane is absent, Atlas does not decide what Shane would want. It records the gap and continues with what is permitted.

**A stale participant must say its as-of point.** "I read the branch at `84e8e69`" is usable. "I know the project" is not.

## 8. What this record does not do

- It creates no new storage. It uses the repository that exists.
- It changes no role name and adds no participant.
- It defines no concept. Every concept stays in its canonical record.
- It does not claim that the protocol is followed. A protocol is a rule, not a result.

## 9. Open questions

| # | Question | Why it matters |
| --- | --- | --- |
| C1 | Is a fourth participant state needed: **diverged**, where two conversations hold incompatible versions? | A divergence is not staleness, and needs a merge rule |
| C2 | Who may mark a record `STALE`? | Currently anyone who notices, which is vague |
| C3 | How is a summary checked against its source, and how often? | Drift is silent until someone reads both |
| C4 | Does the live status table belong in `roles-and-authorship.md` instead? | Two records now describe participants |

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First record: the three continuities, the live participant table, the authority split, the redundancy rules, the rule of assumption, the canonical views, and the absence protocol. |
