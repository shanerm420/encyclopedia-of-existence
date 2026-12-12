# The Encyclopedia of Existence

The master workspace for The Encyclopedia of Existence, and the eventual source of its public publication.

**Status: private development. Nothing is published.** No licence is granted yet. There is no public site.

| Fact | Value |
| --- | --- |
| Originating creator and principal architect | Shane Marshall |
| Repository visibility | Private during the initial development phase |
| Authoritative branch | `main` |
| Licence | Not decided yet. No licence file exists on purpose. |
| Published editions | None |
| Public website | None |
| Chapters written | None |
| Framework records | 4, in `framework/`: `F-001` `unintentional-consequences.md`, `F-002` `thirteenth-principality.md`, `F-003` `information-as-transformation.md`, `F-004` `life-as-exploration.md` |
| Supporting framework files | `registry.md`, `record-statuses.md`, `corrections.md`, `foundational-numbers.md`, `roles-and-authorship.md`, `agent-infrastructure.md`, `architecture-working-map.md`, `master-architecture-source-inventory.md` |
| Principalities with a definition recorded here | 0 of 13. Project history is not measured here. |
| Implementation tasks open | None. The architecture is developed with ChatGPT before any record is written. |
| Research agents | Investigators, never architects. Six per batch, twenty live at most. |

## Three roles, three histories

Roles, recorded in `framework/roles-and-authorship.md`: **Shane Marshall** is the originating creator and principal architect, and holds conceptual direction and approval. **ChatGPT** holds conceptual integration, mathematical analysis, cross-disciplinary connection, architecture and consistency checking. **Freebuff** holds repository management, documentation, version control, implementation and verification.

These are roles, not ranks. A contribution is judged by what it contributed, and the record names which role contributed it.

The three records are kept apart:

1. **Project history**: everything developed in the collaboration. Freebuff cannot see it, so it is reported as unknown, never as zero.
2. **Repository history**: what is committed here.
3. **Publication status**: what Shane Marshall has approved for release. Nothing is approved.

An empty folder is not an empty idea. `framework/record-statuses.md` holds the rules. `framework/corrections.md` holds what was reported, what was found later, and what changed.

## Purpose

This repository is the single authoritative place for the Encyclopedia: its chapters, its source documents, its figures, its research notes, its glossary, and its finished editions. A later reader must be able to see what was added, when, by whom, and on what evidence.

The framework is built by Shane Marshall with ChatGPT and other systems. Freebuff implements and maintains the repository, the files and the publication path. Read `CONTRIBUTING.md` before you change anything. Read `CAPABILITIES.md` for the verified list of what the connected tooling can and cannot do.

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

`framework/` holds concepts that must be cross-referenced across the whole work. A framework record is not a chapter. It is kept so it cannot be lost, and it is cited by chapters rather than repeated inside them.

## The Master Architecture of Existence

The architecture will be described in **one authoritative reference**, named **The Master Architecture of Existence**, at `framework/master-architecture-of-existence.md`. It is the central structural reference for the Encyclopedia, not another independent philosophical chapter. It holds the overall relationship map. Chapters explain, investigate and demonstrate those relationships in depth.

**That file does not exist yet.** No section, table or map has been written.

What does exist is the material around it:

- `framework/architecture-working-map.md`: the architect's working map of 12 December 2026. Five structural levels, the polarity of six and seven, the four transformation names, the six-by-seven proposal, the Thirteenth's structural role, and the governing sequence. Every line carries its class: mathematical, originated, inferred, or working hypothesis. **No cell of the matrix is filled.**
- `framework/master-architecture-source-inventory.md`: what the repository actually contains, element by element, with sources, conflicts and open decisions.
- `framework/foundational-numbers.md`: a holding record for the six numbers and the geometry list, with no interpretation.

Five structures are named, and they are **not interchangeable**: six foundational processes, seven foundational dimensions, thirteen principalities, four transformations and forty-two intersections. The Thirteenth Principality is mapped across the whole system, and is not the last of thirteen equals.

The four transformations are named: Transformance, Transformation, Transcendence and Transalignment. They are **not numbered**, and no identifier is assigned to a name yet.

The six numbers hold **one parent identifier**, `NA-01`, in `framework/registry.md`. There are no identifiers `NA-02` to `NA-07`, and none is planned.

## Research agents

Freebuff can run up to six research agents in one batch, and up to twenty live. A measured test is recorded in `framework/agent-infrastructure.md`, with the published limits and the rules of use.

An agent is an **investigator, not an architect**. It may check a fact, a calculation or a source. It may not define, rename or restructure an element of the architecture. Every finding carries a source or a check, and disagreements are reported, not averaged.

Every folder that has no file yet holds a `.gitkeep` file. Git cannot store an empty folder, so that file holds the place. Delete it when the folder gets its first real file.

`content/`, `assets/`, `publications/`, `sources/`, `glossary/` and `website/` are empty. **No chapter, outline or placeholder text exists.** That is deliberate.

## The main rules, in short

1. `sources/` is read-only. Copy a file out before you change anything, and keep its attribution with the copy.
2. One chapter is one Markdown file. Each one starts with the front matter block in `CONTRIBUTING.md`, which records the author, the origin, the sources, the licence, the status and the reviewer.
3. Keep original concepts separate from AI-generated suggestions. `origin:` and `reviewed_by:` say which is which.
4. Attribution names three things separately: **who originated** an idea, **who formulated** its wording, and **who wrote** the file.
5. `main` is the authoritative branch. Work happens on a branch, then a pull request. Nothing substantial reaches `main` without Shane Marshall's approval.
6. History is never rewritten. Any earlier version must stay restorable.
7. No duplication. A file lives in one place; other places link to it.
8. No licence, no public site, and no published edition until Shane Marshall decides.
9. A framework record never defines an architecture element that its author has not supplied. It records the gap instead.
10. Freebuff records and maintains. It does not invent, redefine, renumber or restructure the architecture.

## How a change happens

1. Shane Marshall states the change in plain words, or writes it on github.com.
2. The change goes on a branch named for its purpose, for example `chapter/cosmology-01`.
3. The branch becomes a pull request. The diff is read. Sources are checked.
4. Shane Marshall approves. The pull request merges into `main`.
5. `main` stays a version a reader may see.

## Decisions still open

1. The licence for original text, separate from the licence of any quoted source.
2. The project name as it will appear on the cover and the site address.
3. The chapter order, and the definition of "approved" for a finished chapter.
4. When the repository becomes public, and what the first dated edition contains.
5. **The map itself**: the names and content of the six processes, the seven dimensions and the first twelve principalities, and the forty-two cells of the matrix. Shane Marshall leads this work with ChatGPT.
6. The structure of the reference file: its sections, its tables and their order.
7. Whether the four transformation names take `T-01` to `T-04`, and in what order.
8. Whether 91 and 365 take a structural position, or stay mathematical.
9. Whether subordinate identifiers are needed under `NA-01`.
