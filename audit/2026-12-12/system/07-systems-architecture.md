# System map — the architecture that exists

**Basis:** files at `528c41e`, read this session. This is the implementation, not a proposal. The proposed
architecture is in `18-proposed-next-generation-architecture.md`.

## 1. Subsystems

| # | Subsystem | Path | What it does | State |
| --- | --- | --- | --- | --- |
| S1 | Framework prose | `src/framework/`, `framework/`, `content/` | States the 13-principality architecture | Prose; 12 of 13 undefined; `content/principalities/` empty |
| S2 | Corpus | `corpus/`, `verified-corpus/`, `research/encyclopedia/` | Holds claims and their statuses | 22 claims, 8 statuses |
| S3 | Study protocol | `research/architecture/learner-test-protocol.md` | Defines design, rubric, pass rule | v3, frozen |
| S4 | Marker packet | `research/architecture/marker-packet.md` | Lets two humans score blind | v3, never used |
| S5 | Control pack | `research/architecture/control-pack.md` | Text-only arm | v2-era, never run |
| S6 | Recruitment pack | `research/architecture/learner-recruitment-pack.md` | Consent forms and checklist | v2, referenced by v3 |
| S7 | Screens | `prototype/*.html` | Deliver the task and produce the record | Implemented, 41 tests, browser-run once |
| S8 | Screen harness | `prototype/screen-tests.js` | Tests the screens in a DOM stub | 41/41 |
| S9 | Audit workspaces | `audit/2026-12-12/` | Defects, repairs, verdicts | 17 reports + this one |
| S10 | Corpus checker | `scripts/consistency_check.py` | Checks corpus records | Exists; spec calls it unbuilt (D-33) |
| S11 | Version control | `.git`, tag `audit-baseline-2026-12-12` | Fixes the baseline | Clean |
| S12 | Publications / site | `publications/`, `website/` | Output surfaces | Empty placeholders |

## 2. Data and evidence flow

```mermaid
flowchart TD
  A[Participant] -->|prediction, text| B[Screen S7]
  B -->|record: evidence, route, hash| C[Coordinator]
  C -->|packet: transcript + evidence| D[Marker 1, human]
  C -->|packet: transcript + evidence| E[Marker 2, human]
  D --> F{Agreement}
  E --> F
  F -->|agree| G[One value per session]
  F -->|disagree| H[Third marker]
  H --> G
  G --> I[Per-scenario count]
  I --> J[Report: engine x/5, diamond x/5]
  K[Claim register S2] -->|facts and statuses| B
  K -->|contested status| D
  K -->|contested status| E
  L[Protocol S3] -->|anchors, pass rule| D
  L -->|anchors, pass rule| E
  L -->|pass rule| I
```

## 3. Evaluation and audit flow

```mermaid
flowchart LR
  V[Baseline 8cadd70] --> W[Repair 528c41e]
  W --> X[Screen @commit]
  X --> Y[screen-tests 41]
  X --> Z[Browser run]
  Y --> AA[Test report]
  Z --> AA
  AA --> AB[Defect register]
  AB --> AC[Repair log]
  AC --> AD[Verdict]
  AE[Human reviewer protocol §9] -.->|not run| AD
  AF[Ethics body] -.->|not run| AD
```

## 4. Dependencies, and what depends on what

| Component | Depends on | Depended on by |
| --- | --- | --- |
| Screen | browser only | record, markers, count |
| Protocol | claim register facts | packet, control pack, analysis |
| Marker packet | protocol §4–§6 | count |
| Control pack | protocol §6, screens' evidence text | control arm |
| Count | marker values, denominator | report, verdict |
| Verdict | count, ethics gates, human review | any next stage |
| Framework prose | nothing | nothing in the study — **no dependency either way** |

The last row is the most important structural fact: **the thirteen-principality framework and the study do
not depend on each other.** The study cites the framework nowhere; the framework's files cite no study
artefact. They share a repository and a vocabulary, not an architecture.

## 5. Disconnected components

| Component | Evidence | Consequence |
| --- | --- | --- |
| `content/principalities/` | empty directory | the framework's 13 named parts have no content |
| `website/` | `.gitkeep` only | no output surface exists |
| `publications/` | empty subdirectories | no edition path |
| `verified-corpus/` | separate tree from `corpus/` | two corpora, no stated relationship |
| 17 root scratch files | `a1.md`, `d2.txt`, `mini*.md` … | tracked but unconnected to any index |
| `github/` copies | duplicate `README.md` and `framework/` | a second tree with no authority |

## 6. Duplicate functions and conflicting responsibilities

| Function | Copies | Conflict |
| --- | --- | --- |
| README | root and `github/` | they disagree about `research/` (D-34) |
| Framework | `framework/`, `src/framework/`, `github/framework/` | no canonical copy |
| Record checking | `scripts/consistency_check.py`, `repository-validation-spec.md`, audit tools | the spec says not built; a checker exists; the audit tools check different things (D-33) |
| Prompts | protocol §2, recruitment pack §2, control pack §2 | three scripts; the control differs by design, the other two should match |
| Numbers | `foundational-numbers.md`, `research/hypotheses/`, `content/mathematics/` | no single register of what is stated vs derived |

## 7. Components with no verification path

1. **The 13 principalities.** No definition, no test, no owner beyond a holding record.
2. **The claim register's external sources.** Six sources have no URL in the register; the audit could not
   check them.
3. **The ethics basis.** No document exists to verify.
4. **The 3-of-5 analysis.** Prose only; no script, so no test.
5. **The control arm.** A document; no run.
6. **The framework's own claims.** No falsification condition stated anywhere in `src/framework/`.

## 8. Information that disappears between stages

| From | To | Lost |
| --- | --- | --- |
| Screen record | Marker packet | the arm (deliberate, correct) |
| Screen record | Marker packet | the screen version's meaning (string, not commit) |
| Debrief | Analysis | the debrief is not scored (deliberate, but unused) |
| Facilitator notes | Analysis | no form exists, so notes are ad hoc |
| Audit findings | Fixes | the mapping is by hand; no automated link |
| v1 protocol | v3 | v1 survives only as quotations (D-02 note) |
| Framework intent | Study | the study never tests the framework |

## 9. Processes that produce a result without preserving the evidence

1. **The 3-of-5 verdict.** A sentence in a report; the marker sheets are the only evidence, and no index
   binds them to a session code.
2. **The claim statuses.** A status can change with no recorded reason or date (no correction record for a
   status change).
3. **The audit verdict.** It is prose. The defect register is its evidence, but no machine link exists
   between a closed defect and the test that closed it beyond the prose in `repair-log-2.md`.
4. **The screen version.** `reconstruction-3` identifies no bytes.

## 10. Where the thirteen principalities operate

| Layer | Principalities present | Absent |
| --- | --- | --- |
| Framework prose | 13 (named), 13th (clarified) | 1–12 undefined |
| Study design | 5 (deconstruction), 6 (reconstruction), 7 (filter), 8 (differentiation), 12 (verification) | the rest have no artefact |
| Software | 2 (activation), 3 (expression), 11 (synchronization) | 10 (emergence) has no test |
| Audit | 7, 9, 12, 13 | 13 is applied only as a closing section |

## 11. The map's verdict

The repository has a **working instrument** and a **disconnected framework**. The instrument is better
verified than the framework has ever been. The framework is the stated purpose and has the least evidence.
That inversion is the architectural finding this map exists to show.
