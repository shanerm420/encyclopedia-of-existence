# The conceptual integration register

| Field | Value |
| --- | --- |
| Kind | Register — **subordinate to `framework/registry.md`**. It records provenance for concepts that entered through current work |
| Status | `OPEN — ACCEPTING ROWS` |
| Origin | Shane Marshall's assignment of 12 December 2026, deliverable D |
| What it is not | Not a registry. Not a glossary. Not a definition source. Not an approval mechanism |
| Identifiers | **None.** Rows are keyed by a slug. A slug is not an identifier and cannot become one except through `framework/registry.md` rule 1 |
| Revision | 5 |

## 0. Subordination, and a correction to revisions 1 to 4

**`framework/registry.md` is the registry. This file is not.** Revisions 1 to 4 of this file behaved as though no registry existed, and named a status vocabulary of their own. That was wrong, and it is corrected here under the four-field protocol in `framework/research-method.md` §12.

| Field | Content |
| --- | --- |
| The original claim | Revisions 1 to 4 presented this file as the place where concepts are registered, and marked missing definitions as "Absent" with the status `UNRESOLVED SOURCE` |
| The independent check | `framework/registry.md` rev 2 already registers `F-001`, `F-002`, `F-003`, `P-13`, the reserved range `P-01`…`P-12` and ten architecture identifiers. `framework/record-statuses.md` rule 2 forbids the word "absent" for this case: *"Never call an idea undiscovered or undefined because it is absent here."* |
| The corrected claim | This file is a **subordinate provenance register**. Where it and `registry.md` differ, `registry.md` wins. A missing definition is `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`, never "absent" |
| How the error entered | A new record was written from the assignment alone, without first searching for existing governance records. The duplicate was created by omission, not by disagreement |

**The rule that follows:** before a record declares itself the home of anything, it cites the record that already owns that ground.

## 1. Two columns, two questions

These rows answer two different questions and they must not be merged.

| Column | Question | Vocabulary |
| --- | --- | --- |
| **Status** | What does this repository hold? | `framework/record-statuses.md`: `PROVISIONAL — UNDER DEVELOPMENT`, `NAME ONLY — DEFINITION NOT YET ESTABLISHED`, `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY`, `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED`, `ESTABLISHED EXTERNAL` |
| **Claim class** | What kind of claim is it? | The six classes: `ORIGINATED`, `INFERRED`, `MATHEMATICAL`, `METAPHYSICAL`, `UNRESOLVED SOURCE`, `WORKING HYPOTHESIS` |

**Why both:** the status measures the repository. The claim class measures the claim. A concept can be `UNKNOWN` in the repository and `ORIGINATED` as a claim. Revisions 1 to 4 used one column for both, which is the crossing that `framework/research-method.md` §3 forbids.

## 2. The row schema

| Field | Content |
| --- | --- |
| Slug | A short stable name, lowercase, hyphenated. Not an identifier |
| The concept | One sentence, in the originator's words where they exist |
| Origin | Who first stated it |
| Formulation | Who worded the version in the record |
| Status | One value from `record-statuses.md` |
| Claim class | One of the six |
| Approval | `RECORDED`, `AWAITING`, or `REFUSED` |
| Note | What is missing, or what would close it |

**Two fields do the work.** *Origin* and *formulation* are separate because a name confers no authorship, and wording is not origin.

## 3. Group A — concepts already in `registry.md`

These are cited, not re-registered. **The registry owns them.** Where a row here and a row there differ, the registry wins.

