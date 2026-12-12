# Grand execution order — checkpoints 1 and 2

| Field | Value |
| --- | --- |
| Kind | Coordination record. Corpus state, agent assignment, and the findings of six parallel workstreams |
| Status | `PARTIAL — CORPUS COMPLETE, SIX OF ELEVEN WORKSTREAMS RETURNED, FULL TEXTS NOT YET COMMITTED` |
| Origin | Shane Marshall's Grand Execution Order, 12 December 2026 |
| What it is not | Not a synthesis. Synthesis is workstream 11 and is not yet written |
| Identifiers | **None assigned** |
| Revision | 1 |

## 1. Checkpoint 1 — the corpus is now complete

**Every tracked framework and research record is fetched and hash-matched to the branch tree.**

| Set | Count | State |
| --- | --- | --- |
| `framework/` | 27 | **All verified.** The last seven were fetched in this pass |
| `research/cannabis/` | 12 | **All verified.** `02`, `07`, `08`, `11` were the last four |
| `research/` other | 7 | Verified, except three workspace-only files named in §6 |
| **Total matched** | **46** | |

**AC-9 is now satisfied for the whole corpus.** No claim below rests on a workspace copy. The one earlier exception is `D-04`, already closed.

## 2. The assignment, as it was distributed

| # | Workstream | Agent | State |
| --- | --- | --- | --- |
| 1 | Corpus reconstruction | Atlas | **Done**, §1 |
| 2 | Integrity and governance | Atlas | **Done** — the defect ledger is the authority |
| 3 | Knowledge-domain map | Domain agent | **Returned**, 24,275 B |
| 4 | Concept and principality map | Concept agent | **Returned**, 21,463 B |
| 5 | Claim verification | Audit agent | **Returned**, 17,106 B |
| 6 | Story and Game | Education agent | **Returned**, 17,953 B |
| 7 | Information architecture | Information agent | **Returned**, 15,982 B |
| 8 | Cross-domain integration | Atlas | **Not done** |
| 9 | Adversarial verification | Auditor | **Owed** — after §11 |
| 10 | Technical architecture | Technical agent | **Returned**, 17,998 B |
| 11 | Whole-project synthesis | Atlas | **Not done** |
| 12 | Roadmap | Technical agent | **Skeleton** only |

**Six agents returned 114,777 bytes. None of it is committed yet** — see §7.

## 3. The single most important number

> **63 domains mapped. 20 have a record. 8 of those study a subject outside the project's own architecture. 35 have no record at all.**

**The 20 records that exist are:** five cannabis files, three numerical records, `F-001` to `F-004`, and the architecture records. **That is the actual size of the Encyclopedia.**

The emptiest groups are the ones the project says it is for: **technology, 7 of 12 domains absent; practical knowledge, 7 of 9 absent.**

**And no relationship between two domain groups is recorded anywhere.** Seven relations were stated. None has a file.

**This answers the question the assignment opened with, and it is not flattering:** the Encyclopedia is one researched species, one chronic condition, one treaty, one set of figurate identities, and four framework proposals. The map is 63 domains wide.

## 4. Findings that change earlier conclusions

### 4.1 I corrected a real finding, and the correction was partly wrong

`evidence-recovery-01` §3.1 says the potency rate "0.29" is not in the package and was a relay defect.

**The audit agent opened Freeman et al. 2021 and found +0.29 points per year, 95% CI 0.11–0.47, over 66,747 samples, 1970–2017.**

| Claim | State |
| --- | --- |
| Is "0.29" in file `03`? | **No.** That part stands |
| Is "0.29" a real figure from the package's own cited source? | **Yes.** The relay was accurate about the number and imprecise about which row carried it |
| Was my "transcription defect" conclusion right? | **Half right.** The file and the source are consistent. The relay conflated two rows, and I called that an error in the number |

**Recorded as `D-19`, and it is mine.** A correction that is itself overstated is the failure this project keeps finding.

### 4.2 A claim the architecture makes is false

`framework/architecture-working-map.md` states that **42 has no regular figurate reading.**

**42 = 6 × 7 = the 6th pronic number.** The one figurate reading the record denies is the rectangle the whole architecture is built on.

**This is the first defect in this project that is a defect in a claim about the world, not about status.** It does not touch the identities: 6·7=42 is correct. It touches the interpretation.

### 4.3 Five records describe one cycle

`F-001` has 11 nodes, `F-002` has 9, `F-004` has 12, `GEN-01` has 11, `ALP-01` has 8. Every one runs intention → action → outcome → observation → evaluation → correction → next input.

`genie-model.md` §4 maps its own steps onto the other records, one by one. **That mapping is the proof.** No record says which version is the general form, and the project has never decided whether it has one cycle or five descriptions of one.

**This is the largest open conceptual question in the repository, and it is Shane Marshall's to answer.**

### 4.4 One name, two triads

"The three continuities" means **project / repository / publication** in `record-statuses.md`, and **conceptual / operational / relational** in `continuity-architecture.md`. The cross-reference register attaches the slug `three-continuities` to the first.

**Two concepts share one name and one slug.** `CONT-01` is proposed and unregistered, so nothing has yet decided which is meant.

