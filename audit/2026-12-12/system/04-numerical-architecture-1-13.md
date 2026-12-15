# Numerical architecture, 1–13 — arithmetic and proposed readings

**Status:** audit document, 12 December 2026. Documentation only; the study is frozen.
**Owner:** numerical audit workstream.
**Method:** every arithmetic statement in this file is computed by
`audit/2026-12-12/system/tools/numbers_check.py`. The output is kept at
`audit/2026-12-12/system/tools/numbers_check.out.txt`. Command:

```
python3 audit/2026-12-12/system/tools/numbers_check.py
```

**Labels used.** `COMPUTED` means the tool produced it. `DEFINITION` means it follows from a
stated definition. `PROPOSED` means a systems-architecture reading that the arithmetic does not
entail. **No `PROPOSED` line is evidence for anything.** The labels `UNITY`, `DUALITY`, `TRIAD`
and the rest are working names taken from the assignment; they are not historical findings.

---

## 1. The numbers, computed

| n | Class | Factorisation | Divisors | τ(n) | σ(n) | Sequence memberships |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | unit | 1 | 1 | 1 | 1 | triangular T1, square, Fibonacci, divisor-count record |
| 2 | prime | 2 | 1, 2 | 2 | 3 | Fibonacci, pronic (1×2), divisor-count record |
| 3 | prime | 3 | 1, 3 | 2 | 4 | triangular T2, Fibonacci, Mersenne prime 2²−1 |
| 4 | composite | 2² | 1, 2, 4 | 3 | 7 | square 2², divisor-count record |
| 5 | prime | 5 | 1, 5 | 2 | 6 | Fermat prime 2²+1, Fibonacci |
| 6 | composite | 2 × 3 | 1, 2, 3, 6 | 4 | 12 | perfect, triangular T3, pronic 2×3, divisor-count record |
| 7 | prime | 7 | 1, 7 | 2 | 8 | Mersenne prime 2³−1 |
| 8 | composite | 2³ | 1, 2, 4, 8 | 4 | 15 | cube 2³, Fibonacci |
| 9 | composite | 3² | 1, 3, 9 | 3 | 13 | square 3² |
| 10 | composite | 2 × 5 | 1, 2, 5, 10 | 4 | 18 | triangular T4 |
| 11 | prime | 11 | 1, 11 | 2 | 12 | repunit 11 |
| 12 | composite | 2² × 3 | 1, 2, 3, 4, 6, 12 | 6 | 28 | abundant, pronic 3×4, divisor-count record |
| 13 | prime | 13 | 1, 13 | 2 | 14 | Fibonacci F7, 6th prime, emirp, Wilson prime |

`COMPUTED`. Two definition notes matter. First, **1 is a unit**, neither prime nor composite; the
tool lists it as a triangular number, a square, a Fibonacci number and a divisor-count record
because each definition admits it. Those are definitional edge cases, not distinctions. Second,
`σ(n)` is the sum of all positive divisors, so a perfect number has `σ(n) = 2n`; the table shows
`σ(6) = 12`.

Sequence membership, computed:

- triangular: 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, **91**
- squares: 1, 4, 9
- primes ≤ 13: 2, 3, 5, 7, 11, 13
- divisor-count records ("highly composite"): 1, 2, 4, 6, 12
- perfect: 6
- Fibonacci: 1, 2, 3, 5, 8, 13
- pronic: 2, 6, 12

`COMPUTED`. Note what is absent: **7 is not triangular, not pronic, and not a divisor of 12**;
**11 is prime and has no small-factor use**; **13 is prime and is not highly composite**. The
framework's two important numbers, 7 and 13, are both primes with no divisibility advantage.

---

## 2. The thirteen, one by one

**1 — unit.** The multiplicative identity. It is not prime, because a prime needs exactly two
divisors. *PROPOSED reading:* a system needs a declared unit before any measurement; the unit is
a choice, not a discovery. The arithmetic says nothing about unity as a principle.

**2 — the only even prime.** Every other even number is composite. *PROPOSED:* a minimal
distinction (same/different) is the smallest test a system can run. But most system properties
are not binary, so 2 is a floor, not a model.

**3 — first odd prime, Mersenne prime.** Three points are the minimum for a closed comparison:
two terms and a relation. *PROPOSED:* a triad is the smallest structure that can express "A
differs from B in respect C". That is a design observation, not a theorem.

**4 — smallest square and smallest composite.** `4 = 2²`, with three divisors. *PROPOSED:* a 2×2
table has four cells; four is the smallest grid that can hold two axes with two values each.