| Slug | The concept | Registry entry | Status (registry) | Note |
| --- | --- | --- | --- | --- |
| `unintentional-consequences` | The Principle of Unintentional Consequences | `F-001` | `PROVISIONAL — UNDER DEVELOPMENT` | `framework/unintentional-consequences.md` |
| `thirteenth-principality` | The Thirteenth Principality as integrating and recursive-correction relationship | `F-002` | `PROVISIONAL — UNDER DEVELOPMENT` | `framework/thirteenth-principality.md` rev 2. Do not renumber |
| `information-as-transformation` | Information as an agent of transformation. Shane Marshall's term is "spells" | `F-003` | `PROVISIONAL — UNDER DEVELOPMENT` | `framework/information-as-transformation.md` |
| `the-four-transformations` | The four transformations | `T-01` … `T-04` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named in `README.md`. Not defined here |
| `the-six-processes` | The six foundational processes | `FP-01` … `FP-06` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | **The names are not in this repository.** They are not inferred |
| `the-seven-dimensions` | The seven foundational dimensions | `FD-01` … `FD-07` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `mx-42` | The 42-intersection matrix | `MX-42` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | **No cell is filled.** Not here, and not anywhere |
| `generative-arithmetic` | Generative Arithmetic | `GA-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `recursive-arithmetic` | Recursive Arithmetic | `RA-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `the-filter` | The filter | `FLT-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `the-observer` | The observer | `OBS-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `the-blanket-effect` | The blanket effect | `BLK-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named only |
| `the-educational-universe` | The educational universe | `EDU-01` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `framework/educational-access.md` is a method for presentation, not a definition of this element |
| `quantum-linguistics` | Language and Quantum Linguistics | `QL-01` | `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | Named in `information-as-transformation.md` |
| `p-01-to-p-12` | The first twelve principalities | `P-01` … `P-12` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Contrast `P-13`, which is `PROVISIONAL` |
| `p-13` | The Thirteenth Principality | `P-13` | `PROVISIONAL — UNDER DEVELOPMENT` | Assigned. Not available for reuse |

## 4. Group B — concepts named in Shane Marshall's records, not yet in the registry

**These are proposals for `registry.md`, not registrations.** Each needs a `registry.md` row before it can be cited anywhere.

