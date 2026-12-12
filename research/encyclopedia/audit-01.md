# Audit 01 — three-domain scientific verification

| Field | Value |
| --- | --- |
| Kind | Audit. Claim-to-source register, recalculation, correction matrix |
| Status | `VERIFIED IN PART` |
| Origin | Shane Marshall's Major Sprint 02, 12 December 2026. Revised for Sprint 03 |
| What it is not | Not an independent review. Atlas wrote the chapters and Atlas ran this audit. **That is not independence** |
| Revision | 2 |

## 0. What revision 2 changes

| Change | Reason |
| --- | --- |
| §5 counted four accidental characters, not ten | **Revision 1 said "the 10-character defects". The count is four**: one zero-width space, two Chinese characters, one soft hyphen |
| §4 added as a correction matrix with the exact replacement text | A correction record is not an applied correction. The matrix makes applying it mechanical |
| Game 01 redesigned in full | The single-efficiency-readout defect |
| The ATP gas-volume question left open, as directed | The original article is not opened, so the reference conditions are not established |

**Independence is still not achieved.** This remains a self-audit.

## 1. Claim-to-source register — `D01`

| ID | Claim as written | Source, and how far it was read | What it establishes | What it does not | Status |
| --- | --- | --- | --- | --- | --- |
| `S01` | Transmission and distribution losses are about 5% | EIA FAQ, "How much electricity is lost in transmission and distribution". **Page read** | "About 5%", averaged 2018–2022, United States | Not a global figure, not a single line | **VERIFIED, scope limited** |
| `S02` | A real plant converts 33 to 40% of fuel energy to electricity | EIA, "More than 60% of energy used for electricity generation is lost in conversion". **Page read** | 2019: 38 quads in, 14 out — about 37% | Nothing about a particular plant | **VERIFIED** |
| `S03` | Efficiency = 3,412 Btu ÷ heat rate | EIA FAQ, "What is the efficiency of different types of power plants". **Page read** | The formula; 10,500 Btu → 33%, 7,500 → 45% | Nothing about the Carnot ceiling | **VERIFIED** |
| `S04` | Lithium-ion cells store 150 to 250 Wh/kg | NASA, *Guidelines on Lithium-ion Battery Use in Space Applications*; a university energy institute page. **Excerpts read** | A state-of-the-art **cell** exceeds 150 Wh/kg; commercial ranges are quoted at 100–250 and 160–300 | **Not pack-level.** Not a validated upper bound | **VERIFIED AS A CELL FIGURE, boundary must be said** |
| `S05` | ATP turnover is about 60 kg a day | BioNumbers `BNID 105606`, citing Buono and Kolkhorst 2001. **Record read; article not opened** | An estimate: 0.136 kg ATP per litre of oxygen; 438 L gives 59.6 kg | **Not a measurement.** Three assumptions behind it | **ESTABLISHED AS AN ESTIMATE** |
| `S06` | The same, clinically | *StatPearls*, "Physiology, Adenosine Triphosphate". **Excerpt read** | 100 to 150 mol per day | Same: a derived accounting | **ESTABLISHED AS AN ESTIMATE** |
| `S07` | Photosynthetic ceiling 4.6% C3, 6% C4 | Zhu, Long and Ort 2010, **quoted in** *J Exp Bot* 72(17) 2021. **Original not opened** | A theoretical maximum at 30 °C and 380 ppm | Not the achieved yield | **ESTABLISHED AS A CEILING, secondary source** |

## 2. Independent recalculation

