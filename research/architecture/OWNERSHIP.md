# Ownership and review rules

These rules exist because two ownership failures occurred in this workstream. Both were caused by the same misreading: an agent found a defect and treated that as permission to edit.

## The absolute rule

**Finding a defect does not grant permission to modify the file.**

An agent that finds a problem outside its assignment must:

1. Name the file and the exact line or clause.
2. State the defect and the proposed correction.
3. Report it to the owner.
4. **Leave the file untouched.**

The owner decides whether to accept the change.

## Two separate authorities

| Authority | What it permits |
| --- | --- |
| **Artifact ownership** | Write access. Exactly one owner per path, stated in the assignment. |
| **Review authority** | Read access and the right to recommend changes. Every agent has it on every file. |

Review authority is broad on purpose. Any agent may challenge any artifact. **None may overwrite one.**

## Governance requirement

**An assignment must name the owner's permitted output path before work begins.**

Technical ability to edit a file is never authorization to edit it. The permission comes from the assignment, and only from the assignment.

A path not named in an assignment is **read-only** for that agent.

## Ledger

One artifact, one owner, one path. The owner is fixed when the assignment is written, not when the file is saved.

| Artifact | Owner |
| --- | --- |
| `numbers-investigation.md` | numbers agent |
| `numbers-challenge.md` | challenge agent |
| `numbers-integration.md` | integrate agent |
| `prediction-test.md` | **disputed** — written by two agents, survivor unknown |
| `prediction-score.md` | score agent |
| `seven-foundations.md` | foundations agent |
| `seven-foundations-review.md` | boundary agent |
| `historical-layer.md` | history agent |
| `historical-number-42.md` | forty-two agent |
| `foundations-instrument.md` | instrument agent, then coordinator |
| `numerical-architecture-synthesis.md` | synthesis agent |
| `historical-interpretation-register.md` | register agent |
| `integrated-architecture.md` | architecture agent |
| `learner-test-protocol.md` | protocol agent, then coordinator (revision 2) |
| `learner-recruitment-pack.md` | recruitment agent, then coordinator (revision 2) |
| `marker-packet.md` | marker-packet agent, then coordinator (revision 2) |
| `protocol-bias-audit.md` | protocol-bias-audit agent; errata appended by coordinator |
| `protocol-revision-plan.md` | coordinator |
| `control-pack.md` | coordinator (written 12 December 2026) |
| `prototype/reconstruction.html` | coordinator (revision 3) |
| `prototype/reconstruction-diamond.html` | coordinator (revision 3) |
| `prototype/screen-tests.js` | coordinator (written 12 December 2026) |
| `OWNERSHIP.md` | coordinator |

**Revision 2 of the three study documents** was applied by the coordinator on the repository owner's
instruction, after the owners' assignments had ended. The old and new text is recorded in
`protocol-revision-plan.md`. The v1 wording of every changed line is quoted there, and the audit quotes
the leading lines in full.

**Revision 3** of the protocol, the marker packet, the recruitment pack and the two screens was applied by
the coordinator on the repository owner's 12 December 2026 repair instruction, after the audit. The old
text is preserved at commit `8cadd70`; the change log is protocol §11 and plan §11. The control pack and
the screen tests are new files and are listed above.

## Recorded failures

| # | Failure | Consequence | Process change |
| --- | --- | --- | --- |
| 1 | Two agents wrote `prediction-test.md` | A 209-line pre-registered test was **destroyed** | One path per assignment |
| 2 | An agent wrote `foundations-instrument.md` outside its assignment | No content lost; file structure became out of order | This document; the absolute rule |

**Failure 1 destroyed work. Failure 2 did not.** The rule does not depend on the outcome. It exists because the second failure happened while the first was still being discussed.

## What a correction requires to count

A correction counts only if it changes the artifact or the process.

Repeating the same review without changing either is a stalemate, not a correction.