**5 — prime, Fermat prime.** Beyond being prime, 5 has no distinguished role in the arithmetic of
6, 7, 12 or 13. The assignment's label "human scale / unresolved role" is a **working
interpretation**. *PROPOSED:* a five-part scheme needs an explicit justification; the arithmetic
supplies none.

**6 — perfect, pronic, triangular, divisor-count record.** `6 = 1+2+3 = 2×3 = T3`. It is the
smallest perfect number. *PROPOSED:* 6 is useful because it has four divisors and factors as
2×3. Its perfection is a genuine property, and it is also rare: the next is 28. Rarity is not
design intent.

**7 — Mersenne prime.** `7 = 2³−1`, the fourth prime. It is not a divisor of 10 or 12, which is
why a 7-day week does not divide a 30-day month evenly. The project's own
`historical-layer.md` records that the week has **no astronomical basis** and that other cultures
used 8- and 10-day weeks. *PROPOSED:* 7 is a cultural choice with real consequences, not a
natural constant.

**8 — cube.** `8 = 2³`, with four divisors. *PROPOSED:* doubling three times; a three-level
binary structure. Nothing in the framework's arithmetic depends on 8.

**9 — square of 3.** `9 = 3²`, three divisors. This is the size of a 3×3 matrix.
*PROPOSED:* a 3×3 matrix is the smallest grid that crosses three levels with three perspectives.
The count is an identity; the choice of three levels is not.

**10 — triangular, decimal base.** `10 = T4 = 1+2+3+4`. Base 10 is a convention, most likely
anatomical. *PROPOSED:* a ten-part scheme inherits the convenience of decimal notation, not a
property of the subject.

**11 — prime, repunit.** Eleven is the smallest two-digit prime and the second repunit. Its
English name is irregular for a linguistic reason, not a mathematical one (see the historical
file). *PROPOSED:* 11 marks the point where a decimal naming system stops being transparent; that
is a fact about language, not about systems.

**12 — highly composite and abundant.** `12 = 2²×3`, six divisors, proper-divisor sum 16. It is
divisible by 2, 3, 4 and 6, which is why clocks, months and dozens use it. *PROPOSED:* 12 is the
most useful small number for subdivision. This is a real practical advantage and not a cosmic
one.

**13 — prime, Fibonacci, emirp, Wilson prime.** `13 = F7`, the sixth prime, and `13` reversed
(`31`) is also prime. It is a **Wilson prime**: `12! ≡ −1 (mod 13²)`. It is also `2² + 3²`.
*PROPOSED:* 13 is the first number that is neither a decimal round number nor a highly divisible
one, yet completes the 6+7 sum. The arithmetic supports the sum; it does not support a claim
that 13 is a principle of reconnection.

**Tool correction.** The first version of `is_wilson_prime` compared the
remainder to `p − 1` instead of `p² − 1`. It reported 13 as **not** a Wilson prime. The second
run reports `True`. The first result was wrong, and it is recorded here rather than deleted.
`COMPUTED`, corrected.

---

## 3. What the arithmetic does not support

1. **It does not support a universal numerology.** The properties above are independent facts.
   Several cultures noticed 7, 12 and 13; that is convergent attention, not a shared system.
2. **It does not privilege 13 over 11.** 11 is prime, like 13; 13 is Fibonacci and a Wilson
   prime, which 11 is not. Those are real differences, and none of them makes 13 a principle.
3. **It does not make a count a structure.** "There are thirteen principalities" is a count.
   Whether they are distinct is a separate question, tested by the project's own distinctness
   rule in `thirteen-position-loop.md`.
4. **It does not establish the labels.** `UNITY`, `STRUCTURE`, `EMERGENCE` and the rest are
   working interpretations. They are `PROPOSED`.

---

## 4. Check against the project's own documents

The project has already corrected the two errors that this kind of audit usually finds:

- `historical-number-42.md` opens by correcting `42 = T(8)`: `T(8) = 36`, and 42 is pronic, not
  triangular.
- `historical-layer.md` reduces `4×91`, `7×52` and `13×28` to the single number 364, and states
  that 365 is a rounding of 365.2422, not an exact year.
- `integrated-architecture.md` states that 13, 42 and 91 are "one identity seen three ways, not
  three confirmations", and that the identities hold for every consecutive pair `a`, not only
  `a = 6`.

No arithmetic contradiction was found in those files. The searches covered `research/` for
`triangular`, `T(8)`, `91`, `365`, `six process` and `six foundations`. The arithmetic here
agrees with the corrections. A document outside those searches was not searched.
