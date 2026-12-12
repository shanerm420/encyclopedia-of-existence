# Study architecture map — participant journey and dependencies

**Audit:** 2026-12-12. **Scope:** the reconstruction study as specified by protocol v2, the recruitment pack
v2, the marker packet v2 and the two frozen screens. **Method:** stage-by-stage trace, then a dependency
map. **Not done:** no session was run, no participant exists, and no screen was altered.

**Status words.** OK — the stage is specified and observable. MISSING — no artifact or record exists.
AMBIGUOUS — two readings are possible. UNOBSERVABLE — nothing in the retained record shows what happened.
UNFAIR — the two arms or two scenarios are not treated the same. INCONSISTENT — documents disagree.
NOT REPRODUCIBLE — a later reader cannot reconstruct it from what is kept.

---

## 1. End-to-end diagram

```mermaid
flowchart TD
  A[Eligibility<br/>pack §1, protocol §1] --> B[Recruitment + screening<br/>pack §1, §4]
  B --> C[Information sheet<br/>pack §2]
  C --> D{Adult or 14-17?}
  D -->|Adult| E1[Consent form A]
  D -->|14-17| E2[Guardian consent B<br/>+ assent C<br/>+ ethics basis]
  E1 --> F[Scenario + arm assignment<br/>protocol §7, §10]
  E2 --> F
  F --> G[Prediction + why0<br/>payload step 1-3]
  G --> H[Evidence reveal<br/>engine 0.625 / diamond facts]
  H --> I[Assumption + diagnosis<br/>step 4]
  I --> J[Revised explanation why1<br/>step 5]
  J --> K[Missed + survived >=20 chars<br/>step 6]
  K --> L[New prediction + refutation]
  L --> M[7 client-side checks]
  M --> N[Record text built in browser<br/>copied by hand]
  N --> O[Two blinded markers<br/>gate + D1-D7]
  O --> P[Scenario-level count<br/>NO RATE below 5 screen]
  P --> Q[Debrief + storage or deletion]
  Q --> R[Independent human review gate]
```

---

## 2. Stage table

| # | Stage | Owning document | Artifact produced | Who acts | Finding |
| --- | --- | --- | --- | --- | --- |
| 0 | Scenario provenance | none | none | author | **MISSING.** Neither scenario has a source record, version, date or author. The evidence text is hard-coded in `prototype/reconstruction.html:289` and `reconstruction-diamond.html:303`. No file states where the 800 K / 300 K case or the diamond case came from |
| 1 | Eligibility | `learner-recruitment-pack.md:15`–`:39`; `learner-test-protocol.md:25` | screening answers (not kept) | facilitator | **AMBIGUOUS.** "No prior thermodynamics beyond knowing engines get hot" is self-reported and not defined. Prior knowledge is recorded but the boundary is a judgement |
| 2 | Recruitment and three exclusions | pack §1, §4 `:143`–`:170` | none | facilitator | **UNOBSERVABLE.** The three screening questions are asked and their answers are not retained. A refused person leaves no record, so recruitment bias cannot be measured later |
| 3 | Information sheet | pack §2 `:41`–`:68` | signed copy for participant | facilitator | OK after v2. Text no longer pre-announces an error |
| 4 | Consent and assent | pack §3 `:73`–`:140` | signed forms | participant, guardian, facilitator | **MISSING.** No rule says where signed consent forms are stored, for how long, who may see them, or how they are destroyed. Pack §5 `:165`–`:183` covers records only |
| 5 | Assignment | protocol §7 `:343`–`:360`, §10 | arm key (prose only) | coordinator | **NOT REPRODUCIBLE.** The draw is described but there is no assignment sheet template, no file name, no field for the draw result, and no rule for who holds the key |
| 6 | Prediction and original explanation | screen step 1–3; `reconstruction.html:168` | `pred` + `why0` + `committedAt` | participant | **UNOBSERVABLE.** `committedAt` is captured at `:168` and never printed in the record at `:289`. The commit time is lost |
| 7 | Evidence reveal | screen; protocol §5 | none in the record | participant | **INCONSISTENT.** Marker packet §2 asks for "the reveal text the learner saw, verbatim", but the record prints only `Actual ceiling: 0.625` (engine) and the diamond facts are not in the record at all. The packet's field cannot be filled from the record |
| 8 | Assumption and diagnosis | screen step 4 | `assume`, `diag` | participant | OK. Both are printed verbatim |
| 9 | Revised explanation | screen step 5 | `why1` | participant | OK |
| 10 | Missed and survived | screen step 6; `reconstruction.html:244` | `missed`, `survived` | participant | **AMBIGUOUS / demand characteristic.** The survived field is mandatory and needs at least 20 characters. A learner who believes nothing survived must write something to continue. The screen therefore forces the answer shape D3 rewards |
| 11 | New prediction and refutation | screen step 7 | `newPred`, `falsify` | participant | OK |
| 12 | Mechanical checks | `reconstruction.html:267`–`:276` | 7 pass/fail lines | screen | **AMBIGUOUS.** Checks run in the browser and are shown to the participant before the record is final. A participant can revise text until all 7 pass. The guard is visible, so it can be gamed |
| 13 | Record generation | `reconstruction.html:289`–`:303` | plain text | participant or facilitator | **NOT REPRODUCIBLE.** No participant code, no date, no screen version, no file hash, no evidence text. Copy is manual; no download button. A record can be edited by hand with nothing to detect it |
| 14 | Marking | `marker-packet.md:40`–`:104` | two sheets per session | two markers | **MISSING.** No calibration set and no gold-standard scripts. Inter-marker agreement is specified but cannot be computed before the first scripts, and there is no rule for what happens when the first two markers disagree on the gate |
| 15 | Control comparison | protocol §6 `:321`, §7 `:345` | control record | facilitator | **MISSING.** No control material exists in the repository. The control's evidence text, wording and layout are specified only as prose. Nothing can be printed or checked today |
| 16 | Scenario analysis | protocol §6 `:298` | count per scenario | coordinator | OK in prose. NO RATE and no pooling are stated in both the protocol and the packet |
| 17 | Debrief | protocol §2 `:88`–`:95` | separate notes | facilitator | OK. Questions are neutral and allow "nothing" |
| 18 | Retention and deletion | pack §5 `:165`–`:183` | study log line | coordinator | **MISSING.** No consent-form retention rule, no incident procedure, no access list, no storage location, no encryption or access control |
| 19 | Independent review | protocol §9 `:415` | reviewer's name and changes | outside reviewer | **MISSING.** No reviewer has been named. The section exists; the event has not happened |
| 20 | Retention of failures | protocol §7 `:372`; pack §5 `:178` | ABANDONED record | facilitator | OK. The rule is stated and distinct from withdrawal |

