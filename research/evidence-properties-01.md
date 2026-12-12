# Evidence properties — the exact `ESTABLISHED EXTERNAL` ledger

| Field | Value |
| --- | --- |
| Kind | Audit record. One row per occurrence, counted by script, with four evidence properties kept apart |
| Status | `COMPLETE — 13 OCCURRENCES LEDGERED. NOTHING RENAMED OR MIGRATED` |
| Origin | Shane Marshall's next pass, items 2 and 3 |
| What it is not | Not a vocabulary change. Not an approval. Not a ruling on the collision |
| Identifiers | **None** |
| Revision | 1 |

## 1. First, my counting error

My previous table claimed 13 occurrences and its categories summed to 12. Shane Marshall caught it. The count is now produced by a script, not by hand.

| Stated before | Correct |
| --- | --- |
| 2 status definitions, 1 quotation, 1 class definition, 8 class uses | **2 definitions, 1 quotation, 1 rule about future use, 1 reference to the status, 8 uses** |
| "six of the eight carry a qualifier" | **All eight uses carry a qualifier or a condition.** Seven quote a missing source; the eighth states what would verify it |
| "nine locations" | **8 uses. The total is 13: 2 + 1 + 1 + 1 + 8 = 13** |

**The arithmetic is written out so it can be checked.** An inventory that cannot be recounted is not an inventory.

## 2. The occurrence ledger

Counted by script over the verified corpus. `Source named?` and `Source opened?` come from the text of each line.

| ID | File:line | What it is | Source named? | Source opened? | Independently verified? |
| --- | --- | --- | --- | --- | --- |
| `E01` | `04-neuro.md:11` | Use, on textbook neuroanatomy | **No** | **No** — "not opened in this session" | No |
| `E02` | `cannabis/04-neuro.md:11` | The same line in the package copy | **No** | **No** | No |
| `E03` | `conceptual-integration-register.md:31` | Quotation of the status vocabulary | — | — | — |
| `E04` | `genie-model.md:147` | Use, as a marker "where a mechanism is named" | **No** | **No** — "No source is cited in this record" | No |
| `E05` | `information-as-transformation.md:79` | A rule about future use | — | — | — |
| `E06` | `integrated-architecture.md:30` | Definition, claim class | — | — | — |
| `E07` | `integrated-architecture.md:560` | Use, on energy potential, "where sourced" | **No** | No | No |
| `E08` | `integrated-architecture.md:562` | Use, on DNA potential, "where sourced" | **No** | No | No |
| `E09` | `integrated-architecture.md:572` | Use, on physical frequency | **No** | No | No |
| `E10` | `master-architecture-of-existence.md:241` | Reference to the status, which "has no entry yet" | — | — | — |
| `E11` | `registry.md:30` | Definition, status | — | — | — |
| `E12` | `universal-frequency.md:21` | Use, "no source cited yet" | **No** | **No** | No |
| `E13` | `universal-frequency.md:31` | Use, with a column stating what would verify it | **No** | **No** | No |

**Eight uses. Zero with a named source. Zero with an opened source. Zero independently verified.**

## 3. The third problem, stated exactly

The class is defined as: *"The claim comes from outside the project. The external source is named separately from Shane Marshall's use of it."*

**Every one of the eight uses applies the class while the line itself says the source is not named.** Two go further and say it was not opened.

| Condition | Count |
| --- | --- |
| Applies the class with no named source | 8 of 8 |
| Says the source was not opened | 2 of 8 |
| Independently verified | **0 of 8** |

**So the term currently marks intent, not standing.** "This is the sort of claim that would be `ESTABLISHED EXTERNAL` once someone found the source" is what the eight rows actually say.

**This is not a vocabulary defect. It is an evidence-integrity defect, and renaming the term would hide it.**

## 4. Four properties, four questions

The distinction Shane Marshall named is correct, and it is four properties, not one:

| # | Property | The question it answers |
| --- | --- | --- |
| **P1** | External origin | Did the claim come from outside this project? |
| **P2** | Source identified | Is a specific source named, with enough detail to find it? |
| **P3** | Source inspected | Was that source opened and read by someone here? |
| **P4** | Independently verified | Did a second party reach the same result without using the first party's work? |

**They are independent.** A claim can be P1 and P2 and neither P3 nor P4. It cannot be P3 without P2, and it cannot be P4 without P3 somewhere in the chain.

