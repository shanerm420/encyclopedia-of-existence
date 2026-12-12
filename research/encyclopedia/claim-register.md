# Canonical claim register

| Field | Value |
| --- | --- |
| Kind | Register. **One authoritative record per proposition** |
| Status | `ACTIVE — BASELINE FROZEN` |
| Origin | Shane Marshall's sprint order, 12 December 2026 |
| What it is | The place where a claim's current status lives. **Chapters cite an ID and do not restate a number** |
| What it is not | Not a summary of the chapters. If this file and a chapter disagree, **this file is right and the chapter is stale** |

## 1. The status vocabulary — seven values, no others

| Status | Means |
| --- | --- |
| `VERIFIED` | A source was inspected and establishes the claim as scoped |
| `QUOTED` | A figure is reported from a source not inspected |
| `ESTIMATE` | Derived from stated inputs. **Not a measurement** |
| `CONTESTED` | Credible sources or methods disagree |
| `SUPERSEDED` | Replaced. **Must not appear in active text** |
| `WITHDRAWN` | Retracted. **Must not appear in active text** |
| `UNRESOLVED` | The evidence needed does not exist yet |

**`MATHEMATICAL` is not a status.** A computation is true or false, not verified or cited. Arithmetic carries a calculation record instead.

## 2. Frozen baseline

| File | Bytes | Blob |
| --- | --- | --- |
| `miniature-01.md` rev 4 | 24,403 | `822c2b57` |
| `miniature-02.md` rev 2 | 23,965 | `df5878f0` |
| `case-study-01-data-centres.md` rev 2 | 12,032 | `186635c3` |
| `audit-01.md` rev 2 | 11,049 | `24f9c52c` |
| `sources-02-03.md` rev 1 | 6,307 | `c7f69256` |

**No silent edits.** Every change from here cites a claim ID.

## 3. Energy

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
| `C-ENERGY-001` | ATP yield per glucose is **29–32** | Conventional range. Organism-dependent. Not a universal constant | `CONTESTED` | `C-REC-001` |
| `C-ENERGY-002` | ATP turnover is **48–53 kg/day** | Conditional on 438 L O₂, 507.18 g/mol, STP gas volume | `ESTIMATE` | `C-REC-001` |
| `C-ENERGY-003` | Photosynthetic ceiling **4.6% C3, 6.0% C4** | Theoretical maximum, 30 °C, 380 ppm | `QUOTED` | — |
| `C-ENERGY-004` | Achieved **2.4% C3, 3.7% C4** | Seasonal, crop canopy | `QUOTED` | — |
| `C-ENERGY-005` | Ceiling ÷ achieved = **1.92** C3, **1.62** C4 | Arithmetic on 003 and 004 | Arithmetic | `C-REC-002` |
| `C-ENERGY-006` | Carnot ceiling `1 − Tc/Th` | Theorem. **Any example must name both reservoirs and justify them** | Theorem | — |
| `C-ENERGY-007` | US fuel-to-electricity conversion **about 37%** | 2019, US utility-scale | `VERIFIED` (EIA) | — |
| `C-ENERGY-008` | T&D losses **about 5%** | US average, 2018–2022 | `VERIFIED` (EIA) | — |
| `C-ENERGY-009` | Li-ion **above 150 Wh/kg** | **Cell level only.** Packs are lower | `VERIFIED` (NASA excerpt) | — |
| `C-ENERGY-010` | Efficiency = **3,412 Btu ÷ heat rate** | US convention | `VERIFIED` (EIA) | — |

## 4. Chemistry

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
| `C-CHEM-001` | Graphite is more stable than diamond below 400 K at ambient pressure | Ambient pressure, T < 400 K | `VERIFIED` (IUPAC; White 2021 abstract) | — |
| `C-CHEM-002` | The two are **roughly 2 kJ/mol apart** | Ambient. Source-to-source variation | `QUOTED` (PCCP 2019 abstract) | — |
| `C-CHEM-003` | Conversion proceeds by **nucleation and interface migration**, arrested by low atomic mobility | Room temperature | `CONTESTED` — **revision 2 gave a bulk-bond-breaking description, which is not the mechanism** | — |
| `C-CHEM-004` | Catalysts change rate, not equilibrium position | Definitional | Theorem-like | — |

