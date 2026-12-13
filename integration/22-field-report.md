# 22. The field, at observation level

**Depends on:** `04-matrix-42.md`; `05-field-observations.csv`; `21-owner-recovery-log.md`.
**Feeds:** the next observation cycle. Nothing here claims a law at any location.

---

## 1. What this report does

The field has 42 locations. This cycle asks one question of each: **is there a real example here, or only a
question?** The answer is in `05-field-observations.csv`, one row per location, and it is:

| Stage | Count | Meaning |
| --- | --- | --- |
| `QUESTION` | 39 | the location exists; no example is recorded |
| `OBSERVATION` | 2 | a real, repeatable occurrence, with a source |
| `TESTED` | 1 | a defined examination, with a result and a limitation |
| total | 42 | |

That is a small number, and it is the honest one. The alternative — filling locations with plausible
relations — is the error this package was built to prevent.

## 2. The three stages, and what each needs

The ladder in `04` §5 is now given evidence requirements. A row may not move up without them.

| Stage | What must exist | What it may claim |
| --- | --- | --- |
| `QUESTION` | the location, the two axes, and the question | that something is worth investigating |
| `OBSERVATION` | an occurrence that happened, a source that can be opened, and a method that another person can repeat | that this happened here, once, under these conditions |
| `TESTED` | a defined examination, its result in numbers or cases, and a stated limitation | that this was examined, with this outcome, up to this limit |

Two rules follow, and they are the point of the whole ladder:

- **A test of the tool is not a test of the location.** The 76 screen assertions test the software. They do
  not establish anything about the intersection, and no row is promoted because they pass.
- **A result does not make a law.** One examination shows what happened under those conditions.

## 3. The three entries

### 3.1 `MX-42[FP-03|FD-02]` — verification × objectivity: **TESTED**

**Examination.** One claim `A`, an in-place negation `B`, and a reworded negation `C`. The screen's gate passes a
text when word overlap is under 0.60 and no copied run of six words or more is found.

**Result.**

```text
A vs B   overlap 0.9643   longest run 12 words   B fails the gate
A vs C   overlap 0.1333   longest run  2 words   C passes the gate
```

**What is established.** At this location the system applies one stated procedure to text and returns a
repeatable number. Any observer who runs it gets the same value. That is objectivity applied to a verification
act, and it is what the gate was built for: detecting copied wording.

**What is not established.** That the procedure reaches meaning. `C` denies `A` and passes. This is a
**boundary of the gate's claim**, not a defect: the gate was never built to judge correctness.

**Limitation.** One claim, one pair of rewrites, one gate. Three cases are not a survey.

### 3.2 `MX-42[FP-03|FD-07]` — verification × time: **OBSERVATION**

The screen's test harness reports a measured duration: 4 ms to compare two 40,000-character texts. Source:
`prototype/screen-tests.js`. It shows that this comparison completes in a measured interval at that size. It does
not show that the interval is the architecture's Time aspect.

### 3.3 `MX-42[FP-04|FD-07]` — integration × time: **OBSERVATION**

A version string carries a hash of the file's content. Two runs of `prototype/stamp-version.py --check` returned
the same two identifiers both times. It shows that identical content gives an identical identifier. It does not
show that integration preserves order in general.

## 4. The 39 that remain questions

They stay questions for three different reasons, and the reason matters:

| Reason | Count | Example |
| --- | --- | --- |
| no source exists in the repository, and no non-participant method reaches it | 30 | `FP-02|FD-01` — generation × subjectivity: nothing in the build records a subject's experience of a generated unit |
| a real example exists only in the built software, but the claim I once made about it was unsourced | 2 | `FP-01|FD-05`, `FP-05|FD-01`: `04` §4 named them; the search found only my own prose, and no software behaviour I can point to. They are demoted to `QUESTION` |
| the only test would need a learner, and the study is frozen | 7 | `FP-05|FD-01` — completion × subjectivity: two markers on one answer would test it; that is a session |

The second row is the important one. Two claims in `04` §4 read like observations and were not. They were written
by me, from memory of an earlier design, and no file supports them. This report withdraws them as observations.
They may return when a screen behaviour or a document is found that supports them.

