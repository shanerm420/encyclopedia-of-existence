# Sources 02–03 — first claim-level inspection for chemistry and biology

| Field | Value |
| --- | --- |
| Kind | Claim-to-source register. First two `D02`/`D03` claims put against sources |
| Status | `TWO CLAIMS INSPECTED. ONE AFFECTS A D01 FINDING` |
| Origin | Shane Marshall's directive that `D02` and `D03` reach the `D01` evidentiary standard |
| Revision | 1 |

## 0. The two findings, first

| # | Finding | Severity |
| --- | --- | --- |
| 1 | **The consensus ATP yield per glucose is 29–32, not 36.** My `D01` estimate used 36, so the 60 kg figure inherits an outdated stoichiometry | **High** — it changes a number in a published chapter |
| 2 | Diamond is **metastable** at atmospheric pressure and graphite is stable below 400 K. My `D02` wording was right; the reason is now precise | Low — confirmed |

## 1. `B01` — ATP yield per glucose

| Field | Content |
| --- | --- |
| Claim in the corpus | 36 ATP per glucose, used as an assumption behind the 60 kg turnover estimate |
| Sources inspected | *J Chem Educ* 87(3), 2010, "Yield of ATP Molecules per Glucose Molecule"; LibreTexts, *Energy yield by complete oxidation of glucose*; PMC 5409486, 2017; OpenStax *Anatomy and Physiology* 24.2. **Abstracts and body text read; not the full papers** |
| What the sources establish | **The 38 figure is described as "partially incorrect".** The consensus is **approximately 29–32 ATP per glucose.** LibreTexts gives a theoretical maximum of **30–32** in eukaryotes using 2.5 ATP per NADH and 1.5 per FADH₂. A 2017 quantitative treatment gives up to **33.45**. **36 is the older convention**, arising from an efficient shuttle and an assumption that every pumped proton makes ATP |
| What they do not establish | A single exact value. **The yield depends on the ATP synthase c-subunit count, which varies between organisms** — so there is no universal integer |
| Status | **`CONTESTED IN TEXTBOOKS, SETTLED IN THE LITERATURE`** — the direction is clear; the decimal is not |

### 1.1 The arithmetic consequence

```text
at 36 ATP: 36 × 507.18 g = 18.26 kg per 134.4 L O2 = 0.1358 kg/L
at 31 ATP: 31 × 507.18 g = 15.72 kg per 134.4 L O2 = 0.1170 kg/L

438 L at 0.1170 = 51.3 kg   (not 59.6 kg)
```

**So the ATP mass estimate falls from about 60 kg to about 51 kg — a 14% reduction — if the modern stoichiometry is used.**

The order of magnitude survives. **The number I published does not**, and it was published with `ESTABLISHED AS AN ESTIMATE` and "three assumptions". The fourth assumption was an outdated constant.

**The deeper lesson is the one worth keeping:** an estimate inherits the errors of its inputs, and a widely printed input can be decades out of date while remaining widely printed. **A derivation is only as current as its oldest constant.**

## 2. `C01` — diamond and graphite

| Field | Content |
| --- | --- |
| Claim in the corpus | "Diamond is metastable. It converts to graphite, extremely slowly at room conditions" |
| Sources inspected | IUPAC Gold Book, entry *diamond* (D01671), text read; White et al., *Angew Chem* 2021, abstract read; *Phys Chem Chem Phys* 2019, abstract read |
| What they establish | IUPAC: diamond is **"thermodynamically stable at pressures above 6 GPa at room temperature and metastable at atmospheric pressure"** (Gold Book, entry `D01671`). White 2021: **for T < 400 K, graphite is always more stable than diamond at ambient pressure.** The gap is about **2 kJ/mol** — they are quasi-degenerate |
| What they do not establish | A rate. **Thermodynamics says which way; it says nothing about how fast.** The slowness is kinetic, and I have no source for its magnitude |
| Status | **`VERIFIED`** for the claim, with the rate marked `NOT ESTABLISHED` |
| Correction needed | None to the claim. **The chapter should say the two are quasi-degenerate, roughly 2 kJ/mol apart**, because "metastable" alone suggests a large energy penalty and there is not one |

## 3. The register, and its honest size

| Domain | Claims identified | Claims inspected | Proportion |
| --- | --- | --- | --- |
| `D01` | about 40 | **7** | 18% |
| `D02` | about 35 | **1** | 3% |
| `D03` | about 45 | **1** | 2% |
| Case study | about 15 | 0 | 0% |

**The counts are my estimate of substantive claims, not a verified census.** They are here so the proportion is visible, and the proportion is the point: **three quarters of the corpus rests on no inspection at all.**

## 4. What this changes in the chapters

| Change | Where | Applied? |
| --- | --- | --- |
| ATP assumption 36 → 29–32, mass estimate 60 → about 51 kg | `miniature-01` §3.4 and §3.7 | **No** |
| Diamond described as quasi-degenerate, about 2 kJ/mol | `miniature-02` `D02` misconceptions | **No** |
| "Three assumptions" becomes four, the fourth being an outdated constant | `miniature-01` §3.4 | **No** |

**Not applied, again.** Two files need whole-file transport and this pass spent itself on the inspection. §0 of the last case study made that complaint about someone else; it applies here.

## 5. What the inspection cannot settle

1. **The exact ATP yield.** Between 29 and 33, organism-dependent. **A range is the honest answer and an integer is not.**
2. **The rate of diamond conversion.** Kinetic, and unmeasured here.
3. **Whether the oxygen-volume basis is standard conditions.** Still open from `audit-01` §2.1.
4. **Whether the 29–32 consensus changes the clinical 100–150 mol figure.** It probably does — the two accountings were closer than they should have been — but I have not checked that source's assumptions.

## 6. What this pass did not do

| Item | Status |
| --- | --- |
| Open any full paper | **No.** Abstracts and body text only |
| Inspect a single `D03` claim beyond `B01` | **No** |
| Inspect a `D02` claim beyond `C01` | **No** |
| Independent review | **None** |
| Apply either correction | **No** |

## 7. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First `D02`/`D03` claim inspection: the ATP yield consensus found to be 29–32 rather than 36, with the arithmetic consequence (60 kg → about 51 kg); the diamond claim verified and found to need the quasi-degeneracy qualifier; a register proportion of roughly one inspected claim in six |
