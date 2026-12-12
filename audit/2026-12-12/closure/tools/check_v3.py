#!/usr/bin/env python3
"""v3 invariants: the contract the study documents and screens must satisfy.

Text-only. Screen behaviour is covered by prototype/screen-tests.js.
The ethics gate is a release gate, not a contract invariant: it can be excluded
from the count so that mutation coverage measures the contract, not the gate.

Run from the repository root:
    python3 audit/2026-12-12/closure/tools/check_v3.py
Exit 0: all invariants hold. Exit 2: at least one does not (fail closed).
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
PATHS = {
    "protocol": "research/architecture/learner-test-protocol.md",
    "marker": "research/architecture/marker-packet.md",
    "control": "research/architecture/control-pack.md",
    "engine": "prototype/reconstruction.html",
    "diamond": "prototype/reconstruction-diamond.html",
    "register": "research/encyclopedia/claim-register.md",
}


def load(root: pathlib.Path = ROOT) -> dict:
    return {key: (root / path).read_text(encoding="utf-8") for key, path in PATHS.items()}


def evaluate(t: dict, gates: bool = True):
    checks = []

    def need(cond: bool, msg: str) -> None:
        checks.append((bool(cond), msg))

    # Protocol
    need("# Blinded learner test — protocol and rubric (v3)" in t["protocol"], "R05 protocol header is v3")
    need("RECONSTRUCT / CAUTIOUS / CORRECT / NEITHER" in t["protocol"], "R05 gate lists CAUTIOUS")
    need("**Route R — reconstruction.**" in t["protocol"], "R05 Route R exists")
    need("**Route C — calibrated uncertainty.**" in t["protocol"], "R05 Route C exists")
    need("D3 ≥ 2" in t["protocol"], "R06 Route R requires D3 >= 2")
    need("NOTHING-TO-KEEP" in t["protocol"], "R06 NOTHING-TO-KEEP exists")
    need("OVER-KEEP" in t["protocol"], "R06 OVER-KEEP exists")
    need("both must be human" in t["protocol"], "R07 two human markers")
    need("denominator" in t["protocol"].lower(), "R09 denominator defined")
    need("third marker" in t["protocol"], "R08 third marker decides")

    # Marker packet
    need("Both markers are human" in t["marker"], "R07 packet states human markers")
    need("Three flags" in t["marker"], "R06 packet has three flags")
    need("Route C" in t["marker"], "R05 packet has Route C")
    need("OVER-KEEP" in t["marker"], "R06 packet has OVER-KEEP")

    # Control pack
    need("The Two Reservoirs" in t["control"], "R10 control engine sheet")
    need("Two Forms of Carbon" in t["control"], "R10 control diamond sheet")
    need("Step 1" not in t["control"], "R10 control has no step framing")

    # Engine screen
    need("An illustrative heat engine" in t["engine"], "R01 engine evidence text")
    need("SCREEN_VERSION" in t["engine"], "R03 engine version field")
    need("Content hash (FNV-1a 32-bit, not cryptographic)" in t["engine"], "R03 engine hash line")
    need("higher than the ceiling" not in t["engine"], "R01 old forced diagnosis absent")
    need('value="held"' in t["engine"] and 'value="unsure"' in t["engine"], "R05 held and unsure options")
    need("isNothing(state.survived) || state.survived.length >= 20" in t["engine"],
         "R02 engine accepts nothing in survived")
    for sid in ["s2", "s3", "s4", "s5", "s6", "s7"]:
        need(f'id="{sid}" class="locked" inert' in t["engine"], f"R01 {sid} is inert")

    # Diamond screen
    need("SCREEN_VERSION" in t["diamond"], "R03 diamond version field")
    need("CONTESTED" in t["diamond"], "R18 contested status in reveal")
    need("isNothing(state.survived) || state.survived.length >= 20" in t["diamond"],
         "R02 diamond accepts nothing in survived")
    need('value="held"' in t["diamond"], "R05 diamond held option")

    # Claim register
    need("C-CHEM-003" in t["register"], "R18 claim exists")
    need("CONTESTED" in t["register"], "R18 claim marked contested")

    if gates:
        ethics = ROOT / "research/architecture/ethics-basis.md"
        if ethics.exists():
            text = ethics.read_text(encoding="utf-8").lower()
            need("decision" in text and "date" in text, "R13 ethics file is a decision, not a stub")
        else:
            need(False, "R13 ethics basis file absent (gate closed)")

    return [m for ok, m in checks if not ok], len(checks)


def failures(t: dict, gates: bool = True) -> list:
    return evaluate(t, gates)[0]


def main() -> int:
    bad, total = evaluate(load())
    print(f"invariants: {total}  failed: {len(bad)}")
    for msg in bad:
        print("  FAIL", msg)
    return 0 if not bad else 2


if __name__ == "__main__":
    sys.exit(main())
