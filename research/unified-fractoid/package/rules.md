# The frozen scoring rules

Four functions. Each is scored 0, 1 or 2. Nothing else is scored.

| Function | Question | 2 | 1 | 0 |
| --- | --- | --- | --- | --- |
| Coverage | Are the relevant constituents, relationships, levels and boundaries named? | all four | two or three | one or none |
| Mechanism | Are the operations named, and does the account explain why they produce the observed behaviour? | the operations and the reason | a rule, a fit, or a calculation that reproduces the output | neither |
| Prediction | Does the account yield an expectation stated before the observation, or checked on data not used to build it? | before the observation, or out of sample | reproduces a value already known and used to build the account | no expectation |
| Reconstruction | Can the state be rebuilt from the inputs, constraints and transformations? | a test that rebuilds it | a route that could, not carried out | not possible |

## Coverage is a gate, not a reward

The integrated reading must name at least as much as the simpler one, and must
not lose on any function. Naming more parts, more relationships or more levels
does not earn the extra level by itself.

## The gain rule

> A reading earns its extra level only if it gains on mechanism, prediction or
> reconstruction. A gain in coverage alone is a tie.

## The verdict

For each system, compare the integrated reading with the **best** of the two
simpler readings, on the four functions.

| Condition | Verdict |
| --- | --- |
| Any function unknown, and the comparison cannot be made | indeterminate |
| The integrated reading is lower on any function | the simpler reading |
| The integrated reading is equal on all four | tie: the simpler reading is preferred |
| The integrated reading is higher on mechanism, prediction or reconstruction, and not lower anywhere | the integrated reading earns its level |

A gain of one point is enough, and it is called **minimal**, not clear. A gain
of two or more, on one function or across two, is **clear**.

## Two terms you must keep apart

- **Prospective**: the expectation is stated before the observation exists, in
  a record you can date.
- **Retrospective**: the account reproduces a value that was already known and
  was used to build the account. It scores 1, not 2.

**Out of sample**: the test uses data that were not used to build the account.
It scores 2, like a prospective test, and it is not the same thing.

## A calculation, an operation and a mechanism

The distinction matters in one benchmark, so it is stated here as a rule and
not left to taste.

- An **operation** is one transformation.
- An **operation chain** is a sequence of transformations that produces the
  outcome. It is the paradigm mechanism.
- A **calculation** is a computation on a model. Its intermediate steps may or
  may not be the physical operations.
- A **derivation** is an argument from premises to a result.

A calculation or a derivation scores 2 on mechanism **only when the quantities
it names in its intermediate steps are physical state variables of the system**
— a density, a potential, a surface, a rate. It scores 1 when it names only the
output. The score depends on what the record names, not on what kind of work
produced it.
