# Science review — reconstruction prototype

Scope: `prototype/reconstruction.html`. Scenario: hot reservoir 800 K, cold reservoir 300 K,
Carnot ceiling `1 − 300/800`.

**Verdict: YES WITH CHANGES.** The arithmetic is right. Three sentences would mislead a learner
about what the number is, and one of them undoes a correction the chapter already made.

## 1. Quantitative check

| Screen statement | Value | Status |
| --- | --- | --- |
| Hot reservoir 800 K, cold 300 K | — | **Correct**, and matches `miniature-01.md:82` |
| "The ceiling … is 0.625" | `1 − 300/800 = 0.625` | **Correct** (`C-ENERGY-006`, `ANALYTIC`) |
| "The ceiling is 1 − 300/800" | shown in the result panel | **Correct** |
| `TRUE_CEILING = 0.625` in script | unused constant | **Correct**, but see §5 |
| Placeholder "If I raise the hot reservoir to 900 K" | `1 − 300/900 = 0.667` | **Correct**; matches the worked check |
| Placeholder "exceeded …" in refutation | — | **Correct** framing: exceeding the ceiling would refute |
| 37% fleet figure | **not present anywhere in the screen** | **Correctly absent** — see §2d |

No figure is wrong. No figure is misattributed. The screen cites no source, which is acceptable
for a single-screen exercise, but it also carries no claim ID, so a reader cannot trace it.

## 2. Honesty of the scenario

**(a) "A steam plant … hot reservoir at 800 K" — the main problem.**
800 K (527 °C) is a plausible superheated-steam temperature, so the label is not
absurd. But the screen then treats that steam temperature as *the hot reservoir*, and the
condenser as *the cold reservoir*. In a real plant the reservoirs are not simply the working
fluid: the hot side is the combustion gas or the reactor coolant, and the cold side is the
cooling water or air, with the working fluid sitting between them at its own temperatures.

`miniature-01.md:82` already refuses this reading in explicit words:

> **Those are illustrative reservoir temperatures, not the measured temperatures of any real plant.**

The screen keeps the 800 K / 300 K pair and drops the word *illustrative*, and it replaces
"illustrative plant" with "steam plant". **That re-creates the exact defect revision 5 removed**
— the reason the 600 K example was withdrawn. This is the strongest finding in the review.

**(b) Does the screen imply 62.5% is achievable?** Not by any single sentence. But it never
says the opposite. A learner reading "The ceiling for these two reservoirs is 0.625" has no
signal that this is an upper bound for a reversible engine that no plant attains.

**(c) Does it conflate a theoretical ceiling with a measured efficiency?** **Yes, in one
sentence.** Step 3 says:

> Your number and the **measured ceiling** disagree.

The ceiling is not measured. It is `ANALYTIC` in the register — true by theorem. A measured
value is the 37% fleet figure, a different object. This sentence teaches the distinction
backwards, and it is the one error of substance on the screen.

Related, and defensible as written: the step-2 note says "nothing here has been corrected for
you", which correctly leaves the learner's own number intact.

**(d) Is the 37% fleet figure used in a way that implies a single plant?** It is not used at
all. A search for `37` returns one hit, and it is the colour `#1a7f37` in the stylesheet, not a
figure. No 37% appears. **That is the correct choice**, because the
screen has no need of it and introducing it would invite the fleet-versus-plant confusion the
chapter spends a paragraph preventing.

## 3. Misleading simplifications a learner could take away

| Takeaway | Risk on this screen | Note |
| --- | --- | --- |
| Reservoir temperature equals working-fluid temperature | **High** — "steam plant" invites it | Requires the illustrative label |
| The Carnot limit is an engineering target to reach | **Medium** — nothing says it is unreachable | Requires the upper-bound sentence |
| Real plants are "bad" for being below the ceiling | **Low** — 37% is absent | Would rise if 37% were added carelessly |
| The ceiling depends only on the source | **This is the assumption the screen is designed to break** | Working as intended |

## 4. Recommended wording changes (three)

**W1 — remove the measured/theoretical conflation.** Step 3.

> Old: `Your number and the measured ceiling disagree. <strong>Which assumption of yours was wrong?</strong>`
>
> New: `Your number and the ideal ceiling for these two reservoirs disagree. <strong>Which assumption of yours was wrong?</strong>`

Why accuracy, not style: "measured" assigns a theoretical limit to a measurement, which is the
specific error the register separates with `ANALYTIC` versus `VERIFIED`.

**W2 — restore the illustrative framing and stop calling it a steam plant.** Step 1.

> Old: `A steam plant takes heat from a hot reservoir at <strong>800 K</strong> and\n         rejects it to a cold reservoir at <strong>300 K</strong>.`
>
> New: `An illustrative heat engine takes heat from a hot reservoir at <strong>800 K</strong> and\n         rejects it to a cold reservoir at <strong>300 K</strong>. Those are illustrative reservoir\n         temperatures, not the measured temperatures of any real plant.`

Why accuracy: without this, the screen asserts something the corpus explicitly refuses, and it
undoes revision 5.

**W3 — state the upper bound in the result panel.** Step 2.

> Old: `"<p>The ceiling for these two reservoirs is <strong>0.625</strong>.</p>" +`
>
> New: `"<p>The <strong>ideal ceiling</strong> for these two reservoirs is <strong>0.625</strong> — an upper bound for a reversible engine, not an efficiency any real plant reaches.</p>" +`

Why accuracy: it prevents the ceiling from being read as an achievable target, which is the
second-simplest misreading after the source-only assumption.

## 5. Smaller notes, not worth a fourth change

- `TRUE_CEILING` is declared and never used. It cannot mislead a learner, but it is dead code
  and a future editor might wire it in believing it is scored.
- The "units" option note says "kelvin, not degrees Celsius, enters the ratio". Correct. A
  clearer phrasing would be "the ratio uses absolute temperature", but the present wording
  does not teach anything false.
- The record line `Actual ceiling: 0.625` is accurate but bare. If W3 is applied, consider
  matching the word "ideal" there so the record and the screen agree.
- The screen shows no claim IDs. For a learner exercise that is fine; for anything that
  presents itself as Encyclopedia content, `C-ENERGY-006` should appear.

## 6. Statement of limits

I checked arithmetic and wording against `miniature-01.md:82` and `claim-register.md`
`C-ENERGY-006` / `C-ENERGY-007`. **I did not open any external thermodynamic source**, and I
make no new science claim. Whether a real 800 K / 300 K installation is representative of
utility plants is outside this review: the screen is not licensed to make that claim, and W2
prevents it.

**Verdict: YES WITH CHANGES.** W1 must be applied before a learner sees the screen. W2 and W3
should be applied in the same edit, because they are the difference between an exercise that
teaches the correction and one that quietly reinstates it.
