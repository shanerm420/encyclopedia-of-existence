# Phase Seventeen — Scientific Evidence Integration, Research Infrastructure, and Independent Validation

**Status:** complete as **infrastructure**. No scientific claim is added. The
capability map, the crosswalk, the evidence classes, the provenance schema, the
sequence, the priorities and the limitations register exist and are machine
checkable. Two capabilities were **exercised**: Crossref metadata lookup and
deterministic local computation. Twenty were **not**.

**Class of this record:** the counts, the interval arithmetic, the citation
snapshot and the schema-fit measurement are `TESTED`. The crosswalk ceilings and
the capability assignments are `INFERENCE`. Nothing here is a result about
nature.

**What this phase refuses to do:** it does not claim that a tool was used when
it was only available, it does not treat a citation as support for a synthesis,
and it does not rewrite a Phase Twelve to Sixteen finding to fit new literature.

---

## 1. The problem this phase solves

The owner now has research tools in ChatGPT that this project does not have:
literature search, citation verification, field mapping, computational
chemistry, protein modelling, genomics, simulation and measured datasets. More
tools can produce more noise. Three failure modes appear immediately:

1. **Availability is read as evidence.** A tool that could find a paper is
   treated as if the paper had been found and had agreed.
2. **A model output is read as a measurement.** A docking score, a predicted
   structure or an ADMET number is quoted as a property of a substance.
3. **A citation is read as support.** A real paper is attached to a synthesis it
   does not contain, and the synthesis looks established.

Phase Seventeen builds the machinery that blocks all three. The machinery is the
deliverable. It does not add a concept, a dimension or a framework.

---

## 2. The freeze

`data/phase17-continuity.csv` holds **nine** preserved items, and the Phase
Sixteen freeze still reads **11 of 11 guards, 0 changed**. No canonical
architecture file was touched.

| Id | Item | Status |
|---|---|---|
| K01 | the eleven Phase Sixteen guards | frozen |
| K02 | the blind package: 7 included, 6 excluded | intact |
| K03 | water: record completeness, not the rule | settled |
| K04 | the six-kind prediction register | settled |
| K05 | solar neutrino: 0.34 and 1.008 | settled |
| K06 | T7: `f` = 0.47 against 1.14 | open hypothesis |
| K07 | T8: a factor of 2.27 | settled |
| K08 | gain not demonstrated: p = 0.25 | not demonstrated |
| K09 | `Q-173` | outstanding |

Each row names how it is preserved and what may change it. Eight of the nine say
`no` or name a test. Only T7, the gain question and `Q-173` remain open, and
each has a stated way to close.

**No historical record was edited.** The new work is in new files. That is the
only way to add a capability without making the past look as if it had the
capability all along.

---

## 3. The capability map

`data/phase17-capabilities.csv`. **Twenty-two** entries in seven groups. Each
carries: capability, domain, inputs, outputs, limitations, availability,
activation, whether it was exercised, the class of what it returns, what it
verifies, and the strongest evidence class a workflow with it can reach.

| Group | Entries | Available to | Activation |
|---|---|---|---|
| academic evidence (CoChat, Pendar, DOI lookup) | 8 | the owner through ChatGPT | OAuth |
| computational science (Rowan, Inductive, Proto) | 3 | the owner through ChatGPT | OAuth |
| biology (Biosimulant, Genomic Intelligence, Tamarind) | 3 | the owner through ChatGPT | OAuth |
| observational data | 1 | the owner through ChatGPT | OAuth |
| statistics | 1 | the owner through ChatGPT | OAuth |
| **Buddy local** | **3** | **this machine** | **none** |
| **requires setup** | **3** | **neither, yet** | **API key or install** |

**The environment probe.** `tools/probe_research_env.py` ran once and wrote
`data/phase17-env.csv`, fourteen rows. What it found:

- Python 3.12.3, CPython. Standard library only: no NumPy, no SciPy.
- No Lean, no Coq, no `pdftotext`. No GPU device.
- No wet laboratory, and none is possible here.
- DNS and HTTPS to `api.crossref.org`: working, status 200.

So the honest local capability is narrow: **deterministic computation and
bibliographic metadata**. The owner's ChatGPT capabilities are much wider, and
this record treats them as the owner's, not as this machine's.

**The three unable rows matter.** Rowan locally, AlphaFold weights and a
Biosimulant key are listed as `neither` with `api_key` or `install`. They are
not silently counted as available. A capability that needs a licence, a GPU or
a key is a different object from one that needs a click.

---

## 4. Availability is not use

The directive asks for four distinctions. This record enforces them with one
rule and one artifact check:

> A capability may be marked `exercised` only when an artifact in this
> repository was produced by it.

| State | Count | Meaning |
|---|---|---|
| available to the owner through ChatGPT | 16 | usable in his conversation, **not** used here |
| available to Buddy directly | 3 | usable here; 2 exercised |
| requires authentication or setup | 3 | not usable anywhere yet |
| **exercised in this phase** | **2** | Crossref lookup, deterministic computation |

The two exercised entries:

- **T17 Crossref metadata.** Ten citations resolved. The output is
  `data/phase17-doi.csv`, with a title, authors, container, year, type, match
  score, update flag and retrieval date for each.
- **T18 local computation.** The eighteen existing labs and this phase's lab.

The twenty unexercised entries are not failures. They are the honest state. A
register that marked them used would be worthless, because the register's only
job is to say what happened.

---

## 5. The crosswalk, and the ceiling

`data/phase17-crosswalk.csv`. **Twelve** research areas, all mapped. Each row
gives the actual question, the disciplines, the theories and terms to check
first, the method, the candidate capabilities, what would count as meaningful
evidence, the limitation, the best reachable class, and why that is the ceiling.

The ceiling is the important column. It is not an aspiration. It is the
strongest class the area can reach **with the capabilities listed**.

| Best class | Areas | Which |
|---|---|---|
| A | 2 | transcendent algebra (a negative finding), the 42-cell architecture (a negative search) |
| B | 1 | reconstruction of existence (a published ontology) |
| C | 4 | Generative Arithmetic, recursive algebra, four transformations, self-reference |
| D | 1 | energy, existential and DNA potential |
| E | 2 | Unified Fractoid, emergence and biological organisation |
| F | **0** | none |
| G | **0** | none |
| I | 1 | the thirteen principles |
| J | 1 | the Cosmic Cycle partition |

Three counts follow, and they are the phase's main analytical result:

- **Seven of twelve areas can reach class C or better.** They are formal or
  bibliographic questions, and the tools genuinely help.
- **Three can reach class D or E.** They need a published measurement, and the
  owner's dataset and modelling tools are the right instruments.
- **Two cannot exceed a project hypothesis or an open question.** The Cosmic
  Cycle partition and the thirteen principles have no external test. No tool
  changes that, because the obstacle is the claim, not the evidence.
- **Zero can reach class F or class G.** Class F needs a physical or biological
  experiment, and class G needs a separate evaluator. The project has neither,
  and no integration supplies one.

**No biological tool is mapped to a mathematical area.** The rule from the
directive is enforced by the mapping: `Genomic Intelligence`, `Tamarind` and
`Biosimulant` appear only on biological rows. `buddy-compute` appears wherever
arithmetic or enumeration helps, because that is what it does.

Two examples show the difference between a tool and a question:

- **Water** is class A as a measurement. The angle, the dipole and the
  vibrational modes are established. The framework's claim is about a
  *mechanism*, and no measurement of an angle can support that. The ceiling for
  the framework claim is lower than the ceiling for the molecule.
- **The Cosmic Cycle** is class J. A search that finds no published 6+7
  partition is weak evidence, and `13 = 6 + 7` is arithmetic. The honest entry
  says the partition is not testable and only its members are.

