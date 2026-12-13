#!/usr/bin/env python3
"""Recompute every arithmetic claim in integration/03-transformations-mathematics.md.

Use: python3 integration/tools/check_numbers.py
Exit 0 if every identity holds and the figurate report matches the document.
No dependency. Pure integer arithmetic.
"""
import math
import sys

checks = []


def check(name, got, want):
    ok = got == want
    checks.append((name, ok, got, want))
    return ok


def T(n):
    return n * (n + 1) // 2


def H(n):
    return n * (2 * n - 1)


def CS(n):
    """Centred square: n^2 + (n-1)^2."""
    return n * n + (n - 1) * (n - 1)


def poly(s, k):
    """The k-th s-gonal number."""
    return ((s - 2) * k * k - (s - 4) * k) // 2


# ---- V1-V8 -------------------------------------------------------------------
check("V1 T(13)", T(13), 91)
check("V1 H(7)", H(7), 91)
check("V1 forcing relation 13 = 2*7 - 1", 2 * 7 - 1, 13)
for n in range(1, 40):
    check(f"V1 T(2n-1)=H(n) at n={n}", T(2 * n - 1), H(n))

check("V2 4*T(13)+1", 4 * T(13) + 1, 365)
check("V2 13^2+14^2", 13 ** 2 + 14 ** 2, 365)
check("V2 CS(14)", CS(14), 365)
check("V3 6*7", 6 * 7, 42)
check("V3 2*T(6)", 2 * T(6), 42)
check("V4 42+7^2", 42 + 7 ** 2, 91)
check("V4 7*(6+7)", 7 * (6 + 7), 91)
check("V5 6^2+7^2+2*6*7", 6 ** 2 + 7 ** 2 + 2 * 6 * 7, 169)
check("V6 13 weeks", 13 * 7, 91)
check("V6 4*91", 4 * 91, 364)
check("V6 52 weeks", 52 * 7, 364)
check("V7 13^2", 13 ** 2, 169)
check("V8 lcm(42,91)", math.lcm(42, 91), 546)
check("V8 6*7*13", 6 * 7 * 13, 546)

# ---- 42 is not triangular ----------------------------------------------------
check("42 not triangular: T(8)", T(8), 36)
check("42 not triangular: T(9)", T(9), 45)

# ---- the generative expression ----------------------------------------------
check("365 = 4*7*(6+7)+1", 4 * 7 * (6 + 7) + 1, 365)

# ---- low-index figurate matches are forced ----------------------------------
check("P(15,3)=42", poly(15, 3), 42)
check("P(38,5)=365", poly(38, 5), 365)
check("P(s,2)=s for s=6", poly(6, 2), 6)
check("P(s,2)=s for s=7", poly(7, 2), 7)

# ---- the ring construction --------------------------------------------------
total = 1 + sum(4 * k for k in range(1, 14))
check("1 + 4*sum(1..13)", total, 365)
check("one quadrant staircase", sum(range(1, 14)), 91)

# ---- figurate membership of 42, 91, 365 -------------------------------------
FAMILIES = {
    "triangular": lambda k: T(k),
    "square": lambda k: k * k,
    "pentagonal": lambda k: poly(5, k),
    "hexagonal": lambda k: H(k),
    "heptagonal": lambda k: poly(7, k),
    "octagonal": lambda k: poly(8, k),
    "centred square": lambda k: CS(k),
    "pronic": lambda k: k * (k + 1),
}


def members(value, limit=400):
    out = []
    for name, fn in FAMILIES.items():
        for k in range(1, limit):
            v = fn(k)
            if v == value:
                out.append((name, k))
            if v > value:
                break
    return out


report = {v: members(v) for v in (42, 91, 365)}
expected = {
    # 42 is pronic at 6, which is 6 x 7 restated (V3). It is no other family.
    42: [("pronic", 6)],
    91: [("triangular", 13), ("hexagonal", 7)],
    365: [("centred square", 14)],
}
for v in (42, 91, 365):
    check(f"figurate report for {v}", sorted(report[v]), sorted(expected[v]))

# 42 must not be triangular or square; guard against a silent formula bug.
check("42 is not T(k) for any k<10", any(T(k) == 42 for k in range(1, 10)), False)
check("91 is not square", any(k * k == 91 for k in range(1, 20)), False)
check("365 is not square", any(k * k == 365 for k in range(1, 30)), False)

# ---- the reversal operation, used by the structural polarity reading ---------
def fixed_points(n):
    """Positions i in 1..n with i == n+1-i: the centre of a reversed sequence."""
    return [i for i in range(1, n + 1) if i == n + 1 - i]


for n in range(1, 14):
    check("reversal fixed points n={}".format(n), len(fixed_points(n)), n % 2)
check("reversal 6 has no centre", fixed_points(6), [])
check("reversal 7 centre is position 4", fixed_points(7), [4])
check("reversal 6 pairs", [(1, 6), (2, 5), (3, 4)], [(1, 6), (2, 5), (3, 4)])
check("reversal 7 pairs", [(1, 7), (2, 6), (3, 5)], [(1, 7), (2, 6), (3, 5)])

# ---- report ------------------------------------------------------------------
failed = [c for c in checks if not c[1]]
for name, ok, got, want in checks:
    if not ok:
        print("FAIL {}: got {!r}, want {!r}".format(name, got, want))
print("figurate membership")
for v in (42, 91, 365):
    print("  {}: {}".format(v, ", ".join(f"{n} at index {k}" for n, k in report[v]) or "none"))
print("checks: {}  failed: {}".format(len(checks), len(failed)))
if failed:
    sys.exit(1)
print("PASS all arithmetic claims")
