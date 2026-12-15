# Reproducibility package specification

**Audit:** 2026-12-12. **Kind:** specification, not an implementation. **Status:** the package does not
exist. **Scope:** what a qualified outside researcher would need to reconstruct the study from this
repository alone, and what is missing today.

---

## 1. What exists today

| Component | State |
| --- | --- |
| Protocol | `research/architecture/learner-test-protocol.md` v2, 4,201 words |
| Recruitment pack | `research/architecture/learner-recruitment-pack.md` v2, 2,184 words |
| Marker packet | `research/architecture/marker-packet.md` v2, 2,054 words |
| Screens | two HTML files, no version, no hash, no build step |
| Scenario provenance | **absent** |
| Evidence provenance | **absent** |
| Data schema | **absent** |
| Assignment record | **prose only** |
| Analysis procedure | **prose only**, no script |
| Test instructions | **absent** for the study; present for the corpus checker |
| Environment record | **absent** |
| Raw data | none exists |
| Consent records | none exist; no storage rule |
| Code licence | not decided (`README.md:10`) |

---

## 2. Missing items, named

### 2.1 Version identifiers

Nothing in the study has a version that a reader can resolve.

- The screens have no version string, no commit hash and no `data-version` attribute. The record does not
  print one. Two sessions on different builds produce identical-looking records.
- The protocol says "v2" in its title, but the file has no hash and the v1 file is gone.
- The claim register has `Schema: 1` and `Revision: 3`; the study documents have no equivalent fields.

**Required:** a version line in each instrument and in every record: `<file> v<n> sha256:<first 12>`.
**Required:** the record prints the screen version and the hash of the evidence block.

### 2.2 Scenario provenance

Neither scenario cites a source for its facts, its numbers or its framing. Protocol §5 cites claim IDs for
the two established facts, which is the right model, but the scenario text itself does not carry them.

**Required:** for each scenario, a provenance block: author, date, claim IDs used, what was changed from
the source material, and what is illustrative rather than sourced. The engine case is already marked
illustrative in earlier reviews; that marking must be in the package, not only in a review file.

### 2.3 Evidence provenance

The exact words a participant read are not stored anywhere except in the HTML source.

**Required:** the reveal text as a separate UTF-8 file with a hash, referenced by the screen and printed in
the record. Then "the evidence the learner saw" is a fact, not an assumption.

### 2.4 Data schema

No schema exists for a session record. The record is free text produced by string concatenation.

**Required:** a schema with, at minimum:

| Field | Type | Note |
| --- | --- | --- |
| `participant_code` | string | `P01`…`P12`, assigned before the session |
| `scenario` | enum | `engine` / `diamond` |
| `arm` | enum | `screen` / `control`, held in the key, not the record |
| `screen_version` | string | `file@sha256:…` |
| `evidence_hash` | string | hash of the reveal text shown |
| `started_at`, `committed_at`, `saved_at` | ISO 8601 | UTC; `committed_at` already exists in the screen and is discarded |
| `pred`, `why0`, `assume`, `diag`, `why1`, `missed`, `survived`, `new_pred`, `falsify` | string | verbatim |
| `overlap`, `longest_run`, `checks_passed` | number | as computed by the screen |
| `marker_1`, `marker_2` | object | gate, D1–D7, clause per dimension, flags |
| `notes` | string | facilitator observations, separate from learner text |

**Required:** one JSON object per session, plus a human-readable text copy. The text copy alone cannot be
validated; the JSON can.

### 2.5 Assignment record

**Required:** an assignment sheet created before recruitment: 12 rows, scenario and arm per row, the draw
method and the time of the draw. Stored with the coordinator, not with the records. Published with the
package after unblinding, with participant codes only.

### 2.6 Analysis procedure

The protocol states the rule in prose. No script computes it.

**Required:** one script that reads the JSON records and prints, per scenario: screen n, passes, rate,
NO RATE flag, OVER-DISCARD count, OVER-ADD count, control n, control outcome, missing and invalid records.
The script must refuse to pool. It must be runnable with no dependencies beyond Python 3.12.

### 2.7 Test instructions and environment

**Required:** a `RUNBOOK.md` with every command, the Python version, the absence of third-party packages,
and the expected output of the corpus checker (21/21, exit 0). The study has no executable test today;
the invariant checker in this audit is the closest thing, and it checks documents, not data.

