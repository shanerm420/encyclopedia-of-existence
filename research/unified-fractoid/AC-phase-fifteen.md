# Phase Fifteen — Independent Evidence and Predictive Validation

**Status:** complete. The Phase Fourteen rules are frozen and applied again
through a second scoring channel. That channel agrees on **5 of 6** verdicts
and **69 of 72** function cells. It is a **procedural simulation, not a
second person**. Prospective evidence exists in **2 of 6** systems. The one
integrated win that survives is the hare–lynx reconstruction gain.

**Class of this record:** the agreement counts are `TESTED`. The provenance
counts are `TESTED`. The answer is `INFERENCE`. Inter-rater reliability is
`QUESTION`, and it stays open.

---

## 1. What this phase can and cannot do

The directive asks for an independent evaluator. No second person is
available to this project. So the phase does the two honest things:

1. It builds a **second scoring channel** that reads an evidence record and
   applies the Phase Fourteen rules mechanically. It never sees the Phase
   Fourteen scores.
2. It labels the result correctly: **a procedural simulation**. It measures
   whether the *rules* reproduce the verdicts, not whether two people agree.

The difference matters. A mechanical channel removes one kind of noise
(channel fatigue, order effects) and adds another (a fixed rule cannot weigh
an ambiguous case). It cannot measure human disagreement.

The Phase Fourteen rules are frozen in `data/phase15-freeze.csv`: seven rules,
seven guard phrases present, **0 changed**.

---

## 2. The second channel

`data/phase15-evidence.csv` records, for each of the 18 rows, four checklist
items and three typed judgments:

| Field | Values | How it becomes a score |
|---|---|---|
| constituents, relationships, levels, boundaries | yes or no | coverage: 4 yes is 2; 2 or 3 is 1; 0 or 1 is 0 |
| mechanism type | chain, calculation, rule, none | 2, 1, 1, 0 |
| prediction kind | prospective, out_of_sample, retrospective, none | 2, 2, 1, 0 |
| reconstruction | test, route, none, unknown | 2, 1, 0, unknown |

The typing is fixed before the scores are read. The channel then applies the
Phase Fourteen decision rule without change.

`data/phase15-simulation.csv` holds the result.

| Measure | Value |
|---|---|
| Function cells compared | 72 |
| Cells that agree | **69** |
| Agreement rate | 0.958 |
| Systems whose verdict agrees | **5 of 6** |
| Verdict agreement rate | 0.833 |
| Simulated wins | **1** |
| Simulated ties | 4 |
| Simulated indeterminate | 1 |

**The one disagreement is the water molecule.** The channel types the
integrated reading's mechanism as a *calculation* (a first-principles
electronic-structure result that reproduces the known angle), not as an
*operation chain*. A calculation scores 1; an operation chain scores 2. That
one point removes the water win and makes it a tie.

This is a real definitional question, not a coding error: **does a
first-principles calculation count as a mechanism?** Phase Fourteen said yes.
The strict reading says no: a calculation reproduces the outcome; a mechanism
narrates the operations that produce it. The two criteria are close, and this
is the only place in the set where they separate.

So the honest report is: the verdicts are **mostly** channel-independent, and
the one exception is the least stable case in the programme. Water has now
had four different verdicts in four phases: contested integrated win,
constituent win, minimal integrated win, tie.

---

## 3. Prediction provenance

`data/phase15-predictions.csv` records eight predictions with a cutoff, the
assumptions, the expected result and the validation data.

| Kind | Rows | What it means |
|---|---|---|
| Prospective | **3** | stated before the observation |
| Out-of-sample | **2** | tested on data not used to build the reading |
| Retrospective | **2** | reproduces a known value |
| Identity | **1** | a theorem, not a prediction |

**Only 3 of 8 are prospective, and they sit in 2 of the 6 systems** (the
hydrogen spectrum and the solar neutrino flux). Five rows have some form of
independence. Two are retrospective, and one is not a prediction at all.

The cases:

- **Hydrogen.** The Rydberg formula predicted lines beyond the four Balmer
  had fitted. The Lyman series was then measured. Error 1.2e-5. This is a
  genuine prospective test — of the physics, not of the architecture.
- **The Sun.** The standard solar model predicted the neutrino flux. The
  chlorine experiment measured about a third of it in 1968. The disagreement
  stood for 30 years and was resolved by neutrino oscillation, not by
  adjusting the Sun. This is the strongest predictive evidence in the set,
  and it is a **disagreement** that validated the framework.