---

## 3. Who can influence the outcome

| Actor | Influence point | Guarded? |
| --- | --- | --- |
| Participant | prediction, revision, survived, refutation; can re-read the evidence; can revise until checks pass | partly — the commit locks `why0`, but the checks are visible and the survived field is forced |
| Facilitator | script delivery, timing, help, assignment handling, record copying | partly — script is fixed; no audio record; record is hand-copied |
| Marker | gate, seven scores, flags | partly — two markers, clause quoting, no calibration |
| Coordinator | arm draw, data assembly, exclusion decisions | **no** — the coordinator holds the arm key and decides exclusions, and no rule separates those roles |
| Author | prompts, evidence, anchors, expected answers | **no** — protocol §9 says so; the independent reviewer is the only guard |

---

## 4. Dependency map

```mermaid
flowchart LR
  P[protocol v2] --> R[recruitment pack v2]
  P --> M[marker packet v2]
  P --> PLAN[revision plan]
  A[bias audit] --> PLAN
  PLAN --> P
  PLAN --> R
  PLAN --> M
  P --> S1[engine screen]
  P --> S2[diamond screen]
  S1 --> REC[record text]
  S2 --> REC
  REC --> MK[marking]
  M --> MK
  CR[claim register] --> P
  CR --> S1
  CR --> S2
  INV[investigative method §8] --> P
```

**Propagation.** A change to any of these forces a change in the others:

| If this changes | These must change |
| --- | --- |
| number of dimensions | protocol §4, §6, §8; marker packet §2, §6; plan §3 |
| scenario text or evidence | screens, protocol §5, marker packet §1, science reviews |
| pass rule | protocol §6; packet §2; plan §3; human-review brief |
| age floor or consent | protocol §1; pack §1, §3; plan §10; ethics review |
| sample size or split | protocol §7, §10; pack checklist; plan §10 |
| record fields | screens; protocol §3; packet §2; reproducibility spec |

The screens are the only components that produce primary data, and they are the only components with no
version identifier. **A change to a screen is invisible in every downstream artifact.**

---

## 5. Findings this map establishes

1. **No stage records its own occurrence.** There is no timestamp in the record, no assignment sheet, no
   recruitment log, no consent-form log and no marker calibration set. The study can be run; it cannot be
   audited afterwards from its own outputs.
2. **The control arm has no material.** It exists as a paragraph, not as a document a facilitator can hand
   over.
3. **The survived field forces a survival claim.** This is the demand characteristic the protocol was
   revised to remove from the spoken script, and it remains in the interface.
4. **The evidence text is not retained.** A marker is asked to mark against evidence that the record does
   not contain.
5. **Scenario provenance is absent.** Neither scenario cites a source, a version or an author.

---

## 6. What this map could not determine

- Whether the screens lock earlier steps after commit. `committedAt` exists, but the lock behaviour was not
  tested in a browser during this audit.
- Whether a participant can reload and start again, producing two records.
- Whether the record copy is checked against the screen before marking.
- How the control material will be delivered, since it does not exist.