---

## 3. Proposed package layout

```text
reconstruction-study/
  README.md                     what this is, status, what is not claimed
  RUNBOOK.md                    commands, versions, expected output
  instruments/
    protocol-v2.md              frozen, with hash
    recruitment-pack-v2.md
    marker-packet-v2.md
    screens/
      engine.html               with version string
      diamond.html
  scenarios/
    engine.evidence.txt         exact reveal text, hash
    diamond.evidence.txt
    provenance.md               author, date, claim IDs, illustrative marks
  control/
    control-pack.md             the material the control actually receives
  data/
    schema.json
    sessions/                   P01.json … (no names)
    assignment-key.json         released after unblinding
    study-log.md                deletion and incident lines
  analysis/
    analyse.py                  per-scenario only; refuses to pool
    expected-output.txt
  audit/
    2026-12-12/                 this audit, unchanged
```

**Excluded from the package:** signed consent forms, guardian forms, assent forms, any name or contact
detail, any recording, and the raw arm key before unblinding.

---

## 4. Retention and privacy

| Item | Keep | Exclude | Why |
| --- | --- | --- | --- |
| Session record (learner text) | yes, pseudonymous | names | the data |
| Consent and assent forms | yes, separately, locked | — | proof of consent; not part of the research dataset |
| Assignment key | yes | — | reproducibility; released only after unblinding |
| Screening answers | **currently not kept** | — | without them, recruitment bias cannot be assessed |
| Deletion log | yes | — | shows withdrawal was honoured |
| Screen version and evidence hash | yes | — | makes the record interpretable |
| Facilitator notes | yes, pseudonymous | anything identifying | context for stalls |
| Audio or video | not planned | — | if ever added, it needs its own consent and retention rule |

**Minimum retention rule proposed:** records and consent forms kept until the write-up is reviewed, then
destroyed; the deletion line records date, count and who deleted. A participant's withdrawal deletes the
record and does not count as a failure. A stopped session is kept and labelled ABANDONED.

**Gap:** no rule today says where consent forms are stored or when they are destroyed. That is a privacy
defect, not a formatting one.

---

## 5. Verification procedure for an outside reviewer

A reviewer with the package and no personal data should be able to do all of this:

1. **Check the instruments.** Run the document invariant checker against `instruments/`. Expect exit 0 and
   a printed count. Then read the protocol §6 and confirm the analysis script implements the same rule.
2. **Check the evidence.** Hash `scenarios/*.evidence.txt` and compare with the hash printed in each
   record. A mismatch means the record was produced by a different build.
3. **Check the assignment.** Confirm 12 rows, 6 per scenario, 5 screen + 1 control per scenario, drawn
   before the first session timestamp. Confirm no substitutions.
4. **Check the records.** Parse `data/sessions/*.json` against `schema.json`. Confirm every record has a
   scenario, a version, an evidence hash and a committed time.
5. **Recompute the counts.** Run `analysis/analyse.py`. Confirm it prints per-scenario counts, refuses to
   pool, and prints NO RATE where screen n < 5.
6. **Check the marking.** Re-score two records from the transcripts alone, blind to arm, and compare with
   the stored sheets. Report disagreement; do not average it away.
7. **Check the retention.** Confirm every deleted record has a log line and no record exists for it.

**What this procedure cannot verify:** whether the learner actually learned anything. It verifies that the
study was run as specified and that its outputs are internally traceable. That limit must be printed in the
package README, not buried.

---

## 6. Acceptance checklist for the package

- [ ] Every instrument carries a version and a hash.
- [ ] Every scenario carries a provenance block with claim IDs.
- [ ] The evidence text is a separate, hashed file.
- [ ] A JSON schema exists and every record validates.
- [ ] Every record prints the screen version, evidence hash and committed time.
- [ ] The assignment sheet exists before the first session.
- [ ] The analysis script refuses to pool and prints NO RATE.
- [ ] Consent forms have a storage, access and destruction rule.
- [ ] The control material exists as a document.
- [ ] The runbook reproduces the corpus check (21/21, exit 0).
- [ ] The README states what the study cannot show.

**None of these is satisfied today except the last, which the protocol states but the package does not
carry.**
