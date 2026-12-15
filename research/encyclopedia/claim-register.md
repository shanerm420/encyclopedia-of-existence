# Canonical claim register

| Field | Value |
| --- | --- |
| Schema | 1 |
| Kind | Register. **One authoritative record per proposition** |
| Status | `ACTIVE — BASELINE FROZEN` |
| Origin | Shane Marshall's sprint order, 12 December 2026 |
| What it is | The place where a claim's current status lives. **Chapters cite an ID and do not restate a number** |
| What it is not | Not a summary of the chapters. If this file and a chapter disagree, **this file is right and the chapter is stale** |
| Revision | 3 |

## 0. What revision 2 fixes

The consistency checker, made to fail closed, **refused to parse this register** and found two defects in it:

| Defect in revision 1 | Now |
| --- | --- |
| Four claims were given the status "Arithmetic", "Theorem" or "Theorem-like", which §1 says are **not** statuses | Those four are `ANALYTIC`, an eighth status, added because the register needed it |
| Status cells carried qualifiers, so a parser could not read one status per claim | **The status leads the cell.** The qualifier follows an em dash |

**The test found this, not a person.** It is the first defect in the register rather than in a chapter.

## 1. The status vocabulary — eight values, no others

| Status | Means |
| --- | --- |
| `VERIFIED` | A source was inspected and establishes the claim as scoped |
| `QUOTED` | A figure is reported from a source not inspected |
| `ESTIMATE` | Derived from stated inputs. **Not a measurement** |
| `CONTESTED` | Credible sources or methods disagree |
| `SUPERSEDED` | Replaced. **Must not appear in active text** |
| `WITHDRAWN` | Retracted. **Must not appear in active text** |
| `UNRESOLVED` | The evidence needed does not exist yet |
| `ANALYTIC` | True by definition, arithmetic or theorem. **Needs a calculation record, not a source** |

**`MATHEMATICAL` is not a status**, and neither is "Theorem". A computation is true or false. `ANALYTIC` says where its truth comes from, which is what the register needs.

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
| `C-ENERGY-001` | ATP yield per glucose is 29–32 | Conventional range, organism-dependent | `CONTESTED` — not a universal constant | `C-REC-001` |
| `C-ENERGY-002` | ATP turnover is 48–53 kg/day | 438 L O₂, 507.18 g/mol, STP volume | `ESTIMATE` — not a measurement | `C-REC-001` |
| `C-ENERGY-003` | Photosynthetic ceiling 4.6% C3, 6.0% C4 | Theoretical maximum, 30 °C, 380 ppm | `QUOTED` — original not opened | — |
| `C-ENERGY-004` | Achieved 2.4% C3, 3.7% C4 | Seasonal, crop canopy | `QUOTED` — no source opened | — |
| `C-ENERGY-005` | Ceiling ÷ achieved = 1.92 C3, 1.62 C4 | Arithmetic on 003 and 004 | `ANALYTIC` | `C-REC-002` |
| `C-ENERGY-006` | Carnot ceiling `1 − Tc/Th` | Any example must name **both** reservoirs | `ANALYTIC` — and the example is under review | — |
| `C-ENERGY-007` | US fuel-to-electricity conversion about 37% | 2019, US utility-scale | `VERIFIED` — EIA | — |
| `C-ENERGY-008` | T&D losses about 5% | US average, 2018–2022 | `VERIFIED` — EIA | — |
| `C-ENERGY-009` | Li-ion above 150 Wh/kg | **Cell level only**; packs are lower | `VERIFIED` — NASA excerpt | — |
| `C-ENERGY-010` | Efficiency = 3,412 Btu ÷ heat rate | US convention | `VERIFIED` — EIA | — |

## 4. Chemistry

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
| `C-CHEM-001` | Graphite is more stable than diamond below 400 K at ambient pressure | Ambient pressure, T < 400 K | `VERIFIED` — IUPAC; White 2021 abstract | — |
| `C-CHEM-002` | The two are roughly 2 kJ/mol apart | Ambient; source-to-source variation | `QUOTED` — PCCP 2019 abstract | — |
| `C-CHEM-003` | Conversion proceeds by nucleation and interface migration, arrested by low atomic mobility | Room temperature | `CONTESTED` — revision 2 gave a bulk-bond-breaking description | — |
| `C-CHEM-004` | Catalysts change rate, not equilibrium position | Definitional | `ANALYTIC` | — |

## 5. Data centres

