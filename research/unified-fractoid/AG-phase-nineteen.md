# Phase Nineteen — Identifier and Title Remediation, and the Five Layers

**Status:** complete. The eleven Phase Twelve rows without a DOI were repaired
in a **new** table, never in the register. **Ten now carry an identifier and a
verified title**; one has neither. The same audit was run again over the
corrected records: **19 rows are mechanically confirmed, 3 are discrepant, 1 is
unresolved**, and after adjudication **22 of 23 rows stand**. In Phase Eighteen,
15 stood. The change is in the **records**, not in the works.

The durable result is not the count. It is the rule the owner asked for:
**transport, identification, metadata agreement, adjudication and statistical
inference are five different properties, and passing one never implies the
next.** The rule is now a table, a tool contract and a checker block.

**Class of this record:** the identifiers, titles, counts and hashes are
`TESTED`. Every decision is `INFERENCE`, made by the author, and labelled. This
phase adds no finding about nature.

---

## 1. What was asked, and the rule fixed before the run

The owner asked for five steps and one safeguard:

1. Preserve the 23-row Phase Eighteen audit as the **immutable baseline**.
2. Repair the 11 rows without a DOI.
3. Add independently verified **titles** and **persistent identifiers** where
   available.
4. **Re-run the same audit** against the corrected records.
5. Keep the original and corrected metadata **side by side**, and keep author
   adjudication **separate** from the mechanical result.
6. **Do not silently replace an edition** because the newer record is easier to
   identify.

The rules below were fixed before the lookups ran. They are written in the
docstring of `tools/remediate_citations.py`.

| Term | Values |
|---|---|
| `object_relation` | `same_object`, `related_object`, `wrong_object`, `not_identified` |
| `outcome` | `confirmed`, `discrepant`, `unresolved`, `not_measured` |
| `confirmed` | transport retrieved **and** title confirmed **and** author confirmed **and** year confirmed **and** no checked field conflicts |
| `discrepant` | a record was returned and at least one field differs |
| `unresolved` | no identifier exists, so no identification is possible |
| `not_measured` | the request failed. It is not a finding about the source |
| `adjudication` | the author's decision, in its own column, never in place of the outcome |

The registry hashes were checked at the start of the run. The tool **refuses to
run** if either the register or the Phase Eighteen baseline has changed.

---

## 2. The baseline, preserved

| Item | Value |
|---|---|
| `data/phase12-sources.csv` | 23 rows, sha256 `595ea389…6eb3ef4`, unchanged |
| `data/phase18-audit.csv` | 23 rows, sha256 `0967fc09…46fe28`, unchanged |
| Phase Eighteen outcome | 14 confirmed, 9 discrepant, 15 stand, 8 do not |
| Phase Eighteen wrong objects | 5, none caught by the score |

Nothing in the baseline was corrected in place. The repair is
`data/phase19-remediation.csv`, 11 rows, with `original_source` beside
`corrected_title` and the identifier. The audit itself is
`data/phase19-rerun.csv`, 23 rows.

---

## 3. The repair: ten identifiers, one refusal

Ten of the eleven rows now carry an identifier that a resolver returned for the
cited work:

| Kind | Rows | Identifiers |
|---|---|---|
| DOI | 4 | `S04`, `S07`, `S13`, `S22` |
| ISBN | 4 | `S09`, `S10`, `S23`, `S17` |
| OpenAlex work | 1 | `S12` |
| Open Library edition | 1 | `S14` |
| none | 1 | `S15` |

**Eight are standards-based persistent identifiers** (four DOI, four ISBN).
One is a stable scholarly index key and one is a stable library edition key;
both are recorded as such, not as DOIs.

**Titles.** Ten titles were added. They are the titles the resolver returned
for that identifier, recorded in `identifier_source`. No title was written from
memory.

**The refusal.** `S15`, Volterra's 1926 memoir, returned no record from
Crossref, Open Library or the AMS archive. It gets **no identifier and no
title**. It is left unresolved on purpose. An invented title would have made the
table look complete and made the audit wrong.

---

## 4. Edition identity is part of the audit

The owner's safeguard was tested by the data, and the data supports it.

