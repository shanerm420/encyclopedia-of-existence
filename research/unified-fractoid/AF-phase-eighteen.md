# Phase Eighteen — Source Audit, and a Correction to the Test

**Status:** complete. The Phase Twelve register was audited against Crossref,
**source by source, with the original citation kept beside the returned
metadata**. Fourteen rows agree mechanically. Nine disagree. After manual
adjudication, **15 of 23 sources stand and 8 do not**. The reassuring part is
narrow: **every source with a DOI resolved to the cited work (12 of 12)**. Every
failure sits in a row with no DOI.

One conclusion from Phase Seventeen is corrected here. The "gap of three" was a
**one-sided** statement. Under a two-sided test the gap is **four**.

**Class of this record:** the counts, the field checks and the interval
arithmetic are `TESTED`. The adjudications are `INFERENCE`, made by the author,
and labelled as such. Nothing here is a claim about nature.

---

## 1. What was asked, and the rule fixed before the run

The owner asked for the audit as the first operational test of the Phase
Seventeen infrastructure, with four requirements:

1. Keep the original citation and the returned metadata **side by side**.
2. Do not overwrite an original reference with a lookup result.
3. Produce **three** outcomes: confirmed, discrepant, unresolved.
4. Do not turn an uncertain match into false certainty.

The rule was fixed before the first row was read:

> **confirmed** — the returned record agrees with the register on first author
> and year, and no field conflicts.
> **discrepant** — a record exists, but at least one field conflicts.
> **unresolved** — no defensible identification.

A fourth state exists and is not an outcome: **not measured**. A failed request
is not a finding about the source. The first pass failed on 13 of 23 rows
because Crossref rate-limited the burst: 16 of the 23 rows failed. Those rows were re-fetched with four
attempts and a delay. The final run has **0 not measured**.

**No file was overwritten.** `data/phase12-sources.csv` is read-only in the
tool, and its hash at audit time is
`595ea389c0b01f063aadd798a193cbc6766291dc448ed6e20c83feaab6eb3ef4`. The audit
writes a new table with 27 columns: the original citation verbatim, the query,
the register DOI, the returned DOI, title, first author, year, container, type,
volume, page, match score, five field verdicts, the conflicts, the outcome, the
adjudication, the adjudicator and the note.

---

## 2. The result

`data/phase18-audit.csv`, 23 rows.

| Outcome | Count |
|---|---|
| confirmed | **14** |
| discrepant | **9** |
| unresolved | 0 |
| not measured | 0 |

Then the adjudication, because the owner asked for a person to decide where the
fields conflict:

| Decision | Count |
|---|---|
| no conflict, mechanically confirmed | 14 |
| accepted as the publication of the cited item | 1 |
| rejected: wrong object | **5** |
| rejected: wrong edition | 1 |
| unresolved: edition conflict | 1 |
| unresolved: no identifier | 1 |
| **stands** | **15 of 23** |
| **does not stand** | **8 of 23** |

The single acceptance is `S22`, the IAU 2015 Resolution B3. The register cites
the *resolution*; the lookup returned the paper that publishes it, Prša et al.
2016 in the *Astronomical Journal*. The title names the resolution, so the
identification is defensible, but the row is not "confirmed": two fields
conflict, and the decision is recorded as a decision.

---

## 3. The split that matters

| Route | Sources | Confirmed mechanically | Stands after adjudication |
|---|---|---|---|
| DOI in the register | 12 | **12** | **12** |
| bibliographic query only | 11 | 2 | 3 |

**All twelve DOIs resolve to the cited work.** That is a real result about the
register: where a DOI was recorded, the transcription is correct. The DOI is
also the only field that can carry that guarantee, because it is an identifier,
not a description.

**The eleven rows without a DOI are where the register is weak.** Eight of the
eleven do not stand. The failure is not random: it is concentrated in the three
books, the two databases or resolutions, and the two older articles that the
register cites by author and journal alone.

---

## 4. Five ways a lookup can be wrong

The eight failed rows fall into five types. The ninth disagreement, `S22`, is the
accepted publication of the cited resolution, and it is not a failure. Only one
type is the one Phase Seventeen caught.