| Figure | Stated | Recomputed | Result |
| --- | --- | --- | --- |
| Carnot, illustrative 800 K / 300 K | 62.5% | `0.6250` | **Match** — revision 3 of the audit replaces the 600 K row, which validated a comparison no longer used |
| Carnot, 900 K / 300 K | 66.7% | `0.6667` | **Match** |
| 2,000 kcal in joules | 8.4 MJ | `8,368,000 J` | **Match** |
| 1 kWh in joules | 3.6 MJ | `3.6 × 10⁶` | **Match** |
| 100–150 mol ATP as mass | 50–76 kg | `50.7`, `76.1` kg | **Match** |
| 438 L O₂ at 0.136 kg/L | 60 kg | `59.6 kg` | **Match** |
| 18.25 kg per 134.4 L O₂ | 0.136 | `0.1358` | **Match, internally consistent** |
| Ceiling ÷ achieved | the superseded two-fold phrasing, retained here as the defect under audit | C3 `1.92×`, C4 `1.62×` | **Right for C3, too strong for C4.** Revision 3: the ratio is `C-ENERGY-005`; the phrase is recorded, not used |
| 42 = pronic(6) | index 6 | `6 × 7 = 42` | **Match** |

### 2.1 The ATP gas-volume question — left open, as directed

The derivation converts 6 mol O₂ to **134.4 L**. That is the molar volume at 0 °C and 1 atm. At 310 K the same gas is 152.6 L.

```text
6 × 22.414         = 134.5 L  at 273 K
6 × 22.414 × 310/273 = 152.6 L  at 310 K
```

**What I cannot say:** whether the original article reports its oxygen consumption at standard conditions. Physiological gas volumes are commonly corrected to STPD for exactly this reason.

**So the finding is narrow and I will not widen it.** The arithmetic is consistent under standard conditions. **Whether the article's 438 L is on that basis is unknown, because the article has not been read.** The correction to the chapter is therefore about **status**, not about the number: the figure is a calculation with three assumptions, and must say so.

## 3. Correction matrix — the exact replacement text

**Eight corrections. Every one comes from a source row or a recalculation. Nothing was changed to agree with another document.**

| # | Original | Location | Finding | Corrected text | Propagates to |
| --- | --- | --- | --- | --- | --- |
| C1 | "ATP turnover per day in an adult: tens of kilograms, commonly stated as 50 to 75 kg" with class `UNRESOLVED` | `miniature-01` §3.4 | `S05`, `S06` | "**50 to 76 kg, derived twice from different accountings** (100–150 mol; 0.136 kg per litre O₂ × 438 L). **A calculation under three assumptions — 36 ATP per glucose, standard-temperature gas volume, complete oxidation. Not a measurement.**" Class: `ESTABLISHED AS AN ESTIMATE` | `D01`, episode 01 (no change needed), audit §2 |
| C2 | "theoretical ceiling near 4.6% for C3 plants, about 6% for C4; field values far lower", `UNRESOLVED` | `miniature-01` §3.4 | `S07` | "**Ceiling 4.6% (C3) and 6.0% (C4)** at 30 °C and 380 ppm. **Achieved: about 2.4% and 3.7%** over a season; 3.5% and 4.3% briefly. The ceiling is 1.92 times the C3 yield and 1.62 times the C4 yield" | `D01`, audit §2 |
| C3 | "roughly 150 to 250 Wh per kg at cell level" | `miniature-01` §3.5 | `S04` | "**Above 150 Wh/kg at cell level** in state-of-the-art cells; commercial ranges are quoted at 100–300. **Pack-level figures are lower**" | `D01` §3.5 |
| C4 | Grid losses not stated in a source row | `miniature-01` §3.5 (absent) | `S01` | Add: "**US transmission and distribution losses averaged about 5%, 2018–2022 (EIA).** A local figure can differ" | `D01` |
| C5 | "about 33 to 40%" | `miniature-01` §3.3 | `S02`, `S03` | "**About 37% in the US in 2019** (38 quads in, 14 out). **Efficiency = 3,412 Btu ÷ heat rate**" | `D01` §3.3 |
| C6 | Game 01: one efficiency readout, one implied ceiling | Spec 01 | Audit §4 | **Full redesign below** | Spec 01 |
| C7 | the superseded two-fold phrasing | `audit-01` §0 and the C2 row | Recalculation | "**1.92 for C3, 1.62 for C4**" | This file |
| C8 | "the 10-character defects" | `audit-01` §5 (rev 1) | Count | "**Four unintended characters: one zero-width space, two Chinese characters, one soft hyphen**" | This file |

