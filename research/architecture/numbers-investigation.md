# Investigation 01 — the numerical architecture

**Author:** investigation subagent, 12 December 2026.
**Status of this file:** a working record. It asserts no meaning for any number.

## 0. Rules used in this file

Every statement carries one tag:

| Tag | Means |
| --- | --- |
| **ESTABLISHED MATHEMATICS** | Proved, or exactly checkable by arithmetic. No source needed |
| **EXTERNAL EVIDENCE** | A cited source. It says whether I opened the source |
| **HYPOTHESIS** | Architecture originated by Shane Marshall. Not evidence |
| **INFERENCE** | Mine. Derived from the above |
| **OPEN** | Not settled by anything in this file |

**No symbolism appears in this file outside §6, which is labelled speculation.**

## 1. The four supplied relations, checked exactly

All arithmetic recomputed with `python3`. No result below was copied.

| Claim | Check | Result |
| --- | --- | --- |
| 13 = 6 + 7 | `13 == 6+7` | **True** — **ESTABLISHED MATHEMATICS** |
| 42 = 6 × 7 | `42 == 6*7` | **True** — **ESTABLISHED MATHEMATICS** |
| 1 + 2 + … + 13 = 91 | `sum(range(1,14)) = 91` | **True** — **ESTABLISHED MATHEMATICS** |
| 91 = 7 × 13 | `7*13 = 91` | **True** — **ESTABLISHED MATHEMATICS** |
| 365 = 4 × 91 + 1 | `4*91+1 = 365` | **True** — **ESTABLISHED MATHEMATICS** |

**All four are true.** Being true is the easy part. §2 asks whether they are separate facts.

## 2. The structural finding: two of these are one fact

This is the most important result in this file.

**Step 1.** If `13 = 6 + 7`, then:

```
7 × 13 = 7 × (6 + 7) = 42 + 49 = 91
```

**INFERENCE.** Given `13 = 6+7` and `42 = 6×7`, the value `91 = 7×13` follows with no new information. **"42 = 6×7" and "91 = 7×13" are not two findings. They are one relation seen at two scales.**

**Step 2.** The sum forms a second path to the same number:

```
1 + 2 + … + 13 = 13 × 14 / 2 = T₁₃ = 91
```

So `91` is triangular **and** the product of two of the proposed numbers. Both are exact.

**Step 3.** `91` also satisfies `91 = 2 × 42 + 7`. This is forced: `2×42 + 7 = 2×6×7 + 7 = 7(2×6+1) = 7×13`. Same fact again.

**Step 4 — the calendar relation.** `365 = 4 × 91 + 1` is exactly `365 = 7 × 52 + 1`, because `52 = 4 × 13`.

```
4 × 91 = 4 × 7 × 13 = 7 × 52 = 364
```

**INFERENCE.** The `4` in `4×91` is not a free choice. It is `52 ÷ 13`, that is, **weeks per quarter**. The relation therefore rests on a **calendar convention**, not on arithmetic alone. **ESTABLISHED MATHEMATICS** that `364 = 7×52 = 4×91`; **HYPOTHESIS** that the year's structure is therefore numerical architecture.

## 3. Consequences table

| Quantity | Fact | Tag |
| --- | --- | --- |
| 42 | pronic: `6 × 7` | ESTABLISHED MATHEMATICS |
| 42 | not triangular | ESTABLISHED MATHEMATICS |
| 42 | `= 2 × T₆`, so every pronic number is twice a triangular number | ESTABLISHED MATHEMATICS |
| 91 | triangular: `T₁₃` | ESTABLISHED MATHEMATICS |
| 91 | not pronic | ESTABLISHED MATHEMATICS |
| 91 | `= 7 × 13`; `= 2×42 + 7` | ESTABLISHED MATHEMATICS |
| 365 | not triangular, not pronic | ESTABLISHED MATHEMATICS |
| 365 | `= 5 × 73` | ESTABLISHED MATHEMATICS |
| 365 | `= 7×52 + 1 = 4×91 + 1` | ESTABLISHED MATHEMATICS |
| 6 | `= 2 × 3`; `T₃` | ESTABLISHED MATHEMATICS |
| 7 | prime | ESTABLISHED MATHEMATICS |
| 12 | `= 13 − 1 = 2 × 6` | ESTABLISHED MATHEMATICS |
| 13 | prime | ESTABLISHED MATHEMATICS |

