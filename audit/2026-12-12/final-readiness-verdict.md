# Final readiness verdict

**Date:** 12 December 2026
**Object:** reconstruction study, v2 working tree
**Status:** **NOT READY FOR HUMAN REVIEW**

---

## The decision

The study is not ready for an independent human reviewer, and it is not close to ethics review or
recruitment.

I did not choose a later status. The prerequisites for a useful review are not met, and a review now would
certify a study that is not the one described in its own documents.

---

## Why this status, in four facts

1. **The object is not fixed.** `git ls-files` returns 0. Both screens, all three study documents and every
   supporting file are untracked. A reviewer cannot show that the file they read is the file that would run,
   and cannot return to the version they reviewed. Protocol v1 survives only as quotations.
2. **The instrument contradicts the protocol at the point of measurement.** The screen tells every
   participant their explanation was wrong and asks which assumption failed, including when the prediction
   was right (`reconstruction.html:74`, `:187`; `diamond:76`). The assumption is chosen from a list labelled
   "a failed assumption — a reconstruction" (`:79–91`). The record cannot show whether the learner
   reconstructed or complied.
3. **The record cannot support the rubric's own test.** D7 is scored against the evidence the learner saw.
   The record does not contain that evidence, a screen version, a timestamp or a hash (`:289–305`). A marker
   cannot check consistency with evidence the record does not hold.
4. **The control arm does not exist as material.** It is described in prose. There is no control pack, script
   or transcript form, so the fairness condition added in v2 cannot be tested or run.

Two supporting facts make the same point: both science reviews describe screens that no longer exist, and
no current review covers either screen; and the document that governs provenance (front matter with
`reviewed_by`) is met by 0 of 53 research files.

---

## What would change the status

In order. Each needs evidence, not a statement.

| # | Condition | Evidence that would satisfy it |
| --- | --- | --- |
| 1 | The tree is versioned | A commit containing the screens, the three study documents and the register; a tag for the audit baseline; `git show` returns the reviewed bytes |
| 2 | The diagnosis branch matches the learner's result | A browser run showing a correct prediction, an under-ceiling prediction and an over-ceiling prediction each get the correct path, with no invented failure required |
| 3 | "Nothing survived" is a valid answer | A browser run recording D3 = 0 through the interface, with the record showing the explicit answer |
| 4 | The record is auditable | A record that prints the evidence shown, the screen version, a UTC timestamp, the arm and a hash |
| 5 | The control pack exists | A control document, a control transcript form, and one dry run by a stand-in who is not a participant |
| 6 | The science is current | A review of each screen as it stands, including the status of `C-CHEM-003` |
| 7 | The ethics basis is written | A named jurisdiction, basis, data controller and approval route, for adults and for minors |

Conditions 1–4 are the review gate. 5–7 are the ethics and recruitment gates. None is satisfied today.

---

## Why not "READY FOR INDEPENDENT HUMAN REVIEW"

A reviewer's time is the scarcest resource in this project. Spending it on documents that contradict the
artifact would produce a review of the wrong object. The protocol's own §9 lists three things to review;
the screen's evidence text is not among them, and the screen is where the defect is.

A review is useful when it can answer: does this instrument measure what it claims? Today the answer is
already no, for a reason no reviewer needs to spend a day discovering: the instrument tells the learner the
answer and then asks them to produce it.

---

## Why not any later status

- **HUMAN REVIEW COMPLETE** would require an independent human to have reviewed v2. None has. This audit is
  six AI workstreams in the same project; it says so in every file.
- **ETHICS REQUIREMENTS SATISFIED** would require a named jurisdiction, a basis, a data controller and an
  approval route. None is recorded.
- **RECRUITMENT MAY BE CONSIDERED** would require all of the above plus a control pack and two human
  markers. None exists.

---

## What this verdict is not

- It is not a judgement that the idea is wrong. The reconstruction mechanic may be sound; this audit cannot
  test that, and neither can any document review.
- It is not a claim that the study can never run. Every blocking defect is mechanical or documentary, and
  each has a named fix.
- It is not ethics approval, legal advice, or independent review.
- It is not final. A later audit with the conditions met can change the status. The evidence, not the
  register, decides.

---

## The one action that unlocks the rest

**Repair the two screen defects that manufacture the outcome, then commit the tree.**

Make the diagnosis conditional on the learner's own result. Accept "nothing survived" as a real answer. Run
three predictions through the screen — 0.75, 0.50 and 0.625 — and keep the records. Then commit, so the fix
has a version and a reviewer has an object.

Everything else — the control pack, the science review, the ethics basis, the reviewer — can proceed in
parallel once that object exists.

---

## Status of the authorization

The 12-session authorization stands: 10 screen + 2 control, 5 + 1 per scenario, NO RATE below five screen
participants. It is unchanged by this audit. It is **not** permission to recruit, and this verdict does not
convert it into permission.