## 5. Cells eligible for testing now

Eligible means: the test needs no participant, no session, and no owner answer.

| Location | Test | Why it is allowed |
| --- | --- | --- |
| `MX-42[FP-06|FD-04]` | rebuild the matrix from `make_matrix.py` and diff | a file operation only |
| `MX-42[FP-04|FD-07]` | change one byte in a copy; confirm only that copy's identifier changes | a file operation only |
| `MX-42[FP-03|FD-07]` | time the comparison at three input sizes; record the curve | a measurement of software |

None of the three needs the six process names, and none changes a definition. All three are properties of the
built system. A reader should not confuse "eligible" with "important": these test tools, not the architecture.

## 6. The Inside boundary case, examined

The directive asks for a precise examination and forbids resolving it for the owner.

### 6.1 What the definition says

`Inside` is defined in `research/architecture/seven-foundations-review.md` §1.3: a case is inside when the
description draws a boundary, the case lies within it, and its behaviour is constrained by that boundary.

### 6.2 What the definition predicts

Take any case that lies within a drawn boundary. The prediction has three parts: a boundary exists, the case is
within it, and the boundary constrains the case. A case that satisfies all three is inside. A case at the
boundary itself should be either inside or outside, and not both.

### 6.3 What the case shows

The review names a cell membrane as the case that defeats the definition "as written". A membrane is what makes
inside and outside applicable to a cell, and it is neither: it separates them. It satisfies "constrained by a
boundary" in the strongest sense and fails "lies within it".

### 6.4 Where the contradiction is

Three explanations fit the same facts. They are not the same claim, and the record does not choose between them.

| Explanation | What would be wrong | What would stay right |
| --- | --- | --- |
| **the definition** | "inside or outside" is a binary that cannot cover a separator | the constraint clause is still doing work |
| **the scope** | the definition covers bounded units, and a membrane is not one | it is correct for units, silent on boundaries |
| **the application** | the membrane was treated as a boundary rather than as a unit with its own inside | the definition may apply to the membrane as a unit |

### 6.5 The observation that would distinguish them

Treat the membrane as a unit and ask the definition's three questions of it: does the description draw a
boundary around the membrane itself, does the membrane lie within that boundary, and is the membrane's behaviour
constrained by it? If all three hold, the application was wrong and the definition survives. If the first holds
and the second fails, the scope is wrong. If no boundary can be drawn around a membrane without already assuming
inside and outside, the definition is wrong.

**Not done here.** That is a three-part observation of one case, and it would settle a question the owner marked
as his. `OPEN`, and recorded as such.

## 7. Contradictions found

| # | Contradiction | Status |
| --- | --- | --- |
| C-1 | `04` §4 named two locations as software instances; no source supports either | **corrected** in this cycle: both are now `QUESTION`, and the claim is withdrawn |
| C-2 | the seven-foundations review states a definition is defeated by its own case, and no document resolves it | **open**, examined in §6, not resolved |
| C-3 | a reworded denial passes the originality gate while an in-place denial fails | **not a contradiction**: the gate detects copying, and §3.1 states the boundary |

## 8. Verification that nothing was invented

| Check | Result |
| --- | --- |
| every row's `label_origin` still marks the label as an agent candidate | 42 of 42 |
| no row uses a name from the conversational candidate set | 0 rows |
| every `OBSERVATION` and `TESTED` row has an observation, a source, a method, a `can_say` and a `cannot_say` | 3 of 3 |
| every source cites a file that exists in the repository | 3 of 3 |
| every `QUESTION` row has empty observation fields | 39 of 39 |
| any owner definition changed | none |
| any relationship asserted at a location | none |

`check_package.py` enforces the first five rows of that table. The last two are enforced by the absence of any
promotion: no row moved to `TESTED` on plausibility, and the only `TESTED` row reports a result that limits its
own claim.

## 9. What the field can do now

It can hold four different things without mixing them: a location with a question, a location with an example,
a location with a test and its limit, and a location where the only route is frozen. That is what the directive
asked for, and it is the smallest version of it that is true.

It cannot yet say what any process does to any foundation. For that it needs the six names, and those remain
yours.
