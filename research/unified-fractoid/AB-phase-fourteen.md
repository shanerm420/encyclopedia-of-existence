# Phase Fourteen — Explanatory Discrimination and Scoring Repair

**Status:** complete. The rubric is rebuilt on four functions. The integrated
reading must now earn its extra level on mechanism, prediction or
reconstruction. A gain in coverage alone is a tie. The result on the six
benchmarks is **two minimal wins, three ties and one indeterminate**.

**Class of this record:** the rule is `PROPOSAL`, tested on the Phase Twelve
scores. The counts are `TESTED`. The verdicts are `INFERENCE`.

---

## 1. The one change that matters

Phase Thirteen found that in 3 of 6 systems the integrated reading and a
simpler reading had **identical scores**. The old rubric could not tell "adds
an explanatory level" from "adds a description".

The repair is one rule:

> **A reading earns its extra level only if it gains on mechanism, prediction
> or reconstruction. A gain in coverage alone is a tie.**

Coverage becomes a **gate**, not a reward. The reading must name at least as
much as the simpler one. It must not lose on any function. But naming more
parts, more relationships or more levels does not earn a level by itself.

That is the testable form of the owner's principle:

> an explanation should earn its additional complexity through additional
> explanatory power.

The rule is stated before the scores are computed. The lab applies it
mechanically. The result is not the one Phase Twelve gave.

---

## 2. The freeze

`data/phase14-freeze.csv` records eight preserved items. All eight guard
phrases are present. Nothing changed:

| Id | Item | Guard |
|---|---|---|
| F1 | Phase Twelve scores | `the Coulomb Hamiltonian gives the spectrum` |
| F2 | Phase Thirteen re-score | `mechanistic 1 to 2` |
| F3 | Phase Twelve winners | `3 of 6` |
| F4 | Tied comparisons | `identical` |
| F5 | Seven weighting scenarios | `no-structural` |
| F6 | Causal and predictive correlation | `0.86` |
| F7 | Six counterexamples | `the solar dynamo` |
| F8 | T2 correction | `A 27.38` |

The Phase Twelve and Thirteen records are not edited. The comparison reads
them. `data/phase14-comparison.csv` holds the three verdicts side by side.

---

## 3. The revised scoring architecture

`data/phase14-criteria.csv`. Four functions, each scored 0 to 2:

| Function | Question | Replaces |
|---|---|---|
| **Coverage** | Are the relevant constituents, relationships, levels and boundaries named? | structural |
| **Mechanism** | Are the operations named, and does the mechanism account for the observed behaviour? | mechanistic and causal |
| **Prediction** | Does the reading yield an expectation stated before the observation, or checked on independent data? | predictive |
| **Reconstruction** | Can the state be rebuilt from the inputs, constraints and transformations? | reconstruct |

Two things are **reported, not scored**:

- **States its uncertainty.** A quality of the claim.
- **Claims a whole-level property.** A property of the system.

Three criteria are **retired**:

| Retired | Why |
|---|---|
| Emergence | It scores the topic, not the explanation. A reading does not become a better explanation because its subject has emergent properties. |
| Uncertainty | It is a quality of the claim. It was giving the integrated reading a point for stating an error, which is honesty, not explanatory power. |
| Structural completeness | It counts items. Counting rewards length. It is now the coverage gate. |

This is the answer to "should complexity be a criterion, a penalty, a
constraint or a reporting dimension?" **A constraint and a reporting
dimension, not a weighted criterion** — and §7 tests all four.

---

## 4. Prediction is now defined by when it was stated

This is the second change, and it is the one that moves the verdicts.

- **2**: the expectation was stated before the observation, or is checked on
  data not used to build the reading.
- **1**: the expectation reproduces a value that was already known and was
  used to build the reading. Retrospective.
- **0**: no expectation.

Glycolysis shows why this matters. The pathway diagram gives the net yield of
two ATP. The yield was known before the diagram was drawn, and the diagram
was fitted to the pathway that produces it. That is a **derivation of a known
fact**, not a prospective prediction. It scores 1.

The solar model scores 2 for a different reason: it predicted the neutrino
flux before the flux was measured, and the first measurements disagreed with
it. That is a prospective test, and it is the strongest kind of prediction
evidence in the set.

