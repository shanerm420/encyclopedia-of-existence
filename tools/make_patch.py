#!/usr/bin/env python3
"""Build one unified patch against committed baseline 2d8bca8."""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "/tmp/patchrepo"

EDITS = []


def edit(path, old, new):
    EDITS.append((path, old, new))


# ---- 1. miniature-01.md : Carnot illustrative comparison ------------------
edit(
    "research/encyclopedia/miniature-01.md",
    "**This is a hard limit, not an engineering shortfall.** A steam plant at 600 K "
    "exhausting at 300 K cannot exceed 50%, however well it is built. **In the United "
    "States in 2019 the conversion from fuel to electricity ran at about 37%**: 38 quads "
    "of energy went in and 14 quads of electricity came out, the rest leaving as waste heat.",
    "**This is a hard limit, not an engineering shortfall.** An illustrative plant with a hot "
    "reservoir at **800 K** and a cold reservoir at **300 K** cannot exceed "
    "`1 − 300/800 = 62.5%`, however well it is built. **Those are illustrative reservoir "
    "temperatures, not the measured temperatures of any real plant.** A real comparison must "
    "name the actual hot and cold reservoirs, their temperatures, and the thermodynamic model "
    "used.\n\n"
    "**In the United States in 2019 the conversion from fuel to electricity ran at about "
    "37%** (`C-ENERGY-007`, EIA, fleet-wide). That figure is **25.5 percentage points below the "
    "illustrative 62.5% ceiling**. **The 37% is a fleet-wide, fuel-to-electricity average, and "
    "the ceiling describes a hypothetical 800 K / 300 K plant.** The 25.5 points are therefore "
    "an arithmetic difference between two different objects. **They are not a measured "
    "plant-specific efficiency gap, and no single installation is being described.** "
    "The 37% comes from 38 quads of energy in and 14 quads of electricity out, the rest "
    "leaving as waste heat.",
)

edit(
    "research/encyclopedia/miniature-01.md",
    "**Worked check:** `1 − 300/600 = 0.5`. A plant exhausting at 300 K from 900 K would be "
    "capped at `1 − 300/900 = 0.667`. **Class: MATHEMATICAL.** The arithmetic is mine; the "
    "ceiling is a theorem, not a calculation.",
    "**Worked check:** `1 − 300/800 = 0.625` for the illustrative pair, and "
    "`1 − 300/900 = 0.667` for a hotter source. **Class: ANALYTIC.** The arithmetic is mine; "
    "the ceiling is a theorem, not a calculation. **Revision 5 replaced a 600 K example, which "
    "gave 50%, because readers took it for plant data.**",
)

# ---- 2. miniature-02.md : ATP active claim --------------------------------
edit(
    "research/encyclopedia/miniature-02.md",
    "| The body turns over about 60 kg of ATP a day | BioNumbers `BNID 105606`, citing Buono "
    "and Kolkhorst, *Adv Physiol Educ* 25:70–71, 2001. **Excerpt read; the article itself not "
    "opened** | An **estimate**: 0.136 kg of ATP per litre of oxygen consumed; 438 L of oxygen "
    "for a marathon gives about 60 kg | **Not a measurement of ATP.** It is a derivation from "
    "an assumed stoichiometry, and the assumption was 36 ATP per glucose |",
    "| The body turns over about **48 to 53 kg** of ATP a day | BioNumbers `BNID 105606`, "
    "citing Buono and Kolkhorst, *Adv Physiol Educ* 25:70–71, 2001. **Excerpt read; the "
    "article itself not opened** | The source reports 0.136 kg of ATP per litre of oxygen "
    "consumed, applied to 438 L. **That is the withdrawn basis: it assumes 36 ATP per glucose, "
    "and it yields about 59.5–60 kg, not 48–53 kg** | **Not a measurement of ATP.** The "
    "corrected range is a separate calculation: 29–32 ATP per glucose at the same oxygen "
    "volume gives 0.109–0.121 kg/L, hence 48–53 kg. See `ATP-RETRACTION-001` |",
)

edit(
    "research/encyclopedia/miniature-02.md",
    "**A theoretical ceiling and an achieved yield differ by a factor of two**, and the popular "
    "version of the photosynthesis number silently swaps them.",
    "```text\n"
    "CORRECTION_RECORD\n"
    "ID: ATP-RETRACTION-001\n"
    "STATUS: WITHDRAWN\n"
    "OLD_VALUE: 36 ATP per glucose, giving about 59.5–60 kg of ATP turnover per day\n"
    "REASON: Outdated ATP-yield assumption. The conventional range is 29–32 per glucose\n"
    "CORRECTED_CLAIMS: C-ENERGY-001, C-ENERGY-002\n"
    "END_CORRECTION_RECORD\n"
    "```\n\n"
    "**A theoretical ceiling and an achieved yield differ by a factor of two**, and the popular "
    "version of the photosynthesis number silently swaps them.",
)

# ---- 3. audit-01.md : arithmetic check -----------------------------------
edit(
    "research/encyclopedia/audit-01.md",
    "| Carnot, 600 K / 300 K | 50% | `0.5000` | **Match** |",
    "| Carnot, illustrative 800 K / 300 K | 62.5% | `0.6250` | **Match** — revision 3 of the "
    "audit replaces the 600 K row, which validated a comparison no longer used |",
)


def main():
    if os.path.isdir(BASE):
        shutil.rmtree(BASE)
    os.makedirs(BASE)
    subprocess.run(["git", "init", "-q", BASE], check=True)
    for sub in ("research/encyclopedia", "scripts"):
        os.makedirs(os.path.join(BASE, sub), exist_ok=True)
        src = os.path.join(ROOT, sub)
        for name in sorted(os.listdir(src)):
            shutil.copy2(os.path.join(src, name), os.path.join(BASE, sub, name))
    env = dict(os.environ, GIT_AUTHOR_NAME="baseline", GIT_AUTHOR_EMAIL="b@x",
               GIT_COMMITTER_NAME="baseline", GIT_COMMITTER_EMAIL="b@x")
    subprocess.run(["git", "-C", BASE, "add", "-A"], check=True, env=env)
    subprocess.run(["git", "-C", BASE, "commit", "-qm", "baseline"], check=True, env=env)

    for path, old, new in EDITS:
        full = os.path.join(BASE, path)
        with open(full, encoding="utf-8") as fh:
            text = fh.read()
        if text.count(old) != 1:
            print(f"FAIL {path}: expected 1 match, found {text.count(old)}")
            return 2
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(text.replace(old, new))

    diff = subprocess.run(["git", "-C", BASE, "diff"], capture_output=True, text=True)
    out = os.path.join(ROOT, "out", "encyclopedia-corrections.patch")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(diff.stdout)
    print(diff.stdout.count("\n@@"), "hunks")
    print("patch bytes:", len(diff.stdout.encode()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