| Slug | The concept | Origin | Status | Claim class | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `fractoid` | Named in `framework/fractoid.md`: a naming sentence, six recorded absences, five questions | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `UNRESOLVED SOURCE` | `AWAITING` | The record may contain the author's own statement that no definition exists, which would make it `NAME ONLY`. That is not established here. **No definition is supplied** |
| `fulcrumoid` | Named in `framework/fulcrumoid.md`, same pattern | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `UNRESOLVED SOURCE` | `AWAITING` | Also a spelling conflict: the repository writes *Fulcrumoid*; the assignment writes *Fulcromoid*. The repository spelling stands |
| `universal-frequency` | Named in `framework/universal-frequency.md` | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `UNRESOLVED SOURCE` | `AWAITING` | The record holds the name and the absences. No definition |
| `ninety-one` | The number 91: 7 × 13, and T(13) = H(7) = 91 | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `MATHEMATICAL` | `AWAITING` | Arithmetic verified, see §6. **The referent is not recorded, and no meaning is assigned** |
| `three-hundred-sixty-five` | 365: 4 × 91 + 1; 13² + 14²; 10² + 11² + 12² | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `MATHEMATICAL` | `AWAITING` | Same: arithmetic verified, referent not recorded |
| `the-four-and-the-one` | Referred to in the records | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `UNRESOLVED SOURCE` | `AWAITING` | No definition here. Not equated with anything |
| `the-thirteen` | 13 = the 3rd centred square; also 2·7 − 1 | Shane Marshall | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | `MATHEMATICAL` | `AWAITING` | See §6 for the notation correction. Referent not recorded |
| `genie-model` | `framework/genie-model.md` | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `RECORDED` | A model, not a claim about the world |
| `relation-as-unit` | Describe by relation, formalise by element | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/relation-as-unit.md` rev 2 |
| `three-continuities` | Project, repository, publication, kept separate | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md`; `record-statuses.md` implements it |
| `anti-loop-protocol` | Eight steps, eight signals, three loop types | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/anti-loop-protocol.md` |

## 5. Group C — concepts from the assignment

| Slug | The concept | Origin | Status | Claim class | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `three-registers` | Function, use and meaning are separate research registers | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/research-method.md` §1. The distinction is his |
| `organization-is-not-exclusion` | Organization is not exclusion; a map is not a limit | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | The rule the scope map must obey |
| `adaptive-presentation` | Education for all ages by changing the presentation, not by removing content | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/educational-access.md` |
| `checkpoint-structure` | Three checkpoints: alignment, working results, consolidated completion | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | In use |
| `no-arbitrary-exclusions` | No subject-matter exclusion that is not argued | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | Bounds the scope map |

## 6. Group D — formulations made in this work

**Every row is a formulation, not an origin.** None is an element. Origin names who first stated it; formulation names who worded the record. **No row carries an identifier.**

| Slug | The concept | Origin | Status | Claim class | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `mixed-register-test` | Five steps to separate a sentence that crosses registers | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Tested three times; fails at section level, see `research/cannabis/12-integration-assessment.md` §6 |
| `verification-scale` | Four marks, from `ATLAS FULL` to `NOT OPENED` | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | In use across the package and the trial |
| `seven-claim-fields` | Claim, register, evidence, source, verification, limitation, status | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | No field for the unit of comparison |
| `five-checks` | Table integrity, headers, links, duplicates, `AWAITING` rows | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | **Insufficient.** The audit found three defect classes it cannot catch: a duplicate registry, a wrong status vocabulary, and a superseded number |
| `seven-step-pipeline` | Define, decompose, research, integrate, verify, synthesise, record | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Used once |
| `second-source-of-truth-test` | A tool is judged by whether it becomes a second place where the text lives | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | **Applied to this file in rev 5 and found wanting** |
| `four-is-not-four` | A four-stage chain is not a four-part transformation | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `RECORDED` | A refusal, recorded in the cannabis index |
| `absent-register-finding` | An absent register is a finding, not a gap | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Proposed amendment A1 |
| `effect-before-mechanism` | A function claim may stand while its mechanism is unknown | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Proposed amendment A2 |
| `identity-classification-definition` | Identity asks which subject; classification asks what kind; definition asks what the term means | Axiom | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | `research/identity-question.md` §3. Axiom's distinction |
| `identity-kinds` | An identity claim states which kind it is and who settled it | Axiom | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Axiom's qualification |
| `identity-is-prior` | Identity is a prior question with its own evidence standard | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | **Its H2 argument needs re-attribution.** The vote on Pluto changed a definition and a classification, not an identity |
| `correction-protocol` | Four fields: the original value, the check, the corrected value, how the error entered | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | Applied in §0 above. Axiom's formulation of the aim: never destroy the trail that allows intelligence to correct itself |
| `fidelity-test` | A presentation passes if a reader at that level reaches the same conclusion as the full record | Atlas | `PROVISIONAL — UNDER DEVELOPMENT` | `WORKING HYPOTHESIS` | `AWAITING` | `framework/educational-access.md` §3. Its §5 companion rule overreaches and is queued for correction |

## 7. Arithmetic, with the notation fixed

**A correction, under the four-field protocol.** `research/quantitative-audit-01.md` §3.1 and the independent audit both found the notation defective.

| Field | Content |
| --- | --- |
| The original claim | Revisions 1 to 4 wrote `13 = C₄(3)`, and elsewhere `C(6,6) = 91`, `C(4,14) = 365` |
| The independent check | `C(n,k)` is the standard symbol for a binomial coefficient. Under that reading, `C(4,3) = 4`, `C(6,6) = 1`, `C(4,14) = 0`. The intended values are centred polygonal numbers, written `Cen(s,k) = s·k(k−1)/2 + 1` |
| The corrected claim | `13 = Cen(4,3)`, the 3rd centred square. `91 = Cen(6,6)`. `365 = Cen(4,14)`. **13 is not a Catalan number**; the fourth Catalan number is 14 |
| How the error entered | A symbol reused without defining it, in a record about precision |

| Claim | Recomputed | Verdict |
| --- | --- | --- |
| 6 + 7 = 13 | 13 | True |
| 6 · 7 = 42 | 42 | True |
| 7 · 13 = 91 | 91 | True |
| 4 · 91 + 1 = 365 | 365 | True |
| T(13) = 91 | 13·14/2 = 91 | True |
| H(7) = 91 (hexagonal) | 7·13 = 91 | True. `H` must be defined as hexagonal; heptagonal H(7) = 70 |
| T(7) = 28 = 4 · 7 | 28 | True |
| 13 · 28 = 364 | 364 | True |
| 13² + 14² = 365 | 169 + 196 | True |
| 10² + 11² + 12² = 365 | 100 + 121 + 144 | True |
| 365 = 4 + 361 | 4 + 19² | True |
| 13 = Cen(4,3) | 4·3·2/2 + 1 | True. **Not a Catalan number** |

## 8. Conflicts, gaps and open decisions

**No item here is called "absent".** Each states what this repository holds, per `record-statuses.md`.

| Item | State | What would close it |
| --- | --- | --- |
| *Fulcrumoid* or *Fulcromoid* | **Conflict.** The repository writes *Fulcrumoid*; the assignment writes *Fulcromoid* | Shane Marshall's ruling. The repository spelling stands |
| Fractoid definition | **Not recorded here.** The record holds a naming sentence and six recorded absences | Shane Marshall supplies it, or confirms that no definition exists yet, which would make it `NAME ONLY` |
| Fulcrumoid definition | Same | Same |
| The six process names | **Not recorded here.** `FP-01`…`FP-06` are reserved and unnamed | Shane Marshall supplies them |
| `P-01` to `P-12` | **Not recorded here.** Reserved as a range | Shane Marshall supplies them |
| Referents of 91, 365, 13, the four, the one | **Not recorded here.** Arithmetic only | Shane Marshall supplies them. No meaning is assigned meanwhile |
| Criterion for improvement (D-26) | **Open** | A measurable definition of "better" |
| A fourth register for identity | **Open, and not proposed as a change.** `research/identity-question.md` rejected both stated arrangements. Its H2 argument is queued for re-attribution | Shane Marshall's ruling |
| Scope map location | **Open.** Proposed at `framework/universal-scope-map.md` | Shane Marshall's ruling |
| Whether the Game of Life is built | **Open** | Shane Marshall's decision |

## 9. The rule against silent promotion

| Change | Who may make it |
| --- | --- |
| Add a row here | Atlas, with origin, status and claim class stated |
| Add a row to `registry.md` | Shane Marshall approves; Freebuff records |
| Give an identifier | **`registry.md` only** |
| Change a status from `PROVISIONAL` to settled | **Shane Marshall only** |
| Define a concept that is not recorded here | **Shane Marshall only** |
| Add a fourth register | **Shane Marshall only** |

**A formulation cannot become an element by repetition.** That is the purpose of this file, and rev 5 is the evidence that the rule applies to the file itself.

## 10. What this register does not do

- It registers nothing. `registry.md` registers.
- It defines nothing.
- It assigns no meaning to any number.
- It creates no identifier.
- It does not approve anything. It records who could.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `309e98c` | 12 December 2026 | First version. Created a parallel registry without searching for `registry.md` |
| 2 | `8aeca3d` | 12 December 2026 | Added trial 01 rows and two open decisions |
| 3 | `41fcba5` | 12 December 2026 | Added identity rows; renamed Group C |
| 4 | `3677321` | 12 December 2026 | Corrected one false note; added two rows |
| 5 | this commit | 12 December 2026 | **Subordinated to `registry.md`**; split status from claim class; replaced every "absent" with the `record-statuses.md` vocabulary; added the sixteen registry entries it had omitted; corrected the `C₄` notation; recorded the audit's three findings against itself |