---

## 6. The ten evidence classes

`data/phase17-classes.csv`. A to J, one row each: definition, what it requires,
the project label it maps to, and **what it may never be reported as**.

| Code | Class | Project label | May never be reported as |
|---|---|---|---|
| A | established scientific result | `ESTABLISHED` | — |
| B | published model | `ESTABLISHED` for existence, `INFERENCE` for use | A |
| C | mathematical result | `ESTABLISHED` | E, F |
| D | computational result | `TESTED` | F, G |
| E | observational result | `ESTABLISHED` or `OBSERVATION` | F |
| F | experimental result | `ESTABLISHED` | — |
| G | independent verification | `TESTED` | — |
| H | project synthesis | `INFERENCE` or `PROPOSAL` | A, G |
| I | project hypothesis | `HYPOTHESIS` | A |
| J | open question | `QUESTION` | A, H, I |

**Twelve forbidden substitutions are encoded**, and the lab checks that a named
set of nine is present: `D→F`, `D→G`, `H→A`, `I→A`, `J→A`, `B→A`, `C→E`,
`C→F`, `E→F`.

Three rules are worth stating in words, because a table hides them:

1. **A computational prediction is never an experimental result.** A docking
   score for a ligand is class D. A measured binding constant is class F. They
   are different objects even when the numbers agree.
2. **A citation is never support for a synthesis.** The paper can be class A and
   the synthesis still be class H. The join between them is the claim under
   test, and no citation supplies a join.
3. **A passing internal checker is never external validation.** `1608 PASS` is
   class D about the code. It says nothing about nature and nothing about
   whether a person can reproduce the judgement.

**Class is not confidence.** A class A result can be quoted with low confidence
in a new domain; a class D result can be highly reproducible. The schema carries
confidence in a separate field so the two cannot be confused.

---

## 7. The provenance schema

`data/phase17-schema.csv`. **Twenty** fields, **sixteen required**, **four
conditional**. One row per field, with purpose, allowed values and a note.

The required set covers the whole chain: the question, the claim, the source and
its identifier and status, the passage, the method, the verification status, the
limitations, the class, the confidence, the affected concept and the effect on
the explanation. The optional set is what only some records need: assumptions,
input provenance, units, conflicting evidence.

Two design choices do the work:

- **`passage_or_data` is required.** A paraphrase is not a passage. This is the
  field that prevents "the paper supports X" without the sentence that does.
- **`effect_on_explanation` has `challenges` as a legal value.** A finding that
  contradicts a project claim has a place to go, and it is not a footnote.

**The retrofit measurement.** The schema was applied to the existing Phase
Sixteen solar table, which has six columns: `id`, `date`, `item`, `value`,
`kind`, `note`. The result:

| Fit | Count |
|---|---|
| direct | 1 |
| partial | 6 |
| absent | 13 |
| **required fields directly or partly available** | **3.0 of 16 (0.188)** |

So the schema is a **forward standard**. It does not fit the historical tables,
and that is a finding, not a defect: the existing records were built to answer
different questions. The correct response is a separate mapping pass for old
records, not a rewrite. Rewriting them would destroy the evidence that the
project changed its standard.

---

## 8. The research sequence

`data/phase17-sequence.csv`. **Ten** steps, each with a gate and the failure it
prevents. The order is the directive's, with the gates made explicit:

1. investigate what is known — *gate: a search log with negative results*
2. fix the question — *gate: one result could refute it*
3. retrieve and verify primary sources — *gate: identifier, date, status*
4. compare competing explanations — *gate: at least two alternatives*
5. formalise where appropriate — *gate: a stated system, or a written reason*
6. choose the method — *gate: error and domain stated before the run*
7. record inputs and outputs — *gate: complete before the result is read*
8. check independently — *gate: a second route, a party, or `not_possible`*
9. state limitations — *gate: one limitation and one open question*
10. only then file it in the Encyclopedia — *gate: class and effect assigned*

