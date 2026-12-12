# Concept registry

One table of the concepts this project actually holds. Its job is to keep the **development history of the ideas**, not only the documents: what a concept is called, in whose words, from whom, on what date, in what state, and where the full text lives.

This registry does not define anything. A definition lives in its own record. The registry cites it.

**These statuses measure one record only: repository history.** They are not a measure of the project, and they are not a measure of publication. See `framework/record-statuses.md`. Corrections to earlier claims are in `framework/corrections.md`.

## How to read this file

| Column | Meaning |
| --- | --- |
| Identifier | Stable. Never reused. Never renumbered. |
| Concept | The name as the contributor wrote it. |
| Status | One of the values in the status table below. It describes the repository, not the project. |
| Supplied by | The person whose concept it is. |
| Wording by | Who wrote the sentences that state it. A machine's wording is not a person's definition. |
| Recorded | The date it entered the repository. |
| Source | The file that holds the full text, with the commit. |

## Status values

| Status | Meaning |
| --- | --- |
| `PROVISIONAL — UNDER DEVELOPMENT` | A working interpretation exists in this repository. It may change. No chapter may cite it as settled. |
| `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | The name is recorded **and the author states that no definition exists yet**. This value is narrowed by revision 2. |
| `RESERVED — IDENTIFIER HELD, CONTENT PENDING` | The identifier is held for a connected system whose content is still being mapped. New in revision 5. |
| `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY` | A definition exists in project history. It has not been supplied here. |
| `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Whether a definition exists is not known to Freebuff. The default for a named element whose history Freebuff did not witness. |
| `ESTABLISHED EXTERNAL` | Knowledge from outside this project. The external source is named separately from Shane Marshall's interpretation or application of it. None is registered yet. |

## Framework concepts

| Identifier | Concept | Status | Supplied by | Wording by | Recorded | Source |
| --- | --- | --- | --- | --- | --- | --- |
| `F-001` | The Principle of Unintentional Consequences | `PROVISIONAL — UNDER DEVELOPMENT` | Shane Marshall | Shane Marshall for the principle and the categories; Freebuff for the file structure and the table headings | 12 Dec 2026 | `framework/unintentional-consequences.md` (v1, blob `6974bbe9`) |
| `F-002` | The Thirteenth Principality as the integrating and recursive-correction relationship | `PROVISIONAL — UNDER DEVELOPMENT` | Shane Marshall, whose stated position is "both, at two levels" | Shane Marshall for the position; ChatGPT for the wording of the first clarification and of the revision 2 clarification, as relayed in his instructions | 12 Dec 2026, revised same day | `framework/thirteenth-principality.md` (v2) |
| `F-003` | Information as an agent of transformation. Shane Marshall's own term is "spells". | `PROVISIONAL — UNDER DEVELOPMENT` | Shane Marshall for the observation and the term | Shane Marshall for the quoted sentences; AI collaborators for the formal title; Freebuff for the record's structure | 12 Dec 2026 | `framework/information-as-transformation.md` (v1) |
| `F-004` | Life as the medium of exploration and self-directed improvement. Title attribution uncertain. | `PROVISIONAL — UNDER DEVELOPMENT` | Shane Marshall for the principle, the observation, the analogy, the purpose proposition, the seven steps and the cycle | Shane Marshall for the quoted parts; ChatGPT for the formulation of the wording; Freebuff for the record's structure, the scientific qualification, the cross-reference marks and the open questions | 12 Dec 2026, revised same day | `framework/life-as-exploration.md` (v3, blob `0700519`) |

### Components recorded inside F-001

Not separate identifiers. They are named in that file, and they are not yet defined outside it.

- The twelve consequence categories.
- The eleven distinctions to investigate.
- The recursive consequence cycle: intention, action, interaction, outcome, unintended consequences, observation, evaluation, correction, reconstruction, new conditions, further consequences.
- The eight safeguards.
- The five distinctions that must not collapse.
- The Alexa observation. It is a single observation supplied by Shane Marshall. Its cause is unverified, and the file says so. It is **not** evidence for the principle.

### Components recorded inside F-002

- Level one: the cross-cutting property, examined across all thirteen principalities.
- Level two: the Thirteenth Principality as integration, recognition, evaluation, verification and recursive correction.
- The nine-step chain: intended, specified, understood, executed, happened, happened indirectly, emerged, was discovered, needs correction or reconstruction.
- Revision 2: the ten cases of anticipated, unrealized and emergent consequence; the wider object; the three distinctions that must remain intact.

### Components recorded inside F-003

- The observation in Shane Marshall's words, and the Moneybagg Yo example.
- The minimal claim: information can produce effects in its recipient.
- The terminology split: "spells" is his; "information as an agent of transformation" is a title proposed by AI collaborators.
- The ten relationships to investigate.
- The cross-reference proposals, none of them written into a chapter.
- Five open questions for the author.