**`S17` is the sharp case.** Phase Eighteen returned DOI `10.1201/9780429492563`
for Strogatz, with a year of 2018 against the cited second edition of 2015.
That DOI belongs to the **2018 CRC reissue**, not to the cited edition. The
2015 second edition has its own ISBN, `9780813349107`, and the Open Library
record gives Westview Press, 3 March 2015. The row is now identified by the
edition's own ISBN. **The edition was repaired, not replaced.**

**The ISBN records do not carry an edition field.** All four resolve to a
title, an author, a year and a publisher. **None states "9th edition" or "6th
edition".** So the edition number is an **author reading of the ISBN and the
year**, not a mechanical check. That is recorded in the table as
`edition_relation = unresolved_no_edition_field` on seven rows. It is not
hidden behind a "confirmed".

**`S23` keeps the register's year.** The ISBN resolves to the sixth edition of
Alberts, but the record gives 2015 where the register says 2014. The register's
year is kept, the year check is `partial`, and the offset of one is adjudicated.
The alternative — writing 2015 into the record because the catalogue says so —
would have replaced one edition's date with another printing's date.

| Edition relation | Rows |
|---|---|
| same edition, volume and pages agree | 2 (`S07`, `S12`) |
| edition field absent from the record | 7 |
| related object, not the cited text | 1 (`S22`) |
| no identifier | 1 (`S15`) |
| **editions silently replaced** | **0** |

---

## 5. The re-run

`data/phase19-rerun.csv`, 23 rows, one route per row:

| Outcome | Count |
|---|---|
| confirmed | **19** |
| discrepant | **3** |
| unresolved | **1** |
| not measured | **0** |

| After adjudication | Count |
|---|---|
| stands | **22 of 23** |
| does not stand | **1 of 23** |

The three differences, all decided by the author after the mechanical pass:

| Row | Mechanical result | Decision | Why |
|---|---|---|---|
| `S04` NIST database | year conflict | `accepted_version_year` | the DOI identifies the database; 2023 is the version consulted and 1999 is the first release |
| `S23` Alberts | year partial, offset of 1 | `accepted_edition_year_offset` | the ISBN identifies the sixth edition; 2015 is a printing or copyright offset |
| `S22` IAU resolution | author conflict, year partial | `accepted_as_publication_of_cited_item` | the DOI identifies the paper that publishes the resolution |

**Seven of the eight Phase Eighteen failures now stand.** `S04`, `S09`, `S10`,
`S12`, `S14`, `S17` and `S23` were **lookup failures, not source failures**.
The eighth, `S15`, has not been identified. That distinction is the practical
result of the phase: a record that failed a query was not a work that failed to
exist.

**The count is this register, not an error rate.** 22 of 23 is a statement about
the repaired Phase Twelve register. It is not the error rate of Crossref, Open
Library, OpenAlex, ISBN or the tool.

---

## 6. Identification is not agreement

The re-run separates the two, and each row shows it:

| Object relation | Rows |
|---|---|
| same object | **21** |
| related object | **1** (`S22`) |
| wrong object | **0** |
| not identified | **1** (`S15`) |

| Metadata agreement | Rows |
|---|---|
| all checked fields agree | **19** |
| a difference is documented | **3** |
| not measured | **1** |

**`S22` is the witness for the pair.** The identifier names the paper that
publishes IAU Resolution B3. The title confirms it. The object is **related**,
not the same: the register cites the resolution, the DOI names its publication.
Two fields differ and the row is not "confirmed". It still **stands**, because
the relation is stated.

**`S23` is the second witness.** The object is the same (ISBN, title, author),
and the year differs by one. Identification passes; metadata agreement does not.
No single "confidence" number would have shown either distinction.

**Title agreement is now testable on ten rows**, and it returned **0 conflicts**
and **10 confirmations**. The other thirteen rows carry `not_collected`: the
twelve DOI rows already identify themselves, and `S15` has no title. This phase
did not widen its scope to restate the DOI rows' titles.

---

## 7. The five layers, as a permanent rule

`data/phase19-layers.csv`, five rows, four forbidden implications.

| Layer | What it establishes | Pass rule | This phase | Cannot imply |
|---|---|---|---|---|
| Transport | data was retrieved | a request returned a record | 22 of 22 requested | identification |
| Identification | the object is the cited object | identifier or title names the work, and the type matches | 21 same, 1 related | metadata agreement |
| Metadata agreement | the fields agree | title, author, year and container are compared one by one | 19 full, 3 differ | adjudication |
| Adjudication | a person assessed each difference | a decision, a reason and an adjudicator | 4 decisions, all author | statistical inference |
| Statistical inference | the prespecified test supports a conclusion | direction and unit fixed before the run, dependence reported | 0 new tests | — |

