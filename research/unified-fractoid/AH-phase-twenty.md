# Phase Twenty — Independent Verification and Verdict Reconciliation

**Status:** complete, with one item deliberately unfinished. The last open row,
`S15`, is now identified from a scholarly index and an archive finding aid. The
four ISBN editions are verified against library and publisher records. The six
Phase Twelve verdicts are reproduced from the same scores, with **0 flips**.
**No independent reviewer has signed the three accepted differences**, so they
stay provisional and `Q-173` stays open.

The register now identifies **23 of 23 rows**: 19 mechanically confirmed, 4
adjudicated. It is not 23 verified readings. No full text was read.

**Class of this record:** the archive results, catalogue records, counts and
hashes are `TESTED`. Every decision is `INFERENCE`, made by the author. The
reproduction of Phase Fourteen is `TESTED` as arithmetic, not as an independent
re-score.

---

## 1. What was asked, and the standard fixed before the run

The owner set five priorities, and one limit: **do not add another statistical
hypothesis and do not expand the scope.**

1. Independent review before the three differences become permanent.
2. Archival resolution of `S15`.
3. Edition-level verification of the four ISBN records.
4. Re-score the Phase Twelve verdicts against the repaired packet, without
   changing the historical record.
5. Keep the 23-row Phase Eighteen audit as the immutable comparison baseline.

The standard was fixed before the search:

| Term | Meaning |
|---|---|
| identified | the cited item is named by a record whose title, author and details match |
| verified edition | a library or publisher record states the edition number for that ISBN |
| reproduced verdict | the Phase Fourteen totals recompute to the same winner from the same scores |
| independent review | a second person decides, with no access to the author's decision |
| provisional | decided by the author, not yet reviewed |

The tool did not run this phase. The evidence is eight archive or catalogue
pages, read on 2026-12-14, recorded with their URLs in
`data/phase20-archives.csv` and `data/phase20-editions.csv`.

---

## 2. The baseline, preserved

| Item | Value |
|---|---|
| `data/phase12-sources.csv` | 23 rows, sha256 `595ea389…6eb3ef4`, unchanged |
| `data/phase18-audit.csv` | 23 rows, sha256 `0967fc09…46fe28`, unchanged |
| Phase Eighteen | 15 of 23 stand |
| Phase Nineteen | 22 of 23 stand, `S15` open |
| Phase Nineteen decisions | 4, all author |

Nothing in the Phase Eighteen or Phase Nineteen tables was edited. The new
evidence is in new tables.

---

## 3. S15: the last row

`S15` is Volterra's 1926 memoir, cited as *Mem. R. Accad. Naz. Lincei* 2 (1926)
31-113. Phase Nineteen found no identifier and left it open.

Eight sources were tried. **One request was not measured**: the Library of
Congress timed out. Two queries returned no record, which is a **measured
negative**, not a failure. The Internet Archive returned one item, a podcast,
not the memoir. Four sources did the work:

| Source | What it establishes |
|---|---|
| OpenAlex `W7248120058` | Volterra, the exact title, volume 2, pages 31 to 113, year 1927 |
| zbMATH `2586915` | the same record, with the review's landing page |
| Liber Liber bibliography | the series, volume, year and pages, field by field |
| Lincei archive inventory | **Busta 108, item 513**: the manuscript, calculations and publication proofs, 1926 |

So the **work** is identified: title, author, volume and pages agree. The year
does not: the index says 1927, the register says 1926. The difference is one,
and it is recorded, not removed. The likely cause is that the index dates the
record by the 1927 reprint or by its own review year; the register cites the
1926 printing. **The 1926 printing still has no catalogue record.** What exists
is an archival locator for the manuscript, which is not a publication
identifier.

The decision is `accepted_index_year_offset`: the identifier names the work, the
volume and the pages match, and the year difference is documented. It is an
author decision and it is labelled as one.

**The register result:** 23 of 23 rows stand. **20 carry a standards-based
identifier** (16 DOI, 4 ISBN). **3 carry a database key** (OpenAlex twice, Open
Library once). The count of standing rows is not a count of verified readings.