- **Water.** VSEPR predicts that an AX2E2 molecule is bent. H2S at 92.1
  degrees and H2Se at 90.6 degrees were not used to build the water reading.
  Out-of-sample, but the rule was fitted to water itself.
- **Glycolysis.** The PFK block is a real out-of-sample prediction. It is the
  strongest evidence for the pathway, and it is not numerical.
- **Hare–lynx.** The lag is fitted to the same record. Retrospective.
- **RSA.** Correctness is a theorem. There is no prediction to test. The
  security claim is an assumption, not a result.

The pattern is clear: **the project's predictive evidence is thin and uneven.**
Two systems carry almost all of it.

---

## 4. The six systems, reassessed

`data/phase15-assessment.csv`.

| System | Phase Fourteen | Simulated | Best supported | Stability |
|---|---|---|---|---|
| hydrogen atom | tie | tie | tie | stable |
| water molecule | win, minimal | **tie** | tie | **unstable** |
| glycolysis | tie | tie | tie | stable |
| RSA | tie | tie | tie | stable |
| hare and lynx | win, minimal | win | cross-level, minimal | winner stable, strength unstable |
| the Sun | indeterminate | indeterminate | indeterminate | stable |

Four systems are stable. One is stable in winner but not in strength. One is
unstable in verdict.

**The one surviving integrated win is hare–lynx**, on reconstruction: the
interaction lets the cycle be rebuilt; the rates alone do not. That is the
kind of gain the repair was built to detect, and it is a modest one.

**Nothing here is a manufactured win.** The rubric reports 4 ties and 1
indeterminate, and the owner's principle holds: the framework is allowed to
say a simpler explanation is better, and it does so in most of the set.

---

## 5. T7: the missing constraint is energy balance

`data/phase15-t7.csv` and experiment 107.

| Profile | T_c | Fraction of the reference |
|---|---|---|
| uniform | 1.147e7 K | 0.73 |
| n = 1 | 9.563e6 K | 0.61 |
| n = 2 | 9.945e6 K | 0.63 |
| n = 3 | 1.082e7 K | 0.69 |
| reference | 1.570e7 K | 1.00 |

The family spans only **1.20x**. The gap to the reference is **1.37x**. So
**no monotonic density profile in this family closes the gap**, and the more
concentrated profiles are not even monotonic in T_c.

The mean molecular weight makes it worse: with the physical value 0.6, the
best profile gives 6.88e6 K, a factor of 2.3 low.

**The missing structure is the energy balance, not the density profile.**
Hydrostatic equilibrium fixes the pressure. The ideal gas law turns pressure
and density into a temperature. Neither says how hot the centre must be. The
central temperature is set by the requirement that the pp chain at that
temperature produces the observed luminosity through the observed radius.
That is a second constraint, and the profile family does not contain it.

**No parameter was tuned.** The conclusion is structural: T7 needs an
energy-generation and transport model. A density profile is not one, and
matching the reference by choosing a profile would be fitting, not
reconstruction.

---

## 6. T8: a provenance correction

`data/phase15-t8.csv` and experiments 108 and 111.

| Source | Size | Effect on the lifetime |
|---|---|---|
| Fuel fraction 0.07 to 0.13 | ±30% | **7.25 to 13.47 Gyr** |
| Solar luminosity | 0.3% | 0.03 Gyr |
| Solar mass | 0.01% | 0.001 Gyr |
| Fusion efficiency | about 2% | 2% |
| Numerical | none (closed form) | 0 |

The fuel fraction **dominates**. The input and numerical uncertainties are
negligible by comparison.

**And the 3.6 per cent is not an independent check.** Phase Twelve computed
`|10.36 - 10| / 10`, where 10 Gyr is a round number from the same kind of
estimate. Phase Thirteen's record called it "3.6 per cent to the age", which
is a mislabel: the age is 4.6 Gyr, not 10. The comparison is against a
convention, not a measurement.

So T8 has **no independent validation**. It is a correct identity with one
assumed input, and its agreement is a consequence of that input.

This is a provenance correction of the same kind as Phase Thirteen's 24 to 23
and Phase Fourteen's clear wins to minimal. It is recorded, not hidden.

---

## 7. The one-point threshold

`data/phase15-threshold.csv`, experiment 109. The Phase Fourteen threshold is
frozen at one point. This study is separate.

| Threshold | Rule | Phase Fourteen wins | Simulated wins |
|---|---|---|---|
| **One point** | a gain of 1 on a gain function | **2** | **1** |
| Two points | a gain of 2, or a gain on two functions | 0 | 0 |
| Capability | the simpler reading must score 0 on that function | 0 | 0 |