---

## 5. Double-counting: from 1.00 to 0.09

`data/phase14-scores.csv` holds 18 rows. `experiment 97` computes the
correlations.

| Set | Criteria | Pairs | Pairs at or above 0.8 | Highest pair |
|---|---|---|---|---|
| Phase Twelve | 7 | 21 | 1 | causal and predictive, **1.00** |
| Phase Thirteen re-score | 7 | 21 | 1 | causal and predictive, 0.86 |
| Phase Fourteen | 4 | 6 | **0** | none above 0.43 |

**In the original scores, causal and predictive were perfectly correlated.**
They were not two measurements. They were one measurement counted twice. The
re-score moved it to 0.86. The repair separates them by definition: mechanism
asks **how** the system produces the behaviour; prediction asks **whether the
expectation came before the observation**. Mechanism and prediction now
correlate at **0.09**.

The six new pairs: coverage and mechanism 0.39, coverage and prediction
−0.27, coverage and reconstruction 0.27, mechanism and prediction 0.09,
mechanism and reconstruction 0.43, prediction and reconstruction 0.42. None
is above 0.43.

So the four functions are not independent, but no pair is redundant. That is
the standard the repair had to meet, and it meets it on this set.

---

## 6. Incremental explanatory gain

`data/phase14-gain.csv`. For each system, the integrated reading is compared
with the **best** simpler reading.

| System | Base | Gain: coverage | mechanism | prediction | reconstruction | Verdict |
|---|---|---|---|---|---|---|
| hydrogen atom | constituent | 0 | 0 | 0 | 0 | **tie** |
| water molecule | system | 0 | **+1** | 0 | 0 | **win, minimal** |
| glycolysis | constituent | 0 | 0 | 0 | 0 | **tie** |
| RSA | constituent | 0 | 0 | 0 | 0 | **tie** |
| hare and lynx | constituent | 0 | 0 | 0 | **+1** | **win, minimal** |
| the Sun | system | 0 | 0 | 0 | unknown | **indeterminate** |

- **Wins: 2.** Water gains a mechanism: the electronic structure explains why
  the angle is 104.48 degrees, where VSEPR states a rule. Hare–lynx gains
  reconstruction: the interaction lets the cycle be rebuilt; the rates alone
  do not.
- **Ties: 3.** Hydrogen, glycolysis and RSA. In each, the integrated reading
  adds a level and **no function value**.
- **Indeterminate: 1.** The Sun. The chain from the fusion rate to T_c sits
  inside the structure model, so the reconstruction credit cannot be checked.
  Phase Thirteen left this cell open; Phase Fourteen reports it as
  indeterminate rather than inventing a winner.
- **Clear wins: 0.**

Glycolysis is the important loss. Phase Twelve called it a **clear** win for
the integrated reading. Under the repaired rubric it is a tie, because its
prediction was retrospective. The clear win was an artefact of scoring a
derivation as a prediction.

---

## 7. Complexity: four treatments, two answers

`data/phase14-complexity.csv` and `data/phase14-treatment.csv`. Every
integrated reading adds one level and one assumption, and **no unsupported
assumption**. Four ways to treat that cost:

| Treatment | Rule | Integrated wins |
|---|---|---|
| T1 report only | the cost is reported, not used | **2** |
| T2 penalty | one point per added level subtracted from the gain | **0** |
| T3 constraint | a gain is blocked only if it adds an unsupported assumption | **2** |
| T4 weighted | parsimony is a fifth criterion, 2 for one level and 1 for two | **0** |

**The verdict depends on how complexity enters the rule.** The two minimal
wins survive T1 and T3. They do not survive T2 or T4.

I do not choose the treatment that gives the better result. I state which one
follows from the principle:

- **T2 double-counts.** A penalty subtracts the same level that limits the
  gain scale, on a coarse 0-to-2 rubric.
- **T4 makes parsimony a free-standing virtue.** A one-level reading would
  win by being short, which is the mirror of winning by being long.
- **T3 blocks only unjustified complexity.** It asks the right question: does
  the extra level rest on an assumption the evidence does not support?

