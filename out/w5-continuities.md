# The three continuities — source inventory and resolution proposal

| Field | Value |
| --- | --- |
| Kind | Investigation. It reconstructs two triads from their originals and locates the collision |
| Status | `COMPLETE — BOTH TRIADS RECONSTRUCTED. ONE COLLISION LOCATED. NO EDIT APPLIED` |
| Origin | Workstream 5 of the Grand Execution Order 2, 12 December 2026 |
| What it is not | Not a new definition. Not an approval. Not an edit to any record |
| Identifiers | **None assigned.** `CONT-01` is discussed, not changed |
| Revision | 1 |

## 1. The question, and the answer stated first

Two triads are said to share the name "the three continuities".

**They do not share it.** Only one triad is ever called that. The second triad is a different three-part separation that **never uses the word "continuity" at all**, and the name was attached to it by one row in one register.

| Triad | Members | Called "the three continuities" by its own record? |
| --- | --- | --- |
| **A** | Project history, repository history, publication status | **No.** `record-statuses.md` contains the word "continuity" **zero times** |
| **B** | Conceptual, operational, relational | **Yes.** It is the section heading of `continuity-architecture.md` §1 |

**So the defect is not two competing definitions. It is one mislabelled row and one mis-cited source.** That is smaller than reported, and more precise.

## 2. The occurrence inventory

Every occurrence of `continu*` in the verified corpus, classified. Case-insensitive. Twelve files contain the string.

| File | Line | Text, shortened | Class |
| --- | --- | --- | --- |
| `continuity-architecture.md` | 26 | `## 1. The three continuities` | **B — the definition** |
| `continuity-architecture.md` | 27–33 | The three-row table: conceptual, operational, relational | **B — the definition** |
| `continuity-architecture.md` | 152 | Revision row: "the three continuities, the live participant table…" | **B — history** |
| `open-architecture-decisions.md` | 60 | `A-25` "Three continuities must be kept: conceptual, operational, relational" | **B — his requirement** |
| `open-architecture-decisions.md` | 61 | `A-26` "Information flows in every direction; authority does not" | B — adjacent rule |
| `open-architecture-decisions.md` | 175, 178, 193, 222 | `P-18` "a protocol, not a storage system"; `P-21` "no new summary file"; "protocols, not mechanisms"; "in force, unproven" | B — boundary and status |
| `concept-cross-reference.md` | 75 | "Continuity architecture `CONT-01` (proposed) … Three continuities, authority split" | **B** |
| `concept-cross-reference.md` | 122 | `L32` "The three continuities … Conceptual, operational, relational, with tests" | **B** |
| `integrated-architecture.md` | 800 | "Three continuities must be kept: conceptual, operational and relational" | **B** |
| `conceptual-integration-register.md` | 89 | `three-continuities` = "Project, repository, publication, kept separate" | **A — mislabelled** |
| `record-statuses.md` | — | **No occurrence.** "The three records" | **A — unnamed** |
| `unity-differentiation-reintegration.md` | 121, 180, 242, 246 | "continuity of commitment"; "origin persists after separation" | **C — a third sense** |
| `roles-and-authorship.md` 58; `genie-model.md` 117; `06-hist.md` 106; `research-method.md` 138; `anti-loop-protocol.md` 92, 106, 113 | — | "the role continues"; "cannot continue"; "a continuous tradition"; "Provenance, continuity, dependencies"; "continue" | C — 5 ordinary uses |
| `repository-validation-spec.md` | 86, 92, 279 | Code `continue` statements | **False positive** |

**Counts, taken from the rows above: 11 rows of triad B; 2 rows of triad A, one of which records that the word is absent; 1 row of the third sense, covering 4 lines; 1 row covering 5 ordinary uses; 1 row of false positives, covering 3 lines.**

## 3. Triad A, reconstructed

**Source:** `framework/record-statuses.md`, §"The three records". Revision 1. Supplied by Shane Marshall and ChatGPT; wording by Freebuff.

| Member | What it holds | Who decides | Where it lives |
| --- | --- | --- | --- |
| **PROJECT HISTORY** | Everything discussed or developed, written down or not | Shane Marshall, with collaborators | Outside the repository, in conversation |
| **REPOSITORY HISTORY** | Everything formally recorded in GitHub | Freebuff records; Shane approves | This repository |
| **PUBLICATION STATUS** | Everything approved for public release | Shane Marshall alone | Nowhere yet |

