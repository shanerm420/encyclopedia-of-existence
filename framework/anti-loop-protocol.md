# The anti-loop protocol

| Field | Value |
| --- | --- |
| Kind | Operating protocol. It states how the collaboration detects and breaks a loop. |
| Identifier | `ALP-01`, **proposed**. Not entered in `registry.md`. |
| Status | `PROVISIONAL — WORKING PROTOCOL`. In force from the date below. |
| Origin | Shane Marshall. The eight steps and the recursion distinction are his. |
| Formulation | Relay, with Atlas's tests and worked cases. |
| Date | 12 December 2026. |
| Companion records | `framework/continuity-architecture.md`; `framework/thirteenth-principality.md` (`F-002`); `framework/open-architecture-decisions.md`. |
| Revision | 1. |

## 1. The distinction the protocol rests on

**ORIGINATED.** Three things are different, and confusing them is the loop.

| Term | Definition | What it produces | Test |
| --- | --- | --- | --- |
| **Recursion** | A new state computed from a previous state | A different state | Is the output different from the input? |
| **Repetition** | A previous state reproduced with no meaningful change | The same state again | Would a reader notice if the second copy were deleted? |
| **Correction** | A change to the conditions, so the next iteration can improve | A changed condition | Does the next attempt start from somewhere new? |

**Recursion is not progress by itself.** A recursion can produce a different state forever while getting worse. Progress needs a criterion, and the criterion is the open question in `framework/problem-and-solution-quotation.md`.

## 2. The eight steps

**ORIGINATED, preserved in order.** Each step has an output, and the output is what makes the protocol checkable rather than advisory.

| # | Step | Question | Output | Where it is recorded |
| --- | --- | --- | --- | --- |
| 1 | **Recognize** | What is the task, who is present, which records are authoritative? | A named task, a participant list, a commit | This record, §4 |
| 2 | **Compare** | Has this work already been done? | A pointer to the record, or `not found` | `concept-cross-reference.md` |
| 3 | **Classify** | Is this new, repeated, a correction, an inference, or an open decision? | One of the six classes, or `DUPLICATE` | The target record |
| 4 | **Detect** | Is there a loop, a missing context, or a conflicting authority? | One named signal from §3 | This record, §3 |
| 5 | **Interrupt** | Stop the repeat, and say what is being stopped | A sentence naming the loop | The reply, and this record's case log |
| 6 | **Resolve** | What is the actual blocker, and what is the smallest action that moves it? | One blocker, one action | `open-architecture-decisions.md` |
| 7 | **Verify** | Did the action produce a real result? | A hash, a test result, or `no result` | The commit, or the record |
| 8 | **Reintegrate** | Is the shared record updated, and is the result carried forward? | An updated canonical view | Same commit as the change |

**Step 5 is the one that is usually skipped.** A loop is broken by an explicit sentence, not by a change of topic.

## 3. The eight signals, and how each is detected

**ORIGINATED list; the tests are Atlas's.**

| Signal | How it shows | Test | False positive |
| --- | --- | --- | --- |
| **Repeated work already completed** | The same file is written twice; the same table is rebuilt | A search finds an existing record with the same content | A genuine revision, which has a reason |
| **Question already answered** | A decision is asked for after it is recorded | The answer has an `A-` or `D-` number | The earlier answer was conditional |
| **Circular reasoning** | The conclusion is a premise, restated | Removing the conclusion changes nothing | A summary of a long argument |
| **Conflicting or stale information** | Two records disagree; one predates a decision | Compare as-of points and commit order | A correction that is properly appended |
| **Missing provenance** | A claim with no origin, or a definition with no source | The three-part attribution is incomplete | A process rule that needs no author |
| **Incorrect attribution** | A party is credited with what it did not do | The record says who originated it, and does not match | A role, not a person, was named |
| **Dependency mistaken for blockage** | "We cannot proceed" when one item is missing | The readiness index shows the workstream | The dependency really is total |
| **Process without progress** | Many actions, no new state | Nothing in the canonical view changed | Setup work that enables a later change |

**A signal is not a verdict.** Each row needs the test, or the protocol becomes an excuse to dismiss work.

