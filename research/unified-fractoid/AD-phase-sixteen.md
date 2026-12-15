# Phase Sixteen — Independent Adjudication and Explanatory Validation

**Status:** complete. The historical architecture is frozen. A **blind
evaluation package** exists and a person can use it. The water ambiguity is
resolved: the disagreement was about **record completeness, not the rule**. The
prediction register now has six kinds and a prospective protocol with **four
registered claims**. T7's answer changes: the missing structure is **the
structure factor, not energy balance**. Explanatory gain is **not demonstrated**
at any threshold, and the phase says so with a test rather than an opinion.

**Class of this record:** the freeze, the package counts, the register counts
and the sign test are `TESTED`. The classification and the water resolution are
`INFERENCE`. Independent human evaluation is `QUESTION`, and it stays open.

---

## 1. What this phase can and cannot do

The directive asks for a genuinely independent evaluation. No second person is
available to this project. Phase Fifteen met that problem by building a second
scoring channel and labelling it a procedural simulation. Phase Sixteen does
not repeat that. It does something narrower and more useful:

1. It **builds the package a person would need**, and it builds it blind: the
   scores, the winners, the comments and the conclusion are all excluded.
2. It **decides the one question that blocked the scoring** — whether a
   calculation is a mechanism — by finding the actual discriminating rule.
3. It **tests whether explanatory gain survives without a threshold**. It does
   not.
4. It **re-opens T7** and gets a different answer from Phase Fifteen's.

What it cannot do: it cannot supply the evaluator. The package is ready. The
evaluation is outstanding, and this record says so in the header and in §13.

`data/phase16-package.csv` lists **7 included items and 6 excluded items**. The
lab checks that every included file exists, that the package data files contain
**0 verdict tokens** and **0 score tokens**. The exclusion is mechanical, not a
promise.

---

## 2. The freeze

`data/phase16-freeze.csv` holds **eleven** preserved items, one for each result
that a new phase could quietly rewrite.

| Id | Item | Source | Guard |
|---|---|---|---|
| F1 | Phase Twelve scores | `Z` | the Coulomb model gives the spectrum exactly |
| F2 | Phase Thirteen re-score | `phase13-scoring.csv` | mechanistic 1 to 2 |
| F3 | Phase Fourteen four functions | `AB` | four functions, each scored 0 to 2 |
| F4 | Phase Fourteen coverage gate | `AB` | a gain in coverage alone is a tie |
| F5 | Phase Fourteen verdicts | `AB` | indeterminate: 1 |
| F6 | Phase Twelve reconstruction tests | `Z` | 3 exact, 3 pass, 2 order, 0 fail |
| F7 | Phase Fifteen simulated channel | `AC` | procedural simulation |
| F8 | Phase Fifteen prediction counts | `AC` | only 3 of 8 are prospective |
| F9 | Phase Fifteen T7 gap | `AC` | 1.37x |
| F10 | Phase Fifteen threshold result | `AC` | wins exist only at the one-point threshold |
| F11 | Phase Fifteen T8 provenance | `AC` | not an independent check |

**11 of 11 guards present, 0 changed.** No historical record was edited. The
freeze reads; it does not write.

---

## 3. The blind package

`package/` holds seven files:

| File | What it gives the evaluator |
|---|---|
| `README.md` | the order of work, the tie rule, the indeterminate rule |
| `rules.md` | four functions, the 0-to-2 anchors, the gain rule, and §7's mechanism rule |
| `benchmarks.csv` | six systems, three readings each, two sources each, the numerical check |
| `evidence.csv` | eighteen rows of what each reading **names**, as plain statements |
| `provenance.csv` | ten predictions with cutoff, expected value and observation. No kind |
| `inputs.csv` | sixteen constants, formulas and tolerances |
| `form.csv` | eighteen rows, four blank cells each |

Three design choices matter, and each one removes an anchor:

- **`evidence.csv` carries no typed judgments.** Phase Fifteen's evidence file
  held the author's `mechanism_type` and `prediction_kind`. Handing that to an
  evaluator would hand over half the scoring. The package gives the statements
  and lets the evaluator type them.
