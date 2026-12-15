# Miniature 01 — the Encyclopedia in small

| Field | Value |
| --- | --- |
| Kind | Construction. A working miniature: one domain built to chapter depth, its relationships, one story episode, one game specification, all connected |
| Status | `CONSTRUCTED — 1 of 12 domains. NOT APPROVED` |
| Origin | Shane Marshall's Major Construction Sprint 01, 12 December 2026 |
| What it is not | Not a plan. Not an outline of a plan. The domain text, the relationships and the episode are written content |
| Identifiers | **None.** Domains are addressed as `D01` in this document only; no registry entry exists |
| Revision | 4 |

## 1. What is here, and what is not

**This is a miniature, not the sprint.** It builds one domain to full depth and connects it to the other eleven by name, so the shape of the finished Encyclopedia is visible and testable.

| Deliverable | Target | In this file |
| --- | --- | --- |
| Domain records | 12 | **1 built** (`D01`), 11 named with their link to `D01` |
| Cross-domain relationships | 50 | **16 written**, classified, with evidence and limits |
| Story episodes | 12 | **1 written** (episode 01) |
| Game specifications | 12 | **1 written** (spec 01) |
| Learning pathways | 1 architecture | **Entry points written** for `D01` |
| Framework integration | 1 assessment | **Done for `D01` only** |
| Quality control | 1 report | **Not done** |

**The other eleven domains are not written.** They are named here with the exact relationship each will carry to `D01`. That is a claim about a plan, and it is labelled as one.

## 2. The twelve domains, and why these twelve

**The selection rule: each domain must share at least one mechanism with two others.** A domain that connects to nothing is a document, not a chapter.

| # | Domain | Its shared mechanisms | Built? |
| --- | --- | --- | --- |
| `D01` | **Energy: flow, storage, transformation** | Every other domain consumes or dissipates it | **Yes** |
| `D02` | Matter and chemical change | Energy is released or absorbed in every reaction | No |
| `D03` | Life: cells, inheritance, evolution | Metabolism is energy flow; evolution is information retention | No |
| `D04` | Information and computation | Measurement costs energy; signals carry information | No |
| `D05` | Mathematics and structure | Conservation laws are symmetries; counting underlies all measurement | No |
| `D06` | Earth and climate | The planet's energy budget sets the climate | No |
| `D07` | Human body and medicine | The body is an energy-budgeted system | No |
| `D08` | Mind and behaviour | Brains are the most energy-expensive tissue per gram | No |
| `D09` | History and civilisations | Energy surplus funds cities, armies and writing | No |
| `D10` | Engineering and materials | Conversion efficiency is an engineering limit | No |
| `D11` | Language, symbol and meaning | Names for quantities must be stable to be useful | No |
| `D12` | Practical knowledge and craft | Skill is stored energy-saving procedure | No |

**Why energy is the first domain.** Every other domain has a physical cost, and that cost is energy. It is the one subject that can be entered from any direction.

## 3. `D01` — Energy: flow, storage, transformation

### 3.1 Overview

Energy is not a substance. It is a **quantity that is conserved** in every process ever measured, and it takes many forms that convert into one another at fixed rates. Nothing in the universe creates or destroys it; everything rearranges it.

The single most useful idea in this domain is not "energy" but **energy quality**. A joule of electricity and a joule of lukewarm water are the same quantity and are not interchangeable. One can run a motor; the other cannot. Every real energy question is a question about quality, not quantity.

### 3.2 Core concepts, defined

