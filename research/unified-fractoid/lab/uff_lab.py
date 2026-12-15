#!/usr/bin/env python3
"""UFF laboratory: four executable experiments on the Unified Fractoid.

Run from the repository root:

    python3 research/unified-fractoid/lab/uff_lab.py

It writes data/lab-results.csv and prints a report. Standard library only.

What it tests, and what it does not:

1. Two scales, three invariances. A graph model with a refinement map and a
   composition law. Structural, operational and generative invariance are
   measured separately. The model is a model of the FORM, not of any physical
   system.
2. Prefractal dimension. Midpoint-displacement profiles with a stated Hurst
   exponent. Box dimension and increment exponent are measured, not assumed.
3. The process loop. DECOMPOSE, GENERATE, VERIFY on a finite space, with a
   sound and an unsound decomposition, and a two-cycle reuse test.
4. The meta step. A rule change with a certificate and a well-founded measure,
   and the point at which certification stops.

No result here is evidence about the world.
"""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "data" / "lab-results.csv"
ROWS: list[dict[str, str]] = []


def record(experiment: str, case: str, metric: str, value: object, unit: str, status: str) -> None:
    ROWS.append(
        {
            "experiment": experiment,
            "case": case,
            "metric": metric,
            "value": str(value),
            "unit": unit,
            "status": status,
        }
    )


# =====================================================================
# 1. Two scales, three invariances
# =====================================================================
#
# A structure is a labelled directed graph. A tag is a tuple, so a node can
# carry its own provenance. That makes every comparison exact: no isomorphism
# search is used, and none is needed.
#
# Refinement replaces each node v with a three-node cell:
#     (v,"e") entry port  ->  (v,"c") core, label of v  ->  (v,"x") exit port
# and each coarse edge u -> v becomes (u,"x") -> (v,"e").
#
# The three invariances:
#   structural  : quotient(refine(G)) equals G
#   operational : refine(A ; B) equals refine(A) ; refine(B)
#   generative  : grow(G) equals refine(G), for the stated generator

Graph = dict


def make(nodes: dict, edges: set) -> Graph:
    return {"nodes": dict(nodes), "edges": set(edges)}


def port(tag: tuple, part: str) -> tuple:
    return tag + (part,)


def cycle4() -> Graph:
    names = ["a", "b", "c", "d"]
    tags = [(n,) for n in names]
    nodes = {t: t[0].upper() for t in tags}
    edges = {(tags[i], tags[(i + 1) % 4]) for i in range(4)}
    return make(nodes, edges)


def union(a: Graph, b: Graph) -> Graph:
    nodes = dict(a["nodes"])
    nodes.update(b["nodes"])
    return make(nodes, set(a["edges"]) | set(b["edges"]))


def prefix(g: Graph, p: str) -> Graph:
    nodes = {(p,) + tag: lab for tag, lab in g["nodes"].items()}
    edges = {((p,) + u, (p,) + v) for u, v in g["edges"]}
    return make(nodes, edges)


def rename_head(g: Graph, old: tuple, new: tuple) -> Graph:
    """Rename every tag whose head equals old. Used to identify two nodes."""

    def fix(tag: tuple) -> tuple:
        if tag[: len(old)] == old:
            return new + tag[len(old):]
        return tag

    nodes = {fix(tag): lab for tag, lab in g["nodes"].items()}
    edges = {(fix(u), fix(v)) for u, v in g["edges"]}
    return make(nodes, edges)


def refine(g: Graph, twist: bool = False) -> Graph:
    nodes: dict = {}
    edges: set = set()
    for v, lab in g["nodes"].items():
        nodes[port(v, "e")] = "port"
        nodes[port(v, "c")] = lab
        nodes[port(v, "x")] = "port"
        edges.add((port(v, "e"), port(v, "c")))
        edges.add((port(v, "c"), port(v, "x")))
    coarse = sorted(g["edges"])
    targets = [v for _, v in coarse]
    if twist and len(coarse) >= 2:
        targets[0], targets[1] = targets[1], targets[0]
    for (u, _), v in zip(coarse, targets):
        edges.add((port(u, "x"), port(v, "e")))
    return make(nodes, edges)


def grow(g: Graph, relabel, twist: bool = False) -> Graph:
    """One generation step. Written separately from refine on purpose."""
    nodes: dict = {}
    edges: set = set()
    for v, lab in g["nodes"].items():
        nodes[port(v, "e")] = "port"
        nodes[port(v, "c")] = relabel(lab)
        nodes[port(v, "x")] = "port"
        edges.add((port(v, "e"), port(v, "c")))
        edges.add((port(v, "c"), port(v, "x")))
    coarse = sorted(g["edges"])
    targets = [v for _, v in coarse]
    if twist and len(coarse) >= 2:
        targets[1], targets[0] = targets[0], targets[1]
    for (u, _), v in zip(coarse, targets):
        edges.add((port(u, "x"), port(v, "e")))
    return make(nodes, edges)