- **`provenance.csv` carries no kind column.** The evaluator classifies each of
  the ten predictions from its cutoff and its observation. The author's
  classification is excluded.
- **The verdict words are absent.** The lab scans the package data files for
  `win`, `tie`, `indeterminate`, `minimal` and `lose`: **0 found**. It scans
  for `score`: **0 found**. The tie and indeterminate rules are in `rules.md`,
  where they belong, because an evaluator who does not know they are allowed
  will never use them.

The package is honest about its own limit: it was built by the project that
produced the explanations, and `README.md` says so in advance.

**What it cannot guarantee.** A blind package does not make an evaluator
independent of the *science*. The six systems, the three readings and the
choice of sources are the project's. An evaluator who rebuilds the readings
differently is producing a different test, and that is a result the project
wants, not an error.

---

## 4. Seven terms on three axes

`data/phase16-classification.csv`. The question behind the water disagreement
was "is a calculation a mechanism?". That question is malformed. The seven
terms are not seven candidates for one slot. They divide into three kinds.

| Term | Kind | Names operations | Is a mechanism | Scores 2 |
|---|---|---|---|---|
| calculation | **activity** | sometimes | no | only if its intermediate quantities are physical |
| operation | **activity** | yes | no | no. It is a constituent |
| operation chain | **explanatory structure** | yes | **yes** | **yes** |
| mechanism | **explanatory structure** | yes | **yes** | **yes** |
| derivation | **activity** | in its steps | only if the steps are physical | only if it displays the operations |
| simulation | **activity** | no | inside the model | as a model result, not as evidence |
| prediction | **evidence** | no | no | no. It scores on the prediction function |

**Four activities, two explanatory structures, one evidence type.** Only two
terms are mechanisms: the operation chain and the mechanism itself. Everything
else is something a person *does* or something a person *has observed*.

The separating rule is not the kind of work. It is **what the record names**:

> A calculation or a derivation scores 2 on mechanism only when the quantities
> it names in its intermediate steps are physical state variables of the
> system. It scores 1 when it names only the output.

That rule is now in `package/rules.md`, so an evaluator applies it before
seeing any case. It was not added to restore a verdict; it was derived from the
seven-term table, and it decides against the original verdict in exactly one
place (§5) and for it in exactly one place.

**A simulation is the hard case.** It is an activity that produces evidence
about a mechanism inside a model. It is never the mechanism itself, and its
output is never independent evidence. That is the same distinction Phase
Fifteen made about its own second channel, applied one level down.

---

## 5. Water: the ambiguity was in the record, not the rule

`data/phase16-water.csv`. Water has now had **four** verdicts in four phases.
Phase Sixteen can say why.

| Stage | What the record names | Mechanism | Verdict |
|---|---|---|---|
| Phase Twelve | the electronic structure fixes the geometry | 1 | contested integrated win |
| Phase Thirteen | the same, re-scored | 1 | system reading wins |
| Phase Fourteen | the electronic structure explains 104.48 degrees | 2 | minimal integrated win |
| Phase Fifteen | the same record, read mechanically | 1 | tie |
| Phase Sixteen | the electron density and the potential-energy surface | 2 | minimal integrated win |

The two channels never disagreed about the rule. They read two different
records. Phase Fourteen's row says "the electronic structure explains why the
angle is 104.48 degrees" — that names an **output**. The mechanical channel
correctly scored that 1. Phase Sixteen's row names the **intermediate
quantities** — the density and the energy surface — and those are physical, so
the same rule gives 2.

So the water win is real **and conditional**: it depends on the reading naming
its operations. The frozen Phase Fourteen record does not name them, so under
that record the honest verdict is a tie. Both values stay in the record. The
rule is unchanged; the input to the rule is now specified.

**One cell still decides the system.** That is a property of a 0-to-2 scale on
a three-reading comparison, and it is why §11 refuses to lean on any single
verdict.

---

## 6. The revised prediction register

`data/phase16-predictions.csv`. Ten rows, **eleven fields** each: predicted
quantity, model and assumptions, cutoff, expected result, independent
observation, comparison method, tolerance, whether it succeeded, and its kind.

| Kind | Rows |
|---|---|
| prospective | **3** |
| out of sample | **2** |
| retrospective | 2 |
| theoretical result | 1 |
| unsuccessful | **1** |
| validation evidence unavailable | 1 |

