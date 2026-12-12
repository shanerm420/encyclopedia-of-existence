# Contributing to The Encyclopedia of Existence

This file states the rules for every change to this repository. Read it before you add, move or publish anything.

## 1. Who owns the work

- **Originating creator and principal architect:** Shane Marshall. He decides what the Encyclopedia says and when it is published.
- **Collaborators:** the project recognizes contributions from ChatGPT, Claude, DeepSeek (including Big Pickle), Gemini, Beam Free, other AI systems and technologies, and the human contributors and generations whose accumulated knowledge makes the work possible.
- **Contributions are not equal.** A suggested wording, a checked citation, a diagram and a written chapter are different kinds of work. Record each one as what it is. Do not present an AI suggestion as a human author's finding, and do not present a small fix as a co-authorship.

## 2. Preservation of original material

1. `sources/` holds the original documents exactly as received. **Never edit, reformat or trim a file in `sources/`.**
2. To use a source, **copy** it into the working area. Keep the original in place.
3. Keep the source's own attribution line, date and licence note with every copy.
4. Do not simplify, rewrite, summarise away or discard original material. A reduction is a new document, and it sits beside the original, not in place of it.
5. When a source and a chapter disagree, the source wins until the chapter is corrected.
6. If a file must be replaced, add the new file and mark the old one as superseded. Do not overwrite it.

## 3. Keep original ideas apart from AI-generated suggestions

Every document states its origin in a front matter block:

```yaml
---
title: ""
author: ""          # the human author of this text, or "none"
origin: ""          # original | collaboration | ai-generated
ai_systems: ""      # every system that helped, with what it did
sources: ""         # paths in sources/ that support this text
license: ""         # empty until the licence decision is made
status: ""          # draft | in-review | approved | published
reviewed_by: ""
updated: ""         # YYYY-MM-DD
---
```

- `origin: ai-generated` marks text no person has claimed or checked yet.
- A suggestion from an AI system stays a suggestion until Shane Marshall or a named reviewer accepts it. The review is recorded in `reviewed_by`.
- Never delete the record of who wrote what, so that a later reader can separate the original concepts from the suggestions.

## 4. Revision history

- Every change is a commit with a message that says **what changed and why**, in one or two sentences.
- `main` is the authoritative branch. It is always a version the reader may see.
- Proposed changes go on a branch named for their purpose, for example `chapter/cosmology-01` or `fix/citation-44`.
- Large or structural changes go through a pull request. The pull request body says what changed, which sources support it, and what is still unchecked.
- Earlier versions stay readable. Do not rewrite history, do not force-push a shared branch, and do not delete a branch that holds unreviewed work. A reader must be able to restore any earlier version.
- One change, one purpose. Do not mix a text edit with a folder move in the same commit.

## 5. Approval

- **Nothing substantial reaches `main` without Shane Marshall's approval.** "Substantial" means a new chapter, a new claim, a change to a definition, a deletion, or a change to this file.
- Small mechanical fixes — a spelling error, a broken link, a moved file — may be merged directly, and the commit message must say that it is mechanical.
- A chapter is `approved` only when its sources are listed and checked, and a named person has signed it off in `reviewed_by`.
- Nothing is published from this repository, and no licence is granted, until Shane Marshall says so.

## 6. Where things go

| Path | Holds |
| --- | --- |
| `content/` | Chapters, one file per chapter, in the subject folder that fits. |
| `assets/figures/` | Figures made for a chapter. |
| `assets/diagrams/` | Diagrams, as SVG. |
| `assets/images/` | Photographs and raster images. |
| `publications/editions/` | Finished editions, ready to download. |
| `publications/announcements/` | Announcement text for a dated release. |
| `sources/` | Original documents, read-only, by kind: scientific, historical, mathematical, philosophical. |
| `glossary/` | One entry per term, with its definition and the chapter that uses it. |
| `research/hypotheses/` | Open questions and proposed answers, marked as unproven. |
| `research/calculations/` | Worked calculations, with inputs and method. |
| `research/cross-references/` | Links between chapters, and the reason for each link. |
| `research/verification/` | Checks made on a claim, and their result. |
| `website/` | The site that presents `content/` to readers. |

No duplication: a file lives in one place. Other places link to it.

## 7. Style of the text

- Write in plain English. Short sentences. Active voice. One idea per sentence.
- Define a term the first time it appears, and add it to `glossary/`.
- Mark an unproven claim as unproven. Mark a guess as a guess.
- Say where a number comes from.

## 8. Licence

There is no licence file yet. That is deliberate. Until Shane Marshall makes the licensing decision:

- the work is not open for reuse,
- every third-party quotation keeps its own licence and attribution,
- no file may be published outside this repository.

## 9. Reporting a problem

Use an issue for a factual error, a missing source or a broken link. Say the file, the line or section, and what is wrong. Do not fix a claim you cannot support.
