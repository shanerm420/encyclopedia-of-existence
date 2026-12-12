# Repository integrity 01 — the identifier scan, and a correction of my own finding

| Field | Value |
| --- | --- |
| Kind | Integrity record. It corrects an earlier finding, then scans every committed identifier reference |
| Status | `COMPLETE — SCAN RUN OVER 39 FILES. THREE FRAMEWORK FILES AND FOUR PACKAGE FILES NOT FETCHED` |
| Origin | Shane Marshall's integration sprint, 12 December 2026 |
| What it is not | Not a change to the registry. Not a promotion of any proposed identifier. Not an approval |
| Identifiers | **None assigned. None entered** |
| Revision | 1 |

## 1. First, a correction of my own finding

**I got IR-7 wrong, and the reason matters more than the error.**

| What I claimed | What is true |
| --- | --- |
| "Six identifiers are named in committed records and unregistered" | **Eight** proposed identifiers are cited, and `F-004` is **not** one of them. It is registered |
| "The registry holds `F-001` to `F-003` and `QL-01`" | The registry is at **revision 6**. It holds `F-001` to `F-004`, `NA-01`, `P-01`, `P-13`, `T-01`–`T-04`, `FP-01`–`FP-06`, `FD-01`–`FD-07`, `MX-42`, `GA-01`, `RA-01`, `FLT-01`, `OBS-01`, `BLK-01`, `EDU-01` and `QL-01` |
| "Registry rule 7 stops the registry keeping up" | Rule 7 is working. The eight proposed identifiers are deliberately outside the registry, and D-20 already asks whether to enter them |

### 1.1 The cause

I read `framework/registry.md` **from the workspace**, not from the branch. The workspace copy is revision 2. The branch copy is revision 6, blob `601eed5b`, 16,829 bytes.

**A local copy is not a source.** Its path looks identical. Only its hash differs, and nothing in a reading tells you which you have.

This is the same defect I reported in workstream C, one level up. C read a conversation record and called it the package. I read a workspace file and called it the repository. C at least marked its evidence. I did not.

### 1.2 The control this yields

| # | Rule |
| --- | --- |
| **AC-9** | Before any file is described, its blob hash must match the branch tree. A file read from disk without a hash check is `UNVERIFIED SOURCE` and supports no claim |

**Applied to this record:** all 39 files scanned were hash-checked against the tree at `c4e196a`. Twenty-four framework files match. The three framework files not fetched are named in §5.

## 2. What the current registry holds that I did not know

Revision 6 changed four things that earlier records in this repository still contradict.

| Item | Earlier record says | Registry rev 6 says | Effect |
| --- | --- | --- | --- |
| `T-01`–`T-04` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | **`NAME ONLY`**, with four names recorded: **Transformance, Transformation, Transcendence, Transalignment** | The names exist. The numbering does not: "which name takes `T-01` is not decided" |
| `MX-42` | `UNKNOWN`, no format | **`PROVISIONAL`**, a six-by-seven grid, cell format **`MX-42[FP-0n|FD-0n]`** | The earlier form `MX-42[P-03|P-07]` is **withdrawn**. Processes by dimensions, not principalities |
| Status vocabulary | Five values | Six: **`RESERVED — IDENTIFIER HELD, CONTENT PENDING`** is new in revision 5 | My proposed report vocabulary did not know it, and must not compete with it |
| `F-004` | Absent from rev 2 | Registered, `PROVISIONAL`, with its own provenance split | IR-7's example was wrong |

**What this does to the Grand Something report:** §4 and §13 cite the old `T-01`–`T-04` status. That citation is stale. **The refusal to map the thirteen stages onto the four transformations still holds, and now for a stronger reason:** the four names are recorded, they are not numbered, and a record cannot address "the third transformation" at all.

## 3. The identifier scan

Scanned: 39 files, hash-checked. Pattern: every identifier family the registry governs, plus the proposed families.

### 3.1 Registered, and referenced

The registry's own contents are consistent. No identifier is defined twice. `P-01` appears both as a range row and as a defined element — **this is the one ambiguity in the registry**, and it is a presentation issue: `P-01` … `P-12` are one range row, so the table defines `P-01` and `P-13` and describes the rest by range.

### 3.2 Proposed, cited, and not registered

| Identifier | Concept | Files citing it | Citations |
| --- | --- | --- | --- |
| `FRC-01` | Fractoid | 3 | 6 |
| `FLC-01` | Fulcrumoid | 3 | 5 |
| `UFR-01` | Universal Frequency | 3 | 4 |
| `GEN-01` | The genie model | 5 | 12 |
| `CONT-01` | Continuity | 4 | 8 |
| `ALP-01` | Anti-loop protocol | 4 | 6 |
| `REL-01` | Relation as unit | 4 | 8 |
| `PAS-01` | The passage quotation | 3 | 7 |
| **Total** | | | **56** |

**None of the eight is in the registry.** All eight are listed in **D-20**, which asks whether to enter them.

## 4. The two-part system Axiom recommends already exists

Shane Marshall's recommendation was to investigate a concept register plus an identifier reference index. **Both are built.**

