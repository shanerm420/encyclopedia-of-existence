# Integration review 01 — the eight workstreams compared

| Field | Value |
| --- | --- |
| Kind | Verification record. It runs levels 2 and 3 of the ladder on the work already produced. It adds no architecture |
| Status | `PARTIAL — TWO OF EIGHT WORKSTREAMS COMPARED IN FULL; SIX COMPARED FROM THE AUDIT RECORD` |
| Origin | Shane Marshall's direction of 12 December 2026: close the integration gaps, do not add architecture |
| What it is not | Not new research. Not a correction of any workstream. Not an approval of any connection |
| Identifiers | **None** |
| Revision | 1 |

## 1. What this review does

The Grand Something report recorded a grade of 1.5 out of 5 for this project's own integration. Shane Marshall's response named the defect in that grade: **a score without a rubric is a judgement, not a measurement.**

This review supplies the rubric, applies it, compares the two workstreams that can be compared from their full text, and records the result against written acceptance criteria.

## 2. The rubric, written before it is used

| Level | 1 point if | 0.5 if | 0 if |
| --- | --- | --- | --- |
| 1. Contributions | Every claim is verified against an opened source | Some claims are verified, some relayed | Claims are asserted without a mark |
| 2. Relationships | Every pair of workstreams with a shared subject has a recorded comparison | Some pairs are compared | No pair is compared |
| 3. The whole | The integrated result is tested against **criteria written before the test** | Criteria exist but were written after the work | No criteria |
| 4. Unexpected outcomes | An independent party examined the whole with a mandate to fail it | An independent party examined some records | No independent examination |
| 5. The corrected whole | Corrections are applied and levels 3 and 4 are re-run | Corrections are applied, not re-tested | Corrections are outstanding |

**The rule that makes the rubric a measurement:** level 3 is 0 when the criteria were written after the work. Writing criteria once, then applying them to output that already exists, finds failures. It cannot earn the level.

## 3. The earlier grade did not survive its own rubric

| Level | Claimed in the report | Rubric value | Why |
| --- | --- | --- | --- |
| 1 | Partial | 0.5 | Correct |
| 2 | Not done | 0 | Correct |
| 3 | Not done | 0 | Correct |
| 4 | Partial | 0.5 | The auditor read five records of eight, not the whole |
| 5 | Not done | 0 | Correct |
| **Total** | **1.5** | **1.0** | **The report overstated by 0.5** |

The error is small and it is the same error the report was written to catch. **A number stated with confidence and not recomputed is a claim, not a measurement.** It is recorded here, not edited out.

**After this review:**

| Level | Value | Why |
| --- | --- | --- |
| 1 | 0.5 | The cannabis package was never opened by any workstream |
| 2 | 0.5 | C and E are now compared. Six pairs remain |
| 3 | 0 | The acceptance criteria in §6 were written today, after the work |
| 4 | 0.5 | The auditor saw five records, and no relationship was examined |
| 5 | 0 | The queued corrections are outstanding |
| **Total** | **1.5** | **Earned, this time, by the work that produced it** |

## 4. The comparison of workstream C against workstream E

Both files were read in full for this review. Both carry the status `PARTIAL` and both state that they could not open the twelve cannabis files.

### 4.1 Where they agree

| Subject | C | E | Correct? |
| --- | --- | --- | --- |
| Water use, 22.7 litres per plant per day | Traces to a 2010 county ordinance draft, not a measurement | "The provenance is not a measurement. A draft ordinance is a regulatory assumption." | **Yes, both** |
| Potency attribution | Recording the trend does not establish that it caused outcomes | Arithmetic only: 12 points at 0.29 points per year needs about 41 years | **Yes, both** |
| The strongest structural result | Not addressed | `T(2n−1) = H(n)` is a theorem, not a coincidence | E alone |

### 4.2 Why that agreement is not corroboration

**This is the most important finding in the review.**

C states that its findings came from "findings already recorded in the project conversation". E states that its cannabis figures are audited "against the execution order's description of it, not against the file".

**Therefore C and E share one source, and it is not a file.** Their agreement on water use is one claim reported twice. Counting it as two independent confirmations would be false verification — the exact failure that level 2 exists to catch.

**The rule this yields:** two workstreams are independent only when they cite different evidence, not different documents. A shared relayed source makes agreement structurally uninformative.

### 4.3 Where they conflict