The counts are the Phase Fifteen counts, with one row split. Phase Fifteen's
"the Sun" row is now two rows, because the electron-neutrino flux and the total
flux are different predictions with different outcomes: one failed at 0.34 of
its value, the other succeeded at 1.008 after 33 years. Splitting them is not
promotion; it is the only way to record that the same model was wrong and right
about two different quantities.

**Prospective evidence still sits in 2 of 6 systems** — the hydrogen atom and
the Sun. `Q5`, the phosphofructokinase block, stays **out of sample**, not
prospective, even though it was stated before its own experiment: the pathway
model was built on other experiments, so the test is out-of-sample for the
model. The Phase Fifteen label was the stricter one and it is kept.

**The tolerances are now explicit**, and two rows show why that matters. `Q1`
passes at 1.2e-5 against a stated 1e-4. `Q8` fails at 0.34 against a stated
1.0. A prediction with no stated tolerance cannot fail, and a test that cannot
fail is not a test.

---

## 7. The prospective protocol, and four registered claims

The directive asks whether new testable predictions can be derived without
changing the model after seeing the validation data. Four can.
`data/phase16-new-predictions.csv`, all with cutoff **2026-12-14**, all
**untested**.

| Id | Claim | Test |
|---|---|---|
| N1 | an integrated reading that adds only coverage scores a tie | apply the frozen rule to a seventh system chosen before scoring |
| N2 | a system with no physical scale has an empty scale part | apply the level field to an unused mathematical system |
| N3 | no system among the six needs a fifth function | score a seventh system and record any function it needs |
| N4 | mechanism and prediction stay below r = 0.5 on new data | score a new set and compute the six pairs |

**These are claims about the framework, not about nature.** That distinction is
the important part. A framework-level prediction is weaker than a physical
prediction, because the framework is the thing being tested and the project
chooses the test. It is still falsifiable: N1 dies on one case where a
coverage-only gain earns a level, and N3 dies on one case that needs a fifth
function.

The protocol is what makes them prospective rather than retrospective. Each row
carries a cutoff, a test chosen in advance, and an empty outcome. None may be
relabelled after the seventh system is scored.

---

## 8. The solar-neutrino record

`data/phase16-solar.csv`. Ten rows, five measurements, seven epochs.

The prediction: **7.6 SNU** in the chlorine experiment. The measurement:
**2.56 SNU**, a ratio of **0.34**. The deficit was confirmed in three
independent channels over thirty years — Kamiokande at 0.46, the gallium
experiments at about 0.54, Super-Kamiokande at 0.44.

What happened next is the part that is usually told wrong. In 2001 the SNO
neutral-current channel measured the **total** flux at **5.09e6 per cm² per s**
against a predicted **5.05e6** — a ratio of **1.008**. The Sun was producing
the right number of neutrinos. About two thirds of them were arriving as muon
and tau flavours, which the chlorine experiment could not see.

So the episode has three parts, and they must not be merged:

- **A prediction failure.** The electron-neutrino flux was predicted and it was
  wrong by a factor of three.
- **A measurement limitation, in part.** The chlorine experiment was sensitive
  only above 0.814 MeV, and the boron-8 flux it depended on had a factor-of-three
  uncertainty in the 1960s. That uncertainty did not explain the deficit; the
  gallium experiments later closed that door.
- **A later theoretical explanation.** Neutrino oscillation, which required new
  particle physics and left the solar model's energy generation intact.

Which assumptions held: the pp chain, the temperature profile, the fusion
cross-sections. Which failed: neutrinos are massless, and flavour is conserved.

**This is not a successful prediction and it is not presented as one.** Its
value is different and larger: it is the clearest case in the set where a
quantitative prediction failed, the failure was informative, and the resolution
was a **missing part of the physical explanation** rather than a repair to the
number. That is what a prediction is for. It is also why the total-flux row
`Q9` scores as a success and the electron-flux row `Q8` scores as a failure:
they are two claims, and only one of them earned its keep.

---

## 9. T7: the structure factor