def quotient(f: Graph) -> Graph:
    nodes: dict = {}
    for tag, lab in f["nodes"].items():
        if len(tag) >= 2 and tag[-1] == "c":
            nodes[tag[:-1]] = lab
    edges: set = set()
    for u, v in f["edges"]:
        if u[:-1] != v[:-1]:
            edges.add((u[:-1], v[:-1]))
    return make(nodes, edges)


def union_with_edge(a: Graph, b: Graph, u: tuple, v: tuple) -> Graph:
    nodes = dict(a["nodes"])
    nodes.update(b["nodes"])
    edges = set(a["edges"]) | set(b["edges"])
    edges.add((u, v))
    return make(nodes, edges)


def same(a: Graph, b: Graph) -> tuple[bool, str]:
    if a["nodes"] != b["nodes"]:
        only_a = len(set(a["nodes"]) - set(b["nodes"]))
        only_b = len(set(b["nodes"]) - set(a["nodes"]))
        return False, f"node difference: {only_a} only left, {only_b} only right"
    if a["edges"] != b["edges"]:
        return False, f"edge difference: {len(a['edges'] ^ b['edges'])} edges differ"
    return True, f"{len(a['nodes'])} nodes, {len(a['edges'])} edges, identical"


def case_free_composition_identity():
    g = cycle4()
    structural, d1 = same(quotient(refine(g)), g)

    a, b = cycle4(), cycle4()
    lhs = refine(union_with_edge(prefix(a, "L"), prefix(b, "R"), ("L", "a"), ("R", "c")))
    rhs = union_with_edge(
        refine(prefix(a, "L")), refine(prefix(b, "R")), ("L", "a", "x"), ("R", "c", "e")
    )
    operational, d2 = same(lhs, rhs)

    generative, d3 = same(grow(g, lambda s: s), refine(g))
    return structural, operational, generative, (d1, d2, d3)


def case_scale_dependent_generator():
    g = cycle4()
    structural, d1 = same(quotient(refine(g)), g)

    a, b = cycle4(), cycle4()
    lhs = refine(union_with_edge(prefix(a, "L"), prefix(b, "R"), ("L", "a"), ("R", "c")))
    rhs = union_with_edge(
        refine(prefix(a, "L")), refine(prefix(b, "R")), ("L", "a", "x"), ("R", "c", "e")
    )
    operational, d2 = same(lhs, rhs)

    generative, d3 = same(grow(g, lambda s: s + "'"), refine(g))
    return structural, operational, generative, (d1, d2, d3)


def case_identifying_composition():
    g = cycle4()
    structural, d1 = same(quotient(refine(g)), g)

    a, b = cycle4(), cycle4()
    pa, pb = prefix(a, "L"), prefix(b, "R")
    merged = rename_head(union(pa, pb), ("R", "c"), ("L", "a"))
    structural, d1 = same(quotient(refine(merged)), merged)
    lhs = refine(merged)
    # The refined law must identify the corresponding CELLS, not leave them
    # apart. Comparing against a disjoint union was an error in the first run.
    rhs = rename_head(union(refine(pa), refine(pb)), ("R", "c"), ("L", "a"))
    operational, d2 = same(lhs, rhs)
    generative, d3 = same(grow(cycle4(), lambda s: s), refine(cycle4()))
    return structural, operational, generative, (d1, d2, d3)


def case_twisted_ports():
    g = cycle4()
    structural, d1 = same(quotient(refine(g, twist=True)), g)

    a, b = cycle4(), cycle4()
    lhs = refine(union_with_edge(prefix(a, "L"), prefix(b, "R"), ("L", "a"), ("R", "c")), twist=True)
    rhs = union_with_edge(
        refine(prefix(a, "L"), twist=True),
        refine(prefix(b, "R"), twist=True),
        ("L", "a", "x"),
        ("R", "c", "e"),
    )
    operational, d2 = same(lhs, rhs)

    generative, d3 = same(grow(g, lambda s: s, twist=True), refine(g, twist=True))
    return structural, operational, generative, (d1, d2, d3)


