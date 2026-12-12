"""Verify every arithmetic claim used in the numerical-architecture audit.

Run: python3 audit/2026-12-12/system/tools/numbers_check.py
No dependencies. Every printed line is computed, not asserted from memory.
"""

import math


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def factor(n):
    if n == 1:
        return "1"
    parts, m, p = [], n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e:
            parts.append(f"{p}^{e}" if e > 1 else str(p))
        p += 1
    return " x ".join(parts)


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(math.isqrt(n)) + 1):
        if n % d == 0:
            return False
    return True


def triangular(n):
    return n * (n + 1) // 2


def is_triangular(n):
    return any(triangular(k) == n for k in range(1, n + 1))


def sigma(n):
    return sum(divisors(n))


def is_perfect(n):
    return n > 1 and sigma(n) - n == n


def is_abundant(n):
    return sigma(n) - n > n


def fibs(limit):
    a, b, out = 1, 1, []
    while a <= limit:
        out.append(a)
        a, b = b, a + b
    return sorted(set(out))


def is_highly_composite(n):
    """n is highly composite if it has more divisors than any smaller positive integer."""
    return all(len(divisors(n)) > len(divisors(k)) for k in range(1, n))


def catalan(k):
    return math.comb(2 * k, k) // (k + 1)


def partition_count(n):
    p = [0] * (n + 1)
    p[0] = 1
    for part in range(1, n + 1):
        for total in range(part, n + 1):
            p[total] += p[total - part]
    return p[n]


def is_centered_hexagonal(n):
    k = 0
    while 3 * k * (k - 1) + 1 <= n:
        if 3 * k * (k - 1) + 1 == n:
            return True, k
        k += 1
    return False, None


def is_pronic(n):
    k = int(math.isqrt(n))
    return k * (k + 1) == n


def is_wilson_prime(p):
    # Wilson prime: (p-1)! == -1 (mod p^2), i.e. remainder p^2 - 1, not p - 1.
    # The first version of this function compared to p - 1 and reported 13 as False.
    return is_prime(p) and math.factorial(p - 1) % (p * p) == p * p - 1


print("== 1-13: arithmetic properties ==")
print("n | prime | factor | divisors | count | sigma | perfect | abundant | triangular | square | fib | highly-composite | pronic")
for n in range(1, 14):
    ds = divisors(n)
    sq = int(math.isqrt(n)) ** 2 == n
    print(
        f"{n} | {is_prime(n)} | {factor(n)} | {ds} | {len(ds)} | {sigma(n)} | "
        f"{is_perfect(n)} | {is_abundant(n)} | {is_triangular(n)} | {sq} | "
        f"{n in fibs(13)} | {is_highly_composite(n)} | {is_pronic(n)}"
    )

print()
print("== Sequence membership ==")
print("triangular T1..T13:", [triangular(k) for k in range(1, 14)])
print("squares 1..13:", [k * k for k in range(1, 14)])
print("primes <= 13:", [n for n in range(1, 14) if is_prime(n)])
print("highly composite <= 13:", [n for n in range(1, 14) if is_highly_composite(n)])
print("perfect <= 13:", [n for n in range(1, 14) if is_perfect(n)])
print("fibonacci <= 13:", fibs(13))
print("pronic <= 13:", [n for n in range(1, 14) if is_pronic(n)])

print()
print("== Claimed equations ==")
claims = [
    ("3 x 3 = 9", 3 * 3, 9),
    ("6 + 7 = 13", 6 + 7, 13),
    ("6 x 7 = 42", 6 * 7, 42),
    ("7 x 13 = 91", 7 * 13, 91),
    ("1 + 2 + ... + 13 = 91", sum(range(1, 14)), 91),
    ("13 x 14 / 2 = 91", 13 * 14 // 2, 91),
    ("4 x 91 + 1 = 365", 4 * 91 + 1, 365),
    ("7 x 52 + 1 = 365", 7 * 52 + 1, 365),
]
for label, got, want in claims:
    print(f"{label:28s} -> {got:4d}  {'TRUE' if got == want else 'FALSE (want ' + str(want) + ')'}")

print()
print("== Relations between the equations ==")
print("4 x 91 =", 4 * 91)
print("7 x 52 =", 7 * 52)
print("13 x 28 =", 13 * 28)
print("4 x 91 == 7 x 52 == 13 x 28:", 4 * 91 == 7 * 52 == 13 * 28 == 364)
print("So the two 365 equations are the same 364 + 1, not two independent facts.")
print("365 = 13^2 + 14^2:", 13**2 + 14**2 == 365)
print("365 = 10^2 + 11^2 + 12^2:", 10**2 + 11**2 + 12**2 == 365)
print("365 is prime:", is_prime(365), "factor:", factor(365))
print("Tropical year 365.2422; calendar 365 differs by:", round(365.2422 - 365, 4), "days")

print()
print("== Other properties often claimed ==")
print("91 = 7 x 13:", 7 * 13 == 91)
print("91 = T13:", triangular(13) == 91)
print("91 is prime:", is_prime(91))
ch, k = is_centered_hexagonal(91)
print("91 centered hexagonal:", ch, "k =", k)
print("42 = 6 x 7 pronic:", is_pronic(42))
print("42 = Catalan(5):", catalan(5) == 42, "Catalan 0..6:", [catalan(i) for i in range(7)])
print("42 = p(10):", partition_count(10) == 42)
print("42 factor:", factor(42), "divisors:", divisors(42))
print("13 is prime:", is_prime(13), "13th prime:", [n for n in range(1, 50) if is_prime(n)][12])
print("13 = Fibonacci F7:", fibs(13)[-1] == 13)
print("13 = T3 + T4 (a false hypothesis):", triangular(3) + triangular(4) == 13,
      "because T3 + T4 =", triangular(3) + triangular(4))
print("13 = 3^2 + 2^2:", 3**2 + 2**2 == 13)
print("13 is Wilson prime:", is_wilson_prime(13))
print("13 is emirp (13 and 31 both prime):", is_prime(13) and is_prime(31))
print("12 divisors:", len(divisors(12)), "12 proper-divisor sum:", sigma(12) - 12)
print("12 x 12 = 144, 12^2:", 12**2)
print("6 is perfect:", 1 + 2 + 3 == 6)
print("9 = 3^2:", 3**2 == 9)

print()
print("== Structure counts ==")
perspectives = ["factual", "conceptual", "metaphorical"]
domains = ["observer", "system", "environment"]
cells = [(d, p) for d in domains for p in perspectives]
print("3 perspectives x 3 domains =", len(cells), "cells")
print("cells:", cells)
print("6 + 1 + 6 =", 6 + 1 + 6)
print("12 + 1 =", 12 + 1)
print("6 processes x 7 foundations =", 6 * 7, "pairings if every process maps to one foundation")
print("7 foundations x 13 principalities =", 7 * 13)