`data/phase16-t7.csv`, experiment 120. Phase Fifteen concluded that the missing
structure was **energy balance**. This phase tests that conclusion by adding
energy balance, and the answer is different.

### 9.1 The scale

The central temperature is set, to within a factor of two, by gravity. Write
the virial temperature scale and a dimensionless structure factor `f`:

    T_v = G M mu m_u / (k R) = 2.295e7 K at mu = 1, and 1.377e7 K at mu = 0.6
    T_c = f T_v

The uniform model gives **f = 0.500**. The polytrope family gives 0.417 to
0.471. The reference value, 1.57e7 K, gives **f = 1.140**. So the family's best
member is **2.28 times** below the reference structure factor, and the gap is
in `f`, not in the arithmetic.

### 9.2 Energy balance, added

The pp rate is `epsilon = epsilon_0 rho X^2 T_6^4` near 15 million K. Two
quantities are needed and both are now stated:

- The **rate coefficient**, calibrated at the reference state: the standard
  solar model's centre produces about **278 W per m³** at 1.5e5 kg per m³, and
  the mean rate is `L/M = 1.92e-4 W/kg`. Their ratio is the reference burning
  integral, **Theta = 0.104**.
- The **model's burning integral**, from a Lane-Emden integration. The
  integrator reproduces the closed forms: `xi_1 = 3.1416` and `rho_c/rho_mean =
  3.290` at n = 1, against 3.2899 known; `rho_c/rho_mean = 54.18` at n = 3,
  against 54.18 known.

| Profile | T_c at mu 0.6 | f | rho_c/rho_mean | Theta | L/L_sun | f required |
|---|---|---|---|---|---|---|
| uniform | 6.882e6 | 0.500 | 1.00 | 0.111 | 0.0016 | **2.495** |
| n = 1 | 5.738e6 | 0.417 | 3.29 | 0.124 | 0.0029 | **1.801** |
| n = 2 | 5.967e6 | 0.433 | 11.40 | 0.124 | 0.0116 | **1.320** |
| n = 3 | 6.492e6 | 0.471 | 54.18 | 0.119 | 0.0740 | **0.904** |
| reference | 1.570e7 | **1.140** | about 106 | 0.104 | 1.000 | — |

The `f required` column asks: keeping this profile's shape, what structure
factor would be needed to produce the solar luminosity? The answer runs from
**0.904** to **2.495**, and the reference's 1.140 is inside that window.

### 9.3 The answer

Three statements, and the third is the one that changes Phase Fifteen.

1. **Energy balance does not repair the family.** The best member produces
   **7.4 per cent** of the solar luminosity, a shortfall of **13.5 times**, and
   that is with the generous fresh-composition `X = 0.7` rather than the core's
   0.34.
2. **The shortfall is in the temperature scale, not the burning profile.** The
   n = 3 profile's burning integral, 0.119, matches the reference's 0.104 to 14
   per cent. The profile shape is nearly right. `T_c` is low by a factor of
   2.4, and `T^4` turns that into 33 times less energy.
3. **So the missing structure is the structure factor `f`, and energy balance
   is the test that exposes it, not the term that supplies it.** Adding the
   energy equation to a family whose `f` is capped at 0.5 does not raise `f`:
   the cap comes from hydrostatic equilibrium plus the ideal gas law, and no
   density profile in the family escapes it.

**No parameter was tuned to the reference temperature.** `f` is an output of
the polytrope index. The rate coefficient was calibrated at the reference state
by construction, which makes the test a test of the *structure*, not of the
nuclear physics. The reference value was never an input to the model.

T7 remains open, and it now has a target instead of a complaint: **f must be
about 1.14, and the family reaches 0.47.**

---

## 10. T8: a sensitivity result, and the right comparison

`data/phase16-t8.csv`. Eight sources.

The fuel fraction runs the lifetime from **7.25 to 13.47 Gyr**, a factor 1.86.
The luminosity contributes 0.03 Gyr and the mass 0.001 Gyr. The numerical
contribution is zero, because the formula is closed. **The fuel fraction
dominates by two orders of magnitude.**