## 5. Data centres

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
| `C-DATA-001` | Industry average PUE **1.52** | Uptime 2026 survey, 644 respondents | `QUOTED` | — |
| `C-DATA-002` | Upstream water is **12×** on-site water | **Retracted: withdrawal and consumption were mixed** | `WITHDRAWN` | — |
| `C-DATA-003` | Google on-site water **+102%**, electricity **+106%**, 2022–2025 | Company-reported | `QUOTED` | — |
| `C-DATA-004` | PUE is **not** a measure of useful computation | By definition | Theorem-like | — |

## 6. Relationships

| ID | Claim | Status |
| --- | --- | --- |
| `C-REL-014` | Climate contributes to dynastic collapse | `CONTESTED` — **was typed `Causal`, which overstated it** |
| `C-REL-023` | Combustion and respiration share the reaction | `VERIFIED` as stoichiometry; **the analogy is not established** |
| `C-REL-024` | DNA is a code | `CONTESTED` — analogical under pressure |
| `C-REL-026` | The species concept | `CONTESTED` |

## 7. Calculation records

### `C-REC-001` — ATP mass

| Field | Value |
| --- | --- |
| Inputs | 438 L O₂ (marathon, BioNumbers); 507.18 g/mol ATP; 134.4 L O₂ per 180 g glucose; yield 29–32 |
| Equation | `mass = yield × 507.18 g ÷ 134.4 L × 438 L` |
| Intermediates | 29 → 0.1094 kg/L → 47.9 kg. 30 → 0.1132 → 49.6. 31 → 0.1170 → 51.2. 32 → 0.1208 → 52.9. 36 → 0.1359 → 59.5 |
| Rounding | kg/L to 4 places; kg to 1 place |
| Assumptions | STP gas volume; complete oxidation; one shuttle pathway; yield constant across the whole oxidation |
| Recalculated | Independently, by script, at `audit-01` and by the auditor |
| Limitations | **Not a measurement.** The oxygen-volume basis is unconfirmed |

### `C-REC-002` — photosynthesis ratios

| Field | Value |
| --- | --- |
| Equation | `ceiling ÷ achieved` |
| Intermediates | `4.6/2.4 = 1.9167`; `6.0/3.7 = 1.6216` |
| Result | **1.92 and 1.62** |
| Superseded | **"a factor of two"** — correct for C3, 19% off for C4 |

## 8. The eight defects, with dispositions

| # | Defect | Disposition | Applied? |
| --- | --- | --- | --- |
| 1 | "differ by a factor of two" in `miniature-02` line 25 | **Correction** to `C-ENERGY-005`: 1.92 and 1.62 | **No** |
| 2 | Two status labels for photosynthesis | **Correction**: `C-ENERGY-003` is `QUOTED`, and no other label is permitted | **No** |
| 3 | "no one has measured it directly" | **Qualification**: only the literature inspected | **No** |
| 4 | "It is quoted everywhere" | **Withdrawal**: no corpus, no frequency analysis | **No** |
| 5 | IUPAC quoted as "above [a threshold]" | **Correction**: paraphrase, or quote with the value | **No** |
| 6 | Diamond mechanism as bulk bond breaking | **Correction** to `C-CHEM-003` | **No** |
| 7 | `R23` "Established by mechanism; the analogy is a trap" | **Correction** to `C-REL-023` | **No** |
| 8 | Carnot example at 600 K without justification | **Qualification** of `C-ENERGY-006` | **No** |

**All eight recorded. None applied.** The next pass applies them and verifies each in the fetched file.

## 9. The consistency test

`scripts/consistency_check.py` searches active content for superseded and withdrawn values. It exits non-zero when a forbidden value appears outside a revision note.

| Check | What it catches |
| --- | --- |
| Forbidden values | "factor of two", "60 kg", "0.117 to 0.129", "[a threshold]", "no one has measured", "quoted everywhere" |
| Unknown claim IDs | A citation to a claim that does not exist |
| Duplicate status labels | More than one status for the same ID |
| Table integrity | Column-count mismatch |
| Accidental characters | Zero-width, soft hyphen, CJK outside a revision note |

**This is the real product of the audit.** The eight defects were found by a person reading. They must be found by a script next time.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First register: seven-status vocabulary, frozen baseline with hashes, twenty-one claims across four areas, two calculation records, all eight audit defects dispositioned, and the consistency test specified |
