# Phase Thirteen — Independent Replication and Adversarial Validation

**Status:** complete. The Phase Twelve baseline is frozen. Six systems are
reconstructed again, 78 coverage cells are re-assessed, 24 level-field
entries are re-assigned, 18 explanation rows are re-scored, the eight
numerical tests are re-computed by a second route where one exists, and six
counterexamples are recorded. Four Phase Twelve classifications are revised.

**Class of this record:** the procedure is `TESTED`. The results are
`TESTED` where a computation gives them and `INFERENCE` where a judgment
gives them. The answer to the final question is `INFERENCE`.

---

## 1. What this phase is, and what it is not

The directive asks for an **independent** replication. This phase cannot
supply one. The same author wrote Phase Twelve and Phase Thirteen. No second
person has used the architecture.

So this phase does the strongest thing that one author can do, and it says
what that is worth:

- It **freezes** the Phase Twelve record before the re-pass.
- It **re-derives** each part from a stated rule, not from the earlier
  cells. The coverage pass uses an audit rule written before the pass. The
  scoring pass is a fresh reading with a written reason for each change.
- It **re-computes** the eight tests by a second method where a second
  method exists.
- It **searches** for counterexamples instead of confirming the model.

The result is a **self-audit**, not a second rater. Its agreement rate is an
**upper bound** on the agreement a real second rater would reach. A second
evaluator would differ more, not less.

This limit is not a defect of the phase. It is the phase's main finding. The
architecture has a reproducible **procedure**. It does not yet have
demonstrated **inter-evaluator reliability**.

---

## 2. The freeze

`data/phase13-freeze.csv` records six frozen components and one guard
phrase for each:

| Id | Component | Guard | Changed |
|---|---|---|---|
| B1 | The Phase Twelve architecture | `frozen architecture` | no |
| B2 | The six benchmark systems | `six benchmarks` | no |
| B3 | The level-field rules | `R1 base` | no |
| B4 | The seven scoring criteria | `seven criteria` | no |
| B5 | The eight reconstruction tests | `There are eight` | no |
| B6 | The Phase Twelve conclusions | `3 of 6` | no |

All six guard phrases are present in `Z-phase-twelve.md`. No component
changed. The re-pass is recorded in new files. `Z-phase-twelve.md` was not
edited. The four revisions in §12 are recorded here and in
`phase13-revisions.csv`, so the Phase Twelve record keeps its own account and
the correction is not silent.

---

## 3. Independent reconstruction

`data/phase13-reconstruction.csv` holds the second pass. Each of the six
systems is described on the same thirteen headings, from the source facts,
with the source ids in a `basis` column. The pass did not copy the Phase
Twelve cells; the wording and the emphasis differ, and the differences are
named in a `divergence` column.

All 78 headings are non-empty. Three systems show a divergence: the water
molecule, RSA, and the Sun. The divergence is a **status** change, not a
missing fact:

| System | Heading | Phase Twelve | Phase Thirteen | Why |
|---|---|---|---|---|
| water molecule | emergent | partial | filled | the bent geometry and the dipole follow from the electronic structure |
| water molecule | cross_level | partial | filled | the chain electronic → geometry → bulk is stated at each step |
| RSA | emergent | partial | filled | correctness follows from Euler's theorem in one step |
| the Sun | cross_level | partial | filled | the chain rate → T_c → L is stated |

The audit rule was: **filled** if the record names the item and the
mechanism or the value that produces it; **partial** if the item is named
but the link is missing, contested or inside a model the reader cannot
check; **not applicable** if the heading has no referent.

Under that rule, Phase Twelve was too strict on **emergence**. It marked a
property partial when the property was *derived* rather than *strongly
emergent*. Those are two different questions. Coverage asks whether the
model accounts for the property. Strong emergence asks whether the property
could in principle be reduced. Phase Twelve mixed them. This is a real
methodological error, and §12 records the revision.

---

## 4. Coverage audit

`data/phase13-coverage.csv` holds 78 independent statuses.
`data/phase13-coverage-diff.csv` holds the disagreement register.