The correct comparison is not the 3.6 per cent. The model lifetime is 10.36
Gyr; the independent observation is the meteoritic age, **4.567 Gyr**; the
comparison is a factor of **2.27**. A main-sequence lifetime 2.27 times the
present age is consistent with a star 44 per cent of the way through its
hydrogen burning, which is an order-of-magnitude statement and not a
measurement.

So T8 stays where Phase Fifteen put it: **sensitivity analysis, not
independent validation.** The single most important input is the one with no
independent measurement.

---

## 11. Explanatory gain without a threshold

`data/phase16-robustness.csv`, experiment 122. Six systems against **seven**
rule variants, 42 cells.

| Variant | Integrated wins |
|---|---|
| V1 Phase Twelve, seven criteria | **3** |
| V2 Phase Thirteen re-score | 2 |
| V3 Phase Fourteen, one point | 2 |
| V4 two points | 0 |
| V5 capability rule | 0 |
| V6 procedural simulation | 1 |
| V7 Phase Sixteen record rule | 2 |

**The win count runs from 0 to 3, and no system keeps one verdict family across
all seven variants.** Water takes three, hare–lynx two, hydrogen two.

Then the threshold-free test. Take the gain on mechanism, prediction and
reconstruction against the best simpler reading: **15 cells** (the Sun cannot
be scored). Of those, **2 are positive, 0 are negative, and 13 are zero.** An
exact one-sided sign test on the two that differ gives **p = 0.25**. That is
not a result at any conventional level.

Two threshold-free measures, neither of which needs a number chosen in advance:

- **Systems with any gain at all: 2.** Water (mechanism, under the Phase
  Fourteen record) and hare–lynx (reconstruction).
- **Largest gain anywhere: 1 point.** On a 0-to-2 scale.

So the honest answer to "can explanatory gain be demonstrated without relying
on a particular threshold?" is **no, not by this evidence**. The threshold was
never the problem. Removing it leaves a gain of one point on two of fifteen
cells, and the sign test cannot separate that from chance.

That is a stronger result than Phase Fifteen's. Phase Fifteen said the win was
threshold-dependent. Phase Sixteen says that even without a threshold, the gain
is **one point, twice**, with no statistical support.

---

## 12. A separate methodological observation

The owner asked for this to be recorded on its own, and not folded into the
architecture. It is recorded here as `OBSERVATION`, not as a claim about
existence.

The programme has now done this, in order: it built an evaluation, applied it,
found errors in the evaluation, changed the evaluation, tested the change, and
found that the change was still not enough. Phases Twelve to Sixteen are one
cycle of that, and Phase Sixteen is the first phase whose main product is a
**test of its own method** rather than a claim about a system.

That is a capability, and it has a precise form: **the framework can lose its
own claims and record the loss without being rebuilt.** It has done so four
times — 3 of 6 wins became 2 minimal wins, then 1; 24 of 24 level-field entries
became 23; a 3.6 per cent agreement became a sensitivity result; and one
definitional cell was found to decide a whole system.

It is not evidence that the architecture is true. It is evidence about the
method's failure modes: it fails by **inflation** (counting a derivation as a
prediction, a calculation as a mechanism, a round number as a measurement) and
each repair has removed one inflation channel and produced a smaller claim.

**This is not a new dimension, a new slot or a new principle.** It does not
enter Framework A, Framework B, the six slots or the typed architecture. It is
a limit on what the method's output means: a framework that can lose its claims
is more trustworthy than one that cannot, and it is still not validated.

---

## 13. The answer to the final question

*Can the Encyclopedia withstand independent examination by someone who did not
construct its explanations, without requiring that person to accept the
original author's interpretations or preferred conclusions?*

**It can be examined that way. It has not yet been, and the phase will not
pretend otherwise.**

What is now true:

- **The package exists and is blind.** Seven files, thirteen items with seven
  included and six excluded, 0 verdict tokens and 0 score tokens in the data.
  A person can start from `package/README.md` and reach a different conclusion;
  the tie and indeterminate rules are stated so that a different conclusion is
  reachable.
- **The one blocking definition is resolved.** Seven terms, three kinds, and a
  rule about what the record names. An evaluator no longer has to guess whether
  a calculation counts.
- **The prediction protocol is prospective by construction.** Four claims with
  a cutoff and a test, none yet run, none promotable after the fact.
