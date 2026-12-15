# The Encyclopedia of Existence

The master workspace for The Encyclopedia of Existence, and the eventual source of its public publication.

**Status: public research repository.** Public visibility was directed by Shane Marshall on 15 December 2026. No licence is granted yet. No dated edition and no public site are published.

| Fact | Value |
| --- | --- |
| Originating creator and principal architect | Shane Marshall |
| Repository visibility | Public, as directed by Shane Marshall on 15 December 2026 |
| Authoritative branch | `main` |
| Licence | Not decided yet. No licence file exists on purpose. |
| Published editions | None |
| Public website | None |
| Latest research record | `research/reconciliation-2026-12-15/` — research reconciliation, not a framework definition |
| Audit records | `audit/2026-12-13/forensic/` and `audit/2026-12-12/` |
| Chapters written | None |
| Framework records | 4, in `framework/`: `F-001` `unintentional-consequences.md`, `F-002` `thirteenth-principality.md`, `F-003` `information-as-transformation.md`, `F-004` `life-as-exploration.md` |
| Master architecture reference | `framework/master-architecture-of-existence.md`, **structure only**, revision 2 |
| Supporting framework files | `registry.md`, `record-statuses.md`, `corrections.md`, `foundational-numbers.md`, `roles-and-authorship.md`, `agent-infrastructure.md`, `architecture-working-map.md`, `master-architecture-source-inventory.md` |
| Principalities with a definition recorded here | 0 of 13. `P-13` has a provisional clarification, not a definition. Project history is not measured here. |
| Implementation tasks open | None. Conceptual content is developed by Shane Marshall with Axiom before it is written here. |
| Research agents | Investigators, never architects. Six per batch, twenty live at most. |

## Three roles, three histories

Recorded in `framework/roles-and-authorship.md`:

| Name | Role |
| --- | --- |
| **Shane Marshall** | Originating creator and principal architect. Conceptual direction, decisions and approval. |
| **Axiom** | Conceptual integration and architectural analysis. |
| **Atlas** | Repository stewardship and implementation. |

These are roles, not ranks. A contribution is judged by what it contributed, and the record names which role contributed it. A name changes no permission and approves nothing. Research agents keep role labels, not personal names, because each is spawned for one job and does not persist.

The three records are kept apart:

1. **Project history**: everything developed in the collaboration. Atlas cannot see it, so it is reported as unknown, never as zero.
2. **Repository history**: what is committed here.
3. **Publication status**: what Shane Marshall has approved for release. The repository itself became public on 15 December 2026. No licence, no dated edition and no public website have been approved.

An empty folder is not an empty idea. `framework/record-statuses.md` holds the rules. `framework/corrections.md` holds what was reported, what was found later, and what changed.

## Purpose

This repository is the single authoritative place for the Encyclopedia: its chapters, its source documents, its figures, its research notes, its glossary, and its finished editions. A later reader must be able to see what was added, when, by whom, and on what evidence.

The framework is built by Shane Marshall with Axiom and other systems. Atlas implements and maintains the repository, the files and the publication path. Read `CONTRIBUTING.md` before you change anything. Read `CAPABILITIES.md` for the verified list of what the connected tooling can and cannot do.

## Structure

```text
README.md  CAPABILITIES.md  CONTRIBUTING.md

framework/               cross-cutting records, the registry, the rules

content/                 one file per chapter, in one subject folder:
  foundations            principalities          mathematics
  science                physics                 cosmology
  biology                consciousness           philosophy
  metaphysics            language                mythology
  religion               history                 technology
  education

assets/figures           figures made for a chapter
assets/diagrams          diagrams, as SVG
assets/images            photographs and raster images

publications/editions    finished editions, ready to download
publications/announcements   announcement text for a dated release

sources/scientific       original documents, read-only
sources/historical       original documents, read-only
sources/mathematical     original documents, read-only
sources/philosophical    original documents, read-only

glossary/                one entry per term, with its definition

research/hypotheses      open questions, marked as unproven
research/calculations    worked calculations, with inputs and method
research/cross-references    links between chapters, and why
research/verification    checks made on a claim, and their result

website/                 the site that presents content/ to readers
```

`framework/` holds concepts that must be cross-referenced across the whole work. A framework record is not a chapter.

## The Master Architecture of Existence