| Measure | Value |
|---|---|
| Cells compared | 78 |
| Agreement | 74 |
| Disagreement | 4 |
| Agreement rate | 0.949 |
| Upgrades (partial to filled) | 4 |
| Downgrades | 0 |

The Phase Thirteen pass alone gives **67 filled, 10 partial, 1 not
applicable**. Three of the four disagreements are accepted. One is kept open:
the Sun's cross-level chain, because the quantitative link from the fusion
rate to T_c sits inside the structure model.

So the **revised** count is **66 filled, 11 partial, 1 not applicable**.
Phase Twelve said 63, 14 and 1.

**Where the disagreement sits.** All four disagreements are in the two
weakest headings: emergence and cross-level interaction. The other eleven
headings agree in all six systems. This is the useful result: the coverage
method is stable on the parts that name facts, and unstable on the parts
that judge whether a link is complete.

**What it does not show.** Four disagreements in 78 cells look small. They
are not small for the two headings that matter most to the thesis, because
those headings are where the architecture makes its distinctive claim. A
0.949 overall rate hides a 0.667 agreement rate on emergence and
cross-level: 4 of the 12 cells changed, and all four changes were in those
two headings.

That sentence is the honest reading: **agreement is high on the inventory
and low on the integration.**

---

## 5. Level-field reproducibility

`data/phase13-levelfield.csv` re-assigns all 24 entries and gives each
convention a verdict.

| Measure | Value |
|---|---|
| Entries | 24 |
| Determined by the rules alone | 21 |
| Need a convention | 3 |
| Verdict: necessary | 1 |
| Verdict: avoidable | 1 |
| Verdict: underspecified | 1 |
| Reproduced with usable conventions | **23** |

The 21 rule-determined entries reproduce exactly. The three conventions do
not behave the same way:

- **Resource scale (RSA). Necessary.** A computational item has no physical
  scale. Without the convention the scale part is empty. No other rule
  choice fills it without dropping the part.
- **Aggregation (hare–lynx). Avoidable.** Parthood is admissible here: a
  population is a whole whose parts are organisms. The aggregation reading
  is more informative, but the rules cannot show it is the only one. A
  convention that could be replaced by a rule is avoidable.
- **Plasma base (the Sun). Underspecified.** The rule says "the plasma
  species the structure model takes as input". The model also takes photons
  and neutrinos. The rule does not say whether they count. Two readers can
  assign two different bases and both can cite the rule.

**The revision.** Phase Twelve claimed the field is determined for 24 of 24
with three conventions. The audit gives **23 of 24**. The Sun base is not a
convention that works; it is a gap in the rule. This is the smallest kind of
failure, and it is the kind that matters: a rule that two careful readers
apply differently is not a rule yet.

The field is a **provisional operational instrument**, as the owner said.
It is not a universal ontology.

---

## 6. Scoring replication

`data/phase13-scoring.csv` is the second reading. Each of the 18 rows is
scored again on the seven criteria. The four changes carry a written reason.

| Measure | Value |
|---|---|
| Rows | 18 |
| Cells compared | 126 |
| Cells changed | 4 |
| Cell agreement | 0.968 |
| Systems where the winner agrees | 5 of 6 |
| Systems where the winner differs | 1 — the water molecule |

**The water flip.** The second reading scores lone-pair repulsion as a
mechanism (2, not 1). The system reading then ties the cross-level reading
at 13, and the tie-break gives the win to the simpler reading. Phase Twelve
called water a contested win for the integrated reading. It is not stable.

**The finding that matters more than the flip.** In **3 of 6** systems the
winning reading and the runner-up have the **same seven scores**. The
vectors are identical:

- hydrogen atom: constituent and cross-level both 2, 2, 2, 2, 2, 1, 2;
- RSA: the same two rows, the same vector;
- water molecule: system and cross-level both 2, 2, 2, 2, 1, 2, 2.

