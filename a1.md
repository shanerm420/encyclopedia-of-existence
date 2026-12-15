# Audit 01 — three-domain scientific verification

| Field | Value |
| --- | --- |
| Kind | Audit. Claim-to-source register, independent recalculation, relationship dispositions |
| Status | `VERIFIED IN PART` |
| Origin | Shane Marshall's Major Sprint 02, 12 December 2026 |
| What it is not | Not an independent review. Atlas wrote the chapters and Atlas ran this audit. **That is not independence** |
| Revision | 1 |

## 0. The independence problem, stated first

**The rule from the sprint: a review is not independent merely because a second agent performed it.**

This audit was performed by the author of the chapters. It is a **self-audit**, and its findings are weaker than an independent review would be. It is recorded as `SELF-AUDIT`, not as `INDEPENDENT REVIEW`.

| Requirement | Done |
| --- | --- |
| Sources opened | **7 claims**, D01 only |
| Numbers independently recalculated | **Yes**, every stated figure |
| Adversarial relationship review | **Partial**, 6 of 28 examined |
| D02 and D03 source audits | **Not started** |
| Independent reviewer | **None** |

## 1. Claim-to-source register — `D01`

| ID | Claim as written | Source, and how far it was read | What it establishes | What it does not | Status |
| --- | --- | --- | --- | --- | --- |
| `S01` | Transmission and distribution losses are about 5% | EIA FAQ "How much electricity is lost in transmission and distribution". **Page read** | "About 5%" averaged 2018–2022 in the US | Not a global figure, and not a figure for any single line | **VERIFIED, scope limited** |
| `S02` | A real plant converts about 33 to 40% of fuel energy to electricity | EIA, "More than 60% of energy used for electricity generation is lost in conversion". **Page read** | In 2019, 38 quads in, 14 quads out — about 37% | Nothing about a particular plant | **VERIFIED** |
| `S03` | Efficiency = 3,412 Btu ÷ heat rate | EIA FAQ "What is the efficiency of different types of power plants". **Page read** | The exact formula; 10,500 Btu → 33%, 7,500 Btu → 45% | Nothing about the Carnot ceiling | **VERIFIED** |
| `S04` | Lithium-ion cells store roughly 150 to 250 Wh/kg | NASA, *Guidelines on Lithium-ion Battery Use in Space Applications*; also a university energy institute page. **Excerpts read** | A state-of-the-art cell exceeds 150 Wh/kg; commercial ranges are quoted at 100–250 and 160–300 | **My upper bound is conservative.** Newer cells reach about 300 | **VERIFIED, needs widening** |
| `S05` | ATP turnover is about 60 kg a day | BioNumbers `BNID 105606`, citing Buono and Kolkhorst 2001. **Record read; article not opened** | **An estimate**: 0.136 kg ATP per litre of oxygen; 438 L gives 59.6 kg | **Not a measurement.** It is a calculation from assumed stoichiometry | **ESTABLISHED AS AN ESTIMATE** |
| `S06` | The same, clinically | *StatPearls*, "Physiology, Adenosine Triphosphate". **Excerpt read** | 100 to 150 mol per day | Same: an accounting, not a measurement | **ESTABLISHED AS AN ESTIMATE** |
| `S07` | Photosynthetic ceiling 4.6% C3, 6% C4 | Zhu, Long and Ort 2010, **quoted in** *J Exp Bot* 72(17) 2021. **The original was not opened** | The theoretical maximum at 30 °C and 380 ppm | Not the achieved yield | **ESTABLISHED AS A CEILING, secondary source** |

**One claim is careless in `D01` and the audit found it:** the storage table gives 150–250 Wh/kg as if it were the top of the range. It is the middle of it.

## 2. Independent recalculation

Every number below was recomputed in a script. No value was copied from the chapters.

