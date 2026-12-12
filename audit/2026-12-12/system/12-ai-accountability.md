# AI accountability

**Status.** Written 12 December 2026 by an AI subagent, for an audit that is itself AI-run. This file is an instance of its problem. It is not independent review. Files read: protocol v3, marker packet, control pack, recruitment pack, `repair-log-2.md`, `defect-register.md`, `verification-and-mutation-tests.md` (results), `prototype/screen-tests.js`, plus targeted reads of both screens. Commands run: `git log -1`, `git ls-files`, `node prototype/screen-tests.js` (**41 of 41, exit 0**, 19:22 UTC). Commit `528c41e` is authored `Freebuff <noreply@codebuff.com>`.

The repository records that agents wrote v1's supporting material (`protocol-revision-plan.md` R6), that the audit and v3 repairs were written by agents (protocol §9), and that the tools were repaired inside the same audit. It does not record which sentences a human wrote. That is UNKNOWN.

## 1. Accountability matrix

| # | Operation | Input | AI output | Decision authority | Human oversight | Verification | Failure condition | Audit record | Correction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | Protocol v1, rubric | Method spec, owner brief | v1 text, six dimensions | Owner accepted | Not recorded line by line | Later bias audit | Leading lines; no evidence dimension | Plan C01–C21 | v2 rewrote them, added D7 |
| A2 | 12 Dec audit | Whole tree at v2 | 37 defects, reports, verdict | None to change the study | None independent | Internal cross-check | Missed defect; wrong severity | `audit/2026-12-12/` (19 files, 3 tools) | `repair-log-2.md` |
| A3 | Checker and runner repair | Tools failing at 38/40, 0 of 20 | Patched tools, 40/40, 20/20 | None | None | Rerun by same agent | Tests detect only tested conditions | Verification doc §6 preserves the first failure | Original finding kept, not rewritten |
| A4 | v3 protocol, marker, control | Audit, owner instruction | v3 text, Route C, control pack | Coordinator applied under owner instruction | Instruction, not line-by-line | Text search, screen tests, this audit | Stale text after edits | Protocol §11; plan §11 | New commit; `8cadd70` keeps v2 |
| A5 | Screen repair | D-01, D-05, D-06, D-11, D-12 | Branching prompt, held/uncertain, record fields | Coordinator applied | None independent | DOM-stub tests (41), rerun today | Shared misreading; no browser | `528c41e`; `screen-tests-after-repair.md` | `git revert 528c41e` |
| A6 | Screen tests | Page script | 41 assertions, 8 cases | None | None | Self-run | Stub models only what its author modelled | `prototype/screen-tests.js` | Test can be deleted; the claim goes with it |
| A7 | Baseline and manifest | Full tree | Commit `8cadd70`, tag, SHA-256 list | Owner asked for a baseline | None | `git`, `sha256sum` | Manifest excludes itself | Git history; `baseline-sha256.txt` | New commit |
| A8 | This audit | Assignment, repo | Two analysis files | Documentation only | None yet | Parent reads | Plausible prose without evidence | This directory | Parent may amend or delete |

In every row the AI wrote the artifact and, in A3, A5 and A6, also the check. In no row did an AI hold authority over the study. The owner's instruction is the authority; the coordinator applied it. That separation is real and is the strongest governance feature here.

## 2. Self-verification: the structural circle

The headline numbers are 40/40 invariants, 20/20 mutations and 41/41 screen assertions. All three were produced by the same context that produced what they test. They are consistency checks, not validity checks. They show the implementation matches the author's reading of the specification. They cannot show the reading is right.

Two concrete limits:

1. **The stub cannot test what it preloads.** `prototype/screen-tests.js:25` gives every fake element `attrs = new Set(["inert"])` at construction. No test asserts that a browser honours `inert`, and the stub has no focus model. The 41 passes therefore say nothing about keyboard blocking, which is exactly what D-29 left open. ESTABLISHED.
2. **The mutation count counts mutations, not defects.** 20/20 means the runner caught the 20 changes it was built to make. It does not mean the checker covers real errors. The audit says this itself. The earlier 38/40 and 0 of 20 are preserved (`verification-and-mutation-tests.md:9–10`). That preservation is the most credible act in the repository: a failed first result was kept.