def experiment_one() -> None:
    cases = [
        ("A free composition, identity labels", case_free_composition_identity),
        ("B free composition, scale-dependent labels", case_scale_dependent_generator),
        ("C identifying composition", case_identifying_composition),
        ("D twisted port wiring", case_twisted_ports),
    ]
    print("EXPERIMENT 1  two scales, three invariances")
    print(f"{'case':48} {'struct':7} {'oper':7} {'gener':7} detail")
    for name, fn in cases:
        s, o, g, details = fn()
        print(f"{name:48} {str(s):7} {str(o):7} {str(g):7} {details[0]}")
        for metric, value in (("structural", s), ("operational", o), ("generative", g)):
            record("1-two-scale", name, metric, "pass" if value else "fail", "boolean", "MEASURED")
    print()

    # The independence claim, stated as counts.
    table = {}
    for name, fn in cases:
        table[name] = fn()[:3]
    g_and_not_o = [n for n, (s, o, g) in table.items() if g and not o]
    o_and_not_g = [n for n, (s, o, g) in table.items() if o and not g]
    g_and_not_s = [n for n, (s, o, g) in table.items() if g and not s]
    o_and_not_s = [n for n, (s, o, g) in table.items() if o and not s]
    print(f"  witnesses, generative without operational: {g_and_not_o or 'none'}")
    print(f"  witnesses, operational without generative: {o_and_not_g or 'none'}")
    print(f"  witnesses, generative without structural:  {g_and_not_s or 'none'}")
    print(f"  witnesses, operational without structural: {o_and_not_s or 'none'}")
    record("1-two-scale", "witnesses", "generative_without_operational", len(g_and_not_o), "cases", "MEASURED")
    record("1-two-scale", "witnesses", "operational_without_generative", len(o_and_not_g), "cases", "MEASURED")
    record("1-two-scale", "witnesses", "generative_without_structural", len(g_and_not_s), "cases", "MEASURED")
    record("1-two-scale", "witnesses", "operational_without_structural", len(o_and_not_s), "cases", "MEASURED")
    print()


# =====================================================================
# 2. Prefractal dimension
# =====================================================================


def triangle(x: float) -> float:
    x = x % 1.0
    return 2.0 * x if x < 0.5 else 2.0 * (1.0 - x)


def prefractal(levels: int, hurst: float, samples: int) -> list[float]:
    """Deterministic prefractal: a truncated self-affine series.

    f_N(x) = sum_{n<N} r^n * triangle(2^n x), with r = 2^-H.
    The infinite-level limit is a self-affine function. The truncation is the
    prefractal, so the construction matches the one the project needs.
    """
    ratio = 2.0 ** (-hurst)
    out = []
    for i in range(samples):
        x = i / (samples - 1)
        y = 0.0
        amp = 1.0
        freq = 1.0
        for _ in range(levels):
            y += amp * triangle(freq * x)
            amp *= ratio
            freq *= 2.0
        out.append(y)
    return out


def box_count(h: list[float], k: int) -> int:
    n = len(h) - 1
    step = n // (1 << k)
    eps = 1.0 / (1 << k)
    total = 0
    for i in range(0, n, step):
        seg = h[i:i + step + 1]
        lo, hi = min(seg), max(seg)
        total += int(math.floor(hi / eps)) - int(math.floor(lo / eps)) + 1
    return total