| Figure | Stated | Recomputed | Result |
| --- | --- | --- | --- |
| Carnot, 600 K / 300 K | 50% | `1 − 300/600 = 0.5000` | **Match** |
| Carnot, 900 K / 300 K | 66.7% | `0.6667` | **Match** |
| 2,000 kcal in joules | 8.4 MJ | `2000 × 4184 = 8,368,000 J` | **Match** |
| 1 kWh in joules | 3.6 MJ | `3.6 × 10⁶` | **Match** |
| 100–150 mol ATP as mass | 50–76 kg | `100 × 507.18 = 50.7 kg`, `150 → 76.1 kg` | **Match** |
| 438 L O₂ at 0.136 kg/L | 60 kg | `59.6 kg` | **Match** |
| 18.25 kg ATP per 134.4 L O₂ | 0.136 | `18.25 / 134.4 = 0.1358` | **Match, internally consistent** |
| Ceiling ÷ achieved | "a factor of two" | C3 `4.6/2.4 = 1.92`; C4 `6.0/3.7 = 1.62` | **Match for C3, overstated for C4** |
| 42 = pronic(6) | index 6 | `6 × 7 = 42` | **Match** |

### 2.1 A finding inside the ATP derivation

The BioNumbers derivation converts `6 mol O₂` to **134.4 L**. That is the molar volume at **0 °C and 1 atm**, not at body temperature.

```text
6 × 22.414 = 134.5 L  at 273 K   (the figure used)
6 × 22.414 × 310/273 = 152.6 L  at 310 K (body temperature)
```

**At body temperature the same six moles occupy about 13% more volume.** So either the 438 L oxygen figure is also at standard conditions, or the two are not on the same basis. **I cannot tell which without the original article, and I have not opened it.**

**This does not change the order of magnitude.** It does show that the 60 kg figure rests on at least three assumptions: 36 ATP per glucose, standard-temperature gas volume, and complete oxidation. **A figure with three assumptions is a model output, not a measurement.**

## 3. Relationship register — dispositions

**Six of 28 were examined adversarially. The rest are marked `NOT YET INVESTIGATED`, which is the honest value.**

| # | Relationship | Disposition | Why |
| --- | --- | --- | --- |
| R01 | Energy → chemical reactions | **Supported** | Bond energy is the accounting; this is the definition of a reaction's enthalpy |
| R03 | Energy → information | **Supported with limitations** | The minimum cost applies to erasure, not to every operation. "Computing costs energy" overstates it |
| R05 | Energy → climate | **Supported** | The planetary energy budget is the climate's input |
| R23 | Fire and respiration | **Analogical only as an explanation** | Chemically identical; mechanically misleading. **Confirmed, as suspected** |
| R24 | DNA as a code | **Analogical only under pressure** | Useful shorthand. A code needs a reader with a purpose; here the reader is the same chemistry |
| R26 | The species concept | **Contested** | Ring species and horizontal transfer break every simple rule |
| R02, R04, R06–R22, R25, R27, R28 | — | **NOT YET INVESTIGATED** | 22 relationships have not been examined |

**R14 is the one most likely to fail.** "Climate change ends dynasties" is a single-cause claim about history, and single-cause claims about history usually fail. It should be demoted before it is defended.

## 4. Adversarial findings on the chapters

| Finding | Severity | Where |
| --- | --- | --- |
| Storage range understates modern cells (300 Wh/kg exists) | Medium | `D01` §3.5 |
| "A factor of two" is right for C3, 1.6 for C4 | Low | `D01` §3.4 |
| ATP figure needs its three assumptions stated | Medium | `D01` §3.4 |
| The Li-ion range is cell-level; packs are lower — stated, but the reader will miss it | Low | `D01` §3.5 |
| `D02` and `D03` have no source at all | **High** | Whole chapters |
| Game 01's efficiency readout implies a single ceiling for all temperatures | Medium | Spec 01 |

**The game finding is the interesting one.** The Carnot ceiling depends on two temperatures. A single readout invites the learner to think there is one maximum efficiency for a heat engine. **The game teaches a false simplification while teaching a true limit.**

## 5. What this audit does not cover

| Item | Status |
| --- | --- |
| `D02` chemistry claims | **None inspected** |
| `D03` biology claims | **None inspected** |
| 22 relationships | Not examined |
| Independent reviewer | **None.** This is a self-audit |
| The 10-character defects in `miniature-01` and `miniature-02` | Not corrected |
| Corrected chapters | **Not written.** The findings are recorded; the chapters still carry the old wording |

**That last line is the most important in this file.** Recording a correction is not applying it. `D01` still says 150–250 Wh/kg and still states the ATP figure without its assumptions.

## 6. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | Seven `D01` claims put against sources, with what each source does and does not establish; every figure recalculated; the standard-temperature assumption found inside the ATP derivation; six relationships given dispositions and 22 marked unexamined; six chapter findings recorded, none yet applied |