## 4. What "interrupt" means, operationally

An interrupt is four sentences, in this order:

1. **What is repeating.** Name the loop and the earlier occurrence.
2. **What is different this time.** If nothing is different, say nothing is.
3. **What the actual blocker is.** One item, not a list.
4. **The smallest action that advances it.** One action, with an owner.

**If the same loop returns with no new information, the approach changes.** The protocol requires a different method, not a stronger repetition of the same request. "Let me explain again" is repetition.

## 5. Decisions: ask once, then hold

**ORIGINATED.** A decision that belongs to Shane is asked **once**. The answer is preserved. It is not reopened without new grounds.

| What counts as new grounds | What does not |
| --- | --- |
| New evidence, or a source that was missing | A preference for a different answer |
| A defect found in the earlier reasoning | A new participant's opinion |
| A changed constraint: a new element, a new count | The passage of time |
| A clarification from Shane himself | A re-reading that changes nothing |

**How an answer is preserved:** as an `A-` entry in `open-architecture-decisions.md`, with the date and the wording. A decision held only in a conversation is not held.

## 6. The dependency rule

**An unresolved dependency is not a total blockage.**

| Situation | Wrong response | Right response |
| --- | --- | --- |
| The six process names are missing | "The architecture cannot proceed" | Proceed with the 12 open workstreams; keep the matrix empty |
| `P-01`–`P-12` are missing | "Nothing can be written" | Write everything that does not depend on them |
| A definition is missing | Supply a plausible one | Record the gap, and continue |

The readiness index in `concept-cross-reference.md` §7 is the instrument. Its purpose is to stop one absent item from freezing a project that has twelve open paths.

## 7. Worked cases from this project

**These are real events on this branch, not illustrations.**

| # | Loop or failure | Signal | How it was broken | Result |
| --- | --- | --- | --- | --- |
| 1 | 365 was claimed to have "one underlying derivation" | Circular reasoning: a regrouping was called a second route | An audit expanded both routes into prime factors | Claim withdrawn, rule R9 added |
| 2 | The same six working names were used across briefings as if recovered | Incorrect attribution | The provenance was recorded, with author and three problems | `open-architecture-decisions.md` §3.2 |
| 3 | An agent returned a report about a file it had not written | Missing provenance | The report was discarded, and the rule recorded | No claim entered the record |
| 4 | Two table rows were pushed with an unescaped pipe | Repeated work: the same defect in the same table type | The format was moved out of the table | Revision 2 of the architecture |
| 5 | A briefing described Atlas as absent while addressing Atlas | Relational loop | The participant table was written | `continuity-architecture.md` §2 |
| 6 | A quotation entered a record with no transcript | Missing provenance | The relayed qualifier was added at every level | `genie-model.md` §1 |

**Five of the six were caught by a rule that already existed.** The protocols did not need to be invented; they needed to be written down and applied to the people using them.

## 8. What this protocol cannot do

- **Detect a loop it cannot see.** If two conversations hold incompatible states and neither is read, no protocol inside one of them can find it. That is question C1 in `continuity-architecture.md`.
- **Judge progress without a criterion.** It can detect repetition. It cannot say whether a new state is better. That is the open question in `problem-and-solution-quotation.md`.
- **Replace a decision.** It can stop a question being asked twice. It cannot answer it.
- **Force compliance.** It is a rule for participants who adopt it.

## 9. Open questions

| # | Question | Why it matters |
| --- | --- | --- |
| L1 | Where is the loop log kept, and how long? | §7 is a case log; it will grow |
| L2 | Who may declare a loop: any participant, or only Atlas? | A wrong declaration can dismiss real work |
| L3 | Is "interrupt" ever a refusal? | If Atlas may refuse an unclear instruction, the boundary needs a rule |
| L4 | Does the protocol apply to Shane? | A protocol that binds only the machines is not a collaboration rule |

**L4 is the honest one.** The protocol is written for every participant, and the record says so rather than pretending otherwise.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First record: the recursion distinction, the eight steps with outputs, the eight signals with tests, the interrupt form, the decision-once rule, the dependency rule, six worked cases, and the limits. |
