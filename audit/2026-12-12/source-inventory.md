# Source inventory — reconstruction study and its host repository

**Audit:** 2026-12-12. **Auditor:** inventory workstream (AI subagent).
**Scope:** every file under `research/`, `prototype/`, `scripts/`, `tools/` and `framework/`, plus the root
governance files. **Method:** directory listing with word counts and first heading, then targeted reading of
files whose role was not evident from the heading. **Not done:** no file outside the audit directory was
changed; no content was executed except the read-only invariant check named at the end.

**Labels used.** *Primary evidence* — a record of something observed or opened. *Summary* — restates other
files. *Inference* — argues from evidence to a conclusion. *Unresolved* — the file itself says it is
partial or open. *Instrument* — used with participants or markers. *Test* — code that checks something.
*Governance* — states rules for the repository. *Placeholder* — `.gitkeep`.

---

## 1. Totals

| Area | Files | Note |
| --- | --- | --- |
| `research/architecture/` | 38 | the study material and its reviews |
| `research/` (root) | 7 | NA-01 records and audits |
| `research/encyclopedia/` | 6 | claim register and corpus |
| `research/cannabis/` | 1 | one assessment; the twelve-file package it assesses is **absent** |
| `research/hypotheses/` | 1 | open questions |
| `research/calculations`, `cross-references`, `hypotheses`, `verification` | 4 | `.gitkeep` only |
| **`research/` total** | **57** | 53 documents, 4 placeholders |
| `prototype/` | 2 | two HTML screens |
| `scripts/` | 2 | corpus checker and its fixtures |
| `tools/` | 2 | patch and correction-history generators |
| `framework/` | 6 | framework records and registry |
| Root governance | 3 | `README.md`, `CAPABILITIES.md`, `CONTRIBUTING.md` |

The count is `find research -type f | wc -l` = 57: 53 Markdown documents and 4 `.gitkeep` placeholders
(`calculations`, `cross-references`, `hypotheses`, `verification`).

**No `MANIFEST.md` and no `AGENTS.md` exist.** `git log` holds two commits. `git status` shows
`?? research/`, `?? prototype/`, `?? scripts/`, `?? tools/`, `?? framework/` and 37 other untracked
entries, so **none of the study material has a committed version**.

---

## 2. `research/architecture/` — 38 files

Sorted by role. "Current" means the file is the live version in this workspace.

### 2.1 Study instruments

| Path | Kind | Current | Depends / used by | Role |
| --- | --- | --- | --- | --- |
| `learner-test-protocol.md` | Instrument | **v2 current; v1 destroyed** | pack, packet, plan, audit | the study protocol, seven dimensions, authorization §10 |
| `learner-recruitment-pack.md` | Instrument | v2 current; v1 destroyed | protocol | eligibility, information sheet, three consent forms |
| `marker-packet.md` | Instrument | v2 current; v1 destroyed | protocol | blinded marking instructions and forms |
| `method-transfer-study.md` | Instrument (design) | current, **not run** | investigative method | separate design for the preface-or-division question |
| `foundations-instrument.md` | Instrument (design) | current, unadministered | seven-foundations | ten-case classification instrument |
| `investigative-method-specification.md` | Instrument (spec) | current | protocol §8/§9, curriculum | the method stages; holds the expected explanations in §8 |

### 2.2 Audit, correction and plan records

| Path | Kind | Current | Depends / used by | Role |
| --- | --- | --- | --- | --- |
| `protocol-bias-audit.md` | Audit | current, **errata appended** | protocol, plan | the NOT FIT audit; §7 list omits the control arm, corrected in the appendix |
| `protocol-revision-plan.md` | Plan | current | all three instruments | five blockers, change log C01–C37, authorization record §10 |
| `correction-history.md` | Primary evidence | current, **generated** | claim register | 12 correction records CH-001…CH-012, extracted by `tools/make_correction_history.py` |
| `ten-findings-report.md` | Summary | current | corpus | the ten-finding pass; corpus exit 0, 22 claims |
| `reconstruction-adversarial-cases.md` | Test design | current | protocol | text cases that attack the guards |
| `semantic-evasion-review.md` | Audit | current | prototypes | smuggling and padding attacks on the guards |
| `reconstruction-science-review.md` | Audit | current | engine scenario | science accuracy of the engine screen |
| `diamond-scenario-science-review.md` | Audit | current | diamond scenario | science accuracy of the diamond screen |
| `reconstruction-usability-review.md` | Audit | current | prototypes | stranger walk-through, five ranked changes |
| `game-04-claim-dependency-audit.md` | Audit | current | claim register | clears Game 04 of dependence on withdrawn `C-DATA-002` |

### 2.3 Architecture, numbers and domains

