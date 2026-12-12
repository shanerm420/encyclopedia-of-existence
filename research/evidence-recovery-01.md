# Evidence recovery 01 — the six unresolved claims, checked against the package

| Field | Value |
| --- | --- |
| Kind | Verification record. It opens the source files and tests the claims that could not be tested before |
| Status | `COMPLETE — SIX CLAIMS RESOLVED AGAINST EIGHT OPENED FILES. FOUR FILES NOT OPENED` |
| Origin | Shane Marshall's direction of 12 December 2026: evidence recovery, not another research report |
| What it is not | Not a correction of the package. Not a re-research of cannabis. Not an approval of any connection |
| Identifiers | **None** |
| Revision | 1 |

## 1. What was opened, and how it was verified

Eight of the twelve package files were retrieved at `28b6e8b` and hashed. The hash is of the file as received, so a later reader can confirm that this review read the same bytes.

| File | Bytes | Blob |
| --- | --- | --- |
| `00-index.md` | 7,361 | `893c4897d085cc9ddbb86371e3a2449e8d034afa` |
| `01-plant-and-cultivation.md` | 11,676 | `9bc2725c9a5d86f7186d4ce3bb925a0822ce25e0` |
| `03-chemistry-and-pharmacology.md` | 10,971 | `b4731e55e3f6c6888ba3680dda6779f7933b0fce` |
| `04-neuroscience-and-effects.md` | 6,825 | `a22776d25d4381b6f18e94e61ec591da343d3172` |
| `05-medicine.md` | 12,012 | `62f9d05d7354aab7bf7aec521b50f108aaa2fba9` |
| `06-history-culture-law.md` | 11,762 | `c3d91af60ca1f35e0b8b58da3962386e209b34ab` |
| `09-encyclopedia-integration.md` | 10,013 | `3f5fe8ea01b0db26ecb0ccaf47bf9a021a333f20` |
| `10-source-ledger.md` | 13,395 | `61ff560fba86f16f66fafa2bf0c7e51162a6a0ef` |

**Not opened:** `02`, `07`, `08`, `11`. Two claims below remain partly open because of that, and each says so.

**The first result is the size.** The eight files hold about 84,000 bytes of sourced research. Both C and E described this package while unable to read a byte of it. That the description was this accurate is a credit to the relaying and to the `RELAYED — NOT OPENED` mark. The mark is what made this recovery possible without a false correction.

## 2. The headline: three of the audit's top findings were relay defects, not package defects

| Finding | Given severity by E | Result |
| --- | --- | --- |
| Potency: the three numbers are inconsistent unless the period is 41 years | High | **Withdrawn.** The period is stated, and the contradictory rate is not in the file |
| NNT 11–20 stated without condition, comparator or time frame | Medium | **Withdrawn.** All are present in one row, with the package's own caveat |
| Yanghai: two dates 2,000 years apart | Medium | **Qualified.** One date is the other, converted. The package already names the error |

**This is the system working as designed.** E marked the figures `RELAYED — NOT OPENED` and said they could not support a correction. It was right. Had it corrected them, it would have corrected a file that had no defect — and the record would have been wrong in a way nobody could see.

## 3. The six claims, resolved

### 3.1 Potency

| Field | Content |
| --- | --- |
| Source and location | `03-chemistry-and-pharmacology.md` §1, rows 3 and 4 |
| What is measured | The mean THC percentage by dry weight in seized or sampled product |
| Units and period | Percentage points of THC by mass. Federal seizure series: about **4% in 1995** to about **16% in 2022** — 27 years |
| The rate, as the file states it | "about **+0.3 percentage points of THC per year**", from a meta-analysis of 12 studies and 66,747 samples covering **1970–2017** (Freeman et al. 2021, *Addiction*) |
| Does the package support the earlier reading? | **No.** The file contains no "0.29 points per year". It states 0.3, and attributes it to a different dataset and a different period from the 4-to-16 series |
| Disposition | **No correction to the package.** Withdraw E's finding 2. Record the relayed rate as a transcription defect |

**Is the package internally consistent?** 12 points over 27 years is 0.44 points a year. The file's 0.3 is from a meta-analysis over 1970–2017. These are two datasets, two periods, and the file does not present one as the other. The apparent contradiction was created by relaying two attributions as one number.

