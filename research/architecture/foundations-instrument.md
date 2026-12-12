# Foundations classification instrument

**Purpose.** A clean test sheet for whether the seven proposed foundations can be applied
consistently by a reader who has only these definitions. Nothing else.

**What is deliberately absent.** No worked examples, no answers, no classification of any
case, and no discussion of where the definitions fail. Those exist elsewhere and must not
reach a reader, or the test measures the reader's reading of this file rather than the
definitions.

**Classification of this file:** INSTRUMENT. The framework it tests is **PROPOSED**,
user-originated.

---

## 1. Definitions to apply

Each definition is stated so that two readers working alone should reach the same verdict.
Apply the clauses in order. **The clause that decided your verdict is the clause you must
cite** in the scoring sheet.

### 1.1 Subjectivity

A case is **subjective** when (i) its defining property is a way things are *for* something,
and (ii) no third-party procedure reaches that property without relying on the subject's
report or on a model of the subject.

### 1.2 Objectivity

A case is **objective** when (i) a stated procedure exists, and (ii) that procedure, applied
by any competent observer, yields the same verdict independently of that observer's state.

### 1.3 Inside

A case is **inside** when (i) the description draws a boundary, (ii) the case lies within it,
and (iii) its behaviour is constrained by that boundary.

### 1.4 Outside

A case is **outside** when (i) a boundary is drawn, (ii) the case lies beyond it, and (iii) it
affects what is inside only across that boundary.

### 1.5 Potentiality

A case is **potential** when (i) a capacity is present, (ii) the outcome has not occurred, and
(iii) no stated condition permanently prevents it.

### 1.6 Actuality

A case is **actual** when (i) the capacity has been realized, in whole or in part.

Actuality is a **matter of degree**. Say so in your reasoning when it decides the case.

### 1.7 Time

**No definition is supplied, by design.** Supplying one would decide a question this
instrument is not asking.

A reader may still record **Time** as a primary or alternative label. If you do, you must
supply, in your reasoning sentence, the sense of time you are using. The instrument records
that sentence verbatim, and the variety of senses supplied is itself a result.

### 1.8 Boundary (candidate, not yet a foundation)

A case is a **boundary** when (i) it is that by which a distinction between included and
excluded is maintained, and (ii) it has properties of its own that neither side has.

Clause (ii) is the substance. Without it, a boundary is only a location between two things.

**Boundary is not listed among the foundations.** You may use it as a primary label, because
one purpose of this test is to find out whether readers need it.

---

## Pre-defined scoring method (set before administration)

The method is fixed here so it cannot be chosen after the sheets are read.

**Per case.** A reader returns: one primary label, the cited clause, one alternative label
or NONE, a boundary answer of YES / NO / UNCLEAR, and one sentence of reasoning.

**What to report, in this order.**

| Measure | How it is computed | Why it is reported |
| --- | --- | --- |
| Raw agreement | Cases where both readers gave the same primary label, out of 12 | The headline number. It is not a result on its own |
| Disagreement table | One row per disagreeing case: case, reader A label and clause, reader B label and clause, and which definition clause is ambiguous | The actual output of the exercise |
| Cohen's kappa | Only if every case carries exactly one label from a closed set | Corrects for agreement that chance alone would produce |
| Per-category agreement | If a case may carry more than one label, agreement is reported for each label separately | Treating multi-label data as single-label inflates the score |
| Every `UNCLASSIFIABLE` | Listed with the reader's reason, never dropped | An unclassifiable case is a gap in the taxonomy, not a reader error |
| Boundary column agreement | Cases where readers agreed on YES / NO / UNCLEAR | Separate question from which foundation the case belongs to |

**Interpretation rule, fixed in advance.** With 12 cases, no agreement statistic is
decisive. A disagreement rate above 2 of 12 on the primary label, or any case that one
reader calls `UNCLASSIFIABLE` and the other labels confidently, is treated as a defect in
the definitions. It is not treated as evidence that the foundations are correct.

**Independence rule.** Two readers who have discussed the definitions are not independent.
Two automated classifiers sharing a conversation are not independent. A run that does not
satisfy blinding is recorded as a rehearsal and gets no kappa.

## 2. Instructions to readers