### 4.5 Every mathematical identity is correct, and the notation is not

The audit agent recomputed **55 assertions in Python with zero mismatches**, including `T(2n−1)=H(n)` for n=1…10 and `4·T(n)+1 = n²+(n+1)²` for n=1…20.

**The `C(s,k)` collision is confirmed:** `C(4,3)` reads as 4, `C(6,6)` as 1, `C(4,14)` as 0. The arithmetic is right. The symbol is wrong.

**One more, found by recomputation:** the pain `NNTB` values are not reproducible from the percentages printed beside them. 1 ÷ 0.06 = 16.7 against NNTB 11; 1 ÷ 0.04 = 25.0 against NNTB 20. The review's pooled estimate explains the gap, and the table does not say so.

## 5. What the six returns agree on

| Agreement | Held by |
| --- | --- |
| The corpus is a foundation, not a corpus of knowledge | Domain, concept, technical |
| Status is the project's weakest layer: claim classes used as statuses, proposals cited as approved | Concept, information, technical |
| A population statistic cannot become a game rule without a model of individual variation | Education, claim audit |
| Documentation is not completion | Domain, technical, claim audit |
| The five-cycle problem is real and unresolved | Concept, education |

**Where they disagree:** the technical agent says **five of six blocked capabilities wait on a decision, not on work.** The concept agent says **the definitions are the missing piece.** Both can be true, and it changes the order of the roadmap: **decisions before engineering, research before both.**

## 6. What is genuinely not done

| Item | State |
| --- | --- |
| Workstream 8, cross-domain integration | Not started. Eight integrations were required |
| Workstream 11, synthesis | Not started |
| Workstream 9, adversarial review | Owed, and it must see §11 |
| Workstream 12 | Skeleton only. Six areas, no content workstreams |
| Three workspace-only files | `na-01-structural-model`, `numerical-geometry-foundations`, `repository-validation-spec` are not tracked at this branch. **They support no claim** |
| External sourcing | The information architecture cites no external source. Before a chapter uses it, it needs citations |
| `README.md` | Never fetched. The intended universe in §3 comes from the assignment, not from the repository's own scope statement |

## 7. Where the six deliverables are

**They are on disk at `out/`, 114,777 bytes, table-clean, and NOT in the repository.**

| File | Bytes |
| --- | --- |
| `w3-domain-map.md` | 24,275 |
| `w4-concept-map.md` | 21,463 |
| `w5-claim-audit.md` | 17,106 |
| `w6-education.md` | 17,953 |
| `w7-information.md` | 15,982 |
| `w10-technical.md` | 17,998 |

**Why they are not committed yet, stated plainly:** each file must be sent through the contents API in full, and this pass did not have the capacity to re-transmit 115,000 bytes after writing them. **They are the next commit, in two batches, and this record is the index that makes them findable.**

**A reader of the repository alone cannot see them.** That is a real gap until they are committed, and it is recorded here rather than hidden.

## 8. Decisions this pass puts to Shane Marshall

| # | Decision | Why it cannot be made here |
| --- | --- | --- |
| 1 | Is there one cycle or five descriptions of one cycle? | It is a statement about his architecture |
| 2 | Which "three continuities" does `CONT-01` mean? | Two concepts share the name |
| 3 | Is `42 = 6 × 7` a figurate reading, and does that change the map? | It touches the interpretation, not the arithmetic |
| 4 | Enter the eight proposed identifiers (D-20)? | His reserved decision, unchanged |
| 5 | Where does AC-9 live as an authority? | It is currently in a research record. **Recommended home: `framework/research-method.md`** |
| 6 | Is `UNRESOLVED SOURCE` an authorised status? | Three records use it. `record-statuses.md` does not define it |

## 9. New defects

| ID | Defect | Severity | Where |
| --- | --- | --- | --- |
| `D-19` | My potency correction was overstated: 0.29 is the source's real figure | **High** | `evidence-recovery-01` §3.1 |
| `D-20n` | "42 has no regular figurate reading" is false; 42 is pronic | **High** | `architecture-working-map.md` |
| `D-21` | Five records describe one cycle and none is designated general | **High** | `F-001`, `F-002`, `F-004`, `GEN-01`, `ALP-01` |
| `D-22` | "The three continuities" names two different triads | Medium | `record-statuses.md`; `continuity-architecture.md` |
| `D-23` | Three records use `UNRESOLVED SOURCE` as a status | Medium | `fractoid`, `fulcrumoid`, `universal-frequency` |
| `D-24` | `conceptual-integration-register` §3 contradicts registry rev 6 | Medium | `T-01`–`T-04`, `MX-42` |
| `D-25` | Broken blob pointer: `relation-as-unit` given as `eeeebd2`, actual `b73a3ddd` | Low | `concept-cross-reference.md` |
| `D-26` | Pain `NNTB` not reproducible from the printed percentages | Medium | `cannabis/05` |

**The ledger in `research/defect-ledger.md` remains the authority.** These are added to it at its next revision.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | Corpus completed and hash-matched, 46 files; records the six agent returns; records 63 domains against 20 records; records five findings that change earlier conclusions; lists eight decisions and eight new defects |