**One observation, offered as a possibility and not a fact:** file `03` lists CBC at **0.29%** and CBD at **0.29%** in the same table. A rate of "0.29 percentage points per year" may have entered the relay from a cannabinoid percentage nearby. That is a guess about how the error arose, and it is marked as one.

**The file's own summary is defensible:** "potency rose roughly four-fold in seized US material over three decades". 4% to 16% is 4×, over 27 years.

### 3.2 The pain NNT

| Field | Content |
| --- | --- |
| Source and location | `05-medicine.md` §4, first row |
| Condition | Chronic neuropathic pain |
| Comparator | Placebo, in 16 randomised trials with 1,750 participants |
| Endpoints and results | ≥30% relief: 39% against 33%, **NNTB 11**. ≥50% relief: 21% against 17%, **NNTB 20** |
| The package's own caveat | **"no high-quality evidence"** — quoted from the Cochrane review |
| Does the package support the earlier reading? | **No.** Condition, comparator, endpoint and both thresholds are present |
| Disposition | **Withdraw E's finding 5.** C's grade stays, with the caveat attached |

**A qualifier that neither workstream carried, and the package does:** the next row gives a **2026 Cochrane update** finding no clear evidence of effect for THC-dominant medicines on ≥50% relief (RD 0.14, 95% CI −0.07 to 0.37), at very low certainty.

**So the accurate sentence is narrower than either file's:** for neuropathic pain, about 1 in 11 patients reaches 30% relief and about 1 in 20 reaches 50%, over a placebo response of 33% and 17%, on evidence the review calls low quality and a 2026 update does not confirm. **The number is real. The benefit is not established.**

Stay in the file's language: the time frame is not stated in that row, and the review's own term is "no high-quality evidence".

### 3.3 The Yanghai date

| Field | Content |
| --- | --- |
| Source and location | `06-history-culture-law.md` §1, opening paragraph |
| What is documented | The Yanghai tomb burial, Turpan: 789 g of cannabis in a leather basket and wooden bowl |
| Units | Years before present, and years BCE |
| The package's statement | About **2,700 years before present, which is about 700 BCE**. Later literature gives about 500 BCE |
| The error the package names | "The widely repeated **2700 BCE** is a before-present to BCE conversion error" |
| Does the package support C's claim? | **Yes, exactly.** C's sentence is true and the package states it with its reason |
| Does the package support C's class? | **No.** C classed it `DIRECT` while holding only a conversation record. The class was wrong when written. It is **correct now**, because the source has been read |

**One limit the package states and neither workstream carried:** potency cannot be recovered from the burial, and **no mechanism for smoking was excavated**. The route may have been oral. Any claim about how it was used is weaker than the date.

### 3.4 Water use, 22.7 litres per plant per day

| Field | Content |
| --- | --- |
| Source and location | `01-plant-and-cultivation.md`; ledger row in `10-source-ledger.md` |
| What is documented | Not a measurement. A **2010 Humboldt County ordinance draft**, propagated by later papers and used in enforcement |
| The named carrier | **Bauer et al., *PLOS ONE*, 2015** — marked `SPECIALIST EXCERPT` in the ledger |
| The package's own note | The papers that repeat the figure also say water-use data are "virtually nonexistent in the published literature" |
| Does the package support C's class? | **No.** C classed it "contradictory evidence". Nothing contradicts 22.7; nothing measured it |
| Disposition | **Reclassify as a provenance failure.** The package already marks it. C's class is the defect, not the figure's arithmetic |

**This closes IR-3.** C's five classes have no place for "a real number that was never a measurement". The package found the right description years before the framework had a word for it.

### 3.5 "99.6% identical" and R² = 0.12

| Field | Content |
| --- | --- |
| Source and location | `01-plant-and-cultivation.md`, label-accuracy row |
| What is measured | Whether market labels predict genome-wide structure |
| Sample and method | **137 samples, 116,296 SNPs** (Watts et al. 2021, *Nature Plants*) |
| The statistic | The first two principal components each explain **R² = 0.12** |
| The finding | Market samples labelled sativa and indica are **not genetically distinct genome-wide** |
| The 99.6% figure | **Not found in `01` or `04`.** Its home is not established by this review |
| Do the two conflict? | **No.** R² = 0.12 measures how much of the variance the labels explain, across many loci. A high whole-genome similarity measures distance, not prediction. Both can hold at once |

