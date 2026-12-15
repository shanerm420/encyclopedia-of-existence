# Defect register — reconstruction study, v2 working tree

**Scope:** the study as it stands on 12 December 2026, in the working tree. No session, no participant,
no commit.

**Severity rule.** CRITICAL: can produce a wrong verdict on its own, or makes the study unauditable.
HIGH: can produce a wrong verdict with one ordinary second condition, or blocks a claim the study needs.
MEDIUM: changes a verdict only in combination, or blocks reproducibility. LOW: quality, not the verdict.
INFORMATIONAL: no action implied.

**Evidence status.** "Verified" means this audit opened the file and read the line. "Reported" means a
workstream reported it with a location and the synthesis did not re-open it. Nothing here is a finding
from a participant session, because none was run.

**Blocks column.** R = independent human review, E = ethics review, C = recruitment.

| ID | Sev | Location | Finding | Evidence | Consequence | Proposed resolution | Human judgement? | Blocks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | CRITICAL | `prototype/reconstruction.html:74`, `:187`; `reconstruction-diamond.html:76` | The diagnosis step always says a failure occurred. Engine: "Your number is higher than the ceiling this pair allows." It is unlocked on commit whatever the number was | Verified | A correct or under-ceiling learner is told the opposite of the result panel and must invent a failed assumption. Compliance becomes "diagnosis" | Branch the step on the learner's own result; add a "my prediction held / no assumption failed" path | Yes: design choice | R, C |
| D-02 | CRITICAL | repository root | Nothing is in version control: `git ls-files` = 0, 42 untracked entries, two commits, both empty of study files | Verified | No instrument has a fixed version. A reviewer cannot prove what was reviewed. v1 survives only as quotations | Commit the tree on a branch; tag the audit baseline; recover v1 if a copy exists | Yes: what is canonical | R |
| D-03 | CRITICAL | `learner-test-protocol.md` §9; `learner-recruitment-pack.md:137` | No ethics or legal basis is recorded for adults. The only ethics gate covers minors | Verified (structure); ethics review E-01 | Adults could be enrolled on the team's own decision that no review is needed | Written basis plus an independent ethics decision before any adult session | Yes: jurisdiction and body | E, C |
| D-04 | HIGH | `reconstruction.html:79–91`; `diamond:83–95` | The failed assumption is a labelled multiple-choice list. One group is titled "A failed assumption — a reconstruction"; the expected assumption is an option | Verified | D1 and D2 can be earned by recognition, not generation | Free text, or a neutral list with no scoring category named | Yes | C |
| D-05 | HIGH | `reconstruction.html:110`, `:244`; `diamond:116`, `:260` | "What was right … and still is?" requires 20 characters. "Nothing survived" cannot be entered | Verified | OVER-DISCARD is suppressed by the interface; protocol §2 allows "none" | Accept "nothing survived" as a first-class answer; validate it equally | Yes | C |
| D-06 | HIGH | `reconstruction.html:289–305`; `diamond:303–319` | The record has no evidence text, screen version, timestamp, hash or arm. `committedAt` exists but is not printed | Verified | D7 cannot be checked against what the learner saw; records cannot be tied to an instrument or session | Print evidence verbatim, version, UTC time, arm and a hash; store a signed copy | No: mechanical | R, C |
| D-07 | HIGH | `reconstruction.html:174–185`, `:123`, `:133`; `diamond:195–200` | The screen supplies the formula, the mechanism, and the shape of the prediction and refutation | Verified | D4, D5 and D6 can be completed from the screen | Withhold the mechanism until the fields are committed, or score against evidence the learner did not see | Yes: changes the task | C |
| D-08 | HIGH | `learner-test-protocol.md` §6–§7; `prototype/` | The control arm exists as prose only. No control pack, script or transcript form exists | Verified (directory) | The control cannot be run, so B5 cannot be tested in practice | Build and review a control pack before any session | Yes | R, C |
| D-09 | HIGH | `learner-test-protocol.md` D3 anchor 0, pass rule | A learner whose first explanation was wholly wrong has nothing true to keep. D3 = 0 makes them fail, although discarding the model was correct | Reported (`false-positive-and-negative-analysis.md` FN-03) | False negative against the best possible learner | Separate "nothing to keep because the original was wholly wrong" from OVER-DISCARD | Yes: rubric change | C |
| D-10 | HIGH | `learner-test-protocol.md` pass rule D3 ≥ 1; rubric case R17 | A false claim can be recorded as "what survived" and still pass. There is no OVER-KEEP state | Reported (`rubric-adversarial-tests.md` R17, A1) | False positive: keeping the error is not penalised | Require D3 ≥ 2 and add a truth check on the surviving clause | Yes: rubric change | C |
| D-11 | HIGH | `reconstruction.html:261–265` | The copy guard compares `why1` with `why0` only, never with the reveal. Copying the evidence scores D4 = 2, D7 = 2 | Reported (`rubric-adversarial-tests.md` R03, A4) | Copying passes as reconstruction | Record longest run against the evidence; cap D4 at 1 for a reproduced mechanism | No: mechanical | C |
| D-12 | HIGH | `learner-test-protocol.md` gate; rubric R02 | Accurate uncertainty is gated CORRECT and cannot pass: "the ceiling is 0.625, I cannot explain why" | Reported (`rubric-adversarial-tests.md` R02) | Calibrated caution fails; invention is rewarded | Add a CAUTIOUS gate outcome, reported separately, never counted as a reconstruction | Yes: design | C |
| D-13 | HIGH | `learner-recruitment-pack.md:59`; protocol §1 | "Two people mark the writing", but nothing requires human markers. Agents are barred as participants, not as markers | Reported (`ethics-and-safeguarding-review.md` E-07) | The participant-facing statement can be false; two model instances are not independent | Require two humans, or change the wording and establish independence | Yes | E, C |
| D-14 | HIGH | protocol §7 withdrawal; pack §5; marker packet §1 | Withdrawal cannot recall the two marker copies. Consent forms and the name key are outside the retention table | Reported (E-04, E-05) | A promise the process cannot keep | Retention map covering copies, forms and key; withdrawal deadline and verification | Yes | E |
| D-15 | HIGH | protocol §7 "not identifiable"; pack §2 | Free-text answers can identify a person, place or school. No redaction step exists before markers see the record | Reported (E-03) | The privacy statement is not true as written | Redaction step and corrected wording, or drop the claim | Yes | E |
| D-16 | HIGH | protocol §7; pack §5 | No security or incident plan: plain-text records, no storage location, no access control, no breach procedure | Reported (E-06) | Safeguarding and data-protection exposure | Document controls, storage, access and breach handling | Yes | E |
| D-17 | HIGH | `reconstruction-science-review.md`; `diamond-scenario-science-review.md` | Both reviews describe text no longer present. The diamond review says nucleation is absent; the screen states it | Reported, spot-checked in `diamond-scenario-science-review.md:28` and screen `:195` | "Reviewed" is true only of an earlier version; no current review covers either screen | Re-review the frozen screens before use | Yes: reviewer | R |
| D-18 | HIGH | `diamond:195–201`; `claim-register.md:72`; protocol §5 | The reveal states `C-CHEM-003`, which the register marks **CONTESTED**, as established. Protocol §5 lists only `C-CHEM-001` and `C-CHEM-002` | Verified | D7 scores a defensible alternative as OVER-ADD against a contested claim | Mark the claim's status in the evidence; align §5 | Yes: science | C |
| D-19 | HIGH | marker packet §1–§2; diamond evidence | The expected mechanism is inside the printed evidence, so the packet is blind to documents but not to the answer | Reported (`marker-reliability-review.md`) | Markers converge on the expected mechanism without being told it is expected | State the evidence status, or score mechanism generation against withheld evidence | Yes | C |
| D-20 | HIGH | marker packet §4 "both scores kept"; protocol §6 3-of-5 | A disputed session has no defined contribution to the count | Reported (F-06) | The same data can yield different verdicts | Pre-register an adjudication rule that produces one value per session | Yes | C |
| D-21 | HIGH | `learner-test-protocol.md:311` | "Screen participants" is undefined: enrolled, completed, or valid | Reported (F-07) | Denominator ambiguity changes NO RATE and the verdict | Define the denominator in the protocol | Yes | C |
| D-22 | MEDIUM | `README.md:15–16`, `:63–66` | README says no chapter exists, one framework addition, and `research/` is empty. The tree holds 216 Markdown files, 57 under `research/` | Verified | A reader is misled about the project's state | Update the README or mark it historical | Yes | R |
| D-23 | HIGH | `CONTRIBUTING.md` §3; `research/` | Front matter with origin, `ai_systems`, `status`, `reviewed_by` is required. 0 of 53 research Markdown files has `origin:` or `reviewed_by:` | Verified | AI-generated and reviewed material cannot be separated, contrary to the project's central rule | Add front matter, or narrow the rule and record the exception | Yes | R |
| D-24 | HIGH | repository-wide | 42 basenames appear in two or more places; 32 are byte-identical. No copy is marked canonical | Reported (`cross-project-consistency.md` C-07) | A reviewer cannot tell which copy governs | Name the canonical copy and mark the rest superseded | Yes | R |
| D-25 | MEDIUM | protocol §6 | 2 of 5 is "indeterminate" with no authorised remedy | Reported (F-08) | A scenario can end with no verdict and no permission to collect more | Pre-register the remedy before the first session | Yes | C |
| D-26 | MEDIUM | protocol §4 kappa rule | A 0.6 kappa threshold on five records per scenario has no useful precision | Reported (`marker-reliability-review.md`) | The agreement rule cannot be applied meaningfully | Report disagreement counts and ranges; drop kappa as a gate at this n | Yes | C |
| D-27 | MEDIUM | `reconstruction.html` record; `:88–93` | The record stores option slugs, not the labels the participant saw | Reported (S-12) | A marker cannot see the chosen wording; the record is not self-contained | Print the label and the slug | No | C |
| D-28 | MEDIUM | `reconstruction.html` result branch | A prediction of exactly 0.625 is displayed as 0.63 | Reported (S-11) | A correct learner sees a rounded number and may doubt it | Display the entered value verbatim | No | C |
| D-29 | MEDIUM | both screens; `reconstruction.html` section locks | Locked steps are a CSS state, not a disabled control; the keyboard path is untested | Reported (S-07); no browser run | A participant could type later answers before the reveal | Disable the controls, not only the display; test with keyboard | No | C |
| D-30 | MEDIUM | pack §1, §3 | No age verification: screening asks about exposure, forms carry no date of birth | Reported (E-09) | A minor could be enrolled as an adult, or an adult as a minor | Add an age check and a rule for uncertainty | Yes | E |
| D-31 | MEDIUM | protocol §2 | No distress or safeguarding procedure, referral route or named lead | Reported (E-08) | A participant who becomes upset has no path | Add a safeguarding section and a named lead | Yes | E, C |
| D-32 | MEDIUM | `OWNERSHIP.md` ledger; coordinator edits | The ledger names 18 artifacts for 57 files. Three agent-owned files were revised by the coordinator under owner instruction | Reported (C-09, C-10); the revision is recorded | Ownership is partly unrecorded | Complete the ledger; record the owner-instruction route | Yes | R |
| D-33 | MEDIUM | `repository-validation-spec.md`; `scripts/consistency_check.py` | The spec says the record checker is "SPECIFIED — NOT BUILT"; a checker exists under another name and checks other things | Reported (C-08) | A reader cannot tell which check governs the corpus | Name the governing checker and mark the spec superseded or partial | Yes | R |
| D-34 | LOW | `README.md`; second README copy | Two README files disagree about `research/` | Reported (C-11) | Confusion about the current file | Keep one, mark the other | Yes | — |
| D-35 | LOW | pack §3 | Consent and assent forms carry no version or date of the form text | Reported (E-16) | A participant could sign an older text | Version every form | No | E |
| D-36 | LOW | pack §2–§3 | No payment, expense or inducement policy | Reported (E-15) | Undefined; could coerce if introduced later | State the policy either way | Yes | E |
| D-37 | INFO | both screens | No injection or data-loss risk from user text was found | Reported (S-18) | None | None | No | — |
| D-38 | MEDIUM | `audit/2026-12-12/tools/` | At audit time the invariant checker had two false failures and the mutation runner aborted at its control, so no green result could be claimed | Verified: 38/40 then 40/40 after repair; 0/20 then 20/20 | The first audit pass could have reported a false failure or a false pass | Repaired and re-run; the original finding is preserved in `verification-and-mutation-tests.md` §6 | No | — |

## Counts

| Severity | Count |
| --- | --- |
| CRITICAL | 3 |
| HIGH | 19 |
| MEDIUM | 11 |
| LOW | 3 |
| INFORMATIONAL | 1 |
| **Total** | **37** |

## Blocking summary

| Gate | Defects that block it |
| --- | --- |
| Independent human review | D-01, D-02, D-06, D-08, D-17, D-22, D-23, D-24, D-32, D-33 |
| Ethics review | D-03, D-13, D-14, D-15, D-16, D-30, D-31, D-35, D-36 |
| Recruitment | everything above, plus D-04, D-05, D-07, D-09, D-10, D-11, D-12, D-18, D-19, D-20, D-21, D-25, D-26, D-27, D-28, D-29 |

**A defect is not closed because a document says it is closed.** Any resolution needs a new line in this
register with the check that shows it.

---

## Repairs after this audit

This register is the audit record and is not rewritten. The repair status of each defect, with the check
that shows it, is in `repair-log-2.md` (12 December 2026): 14 closed, 4 partly, 18 open. The verdict is
still **not ready for human review**.
