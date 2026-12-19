# Continuity Checkpoint — GitHub Access Recovery

**Date:** 2026-12-18  
**Owner:** Shane Marshall  
**Assistant role:** Axiom  
**Status:** CHECKPOINT / RECONCILIATION NOT YET COMPLETE

## GitHub connection diagnosis

The authenticated GitHub account is `shanerm420`. The GitHub App installation is now visible for that account with repository selection set to `all`. The Encyclopedia repository is `shanerm420/encyclopedia-of-existence`; the authenticated account reports admin, maintain, push, pull, and triage permissions.

A write-capability test succeeded: branch `axiom/continuity-reconciliation-2026-12-18` was created from `main`. This confirms that the earlier missing-installation/403 condition is no longer blocking branch creation.

## Two-repository memory architecture

Keep two distinct durable stores:

1. **Project-Axiom** — Axiom identity, role, operating charter, continuity protocol, recovery instructions, checkpoints, and assistant-side research/decision ledger.
2. **Encyclopedia of Existence** — EOE owner concepts, architecture, research, evidence, source records, calculations, decisions, contradictions, open questions, and approved project artifacts.

The repositories may cross-reference one another but must not collapse into one repository or duplicate their primary records. The EOE repository remains the project authority; Project-Axiom remains the assistant-continuity authority.

## EOE continuity baseline

The current working architecture is FR-1 through FR-8. Preserve the distinctions among ESTABLISHED, USER CONCEPT, USER CONCEPT / SYNTHESIS, INFERENCE, PROPOSAL, HYPOTHESIS, QUESTION, CONFLICT, and UNKNOWN. Preserve owner terminology and provenance. Do not silently overwrite older repository history with newer owner clarifications.

Known project state carried into this checkpoint:
- Phase Twenty is closed; do not create Phase Twenty-One without owner direction.
- Q-173 remains open.
- The latest previously verified remote EOE `main` checkpoint was reported as commit `14d081c` (2026-12-15); re-verify the current ref before substantive reconciliation.
- Newer owner clarifications and research state through 2026-12-18 must be reconciled against repository history, not represented as already committed.
- This checkpoint does not claim that the FR-1–FR-8 reconciliation is complete.

## Immediate next work

1. Re-read the current EOE `main` and compare it with the latest owner-approved project state.
2. Produce a provenance-preserving delta/reconciliation record on this working branch.
3. Verify every file and commit after each write.
4. Do not merge into `main` without owner approval.

## Axiom repository status

The Project-Axiom repository has not yet been located or verified as existing. The current GitHub connector exposes repository read/write and branch operations but no repository-creation operation. Do not claim Project-Axiom exists or that its continuity package has been committed until independently verified.