An identical vector means the integrated reading **adds a level and adds no
score**. The rubric cannot separate "adds explanatory content" from "adds a
description". The tie-break decides, and the tie-break prefers the simpler
reading. So the result "the integrated reading does not automatically win"
is true, but for a sharper reason than Phase Twelve gave: **in half the
benchmarks the integrated reading is scored as if it were the simpler one.**

In the second pass the cross-level reading has a strict advantage in **2 of
6** systems (glycolysis and hare–lynx) and no advantage in 4.
Phase Twelve said 3 and 3. The revision is material.

---

## 7. Weights, breadth and the degenerate rubric

`data/phase13-weights.csv` gives seven weighting scenarios: equal,
mechanism, prediction, emergence, reconstruction, structural, and
no-structural.

| Scenario | Systems whose winner changes |
|---|---|
| equal | 0 (baseline) |
| mechanism (mechanistic and causal doubled) | 0 |
| prediction (predictive doubled) | 0 |
| emergence (emergent doubled) | 0 |
| reconstruction (reconstruct doubled) | 0 |
| structural (structural doubled) | 0 |
| no-structural (structural set to 0) | 0 |

**Zero changes in 42 system-scenario cells.** The naive reading is "the
verdicts are robust to weighting". That reading is wrong. The true reason is
§6: in three systems the top two rows are identical, and in the other three
the winner leads by at least 1 on a vector that every scenario scales the
same way. Weights cannot separate rows that are the same.

The **breadth test** is direct: setting structural completeness to zero
changes no winner. So the integrated reading is not winning because it names
more. It is not winning at all in four systems.

The **equivalent-standards test** is weaker than it looks. The re-score
changed both a system row and a cross-level row, so the two readings were
not favoured systematically. But one author made both changes. A real second
rater is still needed.

---

## 8. Reliability measures

`data/phase13-results.csv`, experiment 89.

| Measure | Value |
|---|---|
| Criterion pairs | 21 |
| Pairs with correlation at or above 0.8 | 1 |
| The pair | causal and predictive, r = 0.86 |
| Mean total, constituent | 10.50 |
| Mean total, system | 10.83 |
| Mean total, cross-level | 12.83 |
| Criteria at the ceiling, constituent | 2 of 7 |
| Criteria at the ceiling, system | 1 of 7 |
| Criteria at the ceiling, cross-level | 4 of 7 |
| Criteria where the cross-level mean is highest | 3 of 7 |

**Interpretation.** The seven criteria are not seven independent
measurements. Causal and predictive move together at r = 0.86, so the rubric
double-counts them. That is a design fault, and it favours any reading that
states mechanisms and outcomes together.

The halo test is **negative**: the cross-level mean is highest on only 3 of
7 criteria, not all 7. So the integrated reading is not simply scored higher
everywhere. It is scored higher on structure, mechanism and reconstruction,
and no higher on uncertainty.

The ceiling counts are the warning. The cross-level reading sits at the
maximum on 4 of 7 criteria. A rubric where the favoured reading is at the
ceiling on more than half the criteria cannot discriminate well. The scale
needs a 3 for "states its own error" or a penalty for missing it.

---

## 9. Verification by second routes

`data/phase13-verification.csv` re-computes the eight tests.

| Test | Second route | Result | Agreement |
|---|---|---|---|
| T1 Lyman-alpha | λ = hc/ΔE | 121.50 nm | agree, 5.3e-4 |
| T2 water constants | full inertia tensor | A 27.38, B 14.59, C 9.52 | agree, worst 2.5% |
| T3 glycolysis | count by enzyme step | 2 ATP | agree |
| T4 RSA | second key pair 11 × 13 | 42 → 81 → 42 | agree |
| T5 invariant drift | RK4 with a step four times coarser | 1.37e-9 | agree |
| T6 cycle period | peak-to-peak in the simulation | 9.710 yr | agree, 2.5% |
| T7 solar T_c | none | — | single route |
| T8 solar lifetime | none | — | single route |

**6 of 8** tests have a second computational route, and all six agree.