**The resolution that integration review 01 proposed now has its citation.** A reader who meets "99.6% identical" and "R² = 0.12" side by side is reading two different measurements, not two answers to one question.

**Still open:** where 99.6% comes from. It is not in the two files most likely to hold it. Marked `NOT LOCATED IN THE EIGHT OPENED FILES`, and not guessed.

### 3.6 Does `09-encyclopedia-integration.md` duplicate C's work?

**No. They do different jobs, and C's recommendation 2 is answered: do not merge.**

| File | What it does |
| --- | --- |
| `09` | Proposes connections from the package's **findings** to **architecture elements**: `FD-05`, `FD-06`, `T-01`–`T-04`, `F-001`, `F-002`, `ALP-01`, `F-003`, `F-004`, `OBS-01`, `FLT-01`, `RA-01`, `GEN-01` |
| C | Classifies connections by **evidence class**, assesses **register fit** and **educational readiness** across twelve sections |

**C should cite `09`, not merge into it.** Two records with one job is the duplication the execution order forbids. Two records with two jobs is the division the project wants.

## 4. A new defect, found by reading `09`

### 4.1 The registry is behind the repository

`09` cites `F-004`, `ALP-01` and `GEN-01`. The registry (revision 2) holds `F-001` to `F-003` and `QL-01`.

| Identifier | In the repository? | In `framework/registry.md` rev 2? |
| --- | --- | --- |
| `F-004` | Yes — `framework/life-as-exploration.md` | **No** |
| `ALP-01` | Cited in `09` | **No** |
| `FRC-01` | Proposed in `framework/concept-cross-reference.md`, `framework/fractoid.md` | **No** |
| `FLC-01` | Proposed in `framework/concept-cross-reference.md`, `framework/fulcrumoid.md` | **No** |
| `UFR-01` | Proposed in `framework/universal-frequency.md` | **No** |
| `GEN-01` | Cited in `09`, proposed in `framework/genie-model.md` | **No** |

**Registry rule 7 says a concept is registered only if a committed record names it.** Six concepts are named in committed records and are not registered. **The rule that protects the registry from growing ahead of the repository is now stopping it from keeping up with it.**

This is the opposite failure from the duplicate registry found earlier, and it is the same cause: the registry is maintained by hand, and the repository changed after it.

**Disposition:** `IR-9`, high. It waits for Shane Marshall, because entering an identifier is his decision (D-20 asks exactly this for four of the six).

### 4.2 A conflict of interpretation inside the package

`09` proposes connections to **`T-01`–`T-04`**, the four transformations. The registry holds those as `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`.

**This is not a defect in `09`.** It records a proposal, and it says so. But it means a package file now carries an interpretation of four identifiers whose definitions are not in the repository. If his definitions differ from the package's reading, `09` must change.

**Raised, not resolved.** It also confirms the refusal in `research/grand-something.md` §13: mapping the thirteen stages onto the four transformations cannot be done from the repository, and a package file that has already proposed connections does not change that.

## 5. The two decisions from the earlier review

### 5.1 Spelling — settled, and no file changes

| Item | State |
| --- | --- |
| Ruling | Retain **`Fulcrumoid`** |
| Repository state | **Already consistent.** `framework/fulcrumoid.md`, and every citation, writes `Fulcrumoid` |
| Occurrences of `Fulcromoid` in the repository | **Zero.** Verified by search |
| What this settles | The spelling only. It does not supply a definition, and does not change the status |

**One correction to the ruling's premise, offered plainly:** `FLC-01` **is not entered in the registry.** `framework/fulcrumoid.md` labels it "`FLC-01`, **proposed**. Not entered in `framework/registry.md` yet", and D-20 asks whether to enter it now. The spelling is established in the repository. The identifier is proposed, not established.

### 5.2 Report-status vocabulary — proposed, not applied