### 4.1 Which existing field can hold each property

| Property | Existing field that can hold it | Authorised vocabulary available |
| --- | --- | --- |
| **P1** External origin | Claim class | `ESTABLISHED EXTERNAL`, `ORIGINATED`, `INFERRED`, `RECORDED`, `UNRESOLVED SOURCE` |
| **P2** Source identified | The source column of the claim table, or the source ledger | No vocabulary needed. It is a citation or it is empty |
| **P3** Source inspected | The evidence mark | The package's four marks already do this: `ATLAS FULL`, `SPECIALIST EXCERPT`, `RELAYED — NOT OPENED`, `NOT OPENED` |
| **P4** Independent verification | The grade rubric, level 1 | `VERIFIED` / `UNVERIFIED` — **not an authorised status**, and the rubric is research-side, not record-side |

**The finding:** **P1, P2 and P3 already have a home.** P3 is the gap in the framework records, not in the package — the four marks exist in `10-source-ledger.md` and have never been applied to a framework record.

**P4 has no home.** Nothing in the authorised vocabulary records whether a second party checked anything. That is a real gap, and it is Shane Marshall's to fill.

### 4.2 What this means for the collision

`ESTABLISHED EXTERNAL` is doing **P1** work in the claim-class field and **P1** work in the status field. The two definitions agree because both answer P1.

**So the collision is not semantic after all.** The term means the same thing twice. The problem is that **a P1 label is being read as if it also answered P3 and P4**, and it does not and cannot.

**That reframes the decision.** The question is not "which field owns the term". It is: **what records P3 and P4 for a framework record?** Renaming the term would leave that unanswered.

## 5. Audit of the three corrected records

| Record | Check | Result |
| --- | --- | --- |
| `fractoid.md` | Status is an authorised value | **Pass.** `NOT YET TRANSFERRED` |
| `fractoid.md` | Claim class preserved | **Pass.** `UNRESOLVED SOURCE`, own row |
| `fulcrumoid.md` | Same two checks | **Pass** |
| `universal-frequency.md` | Status differs, and for a stated reason | **Pass.** `UNKNOWN`, because existence of a definition is unknown |
| All three | Meaning unchanged | **Pass.** Revision 2 blocks record the field move and nothing else |
| All three | Blob verified after commit | **Pass.** `57b89de0`, `7be51416`, `11b5f5b0` |

### 5.1 The open risk in the two `NOT YET TRANSFERRED` records

**Shane Marshall's caution is correct.** `NOT YET TRANSFERRED` asserts that a definition exists somewhere. The only support is one sentence: *"Preserve their originating terminology and provisional definitions."*

| Question | Answer |
| --- | --- |
| Does that sentence establish that a definition exists? | **It assumes one.** It instructs preservation, not creation |
| Has any source been located? | **No.** No earlier conversation, note or file is readable here |
| Is `NOT YET TRANSFERRED` therefore provisional? | **Yes, and it must not become a resting place** |

**The status is the honest reading of the instruction. It is not evidence that the definition exists.** If it is never located, the honest later status is `UNKNOWN` or `WITHDRAWN`, and the record must change.

## 6. What is still not done

- **The 42 correction is not applied.** It is authorized and specified, and the file is read. See §7
- No term is renamed or migrated (`ESTABLISHED EXTERNAL`).
- The four properties have no home for P4.
- Seven stale-output audit entries remain.
- Ten artifacts remain unrecovered.

## 7. Note on the 42 patch, before it is applied

Shane Marshall asked for a minimal patch against the exact file rather than a reconstruction. **The repository interface I have only replaces a whole file.** There is no partial update.

**So the transport will be whole-file and the change will be minimal, and this is how the difference will be proven:** after the commit, the result is compared against the original blob `3c437d22`, and the diff must show **exactly two changed lines and nothing else**. If the diff shows any other change, the correction is rejected.

**That converts "I reconstructed it carefully" into a checkable claim.**

## 8. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | Corrects my own occurrence count by script; ledgers all 13 occurrences with source-named, source-opened and independently-verified columns; establishes that all 8 uses apply the class with no named source; separates four evidence properties and locates each in an existing field or names the gap; audits the three corrected records and states the open risk in `NOT YET TRANSFERRED` |