**T2 is the strongest of them.** One geometry gives all three rotational
constants: A 27.38 against 27.877, B 14.59 against 14.5092, C 9.52 against
9.2876. The worst error is 2.5 per cent. So the geometry is corroborated
three times, not once. This also revises the Phase Twelve reading of T2: a
single constant is weak evidence, three constants from one geometry are
strong evidence.

The two without a second route are the honest gaps:

- **T7** needs a stellar structure integration. The virial estimate is one
  route, and its factor of 2.04 is the size of the error a uniform-density
  assumption makes. That is a known limitation, not a check.
- **T8** is one identity with a stated fuel fraction. A second route needs a
  stellar evolution model.

**Classification of the evidence.** The eight tests are not one kind of
thing:

| Kind | Tests |
|---|---|
| Exact mathematical identity | T3, T4 |
| Derived numerical result | T1, T2, T5, T6, T7, T8 |
| Independent comparison with measurement | T1, T2, T6, T8 |
| Internal consistency check | T3, T4, T5 |
| Order-of-magnitude agreement | T7 |

An identity is not a prediction. A reconstruction is not a prediction. A
prediction is not a measurement. The project keeps these apart, and this
table is the audit of that separation.

---

## 10. Adversarial examination

`data/phase13-counterexamples.csv` holds six counterexamples, one for each
kind the directive names.

| Id | Kind | Case | Smallest fix | Changes |
|---|---|---|---|---|
| X1 | a system it cannot reconstruct | the solar dynamo | none; record the boundary | none |
| X2 | a relationship it misclassifies | RSA composition | allow "none" for an item with inputs, not parts | rule |
| X3 | an assignment that does not reproduce | the Sun base | name the species set | rule |
| X4 | an emergent property it cannot explain | hare–lynx stability | none; record it as unexplained | none |
| X5 | an integrated explanation that is worse | hydrogen | report cost next to score | none |
| X6 | a misleading verdict | water | report clear wins before the count | none |

**X2 is the sharpest.** The level field requires a composition relation for
every item. RSA has inputs, not parts. Calling the relation "implementation"
hides the mismatch. An algorithm is not implemented *in* its primes; it
operates *on* them. The field needs a value for "no composition", or it
forces a false description. This is a rule change, not a new dimension.

**X1 is the widest.** The solar dynamo is a real system with a self-exciting
field. It has no fixed inventory of constituents, no stable state, and no
base. The record cannot fill the first heading. The honest response is a
declared boundary, not a new category.

**X4 and X5** show the two ways a framework can overreach: by describing a
property and calling it explained, and by scoring a richer description as a
better explanation.

**No counterexample needs a new dimension.** Two need a rule change. Four
need a record, not a change. That is the answer to §7 of the directive, and
it is consistent with Phase Twelve.

---

## 11. Revised classifications

`data/phase13-revisions.csv`.

| Id | Phase Twelve said | Revised to | Severity |
|---|---|---|---|
| V1 | coverage 63 / 14 / 1 | **66 / 11 / 1** | material |
| V2 | the field is determined 24 of 24 | **23 of 24**; the Sun base is underspecified | material |
| V3 | the integrated explanation wins 3 of 6 | **3 of 6, of which 2 are clear**; lead with 2 | minor |
| V4 | water is a contested integrated win | **not stable**; the re-score gives it to the system reading | material |

The phase also records one error of method, not only of count: Phase Twelve
used "not strongly emergent" as a reason to write "partial" in the coverage
matrix. Coverage and strong emergence are different questions. That error
produced 3 of the 4 coverage disagreements.

---

## 12. The answer to the final question

The question is: *does the Encyclopedia provide a sufficiently precise and
reproducible architecture that independent evaluators can use it?*

**Answer: not yet demonstrated.** The architecture has a reproducible
procedure and a partly reproducible result. It does not yet have evidence
that independent evaluators reach the same result.

What replicates:

- The freeze and the guards: 6 of 6.
- The arithmetic and the identities: 6 of 8 tests have a second route, and
  all six agree.