So T3 is the proposal. Its cost is stated: it treats a one-point gain as
enough. On a 0-to-2 scale, one point is the smallest possible gain, and the
label says so: **minimal**, not clear.

---

## 8. The six adversarial cases

`data/phase14-adversarial.csv`. Six synthetic cases, one for each pattern
the directive names. The lab applies the rule without knowing the expected
answer.

| Case | Pattern | Verdict | Matches |
|---|---|---|---|
| A1 | detail adds no predictive value | loss | yes |
| A2 | simple reading covers and predicts | tie | yes |
| A3 | cross-level reveals a hidden mechanism | win | yes |
| A4 | causal but not predictive | win | yes |
| A5 | predictive without a mechanism | tie | yes |
| A6 | indistinguishable on the evidence | tie | yes |

**6 of 6 match.** The rubric favours the detailed reading in 2 of 6 cases
(A3, A4) and refuses it in 4. It does not prefer a style: a causal account
wins without prediction (A4), and a predictive account is not penalised for
lacking a mechanism (A5, a tie).

A2 is the case that matters. The detailed reading names more and scores
coverage 2 against 1. Under the old rubric that was a win. Under the repair
it is a **tie** — more complete, not more explanatory. That is the principle
in operational form.

---

## 9. Level-field repairs

`data/phase14-levelfield.csv`. The three Phase Thirteen cases are resolved.

| Case | Repair | Status |
|---|---|---|
| RSA resource scale | documented as a convention, with the unit (bits, steps) | documented convention |
| Hare–lynx aggregation | parthood is the governing relation; aggregation is recorded as the alternative | rule |
| Sun plasma base | the boundary is stated: protons, electrons and helium nuclei carry mass and energy; photons and neutrinos are carriers | rule |
| RSA composition | **none**. The item has inputs and operations, not parts | rule |

**Counts:** 23 determined by rule, 1 documented convention, **0
underspecified**, 24 usable. Composition values across the six:
constitution 2, parthood 2, operation sequence 1, **none 1**.

The field now has a value for an item with no parts. The closed list of six
composition relations becomes four governing values plus "none", with the
alternative recorded beside the governing one.

The limit is unchanged: one author applied the repaired rules. No second
reader has.

---

## 10. Verification: one negative result, one sensitivity

`data/phase14-verification.csv`.

**T7, the solar central temperature.** A family of density profiles was
integrated hydrostatically. The uniform case reproduces its analytic central
temperature to **0.03%** (1.147e7 against 1.148e7 K), so the code is right.
But the family spans only **9.56e6 to 1.15e7 K**, below the reference
1.57e7. It does **not** bracket the reference and does **not** corroborate
it.

That is a negative result and it is recorded as one. T7 remains the weakest
test. It needs a real stellar model, and a profile family is not one. Two
things are now clear: the virial route gives 7.7e6 (a mean temperature), the
uniform central route gives 1.15e7, and neither reaches 1.57e7 without
concentration. The missing factor is the structure, not the arithmetic.

**T8, the lifetime.** No second route. The formula is one identity with a
stated fuel fraction. The sensitivity is the useful part: a fraction of 0.07
gives 7.25 Gyr, 0.10 gives **10.36**, 0.13 gives 13.47. The 3.6% agreement
with the meteoritic age holds **only** at 0.10. The agreement is a
consequence of the assumption, not evidence for it.

So the verification count is 6 tests with a second route, 1 partial that
fails to corroborate (T7), 1 with no route (T8).

---

## 11. Historical comparison

`data/phase14-comparison.csv`.

| System | Phase Twelve | Phase Thirteen | Phase Fourteen |
|---|---|---|---|
| hydrogen atom | C ties, A wins | A | **tie** |
| water molecule | C, contested | B | **C, minimal** |
| glycolysis | **C, clear** | C | **tie** |
| RSA | C ties, A wins | A | **tie** |
| hare and lynx | **C, clear** | C | **C, minimal** |
| the Sun | B | B | **indeterminate** |

Read down the column. Phase Twelve found 2 clear integrated wins and 1
contested. Phase Fourteen finds **0 clear and 2 minimal**. The difference is
not a change of data. It is the removal of two sources of inflation:

1. **Emergence and uncertainty were scored as explanatory functions.** They
   gave the integrated reading points for its subject and for its honesty.
2. **Retrospective derivations counted as predictions.** Glycolysis and
   hare–lynx were "clear" partly on that basis.

The narrowing is the result. It is the same kind of correction as Phase
Thirteen's 24 of 24 to 23 of 24, and it points the same way: the framework's
claims get smaller when the test gets stricter.

---

## 12. The answer to the final question

*Can the Encyclopedia distinguish between describing a system more
completely and actually explaining that system better?*

**In form, yes. On this benchmark set, the distinction is zero in four of six
systems.**

- The rule **can** state the difference. A coverage-only gain is a tie
  (adversarial case A2). Detail without predictive value loses (A1). A
  mechanism gain wins (A3, A4).
- The rule **does** separate the double-counted criteria: 1.00 to 0.09.
- On the six systems, the integrated reading adds **no** function value in
  three, an unknown value in one, and **one point** in two.
- **No system shows a clear integrated advantage** under the repaired rule.

That is not a failure of the repair. It is the repair working. Phase Twelve's
"the integrated explanation wins 3 of 6" was too generous. The honest count
is **2 minimal, 3 ties, 1 indeterminate**.

The owner's principle is now a test, and the test is strict: **an explanation
earns its complexity only through a mechanism, a prospective prediction or a
reconstruction that the simpler reading cannot supply.**

---

## 13. Limits

- **One author, one score set.** No second rater. Every count is a
  within-evaluator result.
- **The rule is a proposal.** T3 is chosen by argument, not by evidence. T2
  and T4 give zero wins, and both are defensible.
- **The scale is coarse.** A 0-to-2 scale makes "one point" the smallest gain.
  A 0-to-3 or 0-to-5 scale would separate "a rule" from "a mechanism" better.
- **Six systems.** The discrimination test is on six cases, not a population.
- **The Sun is indeterminate.** One of six verdicts is not a verdict.
- **No new empirical work.** The scores are on the Phase Twelve reconstructions.
- **T7 and T8 are still weak.** One partial route that fails; one sensitivity.
- **No new dimension.** The repair is a rule change and a criteria change.

---

## 14. Preservation

- Phase Twelve and Phase Thirteen records are unchanged. The freeze has 8
  guards and 0 changes.
- The comparison reads the old files and writes new ones.
- Framework A (6+7), Framework B (13 principles), the six slots and the
  typed architecture are untouched.
- No commit, no push.

---

## 15. Registers

- **Concepts** `C-237` to `C-248`, twelve: explanatory function, coverage
  gate, incremental gain, prospective prediction, retrospective prediction,
  complexity cost vector, parsimony constraint, indeterminate verdict,
  minimal win, retired criterion, constituent boundary, profile family. The
  register holds **248** concepts.
- **Questions** `Q-153` to `Q-162`, ten.
- **Hypotheses** `UF-H111` to `UF-H120`, ten.
- **Agenda** experiments 93 to 102.

---

## 16. Completion

| Requirement | Where | Result |
|---|---|---|
| Preserve history | `phase14-freeze.csv` | 8 items, 0 changed |
| Separate the criteria | `phase14-criteria.csv` | 4 functions, 3 retired |
| Investigate double-counting | `experiment 97` | 1.00 to 0.09 |
| Test explanatory gain | `phase14-gain.csv` | 2 minimal, 3 ties, 1 indeterminate |
| Complexity and parsimony | `phase14-treatment.csv` | 4 treatments, 2 and 0 |
| Repair the level field | `phase14-levelfield.csv` | 23 rule, 1 documented, 0 underspecified |
| Adversarial tests | `phase14-adversarial.csv` | 6 of 6 |
| Independent checks | `phase14-verification.csv` | T7 partial and negative; T8 sensitivity |
| Historical comparison | `phase14-comparison.csv` | 0 clear wins |
| Lab and checker | `lab/phase14_lab.py`, `tools/` | 10 experiments, 116 rows |

The rubric now measures four things instead of seven. It no longer rewards
length, topic or honesty. It finds smaller integrated wins than before, and
it says so.
