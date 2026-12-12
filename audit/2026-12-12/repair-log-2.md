# Repair log — 12 December 2026

Applied after the audit, on the owner's repair instruction, before any session. A defect is not closed
because a document says so: each row names the change and the check that shows it. The screens are checked
by `prototype/screen-tests.js` (**PASS 41 of 41**, exit 0; report: `screen-tests-after-repair.md`).

**Version control.** The audited v2 tree is commit `8cadd70`, tag `audit-baseline-2026-12-12`, with
`baseline-sha256.txt` listing every file and its hash. The repairs are a later commit. The study is still
frozen; the commit is not an unfreeze.

| ID | Status | Change | Check |
| --- | --- | --- | --- |
| D-01 | **CLOSED** | Step 3 branches on the learner's own result: above, matched, below. "My explanation still holds" and "I am not sure" are answers. A match is not called a failure | screen-tests: engine 0.625, 0.75, 0.50; diamond graphite, diamond |
| D-02 | **CLOSED** | Tree committed; tag `audit-baseline-2026-12-12`; SHA-256 manifest of every file | `git ls-files` = 284 at the baseline, 288 after the repair; `sha256sum -c` on the manifest |
| D-03 | OPEN | No ethics basis for adults exists | — |
| D-04 | **PARTLY** | The option groups no longer name the scoring category. Recognition is still possible because the expected assumption is still an option | screen-tests read the labels; no test can remove recognition |
| D-05 | **CLOSED** | "Nothing", "none" and "nothing survived" are accepted in both fields, and the interface says so | screen-tests: engine 0.625 and diamond held with "nothing survived" |
| D-06 | **PARTLY** | Record carries screen version, UTC commit and finish times, evidence verbatim, route, label and slug, two copied runs, and a content hash. The arm stays with the coordinator by design. There is still no signed store | screen-tests: record fields on both screens |
| D-07 | OPEN | The screen still supplies the formula and the mechanism | — |
| D-08 | **CLOSED** | `control-pack.md` gives the control script, both participant sheets, the record template and the validity checks | file exists; **not run and not reviewed** |
| D-09 | **CLOSED** | NOTHING-TO-KEEP: if the first explanation was wholly wrong, D3 is excluded from the pass condition instead of scoring 0 | protocol §4 D3; marker packet §2 |
| D-10 | **CLOSED** | D3 needs a true claim (≥ 2); a kept false claim scores 0 and carries OVER-KEEP | protocol §4, §5, §6; marker packet §2 |
| D-11 | **CLOSED** | D4 is capped at 1 when the mechanism is copied from the reveal; the screen records the run against the evidence | protocol §4 D4; screen-tests evidence-copy case |
| D-12 | **CLOSED** | Gate gains CAUTIOUS; Route C lets calibrated uncertainty pass, reported separately and never as a reconstruction | protocol §4 gate, §6; screen-tests 0.50 unsure |
| D-13 | **CLOSED** | Two human markers required; a model or two instances of one model cannot mark | protocol §1; marker packet §3 rule 8 |
| D-14 | OPEN | Withdrawal still cannot recall the marker copies | — |
| D-15 | OPEN | "Not identifiable" is still false as written for free text | — |
| D-16 | OPEN | No security or incident plan | — |
| D-17 | OPEN | Both science reviews still describe earlier text | — |
| D-18 | **CLOSED** | `C-CHEM-003` is marked CONTESTED in the diamond reveal; protocol §5 lists it; D7 allows accepting or rejecting a contested claim | screen-tests: diamond reveal carries CONTESTED |
| D-19 | **PARTLY** | The evidence now carries the status of the contested claim. The expected mechanism is still inside the evidence | protocol §4 D7; screen-tests |
| D-20 | **CLOSED** | One value per session: the third marker decides; if undecidable, UNSCORABLE and counted as not passing. "Both scores kept" never enters a count | protocol §6; marker packet §4 |
| D-21 | **CLOSED** | Denominator defined: consented, assigned to the screen arm, not withdrawn; unfinished counts as not passing | protocol §6; marker packet §2 |
| D-27 | **CLOSED** | The record prints the option label and the slug | screen-tests: label and slug |
| D-28 | **CLOSED** | The record prints the number as typed, not rounded | screen-tests: engine 0.625 record |
| D-29 | **PARTLY** | Locked sections carry `inert`, not only a CSS class. No browser or keyboard run | **unverified**; hand check in `screen-tests-after-repair.md` |
| D-22 to D-26, D-30 to D-36 | OPEN | Not touched by this repair | — |
| D-37, D-38 | No change | Informational; D-38's repair is preserved | — |

## Counts after the repair

| Status | Count |
| --- | --- |
| Closed | 14 (D-01, D-02, D-05, D-08, D-09, D-10, D-11, D-12, D-13, D-18, D-20, D-21, D-27, D-28) |
| Partly | 4 (D-04, D-06, D-19, D-29) |
| Open | 18 |
| Informational | 1 |

## What the verdict is now

**Not ready for human review.** The instrument no longer manufactures the failure, and the scoring no
longer passes copying or a kept error. Three conditions still block a reviewer: the ethics basis for
adults (D-03), the privacy claim (D-15), and the stale science reviews (D-17). The independent human
review in protocol §9 has not happened, and no session has been run.