| # | Subject | C | E | Who is right |
| --- | --- | --- | --- | --- |
| 1 | Pain NNT 11–20 | "Ready" for educational use at Story of Life | Not a measurement: "a number needs its condition, its comparator, its endpoint and its time frame" | **E.** C graded an item ready for use while it lacked the qualifiers that make it a figure at all |
| 2 | Potency trend, 4% to 16% | "Ready" for educational use | High severity. The three numbers agree only over about 41 years; if the period is 21 years the annual rate is wrong by a factor of two | **E on the number, C on the use.** C's readiness depends on a figure E has not cleared |
| 3 | The Yanghai date | "Directly established, after correction" | `NOT OPENED`. "Both cannot be right" | **E on the standard.** See §4.4 — C applied its own class table incorrectly |
| 4 | The class assigned to water use | "Contradictory evidence" | Provenance failure | **E.** No record contains evidence against 22.7 litres. The problem is that nothing measured it |

### 4.4 The finding C made against itself

C's class table defines "directly established evidence" as a case where **"the package states the finding, with a source"**.

C never opened the package. Its own evidence mark for the Yanghai row is `RECORDED`, which C defines as "the finding appears in the project conversation".

**A conversation record is not the package.** The row uses the strongest class on evidence of the weakest kind. This was not found by comparing C with E. It was found by reading C's table against C's marks, and E's `NOT OPENED` mark is what prompted the check.

**Second defect of the same kind:** C's five classes have no place for a **provenance failure** — a figure that is real in its arithmetic and was never a measurement. Water use is that case, and C forced it into "contradictory evidence", which is a different fault with a different repair.

### 4.5 What neither found

| Subject | State |
| --- | --- |
| The period of the potency rise | Neither opened the file. E names the check precisely: if the package says 1995–2016, the rate is 0.57 points per year, about double the quoted 0.29 |
| The Yanghai date's surviving source | Neither confirmed it |
| Whether `09-encyclopedia-integration.md` already does C's work | C raises it as a question. If it does, C is a duplicate record |
| The apparent conflict between `R² = 0.12` and "99.6% identical" | **Nobody compared them.** C uses the first against the sativa/indica labels. E flags the second as an identity claim wearing a percentage. Both can be true — all cannabis is nearly identical, and the labels do not track the small differences — but no record says so, and a reader will meet the two figures as a contradiction |

**The last row is the clearest example of what level 2 is for.** Two workstreams each handled one half of a pair of statistics and neither saw the pair.

## 5. The other six workstreams

These were not re-read for this review. Everything below is marked as from the audit record.

| Workstream | Contradiction | Dependency | Shared assumption |
| --- | --- | --- | --- |
| Capability audit | None found | It states that the coding subagent cannot reach the repository. **C and E are the proof** | That a capability stated in a document matches the capability in the environment |
| Research method | The method's tests operate at sentence level. C found two sections the test cannot handle | C's register assessment uses the method's three registers | That a register assignment is a property of a unit of text |
| Conceptual integration register | Its notation fix (`Cen(s,k)`) answers E's finding 1 | Depends on E's arithmetic audit | That the register can stay separate from the registry |
| Method trial 01 | Superseded placebo figures: "0.72 against 0.28" ignores the 0.35 synthesis | Provides the 63% case to E §4.2 | That a trial's first numbers stay current |
| Identity question | Its §6 and §7 mis-attribute the H2 evidence | C §6 supplies an independent domain for the same conclusion | That identity is a prior question, not a register |
| Educational access | §5 forces meaning claims out of the Story | C §7 applies it to seven findings | That a statistic can move to a new audience without re-checking |

### 5.1 Contradictions across more than two workstreams

| # | Contradiction | Records | Consequence |
| --- | --- | --- | --- |
| 1 | A figure is cleared for educational use before its audit is closed | C §7 against E §4.1, §4.5 | Two of C's seven "ready" grades rest on uncleared numbers |
| 2 | A section-level test is used where the failure is section-level | Method, C §6, education §5 | All three name the same gap from different sides. None of them closed it |
| 3 | A report's status phrase is not in any defined vocabulary | All workstreams | Every file carries `PARTIAL — …`. `record-statuses.md` defines statuses for **registry entries**, not for reports. Twelve files use an undefined phrase |
| 4 | A second record is created for work that already has a home | The duplicate registry; C §9 question 1 | Two instances of one failure mode. Rule 7 of the registry forbids the registry growing ahead of the repository, but nothing forbids a research record duplicating one |

### 5.2 Shared assumptions, stated once