| ID | Claim | Scope | Status | Record |
| --- | --- | --- | --- | --- |
| `C-DATA-001` | Industry average PUE 1.52 | Uptime 2026 survey, 644 respondents | `QUOTED` | — |
| `C-DATA-002` | Upstream water is 12× on-site water | **Retracted: withdrawal and consumption were mixed** | `WITHDRAWN` | — |
| `C-DATA-003` | Google on-site water +102%, electricity +106%, 2022–2025 | Company-reported | `QUOTED` | — |
| `C-DATA-004` | PUE is not a measure of useful computation | By definition | `ANALYTIC` | — |

## 6. Relationships

| ID | Claim | Status |
| --- | --- | --- |
| `C-REL-014` | Climate contributes to dynastic collapse | `CONTESTED` — was typed `Causal`, which overstated it |
| `C-REL-023` | Combustion and respiration share the reaction | `VERIFIED` — as stoichiometry only; the analogy is not established |
| `C-REL-024` | DNA is a code | `CONTESTED` — analogical under pressure |
| `C-REL-026` | The species concept | `CONTESTED` |

## 7. Calculation records

### `C-REC-001` — ATP mass

| Field | Value |
| --- | --- |
| Inputs | 438 L O₂; 507.18 g/mol ATP; 134.4 L O₂ per 180 g glucose; yield 29–32 |
| Equation | `mass = yield × 507.18 g ÷ 134.4 L × 438 L` |
| Intermediates | 29 → 0.1094 kg/L → 47.9 kg. 30 → 0.1132 → 49.6. 31 → 0.1170 → 51.2. 32 → 0.1208 → 52.9. 36 → 0.1359 → 59.5 |
| Rounding | kg/L to 4 places; kg to 1 place |
| Assumptions | STP gas volume; complete oxidation; one shuttle pathway; one yield for the whole oxidation |
| Recalculated | By script at `audit-01`; by the auditor; and by `scripts/consistency_check.py` on every run |
| Limitations | **Not a measurement.** The oxygen-volume basis is unconfirmed |

### `C-REC-002` — photosynthesis ratios

| Field | Value |
| --- | --- |
| Equation | `ceiling ÷ achieved` |
| Intermediates | `4.6/2.4 = 1.9167`; `6.0/3.7 = 1.6216` |
| Result | 1.92 and 1.62 |
| Superseded | **"a factor of two"** — right for C3, 19% off for C4 |

## 8. The eight defects, with dispositions

| # | Defect | Disposition | Applied? |
| --- | --- | --- | --- |
| 1 | "differ by a factor of two" in `miniature-02` | Correction to `C-ENERGY-005` | **Applied — commit pending** |
| 2 | Two status labels for photosynthesis | Correction: `C-ENERGY-003` is `QUOTED`, and no other label is permitted | **No** |
| 3 | "no one has measured it directly" | Qualification: limited to the literature inspected | **Applied — commit pending** |
| 4 | "It is quoted everywhere" | Withdrawal: no corpus, no frequency analysis | **Applied — commit pending** |
| 5 | IUPAC quoted as "above [a threshold]" | Correction: paraphrase, or quote with the value | **Applied — commit pending** |
| 6 | Diamond mechanism as bulk bond breaking | Correction to `C-CHEM-003` | **Applied — commit pending** |
| 7 | `R23` "Established by mechanism; the analogy is a trap" | Correction to `C-REL-023` | **Applied — commit pending** |
| 8 | Carnot example at 600 K without justification | Qualification of `C-ENERGY-006` | **No** |

## 9. The consistency test

`scripts/consistency_check.py`, three classes of check:

| Class | What it does |
| --- | --- |
| Syntactic | Every claim row parses to exactly one status; no duplicates; every chapter citation resolves |
| Computational | Regenerates the `C-REC-001` and `C-REC-002` numbers on every run |
| Structural | Forbidden stale values, table columns, accidental characters |

**It fails closed.** If the register cannot be parsed, if a claim row yields no status, or if fewer claims parse than the register declares, the run **exits 2** and does not report a pass.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `8c16539` | 12 December 2026 | First register: seven-status vocabulary, frozen baseline, twenty-one claims, two calculation records, eight defect dispositions |
| 2 | this commit | 12 December 2026 | **Eight-status vocabulary with `ANALYTIC`**, because four claims had been given non-statuses the checker refused; statuses now lead their cells so a parser can read one per claim |
| 3 | commit pending | 12 December 2026 | **Ten-findings pass applied** in the chapters: the two-fold phrasing replaced with 1.92 / 1.62, the IUPAC quotation given its value (6 GPa), the ATP negatives narrowed and withdrawn, the diamond mechanism corrected to nucleation and interface migration, and `R23` restated as stoichiometry verified with the analogy not established. No claim status was changed |