The same circle is in the study. The authors wrote the prompts, rubric and expected answers; the markers will share that frame; kappa measures agreement, not independence (protocol §7). The packet removes the expected answer, but the expected mechanism is inside the printed evidence (D-19, open). Markers can converge without being told the answer.

Two instances of one model are two samples of one reading. Protocol §1 and `marker-packet.md` §3 rule 8 already forbid a model as a marker.

## 3. Drift found today

| Location | It says | The tree says |
| --- | --- | --- |
| `repair-log-2.md:14` | `git ls-files` = 284 | 288 tracked |
| `marker-packet.md:114` | heading "Two flags" | three flag rows |
| `learner-test-protocol.md:166` | gate is RECONSTRUCT / CORRECT / NEITHER | step 6 adds CAUTIOUS |

None changes a verdict. All three mislead a reviewer who reads only that line. The lesson is not carelessness; it is that a generated document needs a consistency check run after the last edit. The corpus has `check_invariants.py`, written during the v2 audit. It was not run against v3 in this session. UNKNOWN whether it would catch these.

## 4. Authority, oversight, reversal

**Authority.** No AI output decided a study change. The owner authorized the 12 sessions and the repair; the coordinator applied the text; `Freebuff` made the commit. That chain is documented in protocol §10 and plan §10.

**Oversight.** The gap is line-by-line human review of v3. The record shows the direction was authorized; it does not show that a human read the new rubric, Route C or the control pack. UNKNOWN. "The owner authorized it" means the direction, not every sentence.

**Reversal.** The path is good: v2 is `8cadd70`, tagged, with a SHA-256 manifest; the repair is one commit; nothing is pushed; there is no remote. A reviewer can diff and revert. The record hash is FNV-1a and the screen says it is not cryptographic (`reconstruction.html:391`). That honesty beats a false security claim.

**Missing.** No signed record, no access control, no storage location, no incident plan (D-14, D-16 open). An AI-written record is only as trustworthy as the directory it sits in.

## 5. Strongest finding

**The project has no independent node in its verification chain.**

Every check is performed by the same context that produced the thing checked: the rubric by the agents that wrote the prompts, the screen tests by the agent that wrote the screen, the checker repair by the agent whose checker failed, and this audit by an agent in the same conversation. The system is self-consistent and well documented, but not independently verified.

The strongest evidence the project owns is therefore not 40/40 or 41/41. It is the preserved first failure (38/40, 0 of 20 attempted), which shows the tools were wrong and the record says so, and the git baseline, which fixes the bytes for a future reader. Both are external anchors. Neither is an independent judgement. The only planned independent judgement is the human reviewer in protocol §9, and that review has not happened. That is why the study is not ready, and more AI checking cannot change it.

## 6. What would falsify this finding

- A named reviewer, independent of the authors, reads v3 and records the changes required (protocol §9). This creates the first independent node.
- A browser run by a different person reproduces the 41 assertions and adds keyboard results.
- A second AI, given only the record and rubric and no conversation context, reaches the same scores. Weak evidence, but it tests portability.
- A v3 defect is found that none of the 40 invariants, 20 mutations or 41 assertions detected.

## Sources

Internal: protocol §1, §4, §6, §7, §9, §10, §11; `marker-packet.md` §2–§3; `control-pack.md` §5; `protocol-revision-plan.md` R6, §11; `repair-log-2.md`; `verification-and-mutation-tests.md` §6; `prototype/screen-tests.js:25`; `prototype/reconstruction.html:391`; git `8cadd70`, `528c41e`.

External:

- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251). https://doi.org/10.1126/science.aac4716
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *PNAS*, 115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114

Both accessed 2026-12-12.
