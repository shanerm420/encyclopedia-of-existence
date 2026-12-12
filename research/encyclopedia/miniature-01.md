# Miniature 01 — the Encyclopedia in small

| Field | Value |
| --- | --- |
| Kind | Construction. A working miniature: one domain built to chapter depth, its relationships, one story episode, one game specification, all connected |
| Status | `CONSTRUCTED — 1 of 12 domains. NOT APPROVED` |
| Origin | Shane Marshall's Major Construction Sprint 01, 12 December 2026 |
| What it is not | Not a plan. Not an outline of a plan. The domain text, the relationships and the episode are written content |
| Identifiers | **None.** Domains are addressed as `D01` in this document only; no registry entry exists |
| Revision | 1 |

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

**This is a hard limit, not an engineering shortfall.** A steam plant at 600 K exhausting at 300 K cannot exceed 50%, however well it is built. Real plants reach about 33 to 40% of the fuel's energy as electricity, and the rest leaves as waste heat.

**Worked check:** `1 − 300/600 = 0.5`. A plant exhausting at 300 K from 900 K would be capped at `1 − 300/900 = 0.667`. **Class: MATHEMATICAL.** The arithmetic is mine; the ceiling is a theorem, not a calculation.

**4. Quality degrades, quantity does not.** Every real conversion turns some high-quality energy into low-quality heat. That heat still exists. It can no longer do the work.

**This is why "energy shortage" is imprecise.** The energy is all still here. What runs short is energy in a form that can do work, at a place and time where the work is needed.

### 3.4 Energy in living systems

| Fact | Value | Class |
| --- | --- | --- |
| Human daily food energy | about 8,400,000 J, from about 2,000 kcal | ESTABLISHED EXTERNAL — source not opened |
| The body's energy currency | ATP, recharged continuously rather than stored in bulk | ESTABLISHED EXTERNAL — source not opened |
| ATP turnover per day in an adult | tens of kilograms, commonly stated as 50 to 75 kg | **UNRESOLVED.** Widely repeated, and I have not opened a primary measurement |
| Net efficiency of human walking | roughly 20 to 25% | ESTABLISHED EXTERNAL — source not opened |
| Photosynthetic conversion of sunlight to biomass | theoretical ceiling near 4.6% for C3 plants, about 6% for C4; field values far lower | **UNRESOLVED.** Reported values vary widely by definition of the boundary |

**The ATP figure is the kind of number this project must not repeat carelessly.** It is quoted everywhere, it is probably in the right order, and I have not seen the measurement. It is marked `UNRESOLVED`, not `ESTABLISHED`, and a later pass must open a source or drop it.

### 3.5 Storage, and why it is the hard problem

Electricity must be used as it is made. Storage is the attempt to break that rule.

| Store | Energy per kilogram | The limit that dominates | Class |
| --- | --- | --- | --- |
| Lithium-ion cell | roughly 150 to 250 Wh per kg at cell level | Chemistry and heat; pack-level figures are lower than cell-level | ESTABLISHED EXTERNAL — source not opened |
| Pumped hydro | low per kilogram, effectively unlimited per installation | Needs two reservoirs and a height difference | ESTABLISHED EXTERNAL — source not opened |
| Hydrogen, compressed | high per kilogram, very low per litre | Compression costs energy; containment leaks | ESTABLISHED EXTERNAL — source not opened |
| Food, in a body | about 4 to 9 kcal per gram | Mass must be carried | ESTABLISHED EXTERNAL — source not opened |

**The comparison is not "which store is best".** Each is best for one duration: seconds (capacitors), hours (batteries), days (pumped hydro, hydrogen), seasons (chemical fuel). A single number cannot answer a question about time.

### 3.6 Misc​onceptions, with the correction