**The wins exist only at the one-point threshold, which is the smallest gain
the 0-to-2 scale can express.** Under either stricter threshold there are no
integrated wins at all.

That does not make the one-point rule wrong. It makes it **provisional**: it
is a design choice, not a measured threshold. The capability threshold is the
most defensible alternative, because "the simpler reading cannot do this at
all" is a qualitative difference, and it is the difference the project cares
about. But it gives zero wins, and adopting it because it gives zero would be
as bad as adopting one because it gives two.

The honest statement: **the result is threshold-dependent, and the threshold
is not yet justified by evidence.**

---

## 8. The answer to the final question

*Can the repaired framework demonstrate independently reproducible
explanatory gain against evidence that was not used to construct the
explanation?*

**No, not yet.** The reasons are specific:

- **The independence is procedural, not human.** One channel, one author. It
  agrees on 5 of 6 verdicts, and that is a check on the rules, not on
  reproducibility.
- **Prospective evidence exists in 2 of 6 systems.** Two systems carry almost
  all of the predictive weight.
- **The one surviving integrated win is one point on one function**, and it
  disappears under either stricter threshold.
- **The other candidate win is definition-dependent.** Water turns on whether
  a calculation counts as a mechanism.
- **T7 has no second route**, and T8 has no independent validation at all.

**What the framework can do now**, and this is the real gain of the phase:

- It can conclude that a simpler explanation is better. It does so in 4 of 6
  systems.
- It can report an indeterminate result instead of naming a winner. It does
  so for the Sun.
- It can lose its own earlier claims: Phase Twelve's 2 clear integrated wins
  became 0 clear wins, and then 1 minimal win that depends on a threshold.
- It can record a provenance error against itself. T8's 3.6 per cent is not a
  measurement, and the record now says so.

That is what a working evaluation method looks like at this stage. It is not
yet a demonstration of independent explanatory gain.

---

## 9. Limits

- **No second person.** The phase cannot claim inter-rater reliability, and
  does not.
- **The simulation is coarse.** Four checklist items and three typed
  judgments. A second person would disagree more, and in places this scheme
  cannot see.
- **The water verdict is definitional.** One cell decides it.
- **The threshold is provisional.** One point is a design choice.
- **Predictive evidence is thin.** 3 prospective rows, 2 systems.
- **T7 and T8 remain the weak tests.** One has no energy balance, one has no
  independent reference.
- **Six systems.** No wider population.

---

## 10. Preservation

- Phase Twelve, Thirteen and Fourteen records are unchanged.
- The Phase Fourteen rules are frozen with 7 guards and 0 changes.
- T7's uniform-case result is preserved: 1.147e7 K against an analytic
  1.148e7 K, 0.03%.
- T8's sensitivity is preserved and now labelled by source.
- Framework A, Framework B, the six slots and the typed architecture are
  untouched.
- No commit, no push.

---

## 11. Registers

- **Concepts** `C-249` to `C-260`, twelve: procedural simulation, second
  channel, out-of-sample prediction, capability threshold, degree gain,
  evidence channel, prediction register, energy-balance constraint,
  uncertainty decomposition, provisional threshold, function agreement,
  verdict agreement. The register holds **260** concepts.
- **Questions** `Q-163` to `Q-172`, ten.
- **Hypotheses** `UF-H121` to `UF-H130`, ten.
- **Agenda** experiments 103 to 112.

---

## 12. Completion

| Requirement | Where | Result |
|---|---|---|
| Freeze the rules | `phase15-freeze.csv` | 7 rules, 0 changed |
| Independent evaluation | `phase15-evidence.csv`, `-simulation` | procedural simulation, 5 of 6 verdicts |
| Agreement register | `phase15-assessment.csv` | 69 of 72 cells, 1 disagreement named |
| Prospective register | `phase15-predictions.csv` | 8 rows: 3 prospective, 2 out-of-sample |
| Six-system reassessment | `phase15-assessment.csv` | 4 ties, 1 minimal win, 1 indeterminate |
| T7 investigation | `phase15-t7.csv` | the gap is energy balance, 0 tuned |
| T8 decomposition | `phase15-t8.csv` | fuel fraction dominates; provenance corrected |
| Threshold study | `phase15-threshold.csv` | wins only at one point |
| Provenance | §3, §6 | prospective in 2 of 6 systems |
| Lab and checker | `lab/phase15_lab.py`, `tools/` | 10 experiments, 94 rows |

The method now loses its own claims cleanly. That is progress, and it is not
yet the demonstration the directive asks for.
