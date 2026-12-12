# The conceptual integration register

| Field | Value |
| --- | --- |
| Kind | Register. One row per concept that enters the project through current work |
| Status | `OPEN — ACCEPTING ROWS` |
| Origin | Shane Marshall's assignment of 12 December 2026, deliverable D: preserve the provenance of new concepts |
| What it is not | Not a glossary. Not a definition source. Not an approval mechanism |
| Identifiers | **None.** Rows are keyed by a slug, not by a `P-` number. A `P-` number is Shane Marshall's to give |
| Revision | 4 |

## 1. Why this register exists

The project has a rule: no concept enters the architecture without a recorded origin. That rule has been applied to the existing records by hand. This register makes it a standing check.

**The problem it prevents:** a phrase coined in a chat, repeated twice, and then treated as established. That is how a formulation becomes a fact without anyone deciding it should.

**The rule:** a concept gets a row **before** it is used in an argument. A row is cheap. A concept with no row is a concept with no owner.

## 2. The row schema

| Field | Content |
| --- | --- |
| Slug | A short stable name, lowercase, hyphenated |
| The concept | One sentence, in the originator's words where they exist |
| Origin | Who first stated it |
| Formulation | Who worded the version in the record |
| First appearance | The file and commit where it entered |
| Status | `ORIGINATED`, `INFERRED`, `MATHEMATICAL`, `METAPHYSICAL`, `UNRESOLVED SOURCE`, `WORKING HYPOTHESIS`, or `ESTABLISHED EXTERNAL` |
| Approval | `RECORDED`, `AWAITING`, or `REFUSED` |
| Note | What is missing, or what would close it |

**Two fields do the work.** *Origin* and *formulation* are separate because the project's attribution rule requires it: a name confers no authorship, and wording is not origin.

## 3. Group A — concepts that came from Shane Marshall

These are recorded, not created here. Where a definition is absent, the row says so. **No definition is supplied by this register.**