### Components recorded inside F-004

- The metaphysical interpretation: life as a medium of exploration between a proposed spiritual realm and the physical universe. Marked as metaphysical in the file.
- The electromagnetic comparison, and the creator-and-technology analogy in his words.
- The physical distinction, which is Freebuff's analysis and is provisional for want of a source.
- The purpose proposition, the seven steps and the twelve-step cycle.
- Eighteen cross-reference proposals, each marked.
- Five open questions raised by Freebuff.

## The numerical architecture

| Identifier | System | Status | Supplied by | Recorded | Source |
| --- | --- | --- | --- | --- | --- |
| `NA-01` | The connected numerical architecture of 6, 7, 13, 42, 91 and 365, with their stated relationships and the geometry list | `RESERVED — PARENT IDENTIFIER, CONTENT PENDING` | Shane Marshall for the numbers and the three stated identities | 12 Dec 2026 | `framework/foundational-numbers.md`; `framework/architecture-working-map.md` |

One parent identifier, by the decision of 12 December 2026. There are **no** identifiers `NA-02` to `NA-07`, and none is planned. The six numbers are not six principles. Subordinate identifiers may be considered later if the completed map needs them, and they would sit under `NA-01`.

The three stated relationships, recorded as stated and not explained:

```text
6 x 7        = 42
7 x 13       = 91
91 x 4 + 1   = 365
```

A fourth statement is recorded in `framework/architecture-working-map.md`: 6 + 7 = 13, given as an originated relationship between the six processes and the seven dimensions. It is not a definition of either.

`NA-01` is not a definition. It holds the place of one system, and the map is being built by Shane Marshall with ChatGPT.

## Principalities

| Identifier | Concept | Status | Supplied by | Recorded | Source |
| --- | --- | --- | --- | --- | --- |
| `P-13` | The Thirteenth Principality | `PROVISIONAL — UNDER DEVELOPMENT` | Shane Marshall | 12 Dec 2026 | `framework/thirteenth-principality.md` |
| `P-01` … `P-12` | Not named in this repository. No name is invented here. | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | — | 12 Dec 2026 | `README.md`, `framework/thirteenth-principality.md` |

`P-01` to `P-12` are reserved as a range. Their earlier status was `NAME ONLY`. It is corrected in revision 2: absence here does not establish absence from the project.

On 12 December 2026 the architect stated that previous discussions do not currently provide verified original definitions for `P-01` to `P-12`. That statement does not prove that no definition exists. It records that none has been recovered. The status therefore stays `UNKNOWN`, and no name is filled in.

The identifiers carry a numbering. The numbering is not a claim about the structure. `P-13` is mapped across the whole system, and is not the last of thirteen equals. That position comes from `F-002` and from `framework/architecture-working-map.md` §4.

## Architecture elements named but not defined

Each is named in a committed record. None has a definition here. Each holds an identifier so that a later record can take it without renumbering.