1. **Use this file only.** Do not open any file in `research/architecture/`, any chapter, or
   any register. Do not search the project. If you recognise a case from elsewhere, ignore
   what you remember and apply the clauses as written.
2. **Work alone.** Do not discuss a case before writing your sheet. No reader sees another's
   sheet until both are complete.
3. **Cite the clause.** Every verdict names the sub-clause that decided it, for example
   `1.3 (iii)`. A verdict without a clause cannot be scored.
4. **Ambiguity is allowed.** If two foundations genuinely compete, record a primary and one
   alternative. Do not hide the competition by choosing.
5. **Unclassifiable is a permitted answer.** If a case fits no foundation, write
   `UNCLASSIFIABLE` and explain which clause refused it. Do not force a label.
6. **A disagreement is data about the definition, not an error by the reader.** The clearer
   reasoning does not win. The clause that failed to decide is the finding.

---

## 3. The cases

Twelve cases. Cases 1–10 are the original set. **Cases 11 and 12 are ADDED** to make the
mathematical and informational boundary kinds as well represented as the physical one.

Each description is neutral. Nothing in the wording favours a label.

| # | Case |
| --- | --- |
| 1 | A cell membrane across which ions are pumped |
| 2 | A surveyed property line between two farms |
| 3 | A person asleep and dreaming |
| 4 | A viable seed held in a vacuum |
| 5 | Ice at 0 °C, half melted |
| 6 | The set of even numbers |
| 7 | A river bank that moves each year |
| 8 | A sandpile exactly at the angle of repose |
| 9 | A software sandbox running an untrusted process |
| 10 | A fossil in rock |
| 11 | **ADDED.** The set of points where a continuous function is zero, separating the region where it is positive from the region where it is negative |
| 12 | **ADDED.** The decision threshold in an error-correcting code, above which a received signal is read as 1 and below which it is read as 0 |

### 3.1 Boundary kinds covered

| Kind | Cases |
| --- | --- |
| Physical | 1, 5, 7 |
| Conventional or logical | 2, 8 |
| Mathematical | 6, 11 |
| Informational | 9, 12 |
| Non-boundary controls | 3, 4, 10 |

The controls matter. A case set made only of boundaries would let a reader label everything
as a boundary and still score well.

---

## 4. Scoring sheet

Complete one row per case. Copy this table and fill it.

| # | Primary (one, or UNCLASSIFIABLE) | Clause cited | Alternative (or —) | Boundary present | Reasoning, one sentence |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | YES / NO / UNCLEAR | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |

**Reader:** ____________________  **Date:** ____________  **Time label used?** YES / NO

If you used the Time label, write the sense you used once, here: ______________________

---

## 5. How the sheets will be compared

| Outcome | Meaning |
| --- | --- |
| All twelve primary labels match, and both cite the same clause | definitions are usable |
| Labels match but clause citations differ | they agree by luck; the wording needs revision |
| One to three labels differ | the disagreements name the weak clause |
| Four or more labels differ | the definitions do not discriminate; nothing may be built on them |

**Recorded per disagreement:** the case, both labels, both cited clauses, and which clause
failed to decide. The last item is the deliverable. A disagreement with no identified clause
is not usable.

---

## 6. What this instrument cannot show

1. **It cannot show the framework is true.** At best it shows the categories are usable by
   two readers.
2. **It cannot show the taxonomy is complete.** Twelve cases cannot exhaust existence. A
   case scored UNCLASSIFIABLE is evidence of a gap; a clean sheet is not evidence of
   coverage.
3. **It cannot produce independent agreement data if the classifiers share context.** Two
   agents running in the same conversation, having read the same files, are not independent
   readers in the sense this test requires. Their agreement would be weak evidence and must
   be labelled as such.
4. **A single classifier is a rehearsal, not a test.** One reader produces no agreement
   statistic at all, only a demonstration that the sheet can be completed.
5. **It cannot settle whether Boundary is a foundation.** That needs the separate test:
   find a boundary with no distinction, or a distinction with no boundary.

---

## 7. Status

| Item | State |
| --- | --- |
| Definitions | **DRAFT** — untested by two readers |
| Cases | 12 — ten original, two added for coverage |
| Reader sheets completed | **0** |
| Agreement data | **None** |
| Any classification in this file | **None, by design** |
