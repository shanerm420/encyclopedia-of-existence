# Proposed next-generation architecture

**Status:** PROPOSED. Nothing here is implemented. It is a design that answers the audit's findings, and it
needs the owner's approval before any part is built.

## 1. Design rules

1. **One canonical copy per artefact.** Every other copy is marked `SUPERSEDED` with a pointer.
2. **Every artefact carries an identity:** ID, version, commit, SHA-256, owner, status.
3. **History is append-only.** Corrections are records, never overwrites.
4. **Gates fail closed.** A missing ethics file, marker, or hash stops the process; it does not warn.
5. **No self-verification.** The component that produces a claim cannot be the only component that checks it.
6. **Transformations are recorded, not only outputs.** Text → score → count → claim is a chain with a record
   at each step.
7. **Uncertainty is a value, not a failure.** A calibrated "unknown" has its own route and its own column.

## 2. Layers

```mermaid
flowchart TB
  subgraph Governance
    G1[Freeze state] --- G2[Ethics gate] --- G3[Marker register] --- G4[Change authorisation]
  end
  subgraph Evidence
    E1[Source register] --> E2[Claim register]
    E2 --> E3[Artefact register: ID + hash + commit]
  end
  subgraph Instrument
    I1[Screen vN + file hash] --> I2[Record schema vN]
    I2 --> I3[Immutable session packet]
  end
  subgraph Evaluation
    V1[Rubric vN] --> V2[Marker sheets]
    V2 --> V3[Adjudication]
    V3 --> V4[Per-scenario analysis script]
  end
  subgraph Audit
    A1[Independent checks] --> A2[Traceability matrix]
    A2 --> A3[Reconnection record]
  end
  Governance --> Instrument
  Evidence --> Instrument
  Instrument --> Evaluation
  Evaluation --> Audit
  Audit -.->|findings| Governance
```

## 3. New or changed components

| # | Component | Purpose | Boundary |
| --- | --- | --- | --- |
| 1 | `registry/artefacts.yaml` | one row per artefact: id, path, version, commit, sha256, owner, status | read by every check |
| 2 | `registry/claims.yaml` | claims with status, source ID, date, quote location | replaces the prose register as machine source |
| 3 | `registry/sources.yaml` | source ID, author, title, date, URL, access date, what it supports | referenced by claims |
| 4 | `gates/ethics.md` + `gates/state.json` | the written basis and a signed state | blocks `preflight` |
| 5 | `gates/freeze` | a file carrying the frozen commit and its hash | blocks any session tool |
| 6 | `preflight.py` | checks tag, clean tree, ethics, markers, control dry run, record schema | exit 2 on any open gate |
| 7 | `record.schema.json` | the record's required fields and types | validated at finish |
| 8 | `screens/*.html` + `screens.sha256` | screen plus its hash, printed into every record | record cites bytes |
| 9 | `analysis/count.py` | reads marker sheets, applies the route rule, emits one value per session | no prose counting |
| 10 | `docs_check.py` | asserts protocol, packet and pack agree on key strings and versions | fails on drift |
| 11 | `trace.py` | builds the traceability CSV from the registry, refuses VERIFIED with no evidence | CI gate |
| 12 | `reconnection/` | one record per change, nine steps, with file and hash for each | append-only |

## 4. The session packet, redesigned

The packet is assembled by a script, not by hand, from one source of truth:

- the session record (verbatim, redacted of any direct identifier before it leaves the coordinator),
- the evidence text the learner saw,
- the rubric version and its hash,
- the arm, held separately and released only after both sheets.

A withdrawal request then has a defined reach: the coordinator deletes the master, sends a recall notice
with the packet ID, and both markers confirm deletion by packet ID. The confirmation is logged. Paper
copies are avoided, or their number and location are recorded at the start.

## 5. How the Thirteenth Principality operates

It is not a summary layer. It is a **record type** applied to every change:

| Step | Field | Must point to |
| --- | --- | --- |
| 1 | Intended | requirement ID |
| 2 | Specified | spec version and hash |
| 3 | Understood | the person or agent who accepted it |
| 4 | Executed | commit and files |
| 5 | Happened | test output |
| 6 | Indirect | affected components |
| 7 | Emergent | unexpected observations, or "none observed" |
| 8 | Discovered | how and when it was noticed |
| 9 | Corrected | correction record ID |

**Guard:** a record with steps 1–4 filled and 5–9 empty is a plan, not a reconnection. The check refuses it.
That guard is what stops the concept from becoming a heading that hides losses.

## 6. What would be verified, and how

| Capability | Check |
| --- | --- |
| Purpose and architecture explained | `docs_check.py` asserts each layer has an owner and a schema |
| Origin of information | every claim row has a source ID that resolves |
| Facts vs inferences | schema requires an epistemic label from a fixed list |
| Uncertainty preserved | CAUTIOUS route; "unknown" is a legal value |
| Contradictions detected | `claims.yaml` check: two claims with the same subject and incompatible values must be flagged |
| Missing evidence | `trace.py` fails a VERIFIED row with no evidence reference |
| Change tracking | git plus the registry's version columns |
| Self-test | the harness plus a browser test in CI |
| Audit of evaluation | the audit is a separate directory with its own record; no self-sign-off |
| History preserved | append-only corrections; baseline tags |
| Reconnection | one record per change |
| Unintended consequences | step 6 and 7 of the record are mandatory |
| Human review | a signed reviewer record is a gate input |
| Independent reproduction | record + screen hash + commit + analysis script |
| Limitations | each artefact row has a `limits` field |
| Frozen research protection | `gates/freeze` held by hash; preflight refuses a mismatch |
| Learning vs guessing | the gate plus Route C, reported separately |
| Future development | versioned schemas, no rewrite of history |

## 7. What this proposal deliberately does not do

- It does not define the 12 undefined principalities. That is the architect's decision.
- It does not change the 12-session authorization or the freeze.
- It does not choose an ethics body or a jurisdiction.
- It does not claim that a machine record is an independent review.
