# Four open questions on consequences: working analysis

| Field | Value |
| --- | --- |
| Kind | Research note. Not a framework record. Not project doctrine. |
| Status | `PROVISIONAL — UNDER DEVELOPMENT`. Unverified. For Shane Marshall's judgement. |
| Revision | 2. The four proposals now carry their standing. |
| Analysis by | Freebuff, 12 December 2026, at Shane Marshall's request. |
| Authority | None. Nothing here binds the framework. Where this note and a framework record differ, the record wins. |
| Question source | `framework/unintentional-consequences.md` and `framework/thirteenth-principality.md` (revision 2). |

## Standing of the four proposals

This note contains four proposals that Freebuff made. None of them is architecture. Their standing is recorded here so that a later reader does not mistake a suggestion for a decision.

| Proposal | Where | Standing |
| --- | --- | --- |
| The twelve categories are properties of one consequence, not twelve types | A | **Not approved.** Retained as a research proposal. |
| The expectation ledger | B | **Not approved.** Retained as a research proposal. |
| The condition-changing marker | C | **Approved for further investigation.** |
| Four record fields: next record, happened-at, recognised-at, open-or-closed | D | **Not approved.** Retained as a research proposal. |

The analysis and the findings stay as written. Only their standing is fixed here.

The instruction was to investigate, not to finalise. No taxonomy is proposed as settled, and no new category is added to any record.

## A. Are the twelve consequence categories complete?

**Finding: they are not a single list. They are at least three lists laid on top of each other.**

- Direct and indirect answer *how far* the effect travels.
- Immediate and delayed answer *when* it appears.
- Reversible and irreversible answer *whether it can be undone*.
- Foreseeable and unforeseeable answer *whether it could have been known*.
- Beneficial and harmful answer *whose interest it serves*.

So a single event can be indirect, delayed, irreversible, unforeseeable and harmful at the same time. Twelve flat categories hide that, because a reader is invited to pick one.

**Working alternative, not adopted:** keep the twelve as *properties* that can be recorded on one consequence, and stop treating them as types of consequence. Then a record states: distance, time, reversibility, knowability, valence. This composes without limit, and it removes the pressure to invent new categories.

**Cost of the alternative:** a property list is harder to memorise, and it loses the rhetorical force of a named category.

## B. How can a system record an expected outcome that never happens?

**Finding: the hard part is not the record. It is that nothing may remain to show the expectation existed.**

A system that never formed the expected outcome leaves no object to inspect. The expectation lived in a plan, a model, a habit or a person's memory. If that is not written down before the outcome fails, the failure is invisible, and the framework silently records only what happened.

The seven proposed fields are the right minimum. Two are easy to get wrong:

- **The observation period.** Without a stated end, "it did not occur" means only "it had not yet occurred when we stopped looking".
- **Whether the expectation was later revised.** An expectation that was revised is not a failed prediction. It is a prediction that was replaced, and the record must show the date of the revision.

**Distinction the record must carry: *did not occur* is not *was not detected*.** The second is a fact about the observer. The first is a fact about the world. Only the second is safe to claim from a missing signal.

**Proposal, not adopted:** an *expectation ledger*. One line per expectation, written before the outcome is known: what was expected, why, under what conditions, until when, how it would be detected, and later whether it happened. Unresolved lines stay open, and are never closed by silence.

## C. Do condition-changing outcomes need their own category?

**Finding: they are a property of an outcome's relation to what becomes possible next, not a separate kind of cause.**

Almost anything can change conditions if the scale is wide enough. A rule that says "add a category when the conditions change" risks swallowing the whole list, because every irreversible consequence does exactly that.

**Proposal, approved for further investigation:** add a *marker*, not a category. One flag on a consequence record: **does this change what is now possible?** Then the framework can count those cases and decide later, from evidence, whether a category is warranted.

**What is genuinely distinct:** item 7 of revision 2 describes a change to the space of possible outcomes, not one outcome. That is a different object, and it may need a different record shape — a record of *conditions*, not of *events*. This is the strongest case in the four questions for a separate structure. It stays open.

## D. How can recursion, unrealised potential and late recognition be represented without multiplying categories?

**Finding: three of the four are properties of a record, not new kinds of consequence.**

- **Recursive feedback** is a *link*: consequence A is the input to action B. One field, pointing to the next record. No new category.
- **Delayed recognition** is a fact about the observer's knowledge, not about the event. One pair of dates: *when it happened*, *when it was recognised*. The gap between them is the measure.
- **Unrealised potential** is the absence case of question B, recorded once in the same ledger, with the same fields.
- **Delayed effects with no recognition yet** are the only case that needs a standing state: recorded as *outcome not yet known*, left open, and reviewed on a stated date.

**Proposal, not adopted:** no new categories. Add four fields to whatever record shape is finally chosen — next record, happened-at, recognised-at, and open-or-closed. The number of categories stays at twelve, and the complexity moves into fields that can be filled or left blank.

## What would settle these

Only worked cases. Each of the four proposals above makes a testable claim that a real, recorded consequence either fits or breaks. No case is invented here, and none is supplied yet. Until cases arrive, all four answers remain proposals, and the twelve categories remain a working list.

## Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `dc7f022` | 12 December 2026 | First note: four questions, a working analysis of each, four proposals. |
| 2 | this commit | 12 December 2026 | Adds the standing of each proposal. The condition-changing marker is approved for further investigation; the other three are not approved and stay research proposals. The analysis is unchanged. |