`IR-5`. Every research file in this repository carries a status phrase in its header. `framework/record-statuses.md` defines statuses for **registry entries**, and says so. No vocabulary exists for a **report**.

**The existing authorized terms, unchanged:**

| Term | Its home |
| --- | --- |
| `PROVISIONAL — UNDER DEVELOPMENT` | Registry entry |
| `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | Registry entry |
| `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY` | Registry entry |
| `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Registry entry |
| `ESTABLISHED EXTERNAL` | Registry entry |

**The proposal, for approval, in the same form:**

| Proposed term | Meaning | Why it cannot use a registry term instead |
| --- | --- | --- |
| `COMPLETE — ALL CLAIMS VERIFIED AGAINST OPENED SOURCES` | Every claim in the file has been checked against a source that was opened | A report is not a concept. "Provisional" would describe its conclusions, not its verification |
| `PARTIAL — NAMED CLAIMS UNVERIFIED` | Some claims rest on relayed evidence. The header must name them | Forces the reader to find the weak rows |
| `DRAFT — NO VERIFICATION ATTEMPTED` | The file records work in progress and claims nothing | Distinguishes unverified from verified-and-partial |
| `SUPERSEDED — REPLACED BY <path>` | A later record does this work | No registry term marks replacement |
| `WITHDRAWN — SEE <correction>` | The file is kept for history and must not be relied on | Rule 1 of the registry requires withdrawal to keep its identity. A report needs the same |

**The rule that would come with it:** a report may not use `COMPLETE` while any claim in it carries a `RELAYED` or `UNAVAILABLE` mark.

**Status: proposed. Nothing is applied.** `record-statuses.md` is unchanged, and no file's header is rewritten.

## 6. The grade, after the recovery

| Level | Before | Now | Why |
| --- | --- | --- | --- |
| 1. Contributions | 0.5 | **0.5** | Eight files opened and six claims verified. Four files remain, and the 99.6% figure is still unlocated |
| 2. Relationships | 0.5 | **0.5** | C and E are now compared against the source, and a new cross-record defect is found. Six pairs still uncompared |
| 3. The whole | 0 | **0** | The acceptance criteria were written after the work |
| 4. Unexpected outcomes | 0.5 | **0.5** | The auditor has not seen the relationship findings |
| 5. The corrected whole | 0 | **0** | No correction is applied yet. This file queues them |
| **Total** | 1.5 | **1.5** | **The same total, earned differently: three false findings removed, two real defects found** |

**A grade that does not move is not a failed review when the errors it removes equal the errors it finds.** What changed is the content: the package is stronger than the audit said, and the framework's own registry is weaker.

## 7. Defects queued

| # | Defect | Severity | Where | Owner |
| --- | --- | --- | --- | --- |
| IR-7 | The registry is behind the repository: six identifiers named in committed records are unregistered | **High** | `framework/registry.md` | Shane Marshall (D-20) |
| IR-8 | A package file interprets `T-01`–`T-04`, which the registry holds as unknown | Medium | `09-encyclopedia-integration.md` §3 | Shane Marshall |
| IR-9 | C's five evidence classes have no provenance-failure class | **High** | `research/cannabis/12-integration-assessment.md` §3 | Next revision of C |
| IR-10 | C classes a conversation record as `DIRECT` | **High** | same, §4 | **Closed** — the source is now opened, and the class is correct |
| IR-11 | C's NNT and potency readiness grades | Medium | same, §7 | **Qualified** — both numbers stand, with narrower wording in §3.1 and §3.2 |
| IR-12 | The 99.6% figure's home is unknown | Low | Package | Next pass, four files |

## 8. What this recovery does not do

- It does not correct the package. Nothing in the eight files was found false on the claims checked.
- It does not open `02`, `07`, `08` or `11`.
- It does not locate the 99.6% figure.
- It does not enter any identifier into the registry.
- It does not apply the report-status vocabulary.
- It does not change any grade level, and it does not claim the grade is now earned.

## 9. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First evidence recovery: eight files opened and hashed, six claims resolved, three audit findings withdrawn as relay defects, two package defects confirmed, the registry-behind-repository finding, and the report-status proposal |