**The no-conclusion-first guard is mechanical.** Step 1's gate is a search log
that includes the queries that returned nothing. A log with only hits is
evidence of a search for support, not a search. Phase Seventeen does not yet
have a single research finding that went through all ten steps; the sequence is
the standard the next finding must meet.

**Step 8 is the one the project has already failed once.** Phase Fifteen's
second scoring channel was a procedure written by the same author. It was
labelled a simulation, not an independent check, and that label was correct.
The gate now says `not_possible` is a legal outcome. It is the honest one when
no second party exists.

---

## 9. Priorities: twenty benchmarks, three routes

`data/phase17-priorities.csv`. The directive's four groups, every named
benchmark, each with what published evidence can do, what can be calculated,
what needs an experiment, the capability, the best class and the blocker.

| Group | Benchmarks | Priority 1 |
|---|---|---|
| physical | 5 | 5 |
| biological | 5 | 4 |
| mathematical | 6 | 3 |
| large-scale | 4 | 0 |

**Twelve are priority 1.** The pattern is not accidental: the physical
benchmarks are priority 1 because the literature and the arithmetic are both
available; the mathematical ones are priority 1 where a finite check can settle
something; the biological ones are priority 1 for the literature but blocked at
class E by the absence of a laboratory.

**Nine of twenty have class E as their ceiling and six have class C.** Three
have class A, two class B. **No benchmark has class F**, for the same reason as
§5.

Three examples show how the routes differ:

- **Hydrogen.** Literature gives the exact spectrum (A). Calculation gives the
  Rydberg levels with a stated precision (C or D). No experiment is needed. The
  benchmark is settled and should not consume research time.
- **Protein structure.** Literature gives the PDB and AlphaFold (A for the
  method, E for a comparison). Calculation predicts a structure (D). An
  experiment needs a novel protein and a laboratory (F). The route stops at a
  comparison with a deposited structure, and the record must say that a
  predicted structure is not a measured one.
- **Cosmic Cycle.** No route reaches beyond J. The partition is an owner
  concept, and the tools cannot test it. This entry exists to stop a future
  phase from spending a week on it.

---

## 10. The DOI exercise

`tools/verify_doi.py` resolved **ten** seed citations through the Crossref REST
API. The seeds were chosen because the project already relies on them, not
because they were likely to succeed.

**Nine resolved to the cited work.** One did not:

| Id | Cited | Returned | Score |
|---|---|---|---|
| R7 | Shkuratov 1995, *Fractoids and photometry…*, Solar System Research 29 | Shkuratov et al. 1994, *Principle of Undulatory Invariance…*, Icarus | **39.3** |

The median score was **98.9**, and R7 sits at **0.40 of the median**. The other
nine run from 62.1 to 141.2. The tool did not fail: it returned its best
bibliographic match, and the record shows the title, the container, the year and
the score, so a reader can see the mismatch.

This is the most useful result in the phase, because it is the failure mode the
infrastructure exists to catch:

> A resolved DOI is a **metadata** event. It is not evidence that the cited work
> exists as described, and it is never evidence that the work supports a claim.

R7 is the project's own known case: the 1995 paper has **no DOI**, and the
record says so. A less careful pipeline would have attached the 1994 Icarus
paper to the 1995 citation and moved on. The low score is the only signal, and
it exists only because the tool was told to record it.

The snapshot is dated **2026-12-14**, carries `metadata only; full text not
read` on every row, and is checked for structure, not re-fetched. A checker that
needed the network would not be deterministic.

---

## 11. The statistical infrastructure, and an interval that would have lied

The owner's tool list includes effect sizes, confidence intervals and proportion
uncertainty. Those are the only capabilities whose *method* can be reproduced
here exactly, so this phase implements them and uses them on the project's own
Phase Sixteen data.

Computed values, all reproducible by `lab/phase17_lab.py`:

| Quantity | Value |
|---|---|
| positive cells | 2 of 15 |
| non-zero pairs | 2 |
| exact sign test, one-sided | **p = 0.25** |
| Clopper–Pearson 95 per cent, 2 of 15 | **0.017 to 0.405** |
| Wilson 95 per cent, 2 of 15 | **0.037 to 0.379** |
| wins with no losses for p < 0.05, **one-sided** | **5** |
| wins with no losses for p < 0.01 | 7 |
| pairs for 80 per cent power at a true rate of 0.8 | 7 |
| what the programme has | **2** |
| **the gap** | **3 positive cells, no negatives** |

**Correction (Phase Eighteen).** The five-win row is **one-sided**. Under a
**two-sided** exact test, five wins with no losses give p = 0.0625, and **six**
wins are needed. The gap quoted below is a one-sided gap of three; the two-sided
gap is **four**. The direction must be fixed before the run, and cells are not
independent: the fifteen cells come from six systems. `AF` §8.

**The trap.** Both intervals have an upper bound below 0.5. A careless reader
concludes: *the integrated reading is significantly worse than chance.* That
conclusion is **false**. The 13 zeros are ties, not losses. Treating them as
trials against a null of one half answers a question nobody asked. The gain
question is a sign test on the pairs that differ, and that test gives 0.25.

Both statements are arithmetically correct and only one is the finding. The lab
records the false reading explicitly, as `false_reading_detected`, so that the
next phase cannot rediscover it as a result. **A number without its null is not
a finding.** This is the same error as Phase Twelve's correlation of 0.86
between causal and predictive scores, and the same repair: name the comparison
before quoting the number.

**The gap of three is the useful output.** The project does not need a new
framework to demonstrate explanatory gain. It needs three more cells where the
integrated reading beats the best simpler reading, with no cell where it loses,
and each cell registered before it is scored. That is a concrete research
target, and it is reachable without a laboratory.

---

## 12. What the capabilities cannot do

`data/phase17-limitations.csv`, **thirteen** entries, each with what it affects,
a mitigation and a status. Two are mitigated; eleven are open.

The four that bound this phase:

1. **Metadata is not the full text.** Every crosswalk row depends on reading
   papers. The DOI exercise did not read one.
2. **A fuzzy match can return a different paper.** One of ten did. The match
   score and the returned title are now required fields.
3. **A model output is not a measurement.** Rowan, Inductive, Tamarind,
   Biosimulant and Genomic Intelligence all return class D. None returns class
   E or F.
4. **No independent human evaluator exists.** `Q-173` is unchanged. No tool in
   the register can close it, because the question is whether a *person* can
   reproduce the judgements, and a model is not a person.

The last one is the phase's boundary. Everything in §3 to §11 makes the
evidence packet better. None of it makes the packet independently judged.

---

## 13. Continuity, and what may not change

Phase Sixteen is preserved whole. The record now adds one rule that Phase
Sixteen did not have:

> New literature may not be used to re-score the blind package while an
> evaluation is in progress.

The reason is mechanical. If a paper arrives mid-evaluation and the author
changes a benchmark, the evaluator's form no longer matches the package. The
result would be uninterpretable. Corrections go to a new record with provenance,
and the package is versioned if it must change.

**`Q-173` stays outstanding.** The status is in the header of this record, in
`data/phase17-continuity.csv` and in `G-open-questions.md`. The checker looks for
all three. A future phase cannot quietly mark it done.

The four Phase Sixteen findings that a new tool might tempt someone to revise
are listed with the rule that protects them: water, the prediction register, the
solar ratios, T7 and T8. If new evidence changes one, the change is a **new
finding** with a class and a source. The old record keeps its date.

---

## 14. Framework separation

`data/phase17-crosswalk.csv` maps each area separately. Nothing merges.