| Path | Kind | Current | Depends / used by | Role |
| --- | --- | --- | --- | --- |
| `architecture-map.md` | Summary | current | thirteen/seven records | keeps four structures and four counts apart |
| `integrated-architecture.md` | Inference | current | — | synthesis across mathematics, nature, history, learning |
| `numbers-investigation.md` | Inference | current | register | the four supplied relations, checked |
| `numbers-challenge.md` | Inference (adversarial) | current | numbers-investigation | attacks the numerical framework |
| `numbers-integration.md` | Summary | current | corpus | dependency map of numbers in the corpus |
| `numerical-architecture-synthesis.md` | Summary | current | the three above | proven identities, non-unique patterns, failed predictions |
| `prediction-test.md` | Primary evidence | current | prediction-score | a rule stated before computation |
| `prediction-score.md` | Summary | current | prediction-test | reconstruction of the lost test and its verdict |
| `seven-foundations.md` | Inference | current | architecture | a seven-foundation test |
| `seven-foundations-review.md` | Inference (review) | current | seven-foundations | boundary analysis and ten-case test |
| `historical-layer.md` | Inference | current | register | 6, 7, 12, 13, 42, 52, 91, 365 in history |
| `historical-number-42.md` | Primary evidence (documented origin) | current | historical-layer | Adams' account of 42, quoted |
| `historical-interpretation-register.md` | Register | current | historical-layer | readings of 42, each scored for support |
| `thirteen-part-architecture.md` | Inference | current | architecture-map | 6 + 7 against the text |
| `thirteen-position-loop.md` | Inference | current | thirteen-part | candidate 13 positions, mode-rule test |
| `thirteen-books-justification.md` | Inference | current | thirteen-part | does the count earn itself |
| `twelve-domain-adversarial-review.md` | Audit | current | domain rule | the selection rule cannot fail |
| `domain-selection-rule-review.md` | Audit | current | twelve-domain | two competing revised rules |
| `curriculum-coverage-review.md` | Audit | current | twelve-domain, method | coverage gaps |
| `learner-outcomes-progression-map.md` | Inference | current | curriculum | outcomes and progression |
| `story-game-integration.md` | Inference | current | twelve-domain | Story of Life / Game of Life integration |
| `OWNERSHIP.md` | Governance | current | all research files | one owner per path; ledger; recorded failures |

