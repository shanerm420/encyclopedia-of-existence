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

## Purpose

This repository is the single authoritative place for the Encyclopedia: its chapters, its source documents, its figures, its research notes, its glossary, and its finished editions. A later reader must be able to see what was added, when, by whom, and on what evidence.

Read `CONTRIBUTING.md` before you change anything. It holds the rules for preservation, attribution, revision and approval. Read `CAPABILITIES.md` for the verified list of what the connected tooling can and cannot do.

## Structure

```text
.
├── README.md
├── CAPABILITIES.md
├── CONTRIBUTING.md
│
├── content/            one file per chapter, in the subject folder that fits
│   ├── foundations/
│   ├── principalities/
│   ├── mathematics/
│   ├── science/
│   ├── physics/
│   ├── cosmology/
│   ├── biology/
│   ├── consciousness/
│   ├── philosophy/
│   ├── metaphysics/
│   ├── language/
│   ├── mythology/
│   ├── religion/
│   ├── history/
│   ├── technology/
│   └── education/
│
├── assets/
│   ├── figures/        figures made for a chapter
│   ├── diagrams/       diagrams, as SVG
│   └── images/         photographs and raster images
│
├── publications/
│   ├── editions/       finished editions, ready to download
│   └── announcements/  announcement text for a dated release
│
├── sources/            original documents, read-only
│   ├── scientific/
│   ├── historical/
│   ├── mathematical/
│   └── philosophical/
│
├── glossary/           one entry per term, with its definition
│
├── research/
│   ├── hypotheses/     open questions, marked as unproven
│   ├── calculations/   worked calculations, with inputs and method
│   ├── cross-references/  links between chapters, and why
│   └── verification/   checks made on a claim, and their result
│
└── website/            the site that presents content/ to readers
```

Every folder that has no file yet holds a `.gitkeep` file. Git cannot store an empty folder, so that file holds the place. Delete it when the folder gets its first real file.

`content/`, `assets/`, `publications/`, `sources/`, `glossary/`, `research/` and `website/` are all empty. **No chapter, outline or placeholder text exists.** That is deliberate.

## The main rules, in short

1. `sources/` is read-only. Copy a file out before you change anything, and keep its attribution with the copy.
2. One chapter is one Markdown file. Each one starts with the front matter block in `CONTRIBUTING.md`, which records the author, the origin, the sources, the licence, the status and the reviewer.
3. Keep original concepts separate from AI-generated suggestions. `origin:` and `reviewed_by:` say which is which.
4. `main` is the authoritative branch. Work happens on a branch, then a pull request. Nothing substantial reaches `main` without Shane Marshall's approval.
5. History is never rewritten. Any earlier version must stay restorable.
6. No duplication. A file lives in one place; other places link to it.
7. No licence, no public site, and no published edition until Shane Marshall decides.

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