## 4. Base rates: is any of this rare?

**INFERENCE.** A pattern is interesting only if it is rarer than chance. Counted below 400:

| Class | Count below 400 |
| --- | --- |
| Triangular numbers | 27 |
| Pronic numbers | 19 |
| Both | **2** — only 6 and 210 |

**INFERENCE.** `42` is pronic and `91` is triangular. **Each is a common property.** About 1 in 15 small integers is triangular; about 1 in 21 is pronic. **Nothing about `42` being `6×7` is rare.**

**The rarity is in the pairing.** A number that is *both* pronic and triangular is uncommon — 2 cases below 400. But `42` and `91` are **different numbers**, each with one property. **The framework does not claim one number has both.** So the rare case is not the one being used.

**INFERENCE about 365.** Many calendar-derived identities exist. `365 = 6×60+5` is equally exact, as is `365 = 19² + 4`. **A relation counts only if a rule predicts which relation to use before the number is chosen.**

## 5. Infinity

**OPEN.** No arithmetic claim about infinity was supplied, so nothing can be verified.

**ESTABLISHED MATHEMATICS (to prevent an error later):** cardinalities of infinite sets are not measured by ordinary numbers. `ℵ₀` (countable) and `2^ℵ₀` (continuum) are different sizes, and `ℵ₀ + 1 = ℵ₀`. **Any future statement that infinity is "the eighth foundation" or "the loop" must say which infinity and in what sense.** Writing `∞` next to the other numbers implies a shared arithmetic that does not exist.

## 6. Seven foundations and the closing loop

**HYPOTHESIS (user-originated):** seven foundations — Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time — and the seventh returns to the first, closing a loop.

**INFERENCE.** This is a **conceptual** claim, not arithmetic. **No calculation in §1–§4 tests it.** Calling it "verified" because `6 + 7 = 13` would be a category error: the arithmetic constrains counts, not content.

**The honest question it raises:** what observation would the loop predict that a plain list of seven would not? §7 gives four candidate tests.

## 7. What would count as evidence against this

1. **Count-substitution test.** If `13 = 6 + 7` is offered as support for thirteen books, then five-and-eight, four-and-nine, or twelve-and-one also give thirteen. **If the framework cannot say why 6+7 and not 5+8, the identity carries no predictive weight.** It fails if any split is accepted with equal enthusiasm.
2. **Convention test.** `365 = 4×91+1` holds only because `52 = 4×13`. Test it against a 360-day calendar: `360 ≠ 4×91+1`, and `360 = 5×72`. **If the relation vanishes when the convention changes, it is calendar structure, not numerical architecture.**
3. **Order test for the cycle.** Geometry → Numbers → Data → Structures → Bodies → Beings → Time. **If a different ordering of the same seven fits the material equally well**, the cycle is unfalsifiable as stated.
4. **Rarity test.** For any claimed significance of `42` or `91`, compute the base rate first (§4). **If the property is shared by 1 in 15 integers, it cannot carry the argument alone.**

## 8. Speculation, clearly labelled

**Everything in this section is SPECULATION. None of it is established, and none should be quoted as a finding.**

- `91 = 42 + 49` invites the reading that the product at two scales is one relation, not two. This is arithmetic (§2), not symbolism.
- The `+1` in `365 = 4×91+1` is the day that closes the cycle of four quarters. **A tempting reading. Unsupported.** It is one interpretation of a remainder.
- The seven-stage cycle and the seven foundations share the number 7. **This is a count, not a connection.** Any two lists of seven share it.

## 9. What this file does not do

- It does not establish that the framework is true.
- It does not connect the numbers to physics, biology or time. That is a separate investigation, and it needs sources, not arithmetic.
- It does not test the thirteen-book structure against content, because no book structure was supplied to me.

## 10. Open questions for the coordinating researcher

1. **Does any claim depend on `91` being triangular, or only on `91 = 7×13`?** §2 shows the second implies the first here, so the two must not be counted twice.
2. **Is the thirteen-book structure fixed before or after `13 = 6 + 7` was noticed?** If after, the identity cannot be evidence for it.
3. **Which of the four supplied relations is the one the architecture actually needs?** §2 says there is at most two: `13 = 6+7` and the convention `52 = 4×13`.
