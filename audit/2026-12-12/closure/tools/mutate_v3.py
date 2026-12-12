#!/usr/bin/env python3
"""Mutation tests for the v3 invariant checker.

Each case breaks one contract invariant in an in-memory copy and requires the
checker to report at least one failure. Release gates are excluded so that the
result measures the contract, not the open ethics gate.

Run from the repository root:
    python3 audit/2026-12-12/closure/tools/mutate_v3.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_v3  # noqa: E402

CASES = [
    ("protocol", "# Blinded learner test — protocol and rubric (v3)",
     "# Blinded learner test — protocol and rubric (v2)"),
    ("protocol", "RECONSTRUCT / CAUTIOUS / CORRECT / NEITHER", "RECONSTRUCT / CORRECT / NEITHER"),
    ("protocol", "**Route C — calibrated uncertainty.**", "**Route X.**"),
    ("protocol", "D3 ≥ 2", "D3 ≥ 1"),
    ("protocol", "NOTHING-TO-KEEP", "NOTHING"),
    ("protocol", "OVER-KEEP", "OVER-DISCARD"),
    ("protocol", "both must be human", "are required"),
    ("protocol", "denominator", "sample"),
    ("protocol", "third marker", "coordinator"),
    ("marker", "Three flags", "Two flags"),
    ("control", "The Two Reservoirs", "The Engine"),
    ("control", "## 8. What this arm cannot show", "## Step 1\n\n## 8. What this arm cannot show"),
    ("engine", "An illustrative heat engine", "A steam plant"),
    ("engine", "SCREEN_VERSION", "SCREEN_V"),
    ("engine", "isNothing(state.survived) || state.survived.length >= 20",
     "state.survived.length >= 20"),
    ("engine", 'id="s4" class="locked" inert', 'id="s4" class="locked"'),
    ("diamond", "CONTESTED", "KNOWN"),
    ("diamond", "isNothing(state.survived) || state.survived.length >= 20",
     "state.survived.length >= 20"),
    ("register", "CONTESTED", "KNOWN"),
    ("register", "C-CHEM-003", "C-CHEM-999"),
]


def main() -> int:
    texts = check_v3.load()
    caught = 0
    for key, old, new in CASES:
        if old not in texts[key]:
            print("SKIP (text absent)", key, repr(old[:40]))
            continue
        mutated = dict(texts)
        mutated[key] = texts[key].replace(old, new)
        bad = check_v3.failures(mutated, gates=False)
        if bad:
            caught += 1
            print(f"CAUGHT {key}: {bad[0]}")
        else:
            print(f"MISSED {key}: {old[:50]}")
    total = len(CASES)
    print(f"mutations: {total}  caught: {caught}")
    return 0 if caught == total else 1


if __name__ == "__main__":
    sys.exit(main())