| Type | Rows | What was returned |
|---|---|---|
| wrong object: a **book review** | 3 | `S10` a review of Lehninger's 4th edition, `S23` a review of Alberts' 3rd edition, `S14` a 1925 review of Lotka's book |
| wrong object: a **journal record** | 2 | `S12` the record for *Notices of the AMS*, `S15` the record for *Rendiconti Lincei* |
| wrong edition | 1 | `S09` the German edition of 2013, not the ninth edition of 2019 |
| edition conflict | 1 | `S17` Strogatz, where the returned year is 2018 and the register cites the 2015 second edition |
| no identifier | 1 | `S04` the NIST Atomic Spectra Database, which has no DOI; the lookup returned a 2011 paper *about* it |

**The book review is the dangerous case.** A review has a rich, valid,
well-indexed record. Its title contains the book's title. Its year is often
close. A pipeline that checks "a record was found" accepts it. The object is
wrong: it is a few hundred words about the book, not the book.

This is a different failure from `R7` in Phase Seventeen. `R7` was a different
paper by the same author. These are different *kinds of thing* with the right
title in them. No single field catches it. The type and the full title do.

---

## 5. The field the register does not have

The owner asked for **exact title agreement, or an explicitly documented title
discrepancy**. The register cannot supply it.

`data/phase12-sources.csv` has six columns: `id`, `system`, `source`, `kind`,
`class`, `note`. **None is a title.** The title is embedded in the citation
string for some rows and absent for others.

So **23 of 23 rows** carry `title_check = absent_in_register`. The audit checks
author, year, container and DOI, and it records that the strongest of the five
checks the owner asked for was not available.

That is not a defect of the audit. It is the finding: **the Phase Twelve
register cannot support the standard the Phase Seventeen schema now requires**,
because the schema requires `source_title` and the register has no such field.
The repair is a mapping pass that adds the title and the identifier to each row,
kept as a new table, with the old row still visible.

---

## 6. The match score does not catch a wrong object

Phase Seventeen used a relative score flag: below 0.6 of the batch median. It
worked there, because `R7` sat at 0.40 of the median.

In this register the query median is **43.9** and the cut is **26.3**. **No row
falls below it.** The five wrong objects score between 37.1 and 47.3, which is
normal for this batch.

| Detector | Wrong objects caught |
|---|---|
| match score below the cut | **0 of 5** |
| returned type and title | **5 of 5** |

So the score is a **weakness** signal, not a **wrongness** signal. It rises when
the query is thin and falls when the record is rich, and a review has a rich
record. This is why the owner's field-level requirement is the right one, and
why a single "confidence" number would have accepted all five.

`R7` stays where it is: **resolved, score 39.3, flagged, and never accepted.**
It is the permanent negative test, and the lab re-reads it on every run.

---

## 7. One in ten was never an error rate

Phase Seventeen found one false match in ten seeds. Phase Eighteen finds eight
failures in twenty-three sources. Both numbers are real, and **neither is an estimate of the tool's error rate**.
They are two measurements of two different registers.

The samples differ in the way that matters:

- the Phase Seventeen seeds were recent papers, most with a DOI in the seed;
- the Phase Twelve register is a mixed list of papers, books, databases and a
  resolution, and half of it has no identifier.

The failure rate depends on **the register**, not on the tool. A register of
books cited by author and year will fail often. A register of DOIs will fail
rarely. The correct statement is about this register: **8 of its 23 rows do not
stand as written**.

---

## 8. The correction: one-sided, two-sided, and dependence

Phase Seventeen recorded a gap of three positive cells. That statement was
one-sided. The owner is right that the two-sided value is the one that decides,
and that the direction must be fixed before the run.

`data/phase18-statistics.csv`. Exact sign test, no ties, all in one direction:

| Wins | Losses | One-sided p | Two-sided p | Two-sided below 0.05 |
|---|---|---|---|---|
| 2 (observed) | 0 | 0.250 | 0.500 | no |
| 4 | 0 | 0.0625 | 0.125 | no |
| 5 | 0 | **0.031** | **0.063** | **no** |
| 6 | 0 | 0.016 | **0.031** | **yes** |