- **The gain claim is dead on the evidence.** Two positive cells out of fifteen,
  p = 0.25, and the win count moves from 0 to 3 with the rule.
- **The two weak numerical tests are weaker than they looked.** T7 needs a
  structure factor of 1.14 and the family reaches 0.47; T8 has no independent
  reference at all.

What is not true:

- **No independent evaluator has run the package.** That is `Q-173`, and it is
  the next real milestone.
- **The framework has not been shown to explain better than a simpler reading.**
  It has been shown to explain *as well*, in most of the set, and to be
  *preferred* in none on this evidence.
- **Nothing here is a validation.** Every number is an arithmetic consequence
  of published values and stated assumptions.

So the answer is: **yes in form, not yet in fact.** The framework can be handed
to someone else without the author's conclusions travelling with it. Whether it
survives that is unknown, and the honest position is to want the answer even
though it may be negative.

---

## 14. Limits

- **No second person.** The package is built; nobody outside has used it.
- **The package is the author's selection.** Six systems, three readings, two
  sources each. An evaluator may reject the frame, and that is a result.
- **The classification is a proposal.** Three kinds and seven terms are the
  minimum that separates the cases in hand, not a closed list.
- **The water verdict rests on one cell.** The rule is now stated, but a
  different reading could still name its operations differently.
- **The sign test is tiny.** Two non-zero cells. It can fail to find a real
  effect, and it has almost no power.
- **T7's coefficient is calibrated on the model under test.** That is stated,
  and it is why the test is about structure, not about nuclear physics.
- **T8 has no independent reference.** The fuel fraction is unmeasured.
- **Framework-level predictions are weak.** N1 to N4 test the framework, not
  nature.
- **Six systems.** No population, and no seventh system yet.

---

## 15. Preservation

- Phases Twelve to Fifteen are unchanged. **11 guards, 0 changed.**
- The Phase Fourteen scores are read, not rewritten.
- The Phase Fifteen simulation is preserved as a procedural channel, not a
  person.
- The Phase Fourteen water win and the Phase Fifteen tie are both kept; §5
  explains them rather than replacing them.
- T7's Phase Fifteen conclusion is kept and **narrowed**: energy balance is
  necessary and it is not the missing term.
- Framework A (6+7), Framework B (13 principles), the six slots and the typed
  architecture are untouched. **0 foundations changed.**
- No commit, no push.

---

## 16. Registers

- **Concepts** `C-261` to `C-272`, twelve: blind package, evaluator independence, activity, explanatory structure,
  operation chain, derivation, record completeness, validation-unavailable
  prediction, theoretical result, prospective protocol, structure factor,
  recursive methodological examination. The register holds **272** concepts.
- **Questions** `Q-173` to `Q-182`, ten.
- **Hypotheses** `UF-H131` to `UF-H140`, ten.
- **Agenda** experiments 113 to 124.

---

## 17. Completion

| Requirement | Where | Result |
|---|---|---|
| Freeze the historical architecture | `phase16-freeze.csv` | 11 items, 0 changed |
| Resolve the water ambiguity | `phase16-classification.csv`, `phase16-water` | seven terms, three kinds, four verdicts explained |
| Blind evaluation package | `package/` | 7 files, 0 verdict tokens, 0 scores |
| Prospective protocol | `phase16-new-predictions.csv` | 4 claims, cutoff 2026-12-14, 0 tested |
| Revised provenance register | `phase16-predictions.csv` | 10 rows, 11 fields, 6 kinds |
| Solar-neutrino record | `phase16-solar.csv` | 10 rows. Failure, then explanation |
| T7 energy-balance investigation | `phase16-t7.csv` | f = 1.14 required, 0.47 reached, 0 tuned |
| T8 sensitivity | `phase16-t8.csv` | fuel fraction dominates; no validation |
| Gain robustness | `phase16-robustness.csv` | 7 variants, 0 to 3 wins, p = 0.25 |
| Independent evaluator | none | **outstanding** |
| Lab and checker | `lab/phase16_lab.py`, `tools/` | 12 experiments, 122 rows |

The method now has a test it can hand to someone else. That is the milestone.
The result of the test does not exist yet, and this record does not invent one.