| Construct | Phase Seventeen treatment |
|---|---|
| Unified Fractoid | one crosswalk row, class E ceiling |
| Generative Arithmetic | one row, class C ceiling, formalisation is a proposal |
| recursive algebra and algorithms | one row, class C |
| transcendent algebra and algorithms | one row, class A negative finding |
| Cosmic Cycle | one row, class J ceiling |
| the separate thirteen principles | one row, class I ceiling |
| the 42-cell architecture | one row, class A negative |
| the four transformations | one row, class C |
| the six explanatory slots | unchanged; appears as a comparator only |
| the typed architecture | unchanged; not extended |

**Zero new foundational dimensions. Zero new concepts in `data/concepts.csv`.**
The register stays at 272. This phase adds infrastructure records, which are not
Encyclopedia concepts, and the report says so instead of inflating the count.

That is a deliberate constraint. A phase about research quality that adds twelve
concepts has already failed its own test.

---

## 15. What would change the answer

The final question is whether the Encyclopedia can be informed by established
science, open to contradiction, computationally examinable and independently
assessable. This phase can answer three of the four clauses and not the fourth.

| Clause | Status | What would settle it |
|---|---|---|
| informed by established science | **partly** — the map and the classes exist, no finding has run the full sequence | one finding through all ten steps, with a source and a class |
| open to contradiction | **yes, structurally** — `challenges` is a required value, negative results are kept | a finding that contradicts a project claim and is recorded without softening |
| computationally examinable | **yes** — eighteen labs, 1608 checks, deterministic | a result a second person reproduces from the repository alone |
| independently assessable | **not yet** — `Q-173` | one completed form from a person who did not build the package |

The fourth clause is unchanged from Phase Sixteen and will stay unchanged until
a person does the work. The new tools make the package **better sourced**. They
do not make it **independently judged**.

Three falsifiers for this phase's own results:

- A capability marked `not exercised` is used in a later phase, and the register
  is not updated. That would make §3 wrong.
- A finding is filed with a class that the nine forbidden substitutions forbid.
  That would make §6 decorative.
- A new record cannot fill `passage_or_data`. That would make §7 a form nobody
  can complete.

---

## 16. Deliverables

| # | Deliverable | Where |
|---|---|---|
| 1 | Phase Seventeen report | this file |
| 2 | capability register, 22 entries | `data/phase17-capabilities.csv` |
| 3 | question crosswalk, 12 areas | `data/phase17-crosswalk.csv` |
| 4 | evidence classification, A to J | `data/phase17-classes.csv` |
| 5 | provenance schema, 20 fields | `data/phase17-schema.csv` |
| 6 | research sequence, 10 steps | `data/phase17-sequence.csv` |
| 7 | priorities and benchmark-to-method map, 20 rows | `data/phase17-priorities.csv` |
| 8 | limitations and dependencies, 13 rows | `data/phase17-limitations.csv` |
| 9 | Phase Sixteen continuity and `Q-173` status, 9 rows | `data/phase17-continuity.csv` |
| 10 | deterministic lab and checker coverage | `lab/phase17_lab.py`, `tools/check_unified_fractoid.py` |

Supporting records: `data/phase17-citations.csv` (10 seeds),
`data/phase17-doi.csv` (the snapshot), `data/phase17-env.csv` (14 probes),
`data/phase17-results.csv` (the lab output), `tools/verify_doi.py`,
`tools/probe_research_env.py`.

**The answer to the final governing question, stated exactly:**

> The Encyclopedia can now be *tested* against established science in six of
> twelve areas without new capability, and in four more with a published
> measurement. It cannot be tested in two, because the claims are not testable.
> It cannot be *independently assessed* at all until a person completes `Q-173`.
> The infrastructure is auditable: every capability has an availability state,
> every finding has a class, every class has a forbidden substitution, and every
> source has a passage and a status. What the infrastructure cannot supply is the
> one thing the question asks for: someone else's judgement.

That is a smaller answer than a new framework, and it is the one the evidence
supports.