---

## 4. Edition-level verification

Phase Nineteen recorded that no ISBN record states its edition number. That was
true of the ISBN resolver. It is not true of library catalogues.

| Row | ISBN | Edition stated | Year | Record |
|---|---|---|---|---|
| `S09` | 9781319114671 | Ninth edition | 2019 | Penn State, catkey 30277608 |
| `S10` | 9781319228002 | Eighth edition | 2021 | Macmillan Learning product record |
| `S23` | 9780815344322 | Sixth edition | 2015 | UW-Madison, catalog 9910223127702121 |
| `S17` | 9780813349107 | Second edition | 2015 | UW-Madison, catalog 9910223127702121 |

**Four of four editions are confirmed.** Three years agree exactly. The fourth,
`S23`, does not: UW-Madison gives 2015, Blackwell's gives 18 November 2014, and
the register says 2014. **The catalogues disagree with each other**, so the
offset is a catalogue difference, not an error the register can settle. The
register keeps 2014 and the difference stays visible.

This closes `Q-198` and most of `Q-195`: an ISBN identifies a work, and a
**library catalogue** identifies the edition. A resolver that returns only
title, author, year and publisher cannot do it.

---

## 5. The Phase Twelve verdicts, reconciled

`data/phase20-reconcile.csv`. Each system's sources are traced to the repaired
register, and the Phase Fourteen totals are recomputed from
`data/phase14-scores.csv`.

| System | Sources | Standing | Verdict | Totals | Flips |
|---|---|---|---|---|---|
| hydrogen atom | 4 | 4 | tie | 8, 5, 8 | no |
| water molecule | 4 | 4 | cross-level, minimal | 6, 7, 8 | no |
| glycolysis | 3 | 3 | tie | 7, 5, 7 | no |
| RSA | 3 | 3 | tie | 8, 5, 8 | no |
| hare and lynx | 4 | 4 | cross-level, minimal | 6, 5, 7 | no |
| the Sun | 5 | 5 | indeterminate | 6, 7, 6+? | no |

**All six verdicts reproduce. No verdict flips.** Every source behind every
system now stands, so no evidence row is withdrawn.

**This is a reproduction, not an independent re-score.** No score input contains
a citation identity: the four functions are coverage, mechanism, prediction and
reconstruction, and none of them reads a DOI, an ISBN or a title. The repair
therefore **cannot** move a verdict, and the test shows exactly that. It does not
show that a second person would score the systems the same way. That is `Q-173`.

One source is worth a note: `S15` is the only row that could have removed
support from a system, and in hare and lynx the model is also supported by
Lotka's `S14`. No verdict depends on `S15` alone. That is an inference from the
record, not a computation.

---

## 6. Independent review: prepared, not done

The three accepted differences are in `data/phase20-review.csv`: `S04`, `S22`
and `S23`. Each row has the question, the evidence, the author's decision, a
second route and **two blank fields** for a reviewer.

| Item | Value |
|---|---|
| review items | 3 |
| reviewer fields blank | 6 of 6 |
| independent decisions | **0** |
| second route agrees | 3 of 3 |

The second route is a rule written from the decision types: title and author
agree, one field differs, and the identifier kind decides the label. It returns
the same three decisions. **It is written by the same author**, so it is a
consistency check on the record, not evidence of independence. It shows the
decisions follow from stated rules; it does not show the rules are right.

So the three differences stay **provisional**. `Q-173` remains outstanding.

---

## 7. The five layers after the last row

| Layer | Phase Nineteen | Phase Twenty |
|---|---|---|
| transport | 22 retrieved, 1 not attempted | **23 retrieved** |
| identification | 22 same or related, 1 not identified | **23 same or related** |
| metadata agreement | 19 agree, 3 differ | **19 agree, 4 differ** |
| adjudication | 4 decisions, 0 independent | 4 decisions, 0 independent |
| statistical inference | 0 new tests | 0 new tests |