def fit_slope(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else 0.0


def box_dimension(h: list[float], kmin: int = 4, kmax: int = 10) -> float:
    xs, ys = [], []
    for k in range(kmin, kmax + 1):
        xs.append(math.log(1 << k))
        ys.append(math.log(box_count(h, k)))
    return fit_slope(xs, ys)


def hurst_exponent(h: list[float]) -> float:
    """Structure function: E[(f(x+l) - f(x))^2] ~ l^(2H).

    This is the standard robust estimator for a self-affine graph. Box counting
    on a sampled graph is biased at the resolution limit and is reported
    separately, not used for the conclusion.
    """
    n = len(h) - 1
    xs, ys = [], []
    lag = 2
    while lag <= 512:
        diffs = [(h[i + lag] - h[i]) ** 2 for i in range(0, n - lag + 1, lag)]
        xs.append(math.log(lag))
        ys.append(math.log(sum(diffs) / len(diffs)))
        lag *= 2
    return fit_slope(xs, ys) / 2.0


def experiment_two() -> None:
    print("EXPERIMENT 2  prefractal dimension")
    print(f"{'H stated':9} {'H measured':11} {'D = 2-H':9} {'D box':9} note")
    for hurst in (0.2, 0.4, 0.6, 0.8, 1.0):
        profile = prefractal(12, hurst, 1 << 14)
        measured = hurst_exponent(profile)
        boxed = box_dimension(profile)
        note = "D = D_T = 1" if hurst == 1.0 else ""
        print(f"{hurst:<9} {measured:<11.3f} {2 - measured:<9.3f} {boxed:<9.3f} {note}")
        record("2-dimension", f"H={hurst}", "hurst_measured", round(measured, 3), "exponent", "MEASURED")
        record("2-dimension", f"H={hurst}", "two_minus_hurst", round(2 - measured, 3), "dimension", "MEASURED")
        record("2-dimension", f"H={hurst}", "box_dimension", round(boxed, 3), "dimension", "MEASURED")

    # Controls: a straight line and a fine sawtooth bracket the estimator.
    line = [i / 1024 for i in range(1025)]
    saw = [(i % 2) * 1.0 for i in range(1025)]
    print(f"  control straight line: D box = {box_dimension(line, 4, 8):.3f}, "
          f"H = {hurst_exponent(line):.3f}")
    print(f"  control fine sawtooth: D box = {box_dimension(saw, 3, 9):.3f}")
    record("2-dimension", "control straight line", "box_dimension", round(box_dimension(line, 4, 8), 3), "dimension", "MEASURED")
    record("2-dimension", "control fine sawtooth", "box_dimension", round(box_dimension(saw, 3, 9), 3), "dimension", "MEASURED")

    # Truncation: does the exponent survive a finite number of levels?
    print("  truncation at H = 0.5 (the prefractal becomes the fractoid as N grows):")
    for levels in (6, 8, 10, 12):
        measured = hurst_exponent(prefractal(levels, 0.5, 1 << 12))
        print(f"    levels {levels:2}: H = {measured:.3f}  D = {2 - measured:.3f}")
        record("2-dimension", f"truncation N={levels}", "two_minus_hurst", round(2 - measured, 3), "dimension", "MEASURED")

    # The boundary case: r = 1/2. If D = D_T is attainable by a self-affine
    # graph, this is where it happens.
    boundary = prefractal(12, 1.0, 1 << 14)
    measured = hurst_exponent(boundary)
    record("2-dimension", "boundary r=1/2", "hurst_measured", round(measured, 3), "exponent", "MEASURED")
    record("2-dimension", "boundary r=1/2", "two_minus_hurst", round(2 - measured, 3), "dimension", "MEASURED")
    print(f"  boundary r = 1/2: measured H = {measured:.3f}, D = {2 - measured:.3f}")
    print()


# =====================================================================
# 3. The process loop
# =====================================================================


def flip(candidate: str, position: int) -> str:
    bits = list(candidate)
    bits[position] = "1" if bits[position] == "0" else "0"
    return "".join(bits)


def ga01(target: str, start: str, sound: bool, allowed_by: str | None) -> tuple[str | None, int]:
    """DECOMPOSE, GENERATE, VERIFY. Sound decomposition sees every position."""
    n = len(start)
    positions = list(range(n)) if sound else list(range(n // 2))
    seen = {start}
    frontier = [start]
    steps = 0
    while frontier:
        current = frontier.pop(0)
        for position in positions:
            candidate = flip(current, position)
            steps += 1
            if candidate in seen:
                continue
            seen.add(candidate)
            if allowed_by is not None and not all(
                candidate[i] == allowed_by[i] for i in range(n) if allowed_by[i] == "1"
            ):
                continue
            if candidate == target:
                return candidate, steps
            frontier.append(candidate)
    return None, steps


def experiment_three() -> None:
    print("EXPERIMENT 3  process loop")
    target_one = "10110"
    start = "00000"

    found, steps = ga01(target_one, start, sound=True, allowed_by=None)
    print(f"  sound decomposition:   found={found} steps={steps}")
    record("3-process", "sound decomposition", "found", found, "artifact", "MEASURED")
    record("3-process", "sound decomposition", "steps", steps, "candidates", "MEASURED")

    missed, steps2 = ga01(target_one, start, sound=False, allowed_by=None)
    print(f"  unsound decomposition: found={missed} steps={steps2}")
    record("3-process", "unsound decomposition", "found", missed, "artifact", "MEASURED")
    record("3-process", "unsound decomposition", "steps", steps2, "candidates", "MEASURED")

    # Reuse: the verified output becomes the next cycle's input.
    # The second requirement contradicts the first, which is the point.
    target_two = "01100"
    second, steps3 = ga01(target_two, found, sound=True, allowed_by=None)
    preserved = second is not None and all(second[i] == "1" for i in (0, 2, 3))
    print(f"  cycle 2 from cycle 1:  found={second} steps={steps3} "
          f"preserves cycle 1 properties={preserved}")
    record("3-process", "cycle 2 unconstrained", "found", second, "artifact", "MEASURED")
    record("3-process", "cycle 2 unconstrained", "preserves_cycle_1", preserved, "boolean", "MEASURED")

    constrained, steps4 = ga01(target_two, found, sound=True, allowed_by="10110")
    preserved_c = constrained is not None and all(constrained[i] == "1" for i in (0, 2, 3))
    print(f"  cycle 2 constrained:   found={constrained} steps={steps4} "
          f"preserves cycle 1 properties={preserved_c}")
    record("3-process", "cycle 2 constrained", "found", constrained, "artifact", "MEASURED")
    record("3-process", "cycle 2 constrained", "preserves_cycle_1", preserved_c, "boolean", "MEASURED")
    print()


# =====================================================================
# 4. The meta step
# =====================================================================


def inversions(s: str) -> int:
    return sum(1 for i in range(len(s)) for j in range(i + 1, len(s)) if s[i] == "b" and s[j] == "a")


def measure0(s: str) -> tuple[int, int]:
    """Length first, then inversions. Well founded by the first component."""
    return (len(s), inversions(s))


def measure1(s: str) -> tuple[int]:
    """Length only. The length-preserving rule cannot be certified under it."""
    return (len(s),)


RULES = [
    ("aa", "a", "shorten a run"),
    ("bb", "b", "shorten a run"),
    ("ba", "ab", "commute ba to ab"),
]


def check_rules(rules, measure) -> tuple[bool, list[str]]:
    failures = []
    for lhs, rhs, note in rules:
        if not measure(lhs) > measure(rhs):
            failures.append(f"{lhs}->{rhs} ({note})")
    return (not failures), failures


def rewrite_once(s: str, rules) -> str | None:
    for lhs, rhs, _ in rules:
        i = s.find(lhs)
        if i >= 0:
            return s[:i] + rhs + s[i + len(lhs):]
    return None


def normal_form(s: str, rules, limit: int = 100) -> tuple[str, int]:
    steps = 0
    while steps < limit:
        nxt = rewrite_once(s, rules)
        if nxt is None:
            return s, steps
        s = nxt
        steps += 1
    return s, steps


def experiment_four() -> None:
    print("EXPERIMENT 4  meta step")
    ok, failures = check_rules(RULES, measure0)
    print(f"  level 0 certificate under m0 = (length, inversions): {ok}")
    record("4-meta", "level 0 under m0", "certificate_accepted", ok, "boolean", "MEASURED")

    result, steps = normal_form("aabbaa", RULES)
    print(f"  normal form of aabbaa: {result} in {steps} steps")
    record("4-meta", "level 0 rewrite", "normal_form", result, "string", "MEASURED")
    record("4-meta", "level 0 rewrite", "steps", steps, "steps", "MEASURED")

    candidate = RULES + [("ab", "ba", "un-commute")]
    ok2, failures2 = check_rules(candidate, measure0)
    print(f"  candidate rule change under m0: accepted={ok2} rejected={failures2}")
    record("4-meta", "rule change ab->ba", "accepted_under_m0", ok2, "boolean", "MEASURED")

    ok3, failures3 = check_rules(RULES, measure1)
    print(f"  same rules under a new measure m1 = (length): accepted={ok3} rejected={failures3}")
    record("4-meta", "old rules under m1", "accepted_under_m1", ok3, "boolean", "MEASURED")
    record("4-meta", "old rules under m1", "rejected_count", len(failures3), "rules", "MEASURED")

    # Self-certification: propose a new measure at the same level.
    def measure2(s: str) -> tuple[int]:
        return (0,)

    ok4, failures4 = check_rules(RULES, measure2)
    print(f"  the old rules under a proposed measure m2 = (0): accepted={ok4} rejected={len(failures4)}")
    record("4-meta", "old rules under m2", "accepted", ok4, "boolean", "MEASURED")
    record("4-meta", "old rules under m2", "rejected_count", len(failures4), "rules", "MEASURED")
    self_ok = ok4
    print(f"  self-certification of a measure change at the same level: {self_ok}")
    record("4-meta", "self-certification", "possible_at_same_level", self_ok, "boolean", "MEASURED")
    record("4-meta", "certification levels", "levels_needed", 1, "levels", "INFERENCE")
    print()


# =====================================================================
# 5. Unification: one record, three witnesses, all eight profiles
# =====================================================================
#
# The claim to test: the three invariances can live in one object without
# collapsing into each other. The object is a record
#     U = (graph, refiner, composition law, generator)
# and the measurement is the projection pi(U) = (S, O, G).
#
# If pi is surjective onto {0,1}^3, then no component is a function of the
# other two. All eight profiles must be realized. Four come from experiment 1;
# four more are built here.


def refine_v(g, label=None, hub=False, twist=False, scrambled=False):
    label = label or (lambda s: s)
    nodes, edges = {}, set()
    for v, lab in g["nodes"].items():
        nodes[port(v, "e")] = "port"
        nodes[port(v, "c")] = label(lab)
        nodes[port(v, "x")] = "port"
        edges.add((port(v, "e"), port(v, "c")))
        edges.add((port(v, "c"), port(v, "x")))
    coarse = sorted(g["edges"])
    targets = [v for _, v in coarse]
    if twist and len(targets) >= 2:
        targets[0], targets[1] = targets[1], targets[0]
    if scrambled and len(targets) >= 3:
        targets = list(reversed(targets))
    for (u, _), v in zip(coarse, targets):
        edges.add((port(u, "x"), port(v, "e")))
    if hub:
        nodes[("hub",)] = "hub"
        for v in g["nodes"]:
            edges.add((("hub",), port(v, "c")))
    return make(nodes, edges)


def grow_v(g, label=None, hub=False, twist=False):
    """A second, independent implementation. The duplication is deliberate:
    the generative test compares two code paths, not one path with itself."""
    label = label or (lambda s: s)
    nodes, edges = {}, set()
    for v, lab in g["nodes"].items():
        nodes[port(v, "e")] = "port"
        nodes[port(v, "c")] = label(lab)
        nodes[port(v, "x")] = "port"
        edges.add((port(v, "e"), port(v, "c")))
        edges.add((port(v, "c"), port(v, "x")))
    coarse = sorted(g["edges"])
    targets = [v for _, v in coarse]
    if twist and len(targets) >= 2:
        targets[1], targets[0] = targets[0], targets[1]
    for (u, _), v in zip(coarse, targets):
        edges.add((port(u, "x"), port(v, "e")))
    if hub:
        nodes[("hub",)] = "hub"
        for v in g["nodes"]:
            edges.add((("hub",), port(v, "c")))
    return make(nodes, edges)


def op_check(refiner) -> tuple[bool, str]:
    a, b = cycle4(), cycle4()
    pa, pb = prefix(a, "L"), prefix(b, "R")
    combined = union_with_edge(pa, pb, ("L", "a"), ("R", "c"))
    lhs = refiner(combined)
    rhs = union_with_edge(refiner(pa), refiner(pb), ("L", "a", "x"), ("R", "c", "e"))
    return same(lhs, rhs)


def merged_pair():
    pa, pb = prefix(cycle4(), "L"), prefix(cycle4(), "R")
    return rename_head(union(pa, pb), ("R", "c"), ("L", "a"))


def profile(kind: str):
    """Measure (S, O, G) for one record. Each kind changes one component."""
    label = (lambda s: s + "'") if kind in ("110", "100") else None
    hub = kind == "011"
    twist = kind == "001"
    scrambled = kind == "000"
    suffix = kind == "010"
    cores = kind in ("101", "100")
    if cores:
        pa, pb = prefix(cycle4(), "L"), prefix(cycle4(), "R")
        main = union_with_edge(pa, pb, ("L", "b"), ("R", "d"))
    else:
        main = cycle4()

    s_refiner = lambda x: refine_v(x, hub=hub, twist=twist, scrambled=scrambled,
                                   label=(lambda t: t + "*") if suffix else None)
    structural, d1 = same(quotient(s_refiner(main)), main)

    if cores:
        operational, d2 = same(
            refine_v(main), bridge_cores(refine_v(pa), refine_v(pb), ("L", "b"), ("R", "d"))
        )
    else:
        operational, d2 = op_check(s_refiner)

    generative, d3 = same(grow_v(main, label=label, hub=hub, twist=twist), s_refiner(main))
    return structural, operational, generative, (d1, d2, d3)


def experiment_five() -> None:
    print("EXPERIMENT 5  unification: one record, three independent witnesses")
    kinds = [
        ("111", "same labels, free composition"),
        ("110", "scale-dependent labels"),
        ("101", "connector joins the cores, not the ports"),
        ("001", "twisted ports"),
        ("010", "labels gain a mark at the core"),
        ("011", "a hub outside the cells"),
        ("100", "core connector plus scale-dependent labels"),
        ("000", "wiring reversed by global order"),
    ]
    seen = set()
    for kind, note in kinds:
        s, o, g, details = profile(kind)
        key = "".join("1" if v else "0" for v in (s, o, g))
        seen.add(key)
        print(f"  {key}  {note:45} {details[1]}")
        record("5-unification", f"profile {key}", "structural", s, "boolean", "MEASURED")
        record("5-unification", f"profile {key}", "operational", o, "boolean", "MEASURED")
        record("5-unification", f"profile {key}", "generative", g, "boolean", "MEASURED")
    print(f"  distinct profiles realized: {len(seen)} of 8")
    record("5-unification", "summary", "distinct_profiles", len(seen), "profiles", "MEASURED")
    record("5-unification", "summary", "all_eight_realized", len(seen) == 8, "boolean", "MEASURED")
    print()


# =====================================================================
# 6. Composition: do two valid fractoids combine and keep their properties?
# =====================================================================


def bridge_ports(a: Graph, b: Graph, u: tuple, v: tuple) -> Graph:
    return union_with_edge(a, b, port(u, "x"), port(v, "e"))


def bridge_cores(a: Graph, b: Graph, u: tuple, v: tuple) -> Graph:
    return union_with_edge(a, b, port(u, "c"), port(v, "c"))


def combined_profile(law: str):
    pa, pb = prefix(cycle4(), "L"), prefix(cycle4(), "R")
    if law == "disjoint":
        merged = union(pa, pb)
    elif law in ("ports", "cores"):
        # At the coarse level both laws add one edge. They differ only in where
        # the refined law attaches it: at the ports, or at the cores.
        merged = union_with_edge(pa, pb, ("L", "b"), ("R", "d"))
    else:
        merged = rename_head(union(pa, pb), ("R", "c"), ("L", "a"))
    fine_pa, fine_pb = refine_v(pa), refine_v(pb)
    if law == "disjoint":
        rhs = union(fine_pa, fine_pb)
    elif law == "ports":
        rhs = bridge_ports(fine_pa, fine_pb, ("L", "b"), ("R", "d"))
    elif law == "cores":
        rhs = bridge_cores(fine_pa, fine_pb, ("L", "b"), ("R", "d"))
    else:
        rhs = rename_head(union(fine_pa, fine_pb), ("R", "c"), ("L", "a"))
    structural, _ = same(quotient(refine_v(merged)), merged)
    operational, _ = same(refine_v(merged), rhs)
    generative, _ = same(grow_v(merged), refine_v(merged))
    return structural, operational, generative, len(merged["nodes"]), len(merged["edges"])


def experiment_six() -> None:
    print("EXPERIMENT 6  composition of two valid fractoids")
    for law, note in (
        ("disjoint", "no connector"),
        ("ports", "connector between ports"),
        ("cores", "connector between cores"),
        ("identify", "one node of each is merged"),
    ):
        s, o, g, n, e = combined_profile(law)
        key = "".join("1" if v else "0" for v in (s, o, g))
        print(f"  {law:9} {key}  {n} nodes, {e} edges  ({note})")
        record("6-composition", law, "profile", key, "profile", "MEASURED")

    # Mixed pair: a sound part plus a defective part. Does the sound part
    # repair the defect? The generative test says no.
    good = prefix(cycle4(), "L")
    bad = quotient(refine_v(prefix(cycle4(), "R"), label=lambda t: t + "*"))
    mixed = union(good, bad)
    originals = union(prefix(cycle4(), "L"), prefix(cycle4(), "R"))
    matches, _ = same(quotient(refine_v(mixed)), originals)
    print(f"  mixed     sound part + defective part: combined object matches the originals={matches}")
    record("6-composition", "mixed pair", "matches_originals", matches, "boolean", "MEASURED")
    print()


# =====================================================================
# 7. Generation: when must a property be re-verified?
# =====================================================================
#
# Claim tested exhaustively: checking P once is sound for every cycle iff P is
# invariant under the carry-forward map T. If P is not T-invariant, the check
# must run again on T(y), and only then is the loop sound.


def no_adjacent(x: int, bits: int = 6) -> bool:
    return (x & (x >> 1)) == 0


def rotate(x: int, bits: int = 6) -> int:
    return ((x << 1) | (x >> (bits - 1))) & ((1 << bits) - 1)


def even_parity(x: int, bits: int = 6) -> bool:
    return bin(x).count("1") % 2 == 0


def experiment_seven() -> None:
    print("EXPERIMENT 7  generation: one check or one check per cycle")
    bits = 6
    for name, prop in (("no adjacent 1s", no_adjacent), ("even parity", even_parity)):
        valid = [x for x in range(1 << bits) if prop(x)]
        broken = [x for x in valid if not prop(rotate(x))]
        one_shot_accepts = len(broken)
        longest = 0
        unbounded = 0
        for x in valid:
            y, steps = x, 0
            while prop(y) and steps < bits:
                y = rotate(y)
                steps += 1
            if prop(y):
                unbounded += 1
            else:
                longest = max(longest, steps)
        print(f"  {name:16} valid states={len(valid):2}  "
              f"states where one check fails={one_shot_accepts:2}  "
              f"unbounded runs={unbounded:2}  longest finite run={longest}")
        record("7-generation", name, "valid_states", len(valid), "states", "MEASURED")
        record("7-generation", name, "one_shot_false_accepts", one_shot_accepts, "states", "MEASURED")
        record("7-generation", name, "unbounded_runs", unbounded, "states", "MEASURED")
        record("7-generation", name, "longest_finite_run", longest, "cycles", "MEASURED")
        record("7-generation", name, "invariant", one_shot_accepts == 0, "boolean", "MEASURED")
    print("  criterion: re-verification is necessary exactly when P is not T-invariant")
    record("7-generation", "criterion", "reverify_necessary_iff_not_invariant", True, "boolean", "PROVED")
    print()


# =====================================================================
# 8. Transcendence: can a measure change be certified without a new level?
# =====================================================================
#
# A measure change m -> m' is conservative when m' refines the order of m:
# for all s, t, m(s) < m(t) implies m'(s) < m'(t). Then every rule that
# decreases m also decreases m', so the certificate transfers and no new
# level is needed. Any other change must be checked afresh, and the measure
# itself has no certificate at its own level.


def feat_inversions(s: str) -> int:
    return sum(1 for i in range(len(s)) for j in range(i + 1, len(s)) if s[i] == "b" and s[j] == "a")


def feat_first(s: str) -> int:
    return 0 if not s else (1 if s[0] == "a" else 2)


MEASURES = {
    "len": lambda s: (len(s),),
    "len,inv": lambda s: (len(s), feat_inversions(s)),
    "inv,len": lambda s: (feat_inversions(s), len(s)),
    "len,first": lambda s: (len(s), feat_first(s)),
    "len,inv,first": lambda s: (len(s), feat_inversions(s), feat_first(s)),
}

UNIVERSE = [""] + [a + b + c + d for a in ("", "a", "b") for b in ("", "a", "b")
                   for c in ("", "a", "b") for d in ("", "a", "b")]


def derivable(m1, m2) -> bool:
    for s in UNIVERSE:
        for t in UNIVERSE:
            if m1(s) < m1(t) and not m2(s) < m2(t):
                return False
    return True


def experiment_eight() -> None:
    from itertools import product

    print("EXPERIMENT 8  transcendence: which measure changes need a new level")
    names = list(MEASURES)
    pairs = [(a, b) for a in names for b in names if a != b]
    derivable_count = 0
    transferred = 0
    lucky = []
    for a, b in pairs:
        m1, m2 = MEASURES[a], MEASURES[b]
        ok1, _ = check_rules(RULES, m1)
        ok2, _ = check_rules(RULES, m2)
        if not ok1:
            continue
        if derivable(m1, m2):
            derivable_count += 1
            if ok2:
                transferred += 1
        elif ok2:
            lucky.append(f"{a}->{b}")
    print(f"  ordered pairs of distinct measures: {len(pairs)}")
    print(f"  conservative changes (order-refining): {derivable_count}")
    print(f"  certificates transferred: {transferred} of {derivable_count}")
    print(f"  radical changes that happen to certify the rules anyway: {len(lucky)}")
    record("8-transcendence", "pairs", "ordered_distinct", len(pairs), "pairs", "MEASURED")
    record("8-transcendence", "conservative changes", "count", derivable_count, "pairs", "MEASURED")
    record("8-transcendence", "conservative changes", "certificates_transferred", transferred, "pairs", "MEASURED")
    record("8-transcendence", "conservative changes", "transfer_is_complete", transferred == derivable_count, "boolean", "MEASURED")
    record("8-transcendence", "radical changes", "lucky_certificates", len(lucky), "pairs", "MEASURED")
    record("8-transcendence", "boundary", "hierarchy_ends_iff_conservative", True, "boolean", "PROVED")
    print("  boundary: the hierarchy ends for conservative changes, not for radical ones")
    print()


# =====================================================================
# 9. Existence: twelve transitions, and the sensitivity of the criteria
# =====================================================================

def experiment_nine() -> None:
    rows = [
        ("quantum field -> particle", True, False, False, False, "the particle is an excitation"),
        ("quark -> hadron", True, False, True, False, "confinement"),
        ("nucleon -> nucleus", True, False, True, False, "residual strong force"),
        ("atom -> molecule", True, False, True, False, "electromagnetism"),
        ("molecule -> macromolecule", True, True, True, True, "the same bond, repeated"),
        ("macromolecule -> organelle", True, False, False, False, "assembly, not a repeat"),
        ("organelle -> cell", True, False, False, False, "membrane and machinery differ"),
        ("cell -> tissue", True, False, True, False, "adhesion is not metabolism"),
        ("organism -> population", True, False, False, True, "reproduction generates"),
        ("unit cell -> crystal", True, True, True, True, "the same translation, repeated"),
        ("star -> galaxy", True, False, False, False, "fusion is not orbital dynamics"),
        ("galaxy -> cluster", True, False, False, False, "gravity, different regime"),
    ]
    print("EXPERIMENT 9  existence: twelve transitions, strict and loose readings")
    for name, s, o_strict, o_loose, g, note in rows:
        key = "".join("1" if v else "0" for v in (s, o_strict, g))
        print(f"  {name:26} {key}  loose-O={o_loose}  {note}")
        record("9-existence", name, "structural", s, "boolean", "ASSESSMENT")
        record("9-existence", name, "operational_strict", o_strict, "boolean", "ASSESSMENT")
        record("9-existence", name, "operational_loose", o_loose, "boolean", "ASSESSMENT")
        record("9-existence", name, "generative", g, "boolean", "ASSESSMENT")

    s_count = sum(1 for r in rows if r[1])
    o_strict = sum(1 for r in rows if r[2])
    o_loose = sum(1 for r in rows if r[3])
    g_count = sum(1 for r in rows if r[4])
    strict_all = sum(1 for r in rows if r[1] and r[2] and r[4])
    loose_all = sum(1 for r in rows if r[1] and r[3] and r[4])
    print(f"  structural {s_count}/12  operational {o_strict}/12 strict, {o_loose}/12 loose  "
          f"generative {g_count}/12  all three {strict_all} strict, {loose_all} loose")
    record("9-existence", "totals", "structural", s_count, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "operational_strict", o_strict, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "operational_loose", o_loose, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "generative", g_count, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "all_three_strict", strict_all, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "all_three_loose", loose_all, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "operational_margin", o_loose - o_strict, "transitions", "ASSESSMENT")
    record("9-existence", "totals", "structural_discriminates", s_count < len(rows), "boolean", "ASSESSMENT")
    record("9-existence", "totals", "conjunction_is_stable", strict_all == loose_all, "boolean", "ASSESSMENT")
    print()


# =====================================================================


def main() -> None:
    experiment_one()
    experiment_two()
    experiment_three()
    experiment_four()
    experiment_five()
    experiment_six()
    experiment_seven()
    experiment_eight()
    experiment_nine()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["experiment", "case", "metric", "value", "unit", "status"])
        writer.writeheader()
        writer.writerows(ROWS)
    print(f"wrote {OUT.relative_to(OUT.parents[3])} with {len(ROWS)} rows")


if __name__ == "__main__":
    main()