| Part | Where it exists |
| --- | --- |
| The authoritative register | `framework/registry.md`, revision 6, with six status values |
| The reference index | `framework/concept-cross-reference.md`, 22,779 bytes: a source list `S01`–`S21`, an identifier table, a location table `L01`–`L23`, a naming table `N01`–`N13`, and a proposed-identifier table |

**So the recommendation is not to build a system. It is to close the gap between two systems that exist.**

### 4.1 The real defect: citation without status

`concept-cross-reference.md` writes `FRC-01` **(proposed)**. `fractoid.md` writes `FRC-01`, **proposed**. **Both are correct.**

`integrated-architecture.md` and `research/cannabis/09-encyclopedia-integration.md` cite `ALP-01` and `GEN-01` in the same voice as `F-002` and `P-13`. A reader of either cannot tell which identifiers are approved and which are proposals.

**That is the defect.** Not a missing system: **an index that knows the status, and records that quote it without the status.**

| Test | Result |
| --- | --- |
| Does the repository contain the identifier? | Yes, all 56 citations |
| Does it contain its status at the point of citation? | **No, in two of 39 files** |
| Does it contain a decision about entering them? | Yes, D-20 |

## 5. What was not fetched

| File | Why it matters |
| --- | --- |
| `framework/anti-loop-protocol.md` | The home of `ALP-01` |
| `framework/problem-and-solution-quotation.md` | The home of `PAS-01` |
| `framework/master-architecture-source-inventory.md` | Source inventory |
| `research/cannabis/02`, `07`, `08`, `11` | Four package files, about 35,000 bytes |

**No claim in this record depends on them.** The scan counts citations in the 39 files that were hash-checked, and the three framework files would raise the counts, not change the finding.

## 6. The repository, classified

Shane Marshall asked for a whole-project assessment: what is verified, unresolved, defective, or merely documented. This is the first cut, and it is partial by construction.

| Class | Records | What it means |
| --- | --- | --- |
| **Verified against an opened source** | The eight cannabis files (§1 of evidence recovery 01), `registry.md` rev 6, `concept-cross-reference.md`, `fractoid.md`, `fulcrumoid.md`, `universal-frequency.md`, `open-architecture-decisions.md` | Read, hashed, and their claims checked |
| **Unresolved** | The three unfetched framework files, the four unfetched package files, the 99.6% figure, the four `T-` numbers, `P-01`–`P-12`, `FP-01`–`FP-06`, `FD-01`–`FD-07`, `GA-01`, `RA-01`, `FLT-01`, `OBS-01`, `BLK-01`, `EDU-01` | No definition exists in the repository, or the file has not been fetched |
| **Defective** | IR-1 to IR-12, plus this record's IR-13 | Named, owned, and queued |
| **Merely documented** | `integrated-architecture.md` (56,670 bytes), `master-architecture-of-existence.md`, `architecture-working-map.md`, `roles-and-authorship.md` | Large records that restate the architecture. None was tested against a criterion in this pass |

**The fourth class is the honest one and the largest.** Six of the eight workstreams produced documentation. Two produced verification. The ratio is the finding.

## 7. Defects queued

| # | Defect | Severity | Where | Owner |
| --- | --- | --- | --- | --- |
| IR-13 | I described the registry from a workspace copy and reported a finding from it | **High** | `research/evidence-recovery-01.md` §4.1 | Corrected here, §1 |
| IR-7 | **Withdrawn.** The registry is not behind the repository; it is ahead of my reading of it | — | — | Closed |
| IR-14 | Two records cite proposed identifiers without their status | **High** | `integrated-architecture.md`; `cannabis/09` | Shane Marshall, or the next revision of each |
| IR-15 | `P-01`–`P-12` are one range row, so `P-01` reads as both a range and a defined element | Low | `registry.md` | Presentation fix |
| IR-16 | Eight identifiers rest on one open decision (D-20), and 56 citations depend on it | Medium | Repository-wide | Shane Marshall |
| IR-17 | The Grand Something report cites `T-01`–`T-04` as `UNKNOWN`; they are `NAME ONLY` with four names | Medium | `research/grand-something.md` §4, §13 | Next revision |

## 8. What this does to the grade

| Level | Before | Now | Why |
| --- | --- | --- | --- |
| 1. Contributions | 0.5 | **0.5** | 39 files hash-checked; seven still unfetched |
| 2. Relationships | 0.5 | **0.5** | The scan is the most thorough relationship check so far, and it covers identifiers only |
| 3. The whole | 0 | **0** | Criteria still post-date the work |
| 4. Unexpected outcomes | 0.5 | **0.5** | The auditor has not reviewed the combined output |
| 5. The corrected whole | 0 | **0** | Corrections are queued, not applied |

**The grade stays at 1.5, as directed.** What changed is that one of my high-severity findings is now withdrawn, and a more precise one replaces it.

**The pattern across three reviews is now clear, and it is not about the research:** every defect found at the record level so far has been a **status** defect — a classification stronger than its evidence, an evidence mark missing from a citation, a registry read from the wrong copy. None has yet been a defect in a claim about the world.

## 9. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | Withdraws IR-7 and records its cause; records the registry at revision 6; runs the identifier scan over 39 hash-checked files; finds 8 proposed identifiers in 56 citations, none registered; finds the two-part system already exists and the defect is citation without status; classifies the repository into four classes |
