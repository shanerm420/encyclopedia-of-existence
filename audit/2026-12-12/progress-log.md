# Audit progress log

**Date:** 12 December 2026. **Object:** reconstruction study, working tree, frozen.
**Working rule:** no canonical file edited, no commit, no session, no recruitment.

This log records what was done in what order, and what was not done. It does not claim six hours of work.
It records the depth actually reached.

---

## Phase 1 — Establish the state

- Counted the tree: 216 Markdown files. `research/` holds 57 files (53 Markdown, 4 placeholders).
- Checked version control: `git ls-files` = 0; two commits, neither containing study material; 42 untracked
  entries.
- Read root governance: `README.md`, `CONTRIBUTING.md`, `CAPABILITIES.md`, `research/repository-validation-spec.md`.
- Found the first contradiction before any audit file existed: README says `research/` is empty
  (`:63–66`); it is not.
- Output: the brief for six workstreams, each with a named file set and a no-edit rule.

## Phase 2 — Six parallel workstreams

| Workstream | Files produced | Scope |
| --- | --- | --- |
| inventory | source-inventory, study-architecture-map, reproducibility-package-spec | 57 research files; 21 stages; package spec |
| rubric | rubric-adversarial-tests, marker-reliability-review | 22 scored cases; 16 blind cases |
| falsepos | false-positive-and-negative-analysis | 20 FP, 10 FN, design/statistics |
| scenarios | scenario-evidence-review, neutrality-and-demand-audit | 7 alternatives per scenario; 63 strings |
| ethics | ethics-and-safeguarding-review, cross-project-consistency | 16 ethics findings; 15 contradictions |
| software | software-protocol-traceability, verification-and-mutation-tests, extended harness | 18 software findings; 27-row matrix |

Each workstream returned a report with locations. Their reports are the source of the "reported" rows in
the defect register; findings marked "verified" were re-read by synthesis.

## Phase 3 — Test the tests

- The canonical invariant checker failed 38/40. Both failures were checker bugs: a line-wrapped phrase and
  a case mismatch.
- The canonical mutation runner aborted at its control: 0/20 attempted, not 0/20 caught.
- Repaired the checker: whitespace flattening, scoped neutrality checks, a definition-row check for D7, a
  negative check for a lowered minimum, and a bold `NO RATE` check.
- Repaired the runner: one mutation target moved off a line-wrapped phrase, one threshold mutation applied
  to both occurrences.
- Re-ran: **40/40 invariants, 20/20 mutations, exit 0.** The extended harness: **11/11 caught, 2/2
  robustness controls.**
- Recorded the repair in an appendix to `verification-and-mutation-tests.md`. The original failure stays in
  that file: a repair after the fact does not erase the finding.

## Phase 4 — Synthesis

- Consolidated 37 defects into `defect-register.md`, with severity, location, evidence, consequence, fix,
  human-judgement flag and gate.
- Wrote `comprehensive-audit-report.md`, including the 12 direct answers.
- Wrote `human-review-brief.md` for the eventual reviewer, with five checks they can run in 40 minutes.
- Wrote `final-readiness-verdict.md`: **NOT READY FOR HUMAN REVIEW.**
- Counted the blockers: 3 CRITICAL, 19 HIGH, 11 MEDIUM, 3 LOW, 1 INFORMATIONAL.

## Phase 5 — What was not done

| Not done | Why | Consequence |
| --- | --- | --- |
| Browser run of either screen | No browser session was opened in this audit | Behaviour findings are from source; D-29 (CSS-only locks) is unconfirmed |
| Any participant session | Study frozen; no recruitment authorized | No empirical claim about learning exists |
| Second marker | No human marker exists | Kappa and agreement are predicted, not measured |
| Ethics consultation | Not authorized; jurisdiction unknown | No legal conclusion is drawn |
| Primary scientific source | The audit used the project's claim register | Science status is a project claim, not an independent check |
| External model consultation | Not needed; would not add independence | The audit is AI throughout |
| Corpus checker run | Out of scope; the study audit does not depend on it | `scripts/consistency_check.py` was read, not run |
| Repair of canonical defects | Forbidden by the brief | All fixes are proposals with locations |
| Commit | Forbidden by the brief | The audit object itself is unversioned |

## Phase 6 — Deliverables

The 15 required deliverables exist. The extra files are `cross-project-consistency.md`, the two tools, the
extended harness, this log, and the appendix in the verification report. Exact filenames and sizes are in
the final inventory in the chat message; no deliverable was renamed or merged.

**One sentence on confidence:** the coverage is broad and the critical findings are verified at the line.
The depth is not six hours, and no finding here substitutes for the human review the protocol requires.