| Concept | Definition | Class |
| --- | --- | --- |
| Energy | A conserved scalar quantity, measured in joules, that changes form but not total amount in an isolated system | ESTABLISHED EXTERNAL — source not opened |
| Work | Energy transferred by a force acting through a distance | ESTABLISHED EXTERNAL — source not opened |
| Heat | Energy transferred because of a temperature difference | ESTABLISHED EXTERNAL — source not opened |
| Power | The rate of energy transfer, in watts: one joule per second | MATHEMATICAL |
| Entropy | A measure of how many microscopic arrangements give the same macroscopic state | ESTABLISHED EXTERNAL — source not opened |
| Free energy | The part of a system's energy that can do useful work at constant temperature and pressure | ESTABLISHED EXTERNAL — source not opened |
| Efficiency | Useful output divided by energy input, always below the thermodynamic limit | MATHEMATICAL |
| EROI | Energy returned on energy invested: energy delivered divided by energy spent to deliver it, as a ratio | INFERRED from the definition; the values are external claims |

### 3.3 The governing principles

**1. Conservation.** The first law. `ΔU = Q − W` for a closed system: the internal energy changes by the heat added minus the work done.

**2. The direction of spontaneous change.** The second law. In an isolated system, entropy does not decrease. Equivalently: heat does not flow from cold to hot without work being done.

**3. The efficiency ceiling.** For a heat engine working between a hot reservoir at `Th` and a cold one at `Tc`, the maximum possible efficiency is:

```text
η_max = 1 − Tc / Th        (temperatures in kelvin)
```

**This is a hard limit, not an engineering shortfall.** An illustrative plant with a hot reservoir at **800 K** and a cold reservoir at **300 K** cannot exceed `1 − 300/800 = 62.5%`, however well it is built. **Those are illustrative reservoir temperatures, not the measured temperatures of any real plant.** A real comparison must name the actual hot and cold reservoirs, their temperatures, and the thermodynamic model used.

**In the United States in 2019 the conversion from fuel to electricity ran at about 37%** (`C-ENERGY-007`, EIA, fleet-wide). That figure is **25.5 percentage points below the illustrative 62.5% ceiling**. **The 37% is a fleet-wide, fuel-to-electricity average, and the ceiling describes a hypothetical 800 K / 300 K plant.** The 25.5 points are therefore an arithmetic difference between two different objects. **They are not a measured plant-specific efficiency gap, and no single installation is being described.** The 37% comes from 38 quads of energy in and 14 quads of electricity out, the rest leaving as waste heat.

**Worked check:** `1 − 300/800 = 0.625` for the illustrative pair, and `1 − 300/900 = 0.667` for a hotter source. **Class: ANALYTIC.** The arithmetic is mine; the ceiling is a theorem, not a calculation. **Revision 5 replaced a 600 K example, which gave 50%, because readers took it for plant data.**

**4. Quality degrades, quantity does not.** Every real conversion turns some high-quality energy into low-quality heat. That heat still exists. It can no longer do the work.

**This is why "energy shortage" is imprecise.** The energy is all still here. What runs short is energy in a form that can do work, at a place and time where the work is needed.

### 3.4 Energy in living systems

| Fact | Value | Class |
| --- | --- | --- |
| Human daily food energy | about 8,400,000 J, from about 2,000 kcal | ESTABLISHED EXTERNAL — source not opened |
| The body's energy currency | ATP, recharged continuously rather than stored in bulk | ESTABLISHED EXTERNAL — source not opened |
| ATP turnover per day in an adult | **about 48 to 53 kg, conditional on the calculation below** — from 438 L of oxygen at **0.109 to 0.121 kg** of ATP per litre. **Not a measured mass.** Four assumptions: an ATP yield of 29 to 32 per glucose, standard-temperature gas volume, complete oxidation, and a chosen shuttle pathway. **The 60 kg figure in revision 1 was higher because it used 36 ATP per glucose, an older convention** | **ESTABLISHED AS AN ESTIMATE** |
| Net efficiency of human walking | roughly 20 to 25% | ESTABLISHED EXTERNAL — source not opened |
| Photosynthetic conversion of sunlight to biomass | **ceiling 4.6% (C3) and 6.0% (C4)** at 30 °C and 380 ppm. **Achieved: about 2.4% and 3.7%** over a season, and 3.5% and 4.3% briefly. **The ceiling is 1.92 times the C3 yield and 1.62 times the C4 yield** | **CEILING ESTABLISHED; ACHIEVED VALUES ESTABLISHED EXTERNAL — source not opened** |