| Common belief | Correction | Class |
| --- | --- | --- |
| "Energy is used up." | It is converted to lower quality. The total is unchanged | MATHEMATICAL consequence of conservation |
| "Efficiency can be improved indefinitely." | The Carnot limit is a ceiling set by temperatures, not by skill | ESTABLISHED EXTERNAL — source not opened |
| "Renewables cannot supply firm power." | The claim confuses a source with a system. Sources vary; storage and transmission make a system firm | INFERRED |
| "A battery stores electricity." | It stores chemical energy and converts it back at a loss both ways | ESTABLISHED EXTERNAL — source not opened |
| "Basal metabolism is the body's main energy use." | For a sedentary adult it is the largest single share; for an active one, movement can exceed it | **UNRESOLVED** — depends on the activity level, and I have not measured either |

### 3.7 What remains open

1. **How much storage a fully renewable grid needs** depends on weather correlation over decades, and the published estimates span orders of magnitude.
2. **Whether fusion reaches net electricity** is an engineering question with a date that keeps moving. No claim here.
3. **The ATP turnover figure** needs a primary source or removal.
4. **EROI values** for any technology are disputed because the boundary of "invested" is a choice. A ratio without a stated boundary is not a measurement.

## 4. The relationship network — 16 written

**Each relationship states what it is, what supports it, and where it stops.**

| # | From | To | Type | The connection | Limit |
| --- | --- | --- | --- | --- | --- |
| R01 | `D01` | `D02` | Mechanistic | Every chemical reaction either releases or absorbs energy; bond energy differences are the accounting | Does not say which reactions happen. That is kinetics |
| R02 | `D01` | `D03` | Mechanistic | Metabolism is energy flow through a cell; ATP couples it to work | Says nothing about inheritance |
| R03 | `D01` | `D04` | Mathematical | A measurement costs energy; erasing one bit has a minimum cost | The bound is a floor, not a description of real computers |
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

**Title: The Price of Cold**

| Element | Specification |
| --- | --- |
| Learning objective | The learner predicts that moving heat costs energy, and cannot be done for free at any scale |
| Core mechanic | The player has a budget of work units and must move a fixed quantity of heat from a cold box to a warm room |
| Interaction | Drag a "pump" control. Each unit of heat moved up a temperature difference costs more work. Moving heat down the difference returns some work |
| Rules | Work spent per unit of heat moved rises as the temperature difference rises. The budget cannot go negative. The box's temperature falls only when heat actually leaves |
| State changes | Box temperature, room temperature, work remaining, heat moved |
| Feedback | A live efficiency readout that shows never reaching 100%. When the player attempts to beat it, the game explains why the attempt failed rather than blocking it |
| Progression | Level 1: small difference. Level 2: larger. Level 3: the pump's own losses added. Level 4: keep a box cold in a heatwave |
| Difficulty | Rises by temperature difference, not by speed or number of clicks |
| What the learner should understand | **That the cost is structural, not a limitation of the machine they were given** |
| Link to the corpus | `D01` §3.3 principle 3. The cap in the game is the Carnot limit in a form a child can operate |
| Link to the story | Episode 01 ends on the hum; the game is what the hum is |

**Feasibility: high.** One variable, one budget, one temperature. It can be built in a browser without a physics engine.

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

**Nothing is forced. Each framework concept is tested, and two are refused.**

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
| Any external claim in this file has been checked against an opened source | **False. None was opened. Every one is marked** |
| The framework is validated by this domain | **False. Three concepts are refused** |

## 10. What the next installment must do

1. `D02` and `D03`, to the same depth, using `R01` and `R02` as the joins.
2. The next 17 relationships, so that the network reaches 33.
3. Episodes 02 and 03, continuing the hum.
4. Specs 02 and 03.
5. Open at least one primary source for the `UNRESOLVED` figures, or delete them.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First construction installment: `D01` at chapter depth, 16 classified relationships, episode 01, spec 01, entry points, framework integration with three refusals, and an honest status table for the eleven unwritten domains |