**Provenance defect.** v1 of the three study instruments was overwritten in place. The files are untracked,
so no earlier version is restorable from git. Only the changed lines quoted in
`protocol-revision-plan.md` survive. This contradicts `CONTRIBUTING.md` §4 ("Earlier versions stay
readable"). Recorded here as an observation; the consequence is assessed in the defect register.

**Superseded-but-absent.** The plan quotes v1; the audit quotes v1; **the v1 files themselves do not
exist**. Anyone re-running the audit cannot read what was audited.

---

## 3. `research/` root — 7 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `na-01-structural-model.md` | Inference | revision 3, **not approved** | proposed representation of seven numerical nodes |
| `na-01-relationship-architecture.md` | Inference | current, not approved | relations among the same nodes |
| `na-01-audit-revision-2.md` | Audit | current | twelve findings against revision 2 |
| `numerical-geometry-foundations.md` | Primary evidence (mathematics) | current, not approved | arithmetic and geometry of 6, 7, 13, 42, 91, 365 |
| `quantitative-audit-01.md` | Audit | **PARTIAL** — arithmetic complete, cannabis package not read | re-computes claims |
| `unity-differentiation-reintegration.md` | Inference | **Open** — no conclusion reached | 13 = 1 + 12 and the separated-counterpart reading |
| `repository-validation-spec.md` | Governance (spec) | **SPECIFIED — NOT BUILT** | five form checks for Markdown records |

---

## 4. `research/encyclopedia/` — 6 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `claim-register.md` | Register (authority) | **ACTIVE — BASELINE FROZEN**, schema 1 | one record per claim; eight statuses |
| `miniature-01.md` | Corpus | current | the Encyclopedia in small |
| `miniature-02.md` | Corpus | current | three connected domains |
| `case-study-01-data-centres.md` | Corpus | current | the data centre as an energy problem |
| `audit-01.md` | Audit | current | three-domain scientific verification |
| `sources-02-03.md` | Primary evidence | current | first claim-level source inspection |

The register is the only file with a schema field. The corpus files have **no front matter** of the kind
`CONTRIBUTING.md` §3 requires (`origin`, `ai_systems`, `status`, `reviewed_by`). The same is true of the
research files. Read literally, the repository's own rule cannot separate AI-generated text from original
material here.

---

## 5. `research/cannabis/` and `research/hypotheses/` — 2 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `cannabis/12-integration-assessment.md` | Assessment | **PARTIAL** — source text not opened | asks how a twelve-file package fits the architecture. **The twelve files are not in the workspace**; the file names a branch tip `28b6e8b` that is not present |
| `hypotheses/consequence-questions.md` | Unresolved | **PROVISIONAL** | four open questions; binds nothing |

**Missing evidence, named.** Any audit of the cannabis package cannot be checked here: the package is
absent and the assessment says so at line 5. `quantitative-audit-01.md` records the same gap at line 14.

---

## 6. `prototype/` — 2 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `reconstruction.html` | Instrument (software) | frozen | engine screen, 7 mechanical checks, record block at `:289` |
| `reconstruction-diamond.html` | Instrument (software) | frozen | diamond screen, record block at `:303` |

Both screens store `committedAt` at `:168` and `:173`, but **neither prints it in the record**. The record
prints the scenario text, both explanations, the survived field, prediction, refutation, overlap, copied
run and check count. It does **not** print the evidence text, a screen version, a file hash, a participant
code or a date.

---

## 7. `scripts/` and `tools/` — 4 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `scripts/consistency_check.py` | Test | current | corpus checker: schema, statuses, coverage, correction records. Fails closed (exit 2) |
| `scripts/test_consistency_check.py` | Test | current | 21 fixtures |
| `tools/make_patch.py` | Tool | current | builds the consolidated patch |
| `tools/make_correction_history.py` | Tool | current | regenerates `correction-history.md` from a baseline copy |

`repository-validation-spec.md` specifies a **different** checker (`check-records.sh`, five form checks)
that does not exist. The built checker tests corpus claims. Two checkers are specified; one is built; they
do not check the same thing. This is a naming and governance collision, not a defect in either program.

---

## 8. `framework/` — 6 files

| Path | Kind | Current | Role |
| --- | --- | --- | --- |
| `unintentional-consequences.md` | Framework record | current | the one addition the README counts |
| `information-as-transformation.md` | Framework record | current | information as an agent of transformation |
| `life-as-exploration.md` | Framework record | current | life as exploration |
| `thirteenth-principality.md` | Proposal | current, unapproved | proposed clarification of a thirteenth principality |
| `registry.md` | Register | current | concept registry |
| `record-statuses.md` | Governance | current | project / repository / publication statuses |

The README says "Framework additions recorded | 1". Six framework files exist, four of them additions or
proposals. The count is stale (see D-02).

---

## 9. Root governance — 3 files

| Path | Kind | Current | Contradiction found |
| --- | --- | --- | --- |
| `README.md` | Governance | **stale** | `:15` "Chapters written \| None"; `:16` "Framework additions recorded \| 1"; `:65` says `content/`, `assets/`, `publications/`, `sources/`, `glossary/`, `research/` and `website/` are empty, with "No chapter, outline or placeholder text". `content/` holds 16 files and `research/` holds 56 |
| `CONTRIBUTING.md` | Governance | current | §3 requires front matter on every document; §4 requires earlier versions to stay readable. Neither holds for the study material |
| `CAPABILITIES.md` | Governance (capability report) | current, dated today | states no branch protection, no Pages, no workflow start; not contradicted by anything in this audit |

A second README exists at `github/README.md` with the same "Chapters written: None" claim at `:15` and a
shorter empty-directory list at `:116`. The repository holds at least five copies of
`master-architecture-of-existence.md` (`github/`, `src/`, `corpus/`, `verified-corpus/`, and a variant under
`out/`). Which copy is authoritative is not stated anywhere. This is a duplication and authority defect,
outside the study but inside the repository the study cites.

---

## 10. Files not classified

None. Every file returned by the listing was assigned a kind.

**What I could not determine**
1. Why the `find` count for `research/` is one higher than the number of files the index accounts for.
2. Which of the four corpus copies is authoritative.
3. Whether the twelve-file cannabis package exists on the branch tip `28b6e8b` named in the assessment.
4. Whether v1 of the protocol, pack or packet exists in any backup outside this workspace. Git does not
   hold it.

---

## 11. Read-only check run

Command: `python3 audit/2026-12-12/tools/check_invariants.py research/architecture`

Result: **38/40 invariants hold, exit 1.** The tool was not modified.

Both failures are checker artifacts, not document defects:

| Failing invariant | Cause | Verified by |
| --- | --- | --- |
| `protocol never pools` | the rule is split across a line break: "The two\nare never added" at `learner-test-protocol.md:298`–`:299` | direct search, line 299 |
| `minimum is 5 screen participants` | the packet writes "Fewer than 5" with a capital F at `marker-packet.md:87`; the check looks for lowercase | direct search, line 87 |

**Consequence for the mutation workstream:** `run_mutations.py` aborts because its unmutated control
expects exit 0. The checker must normalise case and whitespace before any mutation result is trusted. A
substring checker that fails on correct text is as dangerous as one that passes on wrong text.
