# A. Updated executive summary

**As of 2026-12-12T20:10Z. Repository at `f12fbf8` plus the closure commit. Study frozen.**

## What this pass did

It finished the checks the previous audit left open, fixed the one verified UI defect, and built the
missing verification and completion machinery. It did not expand the architecture and did not touch the
study.

## What is now established

- **Integrity:** every one of the 283 manifest hashes matches; 0 modified, 0 missing; the 283-vs-284
  question is answered (the manifest excludes itself). 42 files added since baseline, 8 changed, 0 removed.
- **The UI defect is fixed:** the revised-explanation field measured 82 px against a 117 px answer. It is now
  138 px against 138 px at 1440 and 390 widths, `scrollTop 0`. The favicon 404 is gone; the console is empty.
- **The v3 contract is testable:** 36 invariants, 20 mutations all caught, 41 component tests pass. The
  mutation run found one weak invariant and it was repaired.
- **The bibliography is enumerated, not verified:** 36 entries, 24 reachable, 2 of 24 read against their
  claims and both held, 12 blocked, 2 returning a rejection page with status 200.
- **The architecture gap is measured:** 0 of 13 principalities defined, 1 proposed; 144 of 156
  relationships unknown, 12 proposed, 0 supported. No definitions were invented.
- **The maths is what it is:** the arithmetic is true and largely dependent (4×91 and 7×52 are one fact);
  42 is not triangular; 91 is T13. The "steeper than 2:1" slope is **UNRESOLVED** and no value was assigned.
- **The register is reconciled:** 48 rows, 19 closed, 3 partly, 25 open, 1 info. One defect closed by
  verified behaviour (N8); two added by testing (N9 refresh loss, N10 paste cost).

## What is still broken

The study cannot run. There is no ethics basis, no withdrawal that reaches both marker copies, a privacy
statement that is false for free text, no storage plan, and stale science reviews. Route C can still pass on
a blanket doubt. One refresh destroys a session. No independent reviewer has signed anything.

## The verdict

**NOT READY** for the research release. The technical review package is ready for an outside reviewer; that
is a different release with a different gate.

## The one-sentence condition

The next step is not more software. It is a written ethics decision and one independent reviewer.