- The level-field rules: 21 of 24 entries reproduce with no convention.
- The coverage inventory: 11 of 13 headings agree in all six systems.
- The winner of the explanatory comparison: 5 of 6 systems.

What does not replicate:

- The level-field conventions: 1 of 3 is underspecified, so 23 of 24, not
  24 of 24.
- The coverage of integration: 4 of 12 cells in emergence and cross-level
  changed, and every change was a disagreement between the two passes.
- The scoring: 4 of 126 cells changed, and 1 of 6 verdicts flipped. With one
  author, that is a lower bound.
- The distinctiveness of the integrated reading: in 3 of 6 systems it is
  scored exactly like a simpler reading.

The honest summary is a **split verdict**. The instrument is precise enough
for one trained reader to apply it twice and get the same answer on the
inventory. It is not yet precise enough to guarantee that two readers get the
same answer on the integration. The final question needs a second rater, and
the phase cannot supply one.

---

## 13. Boundaries and limits

- **One author.** The self-audit ceiling is the main limit. Every agreement
  rate in this record is an upper bound.
- **Judgment, not measurement.** The coverage statuses, the seven scores and
  the convention verdicts are judgments. The lab makes them explicit and
  reproducible; it does not make them true.
- **Six systems.** Breadth of application, not universal coverage.
- **The rubric is degenerate in half the cases.** Identical vectors mean the
  comparison cannot separate two readings there.
- **The criteria are not independent.** Causal and predictive correlate at
  0.86.
- **Two tests have no second route.** T7 and T8.
- **The tests are reconstructions.** None is a new prediction and none is a
  new experiment.
- **No new dimension was added.** One rule change and two wording changes
  are proposed.
- **The dynamo is outside the class.** That is a boundary, not a pass.

---

## 14. Preservation

- `Z-phase-twelve.md` keeps its results and its text. Four results are
  revised in this record, each with the reason. The Phase Twelve file is not
  rewritten.
- `Y-phase-eleven.md` and earlier records are unchanged.
- `phase12-*.csv` files are unchanged. The comparison reads them and does
  not rewrite them.
- Framework A (6+7), Framework B (13 principles), the six slots and the
  typed architecture stay separate. This phase touches none of them.
- No commit and no push.

---

## 15. Registers

- **Concepts** `C-225` to `C-236`, twelve: independent replication,
  evaluator agreement, self-audit ceiling, coverage disagreement, convention
  verdict, weighting scenario, identical score vector, criterion
  correlation, halo effect, second route, non-compositional item, reliability
  ceiling. The register holds **236** concepts.
- **Questions** `Q-143` to `Q-152`, ten.
- **Hypotheses** `UF-H101` to `UF-H110`, ten.
- **Agenda** experiments 83 to 92.

---

## 16. Completion

| Requirement | Where | Result |
|---|---|---|
| Freeze the baseline | `phase13-freeze.csv` | 6 components, 0 changed |
| Independent reconstruction | `phase13-reconstruction.csv` | 6 systems, 78 headings |
| Level-field reproducibility | `phase13-levelfield.csv` | 21 of 24 by rule, 23 of 24 usable |
| Coverage audit | `phase13-coverage.csv`, `-diff` | 74 of 78 agree, 4 registered |
| Scoring reliability | `phase13-scoring.csv` | 4 of 126 cells, 1 flip |
| Weight and breadth analysis | `phase13-weights.csv` | 7 scenarios, 0 changes, reason found |
| Reconstruction verification | `phase13-verification.csv` | 6 second routes, 6 agree |
| Adversarial register | `phase13-counterexamples.csv` | 6 kinds, 0 dimensions |
| Revised classifications | `phase13-revisions.csv` | 4 revisions |
| Limitations and questions | §13, `G-open-questions.md` | 10 questions |
| Lab and checker | `lab/phase13_lab.py`, `tools/` | 10 experiments, 151 rows |

The architecture is frozen. The procedure is reproducible. The result is
partly reproducible. The next test is a second rater, and it cannot be run
by this author.