So **five wins clear the one-sided test and fail the two-sided one.** Six wins
are needed. The gap from the observed two is **four**, not three. The Phase
Seventeen sentence was not wrong; it was incomplete, and the completeness
changes the target.

**The design ceiling is the sharper result.** The fifteen cells come from **six
systems**, and the two positive cells sit in **two** of them. If the unit of
analysis is the system — which the dependence requires, because cells from one
system share a model, a source set and an author — then:

| Systems won | Ties | Two-sided p | Verdict |
|---|---|---|---|
| 2 | 4 | 0.500 | no |
| 5 | 1 | 0.063 | no |
| **6** | **0** | **0.031** | **yes, at the ceiling** |

**A significant two-sided result requires all six systems to win and none to
lose.** One tie anywhere and the design cannot reach 0.05, no matter how the
cells fall. That is a property of the design, not of the evidence, and it is
worth knowing before another phase collects more cells: the current design has
exactly one path to significance, and it is the perfect path.

Two further rules follow, and both are now recorded:

1. **The direction is fixed before the run.** A one-sided test chosen after
   seeing the sign is not a test.
2. **Independence is not assumed.** Cells cluster by system. Any future claim
   must state its unit — cell or system — and report the dependence.

---

## 9. What was not done

- **No original reference was overwritten.** The register is unchanged and its
  hash is recorded.
- **No historical conclusion was rewritten.** The Phase Seventeen sentence
  stands, with a correction beside it in `AE` §11 and finding 211 in the README.
- **No new concept and no new dimension.** The register stays at 272.
- **No adjudication was presented as independent.** Every one is marked
  `adjudicator = author`. `Q-173` is untouched.
- **No error rate is claimed.** Section 7 says why.

---

## 10. Continuity

| Item | Status |
|---|---|
| Phase Sixteen freeze | 11 of 11 guards, 0 changed |
| blind package | 7 included, 6 excluded, no verdict tokens |
| `Q-173` | **outstanding** |
| concepts | 272, unchanged |
| dimensions | 0 added |
| `R7` | still flagged, still not accepted |

The audit changes the **evidence packet**, not the judgements. A person running
the package now gets a register that says which sources stand. That is an
improvement to the packet, and it is still not an evaluator.

---

## 11. What would change the answer

Three falsifiers for this phase:

- A source marked *stands* is shown to cite a different work. That would make
  the adjudication wrong, not the method.
- A second auditor reaches a different decision on the five wrong objects. The
  decisions are recorded one by one, so this is checkable.
- Six systems win with no ties, and the two-sided test still fails. That would
  break §8's arithmetic, which is closed-form and can be checked by hand.

Two things would improve the register without a new framework:

1. **Add an identifier to the 11 rows that lack one.** Seven of them currently
   point at a different object or edition. This is the highest-value repair in
   the whole project, and it needs no theory.
2. **Add the title field.** Then the owner's first requirement becomes testable,
   and the audit can fail a row on the title alone.

---

## 12. Deliverables

| # | Deliverable | Where |
|---|---|---|
| 1 | this audit report | `AF-phase-eighteen.md` |
| 2 | 23 sources, original and returned side by side, 27 columns | `data/phase18-audit.csv` |
| 3 | the one-sided and two-sided table, cell and system | `data/phase18-statistics.csv` |
| 4 | deterministic lab, experiments 136 to 145 | `lab/phase18_lab.py` |
| 5 | the network tool, read-only on the register | `tools/audit_citations.py` |
| 6 | the reproduced counts | `data/phase18-results.csv` |
| 7 | checker coverage | `tools/check_unified_fractoid.py` |

**The answer to the question this phase was given:** the Phase Twelve register
is traceable for its twelve DOI rows and not for the other eleven. Fifteen of
twenty-three sources stand. The failures are wrong objects and wrong editions,
not wrong DOIs. The match score does not detect them; the type and the title do;
and the register does not record the title. **The register needs an identifier
per row before it needs another framework.**
