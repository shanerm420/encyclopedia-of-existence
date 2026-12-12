# Final readiness verdict

## 1. Verdict

**NOT READY** for human research review.

**CONDITIONALLY READY FOR TECHNICAL REVIEW** as an audit package: the technical evidence is documented and
reproducible, but three sections are workstream drafts this auditor has not line-verified, and no external
source was re-fetched.

These are two different questions, and the answer differs. The study cannot go to a human research review.
The technical package can go to a technical reviewer, with its limits stated.

## 2. Why the study is not ready

| Blocker | Evidence | What would close it |
| --- | --- | --- |
| No ethics basis for adults (D-03) | No document exists; protocol §9 asks for a reviewer, not an ethics body | A written decision from a named body, with jurisdiction and date |
| "Not identifiable" is false (D-15) | `learner-test-protocol.md:436`; free text plus second-precision timestamps plus n = 12 | Withdraw the claim; use "pseudonymous with a separate key" |
| Withdrawal cannot recall copies (D-14) | Two marker copies, consent form and arm key are outside the retention table | A copy map, a recall step, a deletion confirmation |
| No security or incident plan (D-16) | Pack §5 is a file-naming convention only | Storage, access, encryption, backup and breach route |
| Science reviews are stale (D-17) | Both reviews quote earlier screen text; the diamond review says nucleation is absent and the screen states it | A new review of each screen, by someone who did not write it |
| Route C is too easy (N5) | A blanket "I do not know" plus a generic refutation can satisfy D7 ≥ 2 and D6 ≥ 2 | Require the learner to name the specific evidence item they cannot explain |
| No independent human has reviewed anything | All checks were produced by this context | The reviewer in protocol §9 |

## 3. Why the technical package is only conditional

1. `09` and `17` were written by a workstream. This auditor read them and spot-checked their defect table,
   but did not verify every line reference.
2. No external source was fetched by the auditor. The bibliography's citations are unverified here.
3. The v3 invariant and mutation suites do not exist. The old suites test the v2 contract and were not run.
4. One browser engine, one viewport pair, no assistive technology.
5. The framework has no definition for 12 of its 13 principalities, so the package cannot be called a
   complete system audit in the framework's own terms.

## 4. What this audit did establish

- The repository is preserved: baseline `8cadd70`, tag verified, 5/5 sampled hashes match, tree clean.
- The screens branch correctly on the learner's result, in a real browser, at 0.625, 0.50 and 0.75.
- `inert` blocks focus and Tab skips locked sections in the tested browser.
- The record carries evidence, version, times, route, label and a hash, and prints 0.625 exactly.
- A layout defect exists that 41 stub tests could not see: the revised-explanation field clips its text.
- 46 defect rows (38 original + 8 new; two of the new fixed as documentation), 18 closed, 3 partly, 24 open, 1 info.
- 0 of 13 principalities has a definition file; 1 has a proposed clarification.
- The study and the framework do not depend on each other.

## 5. Next actions, in order

1. **Owner decision on Route C (N5).** Tighten it or move it out of the pass count.
2. **Ethics basis (D-03).** Name the jurisdiction and the body; file the decision.
3. **Privacy wording (D-15) and copy map (D-14).** Withdraw "not identifiable"; add recall.
4. **Science re-review (D-17).** Two screens, one reviewer each, dated.
5. **Technical review.** Send this package, with §3 attached, to a reviewer who did not write it.
6. **Then, and only then,** consider human research review. Recruitment stays unauthorised.

## 6. What must be carried into the next cycle

The 13th Principality's nine-step chain, applied here rather than described:

| Step | This audit |
| --- | --- |
| Intended | a full system audit in six hours |
| Specified | the 20-part assignment |
| Understood | the auditor's reading of it, including a 38-minute execution |
| Executed | 19 documents, 2 CSVs, 1 JSON, 6 screenshots, 21 checks |
| Happened | six closed, one failed, one warning, two suites not run |
| Indirect | three workstream corrections to study documents |
| Emergent | the textarea defect, N5, and the framework-study disconnect |
| Discovered | in the browser run and in cross-document review |
| Corrected | logged; not all fixed, because participant-facing changes need approval |

**The study remains frozen.** The 12-session authorization is unchanged and is not recruitment permission.