**The ATP figure is the kind of number this project must not repeat carelessly.** It is widely copied, it is probably in the right order, and **no source inspected for this chapter reports a direct measurement of it.** *(Revision 5: "quoted everywhere" is withdrawn, because no corpus and no frequency analysis support it. The negative is narrowed to the literature inspected.)*

**The ATP yield per glucose is the fragile input.** Approximately **29 to 32** is the commonly cited range, and **it is a convention rather than a universal constant**: a 2017 treatment with different mechanistic assumptions reached **33.45**, and older texts print 36 or 38. **The yield depends on the organism, the ATP synthase structure, the proton shuttle used and the accounting assumptions.** So the mass estimate carries a range, and anyone who quotes a single kilogram figure has hidden a choice.

**The conversion, shown so it can be checked.** At 29 ATP: `29 × 507.18 = 14,708 g per 134.4 L = 0.1094 kg/L`, and `438 × 0.1094 = 47.9 kg`. At 32 ATP: `0.1208 kg/L`, and `438 × 0.1208 = 52.9 kg`. At the withdrawn 36: `0.1359 kg/L`, or 59.5 kg.

**The general rule this chapter produced, and it applies to every derivation in the Encyclopedia:** a derivation is only as reliable as its inputs, assumptions, definitions and boundary conditions — and a widely printed input can be decades out of date while remaining widely printed.

### 3.5 Storage, and why it is the hard problem

Electricity must be used as it is made. Storage is the attempt to break that rule.

| Store | Energy per kilogram | The limit that dominates | Class |
| --- | --- | --- | --- |
| Lithium-ion cell | **above 150 Wh per kg at cell level** in state-of-the-art cells; commercial ranges are quoted at 100 to 300 | Chemistry and heat. **Pack-level figures are lower than cell-level**, because casing, cooling and control gear carry mass too | ESTABLISHED EXTERNAL — source excerpt read |
| Pumped hydro | low per kilogram, effectively unlimited per installation | Needs two reservoirs and a height difference | ESTABLISHED EXTERNAL — source not opened |
| Hydrogen, compressed | high per kilogram, very low per litre | Compression costs energy; containment leaks | ESTABLISHED EXTERNAL — source not opened |
| Food, in a body | about 4 to 9 kcal per gram | Mass must be carried | ESTABLISHED EXTERNAL — source not opened |

**Moving electricity is not free either.** In the United States, transmission and distribution losses averaged about 5% between 2018 and 2022. A local figure can differ, and the average hides the worst lines.

**The comparison is not "which store is best".** Each is best for one duration: seconds (capacitors), hours (batteries), days (pumped hydro, hydrogen), seasons (chemical fuel). A single number cannot answer a question about time.

### 3.6 Misconceptions, with the correction

| Common belief | Correction | Class |
| --- | --- | --- |
| "Energy is used up." | It is converted to lower quality. The total is unchanged | MATHEMATICAL consequence of conservation |
| "Efficiency can be improved indefinitely." | The Carnot limit is a ceiling set by the two temperatures, not by skill | ESTABLISHED EXTERNAL — source not opened |
| "There is one maximum efficiency." | There is one for every pair of temperatures. **Raise the cold reservoir alone and the ceiling falls** | MATHEMATICAL |
| "Renewables cannot supply firm power." | The claim confuses a source with a system. Sources vary; storage and transmission make a system firm | INFERRED |
| "A battery stores electricity." | It stores chemical energy and converts it back at a loss both ways | ESTABLISHED EXTERNAL — source not opened |
| "Basal metabolism is the body's main energy use." | For a sedentary adult it is the largest single share; for an active one, movement can exceed it | **UNRESOLVED** — depends on the activity level, and I have not measured either |
| "The ATP yield is 36 per glucose." | **29 to 32 is the common range, and it is a convention.** 36 and 38 are older figures resting on different assumptions about proton pumping and shuttles | **CONTESTED IN TEXTBOOKS, SETTLED IN DIRECTION** |

