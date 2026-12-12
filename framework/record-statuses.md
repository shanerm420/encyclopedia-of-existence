# Record statuses: project, repository, publication

| Field | Value |
| --- | --- |
| Kind | Process record. It states how this project measures the state of an idea. |
| Status | Recorded on the development branch. Pending Shane Marshall's approval. Not merged. |
| Supplied by | Shane Marshall and ChatGPT, 12 December 2026. |
| Wording by | Freebuff, from their instruction. No new rule is added beyond it. |
| Revision | 1. |

## Why this file exists

An empty repository folder is not an empty head.

The repository holds what has been **formally entered**. The project holds what has been **developed in conversation**. Those are not the same quantity, and one must never be read as the other.

## The three records

| Record | What it holds | Who decides | Where it lives | How it changes |
| --- | --- | --- | --- | --- |
| **PROJECT HISTORY** | Everything discussed or developed in the collaboration, whether or not it was written down here. | Shane Marshall, with ChatGPT and the other collaborators named in `CONTRIBUTING.md`. | Outside this repository, in conversation. | By conversation. Freebuff cannot see it and cannot measure it. |
| **REPOSITORY HISTORY** | Everything formally recorded in GitHub: files, wording, dates, commits. | Freebuff records it; Shane Marshall approves it. | This repository. | By commit on a branch, then a pull request, then a merge. |
| **PUBLICATION STATUS** | Everything approved for public release. | Shane Marshall alone. | Nowhere yet. Nothing is approved. | By his explicit decision, and by nothing else. |

## Rules

1. **Never infer project history from the repository.** A missing chapter, a missing definition and an empty folder say one thing only: *not yet transferred*.
2. **Never call an idea undiscovered or undefined because it is absent here.** The registry uses a status for exactly this case: `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`.
3. **A concept with a definition outside the repository is `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY`.** It is not `NAME ONLY`. `NAME ONLY` is used only when the author states that no definition exists.
4. **A recorded definition is not a published definition.** Publication status is separate, and it is currently: nothing approved.
5. **Transfer keeps the original context.** When a prior definition is moved in, the record states which conversation it came from, the date if it is known, and who wrote the words. Where that is unknown, the record says so.
6. **Provenance is never upgraded by accident.** An assistant's phrasing does not become a person's definition because it was copied into a file.
7. **Freebuff does not guess at project history.** If a definition is not supplied, the record stays at `UNKNOWN` until it is. Guessing here would erase the difference this file exists to protect.

## Registry status values, after this record

The three values in `framework/registry.md` stay. Two are added and one is narrowed:

| Value | Meaning |
| --- | --- |
| `PROVISIONAL — UNDER DEVELOPMENT` | As before: a working interpretation, recorded here. |
| `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | Narrowed: the name is recorded, and the author states that no definition exists yet. |
| `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY` | A definition exists in project history. It has not been supplied to the repository. |
| `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Whether a definition exists is not known to Freebuff. Default for a named element whose history Freebuff did not witness. |
| `ESTABLISHED EXTERNAL` | As before. None registered yet. |

## Where the records stand today

| Record | Count |
| --- | --- |
| Project history | Not measurable from here. Reported as unknown, never as zero. |
| Repository history | 3 documents, 3 framework records, 1 registry, 31 folder markers. No chapter. |
| Publication status | 0 records approved. No licence. No site. Nothing published. |

## Consequence for the earlier report

An earlier report said "0 of 13 principalities are defined". The accurate sentence is: **0 of 13 principalities have a definition recorded in this repository.** Their state in project history is unknown to Freebuff. The two claims are different, and only the second one is a claim Freebuff may make.