| Assumption | Held by | Verified? |
| --- | --- | --- |
| The twelve package files can be opened by someone in this project | C, E, capability audit | **No.** No workstream opened one |
| Relayed figures are accurate transcriptions | C, E, trial 01 | **No.** Nothing checks the relay |
| Section-level judgement is sufficient for integration | C explicitly, E implicitly | **Disputed by C's own §6** |
| `PARTIAL — …` is a valid status | All | **No.** Undefined |
| An independent workstream's agreement is evidence | Implicit in every cross-reference | **No.** See §4.2 |

## 6. Acceptance criteria

Written now. They apply to every workstream, present and future.

| # | Criterion | Test |
| --- | --- | --- |
| AC-1 | Every claim names its evidence kind: opened, relayed, or none | Read the evidence marks. A claim without one fails |
| AC-2 | No claim uses a stronger class than its evidence supports | Read the class against the mark. A `RECORDED` finding may not be `DIRECT` |
| AC-3 | Every pair of workstreams with a shared subject has a recorded comparison | List the subjects. Each pair needs one row |
| AC-4 | Where two workstreams share a source, their agreement is marked as not corroboration | Read the comparison row |
| AC-5 | Every number in a downstream deliverable has passed its own audit | Follow the number to its audit row |
| AC-6 | Every status phrase comes from a defined vocabulary, or its absence is recorded | Compare the phrase to the vocabulary |
| AC-7 | No deliverable duplicates an existing record without stating why | Check for a second file on one subject |
| AC-8 | Every defect found is queued with severity and owner | Read the queue |

## 7. The verdict against the criteria

| # | Verdict | Evidence |
| --- | --- | --- |
| AC-1 | **Pass for C and E.** Untested for six | Both mark every row |
| AC-2 | **Fail** | C's Yanghai row, §4.4 |
| AC-3 | **Fail before this record. One of many pairs now done** | §4 is the first |
| AC-4 | **Fail** | No record stated it before this one |
| AC-5 | **Fail** | C §7 grades potency and NNT ready; E has both open |
| AC-6 | **Fail** | Twelve files use `PARTIAL — …`, which nothing defines |
| AC-7 | **Fail, unresolved** | C §9 question 1 |
| AC-8 | **Partial** | M1–M5 queued. This review adds five more, §8 |

**Six fails out of eight, and two of them are failures of this project against its own written standards.** That is the demonstration Shane Marshall asked for: the procedures were applied to the actual output, and the output did not pass.

## 8. Defects queued by this review

| # | Defect | Severity | Where | Owner |
| --- | --- | --- | --- | --- |
| IR-1 | The 1.5 grade was overstated; the rubric gives 1.0 | Medium | `research/grand-something.md` §11 | Next revision |
| IR-2 | A `RECORDED` finding is classed as `DIRECT` | **High** | `research/cannabis/12-integration-assessment.md` §4 | Next revision |
| IR-3 | The five classes have no provenance-failure class | **High** | same, §3 | Next revision |
| IR-4 | Two "ready" educational grades rest on unaudited numbers | **High** | same, §7 | Next revision |
| IR-5 | No report-status vocabulary exists | Medium | Project-wide | Shane Marshall's decision |
| IR-6 | "Kikelson" should read "Kivelson" | Low | `research/grand-something.md` §17 | Next revision |

## 9. The one action that moves the grade

**Almost every open finding in C and E closes at the same moment: when one person with repository access opens the twelve files.**

| Check | Closes |
| --- | --- |
| The period of the potency rise | E finding 2, C's potency readiness |
| The Yanghai date and its source | E finding 4, C's Yanghai class |
| Whether `09` already does C's work | IR-7, the duplicate-record risk |
| Whether genetics, biosynthesis, economics, technology and environment are present | C's four unassessed areas |
| The NNT's condition, comparator, endpoint, time frame | E finding 5, C's NNT readiness |

**Until that is done, level 1 cannot exceed 0.5, and no amount of further writing changes that.** This is the demonstration the project needs, and it is one task, not a phase.

## 10. What this review does not do

- It does not correct any workstream. It queues the corrections.
- It does not claim six workstreams were read. They were compared from the audit record, and each row says so.
- It does not earn level 3. The criteria were written after the work.
- It does not add architecture, identifiers or records.
- It does not claim the rubric is complete. One rubric, applied once, is a first measurement.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First integration review: the rubric, the correction of the 1.5 grade to 1.0, the full C–E comparison, four conflicts, the non-independence finding, eight acceptance criteria with six fails, and six queued defects |