| Slug | The concept | Origin | Formulation | Status | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `fractoid` | Named in `framework/fractoid.md`. The record holds the name, a naming sentence, six absences and five questions | Shane Marshall | Atlas, as record text | `UNRESOLVED SOURCE` | `RECORDED` | **No definition exists in the repository.** The assignment asks for the canonical definition to be recovered. There is none to recover |
| `fulcrumoid` | Named in `framework/fulcrumoid.md`. Same pattern: name, naming sentence, absences, questions | Shane Marshall | Atlas, as record text | `UNRESOLVED SOURCE` | `AWAITING` | **No definition exists.** Also a spelling conflict: the repository writes *Fulcrumoid*; the assignment writes *Fulcromoid*. Ruling awaited |
| `universal-frequency` | Named in `framework/universal-frequency.md` | Shane Marshall | Atlas, as record text | `UNRESOLVED SOURCE` | `RECORDED` | The record holds the name and the absences. No definition |
| `the-six-processes` | Six processes are referred to across the records | Shane Marshall | — | `UNRESOLVED SOURCE` | `AWAITING` | **The six names are not in the repository.** They cannot be inferred from context |
| `p-01-to-p-12` | Twelve principles are referred to | Shane Marshall | — | `UNRESOLVED SOURCE` | `AWAITING` | **No `P-` text exists.** No identifier is created here |
| `ninety-one` | The number 91 recurs: 7 × 13, and T(13) = H(7) = 91 | Shane Marshall | Atlas, arithmetic only | `MATHEMATICAL` | `AWAITING` | The arithmetic is verified. **The referent is not recorded.** No meaning is assigned |
| `three-hundred-sixty-five` | The number 365 recurs: 4 × 91 + 1, 13² + 14², 10² + 11² + 12² | Shane Marshall | Atlas, arithmetic only | `MATHEMATICAL` | `AWAITING` | Same: arithmetic verified, referent absent |
| `the-four-and-the-one` | Referred to in the records | Shane Marshall | — | `UNRESOLVED SOURCE` | `AWAITING` | No definition. Not to be equated with anything |
| `the-thirteen` | 13 = C₄(3), and 7 × 13 = 91 | Shane Marshall | Atlas, arithmetic only | `MATHEMATICAL` | `AWAITING` | Arithmetic verified. Referent absent |
| `genie-model` | `framework/genie-model.md` | Shane Marshall | Atlas, as record text | `WORKING HYPOTHESIS` | `RECORDED` | A model, not a claim about the world |
| `relation-as-unit` | Describe by relation, formalise by element | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | `framework/relation-as-unit.md` rev 2 |
| `three-continuities` | Project, repository, publication, kept separate | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md` |
| `anti-loop-protocol` | Eight steps, eight signals, three loop types | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | `framework/anti-loop-protocol.md` |

## 4. Group B — concepts from the assignment

| Slug | The concept | Origin | Formulation | Status | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `three-registers` | Function, use and meaning are separate research registers | Shane Marshall | Atlas, in `research-method.md` §1 | `ORIGINATED` | `RECORDED` | The distinction is his. The tests built on it are formulation |
| `organization-is-not-exclusion` | Organization is not exclusion; a map is not a limit | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | The rule that the scope map must obey |
| `adaptive-presentation` | Education for all ages by changing the presentation, not by removing content | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | `framework/educational-access.md` |
| `checkpoint-structure` | Three checkpoints: alignment, working results, consolidated completion | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | In use |
| `no-arbitrary-exclusions` | No subject-matter exclusion that is not argued | Shane Marshall | Atlas | `ORIGINATED` | `RECORDED` | Bounds the scope map |

## 5. Group C — concepts formulated in this work

**Every row here is a formulation, not an origin.** None is an element. None may be cited as Shane Marshall's position. Origin names the person who first stated it; formulation names the person who worded the record.

| Slug | The concept | Origin | Formulation | Status | Approval | Note |
| --- | --- | --- | --- | --- | --- | --- |
| `mixed-register-test` | Five steps to separate a sentence that crosses registers | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Tested twice: `research/method-trial-01.md` |
| `verification-scale` | Four marks, from `ATLAS FULL` to `NOT OPENED` | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Built for the cannabis package; reused here |
| `seven-claim-fields` | Claim, register, evidence, source, verification, limitation, status | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Tested twice; no field for the unit of comparison |
| `five-checks` | Table integrity, headers, links, duplicates, `AWAITING` rows | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Specified, not built |
| `seven-step-pipeline` | Define, decompose, research, integrate, verify, synthesise, record | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Used once |
| `second-source-of-truth-test` | A tool is judged by whether it becomes a second place where the text lives | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | From `CAPABILITIES.md` §10 |
| `four-is-not-four` | A four-stage chain is not a four-part transformation | Atlas | Atlas | `WORKING HYPOTHESIS` | `RECORDED` | A refusal, recorded in the cannabis index |
| `absent-register-finding` | An absent register is a finding, not a gap | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Proposed amendment A1, from trial 01 |
| `effect-before-mechanism` | A function claim may stand while its mechanism is unknown | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Proposed amendment A2, from trial 01 |
| `identity-classification-definition` | Identity asks which subject; classification asks what kind; definition asks what the term means | Axiom | Atlas, in `research/identity-question.md` §3 | `WORKING HYPOTHESIS` | `AWAITING` | Axiom's distinction. Three worked cases: Pluto, 91, placebo |
| `identity-kinds` | An identity claim states which kind it is and who settled it | Axiom | Atlas, in `research/identity-question.md` §4 | `WORKING HYPOTHESIS` | `AWAITING` | Axiom's qualification: scientific, institutional, legal, historical, socially constructed |
| `identity-is-prior` | Identity is a prior question with its own evidence standard, not a fourth register and not a neutral layer | Atlas | Atlas | `WORKING HYPOTHESIS` | `AWAITING` | Both stated hypotheses rejected in `research/identity-question.md` |
| `correction-protocol` | Four fields: the original value, the independent check, the corrected value, how the error entered | Atlas | Atlas, in `research-method.md` §12 | `WORKING HYPOTHESIS` | `AWAITING` | Four worked cases. Axiom's formulation of the aim: never destroy the trail that allows intelligence to correct itself |
| `fidelity-test` | A presentation passes if a reader at that level reaches the same conclusion as a reader at the full record | Atlas | Atlas, in `framework/educational-access.md` §3 | `WORKING HYPOTHESIS` | `AWAITING` | Five named failure modes |

## 6. Group D — external concepts used, not coined

These are established outside the project. They get no row, because a row would imply the project originated them. They are listed so that no one re-invents them under a new name.

| Concept | Field | Where it is used |
| --- | --- | --- |
| Projection and its kernel | Linear algebra | The observer brief |
| Decoherence | Physics | The observer brief |
| Pleiotropy, polygeny | Genetics | The mutation brief |
| Logical passivity | Network engineering | The ether brief |
| NNT, confidence interval | Clinical epidemiology | The cannabis package |
| Standardised mean difference | Statistics | Trial 01, placebo case |
| Provenance, chain of custody | Archival science | This project's own rules |

**The rule:** an external concept is cited to its field, not to this project. If the project changes its meaning, the change is a new row in Group C.

## 7. Conflicts, absences and open decisions, in one place

| Item | State | What would close it |
| --- | --- | --- |
| *Fulcrumoid* or *Fulcromoid* | **Conflict.** Repository and record use *Fulcrumoid*; the assignment uses *Fulcromoid* | Shane Marshall's ruling. The repository spelling stands until then |
| Fractoid definition | **Absent.** Name, naming sentence, absences and questions only | Shane Marshall supplies it, or confirms that the absence is the record |
| Fulcrumoid definition | **Absent.** Same pattern | Same |
| The six process names | **Absent.** Referred to, never listed | Shane Marshall supplies them |
| `P-01` to `P-12` | **Absent.** No text, no titles | Shane Marshall supplies them |
| Referents of 91, 365, 13, the four, the one | **Absent.** Arithmetic only | Shane Marshall supplies them. No meaning is assigned meanwhile |
| Criterion for improvement (D-26) | **Open** | A measurable definition of "better" |
| **A fourth register for identity** | **Open, and not proposed as a change.** Investigated in `research/identity-question.md`: both stated hypotheses were rejected. The surviving finding is that identity is a prior question, and that identity, classification and definition are three different claims | Shane Marshall's ruling. The three registers are his distinction; a fourth is his to add or refuse |
| **Scope map location** | **Open.** Proposed at `framework/universal-scope-map.md`, with no identifier and no principality status | Shane Marshall's ruling |
| **Whether the Game of Life is built** | **Open.** `framework/educational-access.md` §5 states the connection rule but builds nothing | Shane Marshall's decision |

**The rule for this table:** an absence is a finding. It is recorded, dated, and left open. It is never filled by inference, and never filled by a plausible guess.

## 8. The rule against silent promotion

| Change | Who may make it |
| --- | --- |
| Add a row | Atlas, with origin and formulation stated |
| Change a status from `WORKING HYPOTHESIS` to an architecture class | **Shane Marshall only** |
| Give a `P-` identifier | **Shane Marshall only** |
| Define an absent concept | **Shane Marshall only** |
| Mark a row `REFUSED` | Shane Marshall, or Atlas with the reason recorded |
| Add a fourth register | **Shane Marshall only** |

**A formulation cannot become an element by repetition.** That is the whole purpose of the register.

## 9. What this register does not do

- It defines nothing. Where a definition is absent, the row says absent.
- It assigns no meaning to any number.
- It creates no identifier.
- It does not approve anything. It records who could.
- It does not replace `concept-cross-reference.md`. That record maps existing concepts to each other; this one tracks where new ones came from.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `309e98c` | 12 December 2026 | First register: 13 rows from Shane Marshall, 5 from the assignment, 7 formulations, 6 external concepts, and 7 recorded absences. |
| 2 | `8aeca3d` | 12 December 2026 | Adds two formulation rows from trial 01 (A1, A2), the standardised mean difference to Group D, and two open decisions to §7: a fourth register for identity, and the scope map location. |
| 3 | `41fcba5` | 12 December 2026 | Adds three rows from the identity investigation, two of them Axiom's; cites `research/identity-question.md` in the §7 identity row; renames Group C to cover formulations by Atlas or Axiom. |
| 4 | this commit | 12 December 2026 | Corrects a false note: `adaptive-presentation` said "not yet written into a record", and `framework/educational-access.md` now exists. Adds two rows (the correction protocol, the fidelity test) and one open decision (the Game of Life). |