| Identifier | Concept | Status | Named in | Recorded |
| --- | --- | --- | --- | --- |
| `T-01` … `T-04` | The four transformations: **Transformance**, **Transformation**, **Transcendence**, **Transalignment**. Names recorded; identifiers not assigned. | `NAME ONLY — DEFINITION NOT YET ESTABLISHED` (names now recorded; one-line statements exist) | `README.md`, `framework/architecture-working-map.md` §2 | 12 Dec 2026 |
| `FP-01` … `FP-06` | The six foundational processes | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `README.md`, `framework/unintentional-consequences.md` | 12 Dec 2026 |
| `FD-01` … `FD-07` | The seven foundational dimensions | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `MX-42` | The 42-intersection matrix: six processes by seven dimensions | `PROVISIONAL — UNDER DEVELOPMENT` (structure proposed; no cell filled) | `framework/architecture-working-map.md` §3 | 12 Dec 2026 |
| `GA-01` | Generative Arithmetic | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `RA-01` | Recursive Arithmetic | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `FLT-01` | The filter | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `OBS-01` | The observer | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `BLK-01` | The blanket effect | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `EDU-01` | The educational universe | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | same | 12 Dec 2026 |
| `QL-01` | Language and Quantum Linguistics | `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | `framework/information-as-transformation.md` | 12 Dec 2026 |

**The four transformation names are recorded, and they are not numbered.** `Transformance`, `Transformation`, `Transcendence` and `Transalignment` are listed in the order the architect wrote them. Which name takes `T-01`, `T-02`, `T-03` or `T-04` is not decided, and this registry does not decide it. A list order is not a sequence numbering.

`MX-42` has no cells yet. A cell will be written as `MX-42[FP-0n|FD-0n]`, and only when both its process and its dimension have a name. The earlier form `MX-42[P-03|P-07]` is withdrawn by revision 6: the matrix is processes by dimensions, not principalities by principalities.

`QL-01` is new in revision 2. It was named in the instruction that became `F-003`. It has a name and nothing else, and Freebuff has not been told that a definition exists.

The ranges are separate structures. Four transformations, six processes, seven dimensions, thirteen principalities and forty-two intersections are related, and they are not interchangeable. No record may use one in place of another.

## Rules this registry keeps

1. **An identifier is never reused and never renumbered.** A withdrawn concept keeps its identifier and gets the status `WITHDRAWN`, with the reason and the date.
2. **Original wording is kept.** A revision adds a row or a new revision block. It never silently overwrites earlier wording, and the earlier commit stays readable.
3. **A machine's wording is labelled as a machine's wording.** In `F-002`, the position is Shane Marshall's; the sentences are ChatGPT's. In `F-003`, the quoted observation is his; the title is theirs. In `F-004`, the split is recorded part by part.
4. **A name is not a definition, and an empty folder is not an empty project.** `UNKNOWN` is not `NAME ONLY`.
5. **External knowledge is marked, and its source is named separately** from this project's interpretation or application of it.
6. **Nothing is cross-referenced yet.** No chapter cites an identifier, because no chapter exists. The cross-reference index starts empty.
7. **A concept is registered only if a committed record names it.** The registry grows with the repository, not ahead of it.
8. **Publication is a third, separate status.** Nothing in this file is approved for release. Nothing is published.

## Provenance that remains unknown

Recorded openly, so that a later reader can see the gaps rather than assume a complete chain.

| Gap | What is unknown |
| --- | --- |
| Authorship split in `F-002` | Which sentences are Shane Marshall's own and which are ChatGPT's paraphrase. The position is his; the wording arrived through an assistant. |
| The title of `F-004` | Whether "life as the medium of exploration and self-directed improvement" is his phrase or an assistant's summary. |
| The Alexa observation | The location, the date, the devices and the configuration are not recorded. Whether the incident was reproduced is unknown. Nothing about the cause is verified. |
| The Moneybagg Yo example | The track, the date, the place and the people are not recorded. Only that a friend played a song and another person danced. |
| The source of the ten consequence cases and the ten revision 2 cases | Whether the lists are Shane Marshall's own, or a synthesis produced with an assistant and then adopted. |
| The naming of `P-01` to `P-12` | On 12 December 2026 the architect stated that no verified original definition exists. Whether any was ever written is still unknown. |
| The origin of the architecture terms | Whether the thirteen principalities, four transformations, six processes, seven dimensions and 42 cells were named by Shane Marshall alone, or with an assistant. |
| The earlier use of the four transformation names | The working map states they were developed in project discussions. No earlier written record exists in this repository, so the earlier wording cannot be compared. |
| The numbers 91 and 365 | They were absent from the repository until revision 3. Where they came from, and when they entered the project, is not recorded. They still have no named structural counterpart. |
| The earlier conversations | No index of project history exists in this repository. Freebuff cannot see it and cannot date it. |
| Whether "spells" predates this conversation | The term may have been used earlier in the project. Not recorded either way. |
| `F-001` wording | Which parts of the file are his words and which are Freebuff's framing. The principle, categories, distinctions and example are his; the section order and the table headings are Freebuff's. |

## Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `656a222` | 12 December 2026 | First registry: 2 framework concepts, 13 principality identifiers, 10 architecture identifiers, the status values, the rules, and the provenance gaps. |
| 2 | `db1b7b9` | 12 December 2026 | Adds `F-003` and `QL-01`. Adds the statuses `NOT YET TRANSFERRED` and `UNKNOWN`, and narrows `NAME ONLY`. Changes the twelve principalities and ten architecture elements from `NAME ONLY` to `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`. |
| 3 | `d2a6f32` | 12 December 2026 | Adds `F-004` with its part-by-part provenance, and its components. Adds the section for the foundational numbers. Adds the `F-004` title and the 91/365 gaps to the provenance table. Corrects the earlier omission of `F-004`. |
| 4 | `5999e00` | 12 December 2026 | Records the decision that the six numbers will take identifiers later, as one connected numerical architecture. States that the five structure ranges are not interchangeable. States that `P-13` is mapped across the system. Updates the `F-004` provenance column. |
| 5 | `648ca61` | 12 December 2026 | Reserves `NA-01`, one parent identifier for the connected numerical architecture. Adds the status `RESERVED`. States that there are no `NA-02` to `NA-07`. |
| 6 | this commit | 12 December 2026 | Records the four transformation names, without numbering them. Changes `T-01`–`T-04` from `UNKNOWN` to `NAME ONLY`. Changes `MX-42` from `UNKNOWN` to `PROVISIONAL`, as a six-by-seven grid with no cells. Corrects the cell format to processes by dimensions. Records the 6 + 7 = 13 statement and the 12 December statement on `P-01`–`P-12`. |
