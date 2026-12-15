# Blind evaluation package — Encyclopedia of Existence, explanatory architecture

This package asks you to do one job: **score six scientific systems as
explanations, and decide whether a more detailed explanation beats a simpler
one.** You are not asked to agree with the project. You are not told what the
project concluded, and this package contains none of its scores, verdicts or
comments.

If your result differs from the project's, that is a finding, not an error.

## What you have

| File | What it holds |
| --- | --- |
| `README.md` | this instruction sheet |
| `rules.md` | the four functions, their anchors, and the decision rule |
| `benchmarks.csv` | the six systems, the three readings per system, and the primary sources |
| `evidence.csv` | what each reading names, as plain statements. No judgement |
| `provenance.csv` | ten predictions with their cutoff, expected value and observation |
| `inputs.csv` | the constants and formulas for the numerical checks, with tolerances |
| `form.csv` | the answer sheet. Eighteen rows, four blank cells each |

## The order of work

1. Read `rules.md` once. Do not score yet.
2. For each system in `benchmarks.csv`, read the three readings and the
   sources. `evidence.csv` restates what each reading names; you may go to the
   sources instead, and you should if you disagree with the restatement.
3. For each system, classify each prediction in `provenance.csv` as one of:
   prospective, out of sample, retrospective, theoretical, unsuccessful, or
   validation unavailable. Use the cutoff and the observation only.
4. Score the eighteen rows on the four functions, 0 to 2, on `form.csv`.
   Score each row on its own. Do not adjust a row to keep a system consistent.
5. Compare, within each system, the integrated reading with the **best** of the
   two simpler readings. Apply the gain rule in `rules.md`.
6. Write the verdict for each system: the integrated reading earns its level,
   or the simpler reading is at least as good, or the evidence cannot decide.
7. Keep any comment you write. The project wants to read it.

## Three rules you must not skip

**A tie is a real result.** If the best simpler reading and the integrated
reading score the same on all four functions, the verdict is a tie, and the
simpler reading is the preferred explanation. Do not award the integrated
reading a point for being more complete, for naming more parts, or for stating
its uncertainty.

**An indeterminate result is a real result.** If a cell cannot be scored from
the evidence, write `?` and set the verdict to indeterminate. Do not guess a
value to avoid an indeterminate verdict.

**You may conclude that a simpler explanation is better.** That is the
expected use of the rule in most systems. A result in which the integrated
reading loses is not a failure of your work.

## What not to do

- Do not look for the project's scores. They are not in this package.
- Do not change a score after you see a verdict. Fill the eighteen rows first,
  then read your own table.
- Do not use a source that the benchmark does not list, except to check a
  number. If you do, say so.

## What to return

- The completed `form.csv`.
- One paragraph per system: what the integrated reading adds, if anything.
- The six verdicts.
- A list of the places where the rule was ambiguous, and what you did.

## One limit, stated in advance

This package was built by the project that produced the explanations. Its
selection of systems, of readings and of evidence is the project's. If you
think a benchmark is unfair, or that a reading is a straw man, say so; that
is the most useful thing you can return.