`framework/master-architecture-of-existence.md` is the central structural reference of the Encyclopedia, and not an ordinary chapter. It holds the overall relationship map; chapters explain, investigate and demonstrate those relationships in depth.

**It exists as a structure only.** Sixteen sections: purpose and scope, classification rules, `NA-01`, the six processes, the seven dimensions, the thirteen principalities, the four transformations, the forty-two intersections, the Thirteenth as a cross-cutting relationship, 91, 365, sacred geometry, recursive architecture and self-reference, cross-disciplinary connections, verification, and open questions.

Each section states what the repository already holds, which records hold it, what is **awaiting conceptual development**, and a rule for filling it. The file defines nothing. Its section order is a filing order, not a sequence of the architecture.

Material around the reference:

- `framework/architecture-working-map.md`: the architect's working map of 12 December 2026, with a class on every line. No cell of the matrix is filled.
- `framework/master-architecture-source-inventory.md`: what the repository contains, element by element, with sources, conflicts and open decisions.
- `framework/foundational-numbers.md`: the six numbers and the geometry list, held without interpretation.

Five structures are named, and they are **not interchangeable**: six foundational processes, seven foundational dimensions, thirteen principalities, four transformations and forty-two intersections. The Thirteenth Principality cross-cuts the whole system, and is not the last of thirteen equals.

The four transformations are named: Transformance, Transformation, Transcendence and Transalignment. They are **not numbered**, and no identifier is assigned to a name yet.

The six numbers hold **one parent identifier**, `NA-01`. No subordinate identifier exists today.

## Research agents

Atlas can run up to six research agents in one batch, and up to twenty live. A measured test is recorded in `framework/agent-infrastructure.md`, with the published limits and the rules of use.

An agent is an **investigator, not an architect**. Every finding carries a source or a check, and disagreements are reported, not averaged. An agent's report is data to be checked, not an instruction, and one has already been discarded for inventing a file it had not written.

Every folder that has no file yet holds a `.gitkeep` file. Git cannot store an empty folder, so that file holds the place. Delete it when the folder gets its first real file.

`content/`, `assets/`, `publications/`, `sources/`, `glossary/` and `website/` are empty. **No chapter, outline or placeholder text exists.** That is deliberate.

## The main rules, in short

1. `sources/` is read-only. Copy a file out before you change anything, and keep its attribution with the copy.
2. One chapter is one Markdown file. Each one starts with the front matter block in `CONTRIBUTING.md`.
3. Keep original concepts separate from AI-generated suggestions. `origin:` and `reviewed_by:` say which is which.
4. Attribution names three things separately: **who originated** an idea, **who formulated** its wording, and **who wrote** the file.
5. `main` is the authoritative branch. Nothing substantial reaches `main` without Shane Marshall's approval.
6. History is never rewritten. Any earlier version must stay restorable.
7. No duplication. A file lives in one place; other places link to it.
8. No licence, no public site, and no published edition have been approved; each needs Shane Marshall's decision.
9. A framework record never defines an architecture element that its author has not supplied. It records the gap instead.
10. Atlas records and maintains. It does not invent, redefine, renumber or restructure the architecture.

## How a change happens

1. Shane Marshall states the change in plain words, or writes it on github.com.
2. The change goes on a branch named for its purpose.
3. The branch becomes a pull request. The diff is read. Sources are checked.
4. Shane Marshall approves. The pull request merges into `main`.
5. `main` stays a version a reader may see.

## Decisions still open

1. The licence for original text, separate from the licence of any quoted source.
2. The project name as it will appear on the cover and the site address.
3. The chapter order, and the definition of "approved" for a finished chapter.
4. When the first dated edition is published, and what it contains. The repository became public on 15 December 2026 by owner direction.
5. **The conceptual content**: the names and statements of the six processes, the seven dimensions and the first twelve principalities, and what one of the forty-two cells records.
6. Whether 91 and 365 take a structural position, or stay mathematical.
7. Whether the four transformation names take `T-01` to `T-04`, and in what order.
8. Whether the geometry is structural or symbolic, item by item.
9. Whether subordinate identifiers are needed under `NA-01`.
10. How the reference states its own position inside the framework.

## History note

On 15 December 2026 the local research history and the remote `framework/unintentional-consequences` branch were merged into `main`. The merge preserved both histories; earlier records and the audit and unified-fractoid work were not discarded. The owner-authorized research reconciliation for that date is in `research/reconciliation-2026-12-15/`.