### 3.7 What remains open

1. **How much storage a fully renewable grid needs** depends on weather correlation over decades, and the published estimates span orders of magnitude.
2. **Whether fusion reaches net electricity** is an engineering question with a date that keeps moving. No claim here.
3. **What reference conditions the 0.136 kg per litre figure uses.** If the oxygen volume is reported at body temperature rather than standard conditions, the mass estimate shifts by about 13%. **The original article has not been read.**
4. **The exact ATP yield.** Between 29 and 33, organism-dependent. **A range is the honest answer and an integer is not.**
5. **Whether the clinical 100 to 150 mol per day figure changes** under the revised yield. **It has not been reconstructed, and scaling it by a percentage would be a guess.**
6. **EROI values** for any technology are disputed because the boundary of "invested" is a choice. A ratio without a stated boundary is not a measurement.

## 4. The relationship network — 16 written

**Each relationship states what it is, what supports it, and where it stops.**

| # | From | To | Type | The connection | Limit |
| --- | --- | --- | --- | --- | --- |
| R01 | `D01` | `D02` | Mechanistic | Every chemical reaction either releases or absorbs energy; bond energy differences are the accounting | Does not say which reactions happen. That is kinetics |
| R02 | `D01` | `D03` | Mechanistic | Metabolism is energy flow through a cell; ATP couples it to work | Says nothing about inheritance |
| R03 | `D01` | `D04` | Mathematical | A measurement costs energy; erasing one bit has a minimum cost | The bound is a floor, and it applies to erasure rather than to every operation |
| R04 | `D01` | `D05` | Structural | Conservation of energy follows from a symmetry of time | The derivation needs physics most readers do not have |
| R05 | `D01` | `D06` | Causal | The planet's energy budget sets its climate | Does not predict any particular weather event |
| R06 | `D01` | `D07` | Functional | The body runs on a budget and spends it on repair, movement and heat | Individual variation is large |
| R07 | `D01` | `D08` | Functional | Nervous tissue is expensive, so brains are small and selectively useful | Does not explain what thought is |
| R08 | `D01` | `D09` | Causal | Agricultural surplus funds cities; surplus comes from energy capture | Weak as a single-cause theory of history |
| R09 | `D01` | `D10` | Functional | Efficiency limits are engineering limits | Materials science supplies no exemption from them |
| R10 | `D01` | `D11` | Historical | Units — joule, watt, calorie — are conventions that had to be agreed | Names do not change quantities |
| R11 | `D01` | `D12` | Functional | Craft compresses skill into procedure that saves energy and error | Not all skill is energy-saving |
| R12 | `D02` | `D03` | Mechanistic | Life is chemistry in a membrane | Chemistry alone does not explain self-replication |
| R13 | `D03` | `D04` | Analogical **and** mechanistic | DNA carries information; the analogy is real because the mapping is exact for copying fidelity | **Contested at the edges.** "Information" in biology is not the same quantity as in engineering |
| R14 | `D06` | `D09` | Causal | Crop failures move populations and end dynasties | Climate is one cause among many |
| R15 | `D08` | `D11` | Structural | Language is compressed shared reference, so it saves the cost of re-deriving | The compression metaphor is not a measurement |
| R16 | `D05` | `D10` | Functional | Every engineering calculation is applied mathematics | Mathematics does not choose the material |

**`R02` is now a worked example of its own limit.** The relationship is mechanistic and correct, and the number that carries it — the ATP yield — turned out to be a convention. **A correct relationship can carry a wrong constant.**