**What the triad is for:** rule 1 — "Never infer project history from the repository." Rule 4 — "A recorded definition is not a published definition."

**So triad A answers: where does a claim live, and who decides its state?** It is a separation of **records by authority and location**, and the word "continuity" appears nowhere in it.

## 4. Triad B, reconstructed

**Source:** `framework/continuity-architecture.md` §1. Revision 1. Origin: Shane Marshall — "The three kinds of continuity are his." Formulation: relay; the structure and tests are Atlas's.

| Kind | What must survive | Failure mode | How to detect it |
| --- | --- | --- | --- |
| **Conceptual** | Original meaning, authorship, definitions, provenance | An idea loses its author, or an inference becomes a fact | A claim with no class, or a definition with no source |
| **Operational** | Task status, file locations, commits, dependencies | Work is repeated, or a finished item is treated as open | Two records of one task; a question already answered |
| **Relational** | Participant identities, responsibilities, authority, availability | A participant is credited with work it did not do | A briefing addressed to the party it calls absent |

**What the triad is for:** §0 records three failures in one exchange — a briefing addressed to the party it described as elsewhere, an observation attributed to Atlas that Atlas never made, and a quotation that arrived through a relay. **None was a storage failure.** Each was a failure to mark who, when and how.

**So triad B answers: what is lost between conversations, and how is the loss detected?** It is a separation of **losses by kind**.

## 5. Are they the same triad?

**No. Neither is a subset of the other.** The mapping is exact:

| Triad A member | Nearest triad B member | Same? |
| --- | --- | --- |
| Project history | **Conceptual** | **Partly.** Both hold meaning and authorship. A is where it lives; B is what must survive |
| Repository history | **Operational** | **Partly.** Both hold files and commits. A is the store; B is the task state |
| Publication status | **Nothing** | **No counterpart.** B has no release gate |
| — | **Relational** | **No counterpart.** A has no participant axis |

**Two shared axes, one unmatched member each.** That is the structural result, and it is why neither can be deleted.

**The scale test:**

| Question | Triad A | Triad B |
| --- | --- | --- |
| What kind of thing is separated? | Records | Losses |
| Who is the subject? | The project's memory | The participants |
| What does it prevent? | Reading one record as another | Losing who said what |
| At what scale does it operate? | Institutional: project, repository, publication | Conversational: one exchange, one participant |
| Can it be checked by a reader? | Yes — the file is in one of three places | Yes — a claim has a class or it does not |

**Both are legitimate. They are two different cuts of one space, and the space has four members, not three.**

## 6. The collision, located exactly

**One row causes it.** `framework/conceptual-integration-register.md` line 89:

> `| `three-continuities` | Project, repository, publication, kept separate | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md`; `record-statuses.md` implements it |`

**Three faults in one row:**

| # | Fault | Evidence |
| --- | --- | --- |
| 1 | **The name is taken from the other triad.** `three-continuities` is the heading of `continuity-architecture.md` §1, which defines conceptual/operational/relational | §4 above |
| 2 | **The source is wrong.** The row cites `continuity-architecture.md` **first**, and says `record-statuses.md` "implements it". The reverse is true: `record-statuses.md` defines the triad, and `continuity-architecture.md` defines a different one | §3 and §4 above |
| 3 | **The description is right.** "Project, repository, publication, kept separate" is an accurate summary of `record-statuses.md` | §3 above |

**So the row's content is correct and its label and citation are wrong.** That is why the defect looked like two competing definitions: a reader who greps the phrase finds the register row and the protocol, and concludes the project has two definitions of one thing. **It has one definition of each, and one bad row.**

**No identifier conflict exists.** `CONT-01` is the continuity *architecture* — a protocol. It is not triad A, and the register row does not claim it is.

## 7. The third sense, which is neither triad

`research/unity-differentiation-reintegration.md` uses "continuity" four times, and in a sense that belongs to neither triad:

> "Sameness of substance is not the same as continuity of commitment." (line 242)
> "A counterpart that is no longer the same can still be connected by origin." (line 246)

**This is continuity as persistence of connection across change** — Ricoeur's *idem* against *ipse*, applied to a hypothesis about identity. It is a **philosophical** use, it is load-bearing for that record, and it is not a triad. It answers a different question: what makes something the same thing after it has changed? Neither A nor B asks that.

## 8. The twelve dimensions

The assignment named twelve. For each: which triad covers it, if either.

| Dimension | Triad A | Triad B | Covered? |
| --- | --- | --- | --- |
| **Time** | The "how it changes" column; recorded dates | §2 as-of points; §7 stale state | **Both, partly** |
| **Identity** | — | Relational: participant identity | **B only** |
| **Structure** | The three records themselves | The three kinds | **Both** |
| **Information** | Publication status as a release gate | Conceptual: meaning and provenance | **Both, differently** |
| **Memory** | Project history | Conceptual | **Both** |
| **Relationships** | — | Relational | **B only** |
| **Evolution** | "How it changes" per record | Operational: task state over time | **Both** |
| **Knowledge transmission** | Rule 5: transfer keeps its context | Conceptual: provenance | **Both** |
| **Historical preservation** | Repository history | Operational: commit history | **Both** |
| **System state** | The status values | §2 participant state | **Both** |
| **Revision history** | Commit, then pull request, then merge | Operational | **Both** |
| **Educational progression** | — | — | **NEITHER** |

**Eleven of twelve are covered by at least one triad. One is covered by neither.**

## 9. The gap: educational progression

**Neither triad has an educational axis.** That is not a criticism of either: both were written before the educational workstream existed.

It matters because the Encyclopedia is now explicitly an educational system, and the question "what must survive so that a learner's progress is not lost?" has no home. A learner's state is not project history, not repository history, not publication status, and it is not conceptual, operational or relational continuity either.

**Recorded as a question, not a proposal.** Naming a fourth continuity would be a new concept, and that is Shane Marshall's to decide. The question is:

> Is educational progression a fourth kind of continuity, a member of triad B's operational kind, or a separate concern that belongs to the educational architecture?

**No answer is offered here.**

## 10. Recommendation

**Keep the name for triad B. Rename the register row for triad A. Correct the citation.**

| # | Action | Why |
| --- | --- | --- |
| 1 | `three-continuities` stays with conceptual/operational/relational | It is the only record that uses the phrase, it is his requirement (A-25), and three records cite it that way |
| 2 | The register row for triad A is renamed `three-records` | It describes three records, and its own source record never says "continuity" |
| 3 | The register row for triad A cites `record-statuses.md` alone | `continuity-architecture.md` defines a different triad |
| 4 | A second register row is added for the real `three-continuities` | Otherwise the slug disappears from the register and the protocol loses its entry |
| 5 | One sentence is added to each of the two source records | So the next reader does not have to find this file |

**Renaming a register slug is not renumbering an identifier.** Registry rule 1 protects identifiers. A slug in the conceptual-integration-register is a label, and the register is Shane Marshall's to change. **Nothing is applied.**

## 11. The exact edits

### 11.1 `framework/conceptual-integration-register.md`, line 89

**Replace the row with two rows:**

```text
| `three-records` | Project history, repository history, publication status, kept separate | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/record-statuses.md` |
| `three-continuities` | Conceptual, operational, relational | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md` |
```

### 11.2 `framework/record-statuses.md`, §"The three records"

**Add one sentence after the table:**

> These three are **records**, not the three continuities. The three continuities are conceptual, operational and relational, and they are defined in `framework/continuity-architecture.md`.

### 11.3 `framework/continuity-architecture.md`, §1

**Add one sentence after the table:**

> These are not the three records of `framework/record-statuses.md`. That record separates **where a claim lives**; this one separates **what is lost between conversations**. Two members correspond and one does not, in each direction.

### 11.4 `research/unity-differentiation-reintegration.md`, §on idem and ipse

**Add one sentence:**

> This is a third sense of continuity — persistence of connection across change — and it belongs to neither triad. It is not a candidate for a fourth kind.

## 12. What this record does not do

- It does not define a fourth continuity, and it does not name one.
- It does not change `CONT-01`, its status, or its proposed identifier.
- It does not apply any edit in §11. Every one waits for approval.
- It does not resolve the educational question in §9, and it does not claim the occurrence inventory is exhaustive outside the verified corpus.

## 13. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | not committed | 12 December 2026 | First record: full occurrence inventory over 12 files, both triads reconstructed from their originals, the subset and scale tests, the single colliding row located, the third sense separated, the twelve-dimension coverage table, the educational gap, and four exact edits |