**Each implication has a witness, and every witness is a real row:**

- transport passed and identification failed — the five wrong objects of Phase
  Eighteen, every one of them retrieved;
- identification passed and metadata failed — `S22`, where the DOI names the
  publication of the resolution and two fields conflict;
- metadata failed and adjudication was needed — `S23`, where the year offset is
  one;
- adjudication passed and inference did not follow — 22 sources stand and this
  phase adds **no p-value and no claim**.

**Where the rule lives.** It is not a paragraph only: the tool's docstring
fixes the five terms, the layer table fixes the pass rule and the witness, the
re-run carries one column per layer, and the checker asserts that the five rows
are distinct and that the four implications are present. A later phase that
tries to read a transport pass as an identification pass now contradicts a
table, a column and a check.

**This is the distinction worth protecting.** A retrieved record, an identified
object, an agreeing record, an adjudicated difference and a supported conclusion
are five different achievements. They were one number before Phase Eighteen.

---

## 8. The score has nowhere to stand

The re-run issues **22 identifier requests and produces 0 match scores**. An
identifier route returns one record; there is no candidate list to score. All
23 rows carry `match_score = not_applicable`.

| Item | Value |
|---|---|
| scores produced | **0** |
| identifiers checked | 22 |
| identified without a score | **22** |
| wrong objects | **0** |

This does not prove that a future route cannot fail. It shows that **the route
this phase uses cannot be fooled by a score, because it does not use one**. The
protection is the identifier plus the title, and the score is not part of it.

---

## 9. What was not done, and what is still open

- **The register was not edited.** `phase12-sources.csv` keeps its hash. The
  corrected metadata is a new table.
- **Phase Eighteen was not rewritten.** Its counts stand as the audit of the
  original register.
- **No new concept and no new dimension.** The register stays at 272.
- **No framework was merged.** A and B stay separate.
- **No independent adjudicator.** Four decisions are the author's. `Q-173`
  remains outstanding.
- **No full text was read.** Every row is metadata only. Identification is not
  comprehension.
- **No Phase Twelve verdict was re-scored.** The repaired packet has not been
  given to a reader, and the six-system results are unchanged.
- **`S15` is open.** It needs an archive, not a lookup.
- **The twelve DOI rows carry no stored title.** The corrected register tests
  ten titles, not twenty-three. That is a stated limit, not a completed repair.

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
| Phase Eighteen baseline | unchanged, hash recorded |
| Phase Eighteen statistics | unchanged, 0 new p-values |

The evidence packet is better: 22 of 23 rows now identify themselves. The
judgements are where they were. A better packet is not an evaluator.

---

## 11. What would change the answer

- One of the ten added identifiers is shown to name a different work. That
  would make a repair wrong, not the method.
- A second auditor rejects one of the three accepted differences. The
  decisions are listed one by one, so this is checkable.
- A resolver returns a record for `S15`. Then the last open row closes and the
  register reaches 23 of 23.
- An ISBN record is found that states its edition number. Then the edition
  reading becomes a mechanical check, and `Q-198` closes.

---

## 12. Deliverables

| # | Deliverable | Where |
|---|---|---|
| 1 | this record | `AG-phase-nineteen.md` |
| 2 | 11 repaired rows, original and corrected side by side | `data/phase19-remediation.csv` |
| 3 | the same audit over the corrected records, 23 rows | `data/phase19-rerun.csv` |
| 4 | the five layers, four forbidden implications | `data/phase19-layers.csv` |
| 5 | deterministic lab, experiments 146 to 156 | `lab/phase19_lab.py` |
| 6 | the network tool, read-only on both baselines | `tools/remediate_citations.py` |
| 7 | the reproduced counts | `data/phase19-results.csv` |
| 8 | checker coverage | `tools/check_unified_fractoid.py` |

**The answer to the question this phase was given:** the eleven DOI-less rows
can be repaired with an identifier and a title. Ten were. The repaired register
identifies 22 of 23 rows, and the last row needs an archive. The five layers
are now a rule of the programme, not a correction to one audit.