**Two of these are marked contested** (`R13`, and `R08`'s weak causal claim). **That marking is the honest part.** A relationship network that contains no contest is a network that was not examined.

**34 relationships remain** to reach the target of 50.

## 5. Story of Life — episode 01

**Title: The Joule That Would Not Stay Still**

**Learning objective:** the learner can state that energy is conserved but degrades in quality, and can give one example of each.

---

A girl named Sena is given a glass of water and told to make it cold without a refrigerator.

She puts it in the shade. It stays warm.

She wraps it in a cloth. It stays warm. Her grandmother laughs and says the cloth keeps the cold *out*, which is the wrong idea, and Sena knows it is wrong but cannot say why.

Her brother brings a bowl of ice. She puts the glass in the ice. It gets cold. He says: "The cold went in."

Sena thinks about this for a long time. Then she says the thing the episode exists for:

> "Nothing went in. Something went *out* — and it went into the ice, and now the ice is water. The cold wasn't a thing that moved. The heat was."

Her brother says that is the same thing said backwards.

It is not, and here is why. If cold were a thing, it could be poured and stored and it would run out. Heat is not like that. You can keep moving heat out of a room, forever, and you never run out of the ability to do it — but you always need something to move it *into*, and you always pay for the moving.

The family's refrigerator is on the other side of the wall. It hums. Sena asks what the humming is.

> "That is the price."

**The episode ends with the price, not the answer.** In the next episode she finds out what the price buys, and that it cannot be paid back in full.

**What this episode teaches, and does not:**

| Taught | Not taught |
| --- | --- |
| Heat is energy in transit; cold is not a substance | The second law as a formal statement |
| Moving heat requires work | Entropy |
| Energy is conserved while quality falls | Any equation |

**Continuity:** the refrigerator's hum returns in episode 04 as the sound of a power station, and in episode 09 as the sound of a city.

## 6. Game of Life — specification 01

**Title: Two Reservoirs** (revision 2; revision 1 was called "The Price of Cold" and taught a false model)

**Why revision 1 failed.** It showed one efficiency number, which invites the learner to think a heat engine has one maximum efficiency. It does not. **There is one ceiling for each pair of reservoir temperatures**, and a single readout cannot say that.

| Element | Specification |
| --- | --- |
| Learning objective | The learner can state that the ceiling depends on **both** reservoir temperatures, and that a real engine sits below its ceiling |
| Core mechanic | The player sets a **hot** reservoir and a **cold** reservoir, then runs an engine between them and spends fuel |
| Temperatures | **Kelvin, shown as absolute.** Typing 27 °C displays 300 K. A negative Celsius entry is refused, with the reason stated |
| The two readouts | **Theoretical ceiling and actual efficiency, side by side and always visible.** Neither can be hidden |
| Interaction | Change either reservoir. The ceiling moves. **Raising the cold reservoir alone lowers the ceiling** — the experiment a one-temperature game cannot offer |
| Rules | Actual efficiency never exceeds the ceiling. Chasing a higher ceiling by raising the hot side also raises the fuel cost and the material limit |
| Feedback | If the player builds an engine above the ceiling, **the game runs it, shows the failure, and names the assumption that broke** |
| Progression | 1: fix both, watch the gap. 2: raise the hot side. 3: **raise the cold side until the ceiling collapses**. 4: set the actual efficiency to about 37% and ask what ceiling that implies |
| Difficulty | Rises by how close the player must get to the ceiling, not by speed |
| What the learner should understand | **The ceiling is a property of the two temperatures, not of the machine's quality**, and a real engine never reaches it |
| Link to the corpus | `D01` §3.3 principle 3, and the new misconception row in §3.6 |
| Link to the story | Episode 01 ends on the hum; this game is what the hum is |

**Feasibility: high.** Two numbers, one subtraction, one comparison. It can be built in a browser with no physics engine.

## 7. Learning pathways — entry points for `D01`

| Entry | First step | Where it leads |
| --- | --- | --- |
| From a kitchen | Episode 01, then spec 01 | `D02` — why food releases energy |
| From an electricity bill | §3.5 storage table | `D10` — why a kilowatt-hour costs what it costs |
| From a body | §3.4 | `D07` — where the body spends its budget |
| From a history book | `R08` | `D09` — surplus and cities |
| From mathematics | §3.3 principle 3, worked | `D05` — symmetry and conservation |

**The rule these follow: an entry point is a question a person already has.** None begins with a definition.

## 8. Framework integration for `D01`

**Nothing is forced. Each framework concept is tested, and three are refused.**

| Concept | Does it apply to `D01`? | Why |
| --- | --- | --- |
| Relation as Unit | **Weakly.** An energy conversion is a relation between two states. But calling it a unit adds nothing a table of states does not | Not used |
| Continuity | **Yes, mechanically.** Energy is continuous through every conversion. This is the strongest fit in the set | Used in §3.3 |
| Information as an Agent of Transformation | **Partly.** Measurement cost (`R03`) is a real link. The larger claim is not established | Used only for `R03` |
| Unintentional Consequences | **Yes, strongly.** Efficiency gains that raise total consumption are the clearest case in the domain | Not developed here — it needs its own domain |
| The Thirteenth Principality | **No.** This domain supplies no evidence for or against it | **Refused.** No link invented |
| Fractoid / Fulcrumoid | **Cannot be assessed.** Their definitions are not located | **Refused.** See `V-04` |
| Universal Frequency | **No.** Frequency is measurable; no framework role is established here | **Refused** |

**Three refusals out of seven.** A framework assessment that accepts everything has not assessed anything.

## 9. Status, stated plainly

| Claim | Status |
| --- | --- |
| One domain is written to chapter depth | **True** |
| Sixteen relationships are written and classified | **True** |
| One story episode and one game specification are written | **True** |
| Eleven domains, 34 relationships, 11 episodes and 11 specifications exist | **False. They are named, not written** |
| Any external claim in this file has been checked against an opened source | **In part.** Seven claims were put against source material; **the rest were not** |
| The framework is validated by this domain | **False. Three concepts are refused** |

## 10. What the next installment must do

1. `D02` and `D03`, to the same depth, using `R01` and `R02` as the joins.
2. The next 17 relationships, so that the network reaches 33.
3. Episodes 02 and 03, continuing the hum.
4. Specs 02 and 03.
5. Reconstruct the clinical 100 to 150 mol per day figure from its own derivation, rather than scaling it.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `ae79bec` | 12 December 2026 | First construction installment: `D01` at chapter depth, 16 classified relationships, episode 01, spec 01, entry points, framework integration with three refusals, and an honest status table for the eleven unwritten domains |
| 2 | `184bee4` | 12 December 2026 | Six corrections applied from `audit-01` rev 2: the ATP status changed to an estimate; photosynthesis split into ceiling and achieved; the lithium-ion figure widened with the pack boundary stated; grid losses added; plant efficiency given as 37% with the heat-rate formula; Game 01 rebuilt with two reservoirs. One zero-width space removed |
| 3 | `ad73427` | 12 December 2026 | **ATP yield corrected from 36 to the 29–32 convention, with the 33.45 alternative named; the mass estimate fell from 60 kg to about 48–53 kg; the assumptions became four; a new misconception row for the yield; `R02` annotated as a correct relationship carrying a wrong constant** |
| 4 | this commit | 12 December 2026 | **Arithmetic error in revision 3 corrected.** It gave the per-litre rate as **0.117 to 0.129 kg**, which does not correspond to 29–32 ATP; the correct range is **0.109 to 0.121 kg**. The conversion is now shown step by step so it can be checked. The 48–53 kg result was unaffected because it was computed from the yield directly, not from the wrong intermediate |