The new row adds one distinction to the rule, and it is the distinction this
phase was built to test: **identifying a work is not identifying a printing, a
version or an edition.** `S15` is the work with a 1927 index year; `S23` is the
sixth edition with two catalogue years; `S17` is the second edition and not the
2018 reissue; `S04` is the database and not one of its versions.

The five layers did not need a sixth column. The new distinction fits inside
identification, with the printing or version recorded beside it.

---

## 8. What this does not establish

- **No independent reviewer.** Three decisions await one. `Q-173` is open.
- **No full text was read.** Every row is metadata, catalogue or archive
  metadata. Identification is not comprehension.
- **No catalogue record of the 1926 printing.** The archive locator is for the
  manuscript, not the printed memoir.
- **One request was not measured.** The Library of Congress timed out. A query
  that returns no record is a measured negative and is counted as one.
- **No independent re-score.** The Phase Twelve verdicts were reproduced from
  the author's own scores.
- **No new statistical claim.** 0 new p-values, 0 new hypotheses.
- **No concept and no dimension.** The register stays at 272.

---

## 9. Continuity

| Item | Status |
|---|---|
| Phase Sixteen freeze | 11 of 11 guards, 0 changed |
| blind package | 7 included, 6 excluded |
| `Q-173` | **outstanding** |
| concepts | 272, unchanged |
| dimensions | 0 added |
| Phase Eighteen baseline | unchanged, hash recorded |
| `R7` | still flagged, still not accepted |

---

## 10. What would change the answer

- A reviewer rejects one of the three differences. The row would move from
  accepted to disputed, and the standing count would fall.
- A catalogue record of the 1926 Lincei volume is found. Then `S15` would carry
  a publication record, and the archival locator would become a second source.
- A second scorer reproduces the Phase Fourteen totals differently. Then the
  reconciliation would be a re-score, and the flips would be counted.
- A copy of the Alberts sixth edition settles 2014 against 2015. Then the last
  catalogue difference closes.

---

## 11. Closure boundary

Phase Twenty is the **formal closure of the mechanical citation audit**. The
boundary is `data/phase20-closure.csv`, seven rows.

**Closed.** The register identifies 23 of 23 rows: 19 confirmed and 4
adjudicated, with 20 standards-based identifiers and 3 database keys. The Phase
Twelve register and the Phase Eighteen audit keep their hashes. No further
mechanical repair is planned without a new source.

**Open, and transferred to human verification.** Four items do not close here:

- the 1926 printing of `S15`, which has an archival locator and no catalogue
  record;
- the Alberts year, which the catalogues give as 2014 and 2015;
- the three accepted differences, which have six blank reviewer fields;
- the Phase Twelve verdicts, which are reproduced and not independently
  validated.

**Retained.** A measured negative is not the same as a request that failed. Two
queries returned no record; one returned an unrelated item; one request timed
out. A missing answer is not evidence of absence.

**No Phase Twenty-One is opened by this record.** The next phase needs a person
or an archive, not another table.

---

## 12. Deliverables

| # | Deliverable | Where |
|---|---|---|
| 1 | this record | `AH-phase-twenty.md` |
| 2 | eight archive and index sources for `S15` | `data/phase20-archives.csv` |
| 3 | four ISBN editions and their catalogue records | `data/phase20-editions.csv` |
| 4 | three review items with blank reviewer fields | `data/phase20-review.csv` |
| 5 | six systems, their sources and the reproduced verdicts | `data/phase20-reconcile.csv` |
| 6 | deterministic lab, experiments 157 to 166 | `lab/phase20_lab.py` |
| 7 | the reproduced counts | `data/phase20-results.csv` |
| 8 | the closure boundary, seven rows | `data/phase20-closure.csv` |
| 9 | checker coverage | `tools/check_unified_fractoid.py` |

**The answer to the question this phase was given:** the safeguards held. The
last row is identified, the editions are verified, and the verdicts do not move.
The one thing that did not happen is the one that needs a person: an independent
reviewer has not signed the three differences, so they remain provisional.