**Applied?** C7 and C8 are applied in this revision, because they are in this file. **C1 to C6 are NOT applied**; they change `miniature-01`, a 19,568-byte file whose transport replaces it whole.

## 4. Game 01 — redesign, because the old model was false

**Defect:** the ceiling `η = 1 − Tc/Th` needs two temperatures. The old game showed one efficiency and implied one maximum.

| Element | Redesigned specification |
| --- | --- |
| Objective | The learner can state that the ceiling depends on **both** reservoir temperatures, and that a real engine sits below it |
| Core mechanic | The player sets a **hot** reservoir and a **cold** reservoir, then runs an engine between them |
| Temperatures | **Kelvin, stated as absolute.** Entering 27 °C shows as 300 K. Entering a negative Celsius value is refused with the reason |
| Display | **Two readouts, always visible together: the theoretical ceiling, and the engine's actual efficiency** |
| Interaction | Change either reservoir. The ceiling moves. **Raise the cold reservoir alone and the ceiling falls** — the case a single-temperature game cannot teach |
| Rules | Actual efficiency never exceeds the ceiling. If the player raises the hot reservoir to chase efficiency, a fuel-cost meter rises with it |
| Feedback | When the player builds an engine above the ceiling, the game **runs it, shows it failing, and explains which assumption it broke** |
| Progression | 1: fix both, observe the gap. 2: raise the hot side. 3: **raise the cold side** — the counter-intuitive level. 4: build to a real engine's efficiency (about 37%) and see what ceiling that implies |
| Understanding | **The ceiling is a property of the two temperatures, not of the machine's quality** |
| Links | `D01` §3.3 principle 3; episode 01's hum |

**This is not cosmetic.** The old model rewarded a false inference and would have produced a learner who believes in a universal efficiency limit.

## 5. Relationship register

| # | Relationship | Disposition |
| --- | --- | --- |
| R01 | Energy → reactions | **Supported** |
| R03 | Energy → information | **Supported with limitations** — the minimum cost applies to erasure, not to every operation |
| R05 | Energy → climate | **Supported** |
| R23 | Fire and respiration | **Analogical only as an explanation** |
| R24 | DNA as a code | **Analogical under pressure** |
| R26 | Species concept | **Contested** |
| R14 | Climate → dynasties | **Not rejected. Needs case evidence.** Climate contributes; a single cause will not carry it. **Not yet investigated** |
| R02, R04, R06–R13, R15–R22, R25, R27, R28 | — | **NOT YET INVESTIGATED** — 21 relationships |

## 6. Unintended characters

**Four, in two files. None corrected, because both files need whole-file transport.**

| File | Character | Where | Count |
| --- | --- | --- | --- |
| `miniature-01.md` | Zero-width space `U+200B` | Heading 3.6, between `c` and `o` of "Misconceptions" | 1 |
| `miniature-02.md` | Chinese characters `U+590D` and `U+6742` | `D03` misconceptions, row 4, in place of "complex" | 2 |
| `miniature-02.md` | Soft hyphen `U+00AD` | Game 03 rules, inside "Population" | 1 |

**Total: four.**

## 7. What is not done

| Item | Status |
| --- | --- |
| C1–C6 applied to `miniature-01` | **No** |
| `D02` sources | **None inspected** |
| `D03` sources | **None inspected** |
| 21 relationships | Not examined |
| Independent reviewer | **None** |
| Cross-domain propagation | **Not done** — the corrections exist in one table only |

## 8. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `c88b0ce` | 12 December 2026 | Seven `D01` claims against sources; all figures recalculated; the standard-temperature assumption found; six relationships dispositioned |
| 2 | this commit | 12 December 2026 | The character count corrected from ten to four; eight-row correction matrix with exact replacement text; Game 01 redesigned with two reservoirs and absolute temperatures; the ATP gas-volume question narrowed to what the evidence supports |
