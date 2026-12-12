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
| Supporting framework files | `registry.md`, `record-statuses.md`, `corrections.md`, `foundational-numbers.md` |
| Principalities with a definition recorded here | 0 of 13. Project history is not measured here. |

## Three records, kept apart

1. **Project history** — everything developed in the collaboration. Freebuff cannot see it, so it is reported as unknown, never as zero.
2. **Repository history** — what is committed here.
3. **Publication status** — what Shane Marshall has approved for release. Nothing is approved.

An empty folder is not an empty idea. `framework/record-statuses.md` holds the rules. `framework/corrections.md` holds what was reported, what was found later, and what changed.

## Purpose

This repository is the single authoritative place for the Encyclopedia: its chapters, its source documents, its figures, its research notes, its glossary, and its finished editions. A later reader must be able to see what was added, when, by whom, and on what evidence.

The framework is built by Shane Marshall with ChatGPT, Claude, DeepSeek (including Big Pickle), Gemini, Beam Free and other systems. Freebuff implements and maintains the repository, the files and the publication path. Read `CONTRIBUTING.md` before you change anything. Read `CAPABILITIES.md` for the verified list of what the connected tooling can and cannot do.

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

`framework/foundational-numbers.md` holds the numbers 6, 7, 13, 42, 91 and 365, the three stated identities, and the geometry list. It is a holding record: no interpretation, and no identifier scheme. Their documentation structure is Shane Marshall's decision.

Every folder that has no file yet holds a `.gitkeep` file. Git cannot store an empty folder, so that file holds the place. Delete it when the folder gets its first real file.

`content/`, `assets/`, `publications/`, `sources/`, `glossary/` and `website/` are empty. **No chapter, outline or placeholder text exists.** That is deliberate. The 13 subject folders stay empty until their ideas agree with one another.

## The main rules, in short

1. `sources/` is read-only. Copy a file out before you change anything, and keep its attribution with the copy.
2. One chapter is one Markdown file. Each one starts with the front matter block in `CONTRIBUTING.md`, which records the author, the origin, the sources, the licence, the status and the reviewer.
3. Keep original concepts separate from AI-generated suggestions. `origin:` and `reviewed_by:` say which is which.
4. `main` is the authoritative branch. Work happens on a branch, then a pull request. Nothing substantial reaches `main` without Shane Marshall's approval.
5. History is never rewritten. Any earlier version must stay restorable.
6. No duplication. A file lives in one place; other places link to it.
7. No licence, no public site, and no published edition until Shane Marshall decides.
8. A framework record never defines an architecture element that its author has not supplied. It records the gap instead.
9. Freebuff records and maintains. It does not invent, redefine, renumber or restructure the architecture.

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
5. **The architecture itself**, including the map from 6, 7, 13, 42, 91 and 365 to the four transformations, six processes, seven dimensions and thirteen principalities. The records name these elements. None is described here, so no cross-reference is written without inventing it.
6. Whether each of the six numbers takes an identifier, and in which scheme.
