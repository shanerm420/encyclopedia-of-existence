# Case study 01 — the data centre as an energy problem

| Field | Value |
| --- | --- |
| Kind | Research case study. `D01` applied to a real engineering system |
| Status | `RESEARCHED — figures sourced and quoted, none independently verified` |
| Origin | Shane Marshall's data-centre directive, 12 December 2026 |
| What it is not | Not an endorsement of any cooling technology, and not a projection |
| Revision | 1 |

## 1. The question, stated as a ratio

**Maximise useful computation while minimising total resources consumed.** Both halves need a definition before any facility can be compared.

| Term | A defensible definition | What is excluded, and why it matters |
| --- | --- | --- |
| **Useful computation** | Work actually delivered to a user, at the reliability promised, in the window promised | **Capacity is not computation.** An idle server has infinite energy per useful operation |
| **Total resources** | Electricity bought, water withdrawn **and consumed**, land, materials embodied in the building and the machines, and the waste heat rejected or recovered | Almost every published metric counts only the first |

**The ratio is not a single number.** It has at least five denominators, and they trade against each other. **A case study that reduces it to one has failed at the first step.**

## 2. PUE is the trap, and it is a specific trap

**PUE = total facility energy ÷ IT equipment energy.** It was introduced in 2007, and it excludes water use and IT efficiency by construction.

| Year | Industry average PUE |
| --- | --- |
| 2007 | 2.50 |
| 2014 | 1.65 |
| 2018 | 1.58 |
| 2021 | 1.55 |
| 2024 | 1.56 |
| 2025 | 1.54 |
| 2026 | 1.52 |

**Source: Uptime Institute Global Data Center Survey, 2025 and 2026 editions. Figures read from the published reports.** The 2026 figure is a mean of 644 respondents; the 2025 figure a weighted average of 681.

**Read that table carefully.** The industry average fell steeply for seven years and has been **nearly flat for the last eight**. Uptime describes this as "relative stasis".

Now compare the leaders:

| Operator | Fleet PUE | Period |
| --- | --- | --- |
| Meta | 1.08 | 2024 |
| Google | 1.09 | 2025, trailing twelve months |
| AWS | 1.14 | 2025 |
| Microsoft | 1.16–1.17 | FY24–FY25, global |
| Industry average | 1.52 | 2026 |

**So the average is not improving while the best are at 1.08.** Both facts are true, and together they say something the average alone hides: **the best practice is far ahead of typical practice, and the gap is not closing.** A facility built to the average is not catching up; it is falling further behind the frontier.

## 3. The finding that changes the comparison

**On-site water is not the water that matters most.**

| Figure | Value | Source status |
| --- | --- | --- |
| Water used at power plants to generate US data-centre electricity, 2023 | about **800 billion litres** | Lawrence Berkeley National Laboratory, as reported in a trade analysis. **Second-hand; not opened** |
| On-site data-centre water, same estimate | about **12 times smaller** | Same |
| Google on-site water, 2025 | 39.8 billion litres, **+102% since 2022** | Reported figures |
| Google electricity, same period | **+106%** | Same |

**That last pair is the important one.** Google's water grew almost exactly in step with its electricity — 102% against 106%. **So its water per unit of computing did not improve; it held still.** A facility can report a falling WUE and still consume more water, because the numerator and the workload both grew.

**And the 12× figure means a "water-free" facility can be the thirstier one.** A dry, closed-loop data centre using no on-site water, powered by a grid that evaporates water at the power station, may consume more total water than an evaporatively cooled facility on a low-water grid. **The metric measured the wrong boundary.**

## 4. The cooling comparison, without a winner

| Approach | What it does well | Its cost | Where it fails |
| --- | --- | --- | --- |
| Air cooling | Simple, no water on site, cheap to service | Needs a large temperature difference; limited density | Cannot cool very dense racks without moving a lot of air, which itself costs energy |
| Direct-to-chip liquid | Carries heat at a higher temperature; allows higher coolant supply temperatures | Plumbed connections inside the machine; fluid management | Needs the heat to go somewhere useful or it is just a shorter path to the same rejection |
| Immersion | Very high density; quiet | Fluid cost, maintenance access, fluid lifetime | Heat removal still needs a rejection path |
| Evaporative | Cheap rejection in a dry climate | **Consumes water**, up to 2.5 L per kWh in reported cases | Fails in water-stressed regions, and the water is often potable |
| Free cooling | Uses ambient air or water | Depends entirely on climate | Fails in hot, humid locations |

**Published WUE spans 0.12 to 0.91 L/kWh among major operators, and up to 2.5 for evaporative systems.** That range is roughly twenty-fold, and it is not a measure of virtue: it reflects climate, heat-rejection topology and operating set points.

**One mechanism is genuinely general, and it is a physics result, not a vendor claim:** a higher server-side heat-transfer coefficient allows a higher coolant supply temperature for the same chip limit. That widens the range of ambient conditions where heat can be rejected **without evaporation**.

**Read the second half of that sentence carefully.** The better heat transfer is an **enabling condition** for low water use. It does not determine it. A facility with excellent cold plates and a badly chosen set point still evaporates water.

## 5. Where `D01` does the work

**This case study is not an application of thermodynamics. It is thermodynamics.**

| `D01` principle | How it appears here |
| --- | --- |
| Quality, not quantity | Waste heat at 30 °C is abundant and nearly useless. At 60 °C it can heat a building. **The same joules, a different answer** |
| The ceiling depends on both temperatures | A chip at 85 °C rejecting to 35 °C water has a poor ceiling; rejecting to 55 °C water has a better one **and** a usable output |
| Every conversion degrades quality | Each stage — chip to cold plate, plate to loop, loop to air or river — loses quality. **A heat-reuse chain with four stages may deliver tepid water** |
| Storage is the hard problem | Computing demand is flat-ish; renewable supply is not. The facility is a storage problem wearing a building |

**The waste-heat question is therefore a temperature question, and the temperature is set by the cooling design.** That is the link between an engineering choice and an energy-quality outcome, and it is the reason this case study belongs in `D01`.

## 6. What I did not do

| Item | Status |
| --- | --- |
| Open the Uptime reports | **No.** Figures read from published summaries and quoted tables |
| Open the LBNL water estimate | **No.** It reached me second-hand |
| Verify any operator's self-reported PUE or WUE | **No.** These are self-reported, and no auditor saw them |
| Measure anything | **Nothing.** This file contains no measurement of mine |
| Compare on a common workload | **No.** A PUE without a workload definition does not compare two facilities |
| Embodied carbon and materials | **Not covered** |

**Every number in this file is quoted, not verified.** That is the honest status, and it is weaker than the `D01` claims that were put against sources I read.

## 7. Game of Life — specification 04

**Title: The Facility**

| Element | Specification |
| --- | --- |
| Objective | The learner can improve one metric while damaging another, and can say why a single number cannot decide |
| Core mechanic | Operate a facility for 30 simulated days. Choose cooling type, coolant supply temperature, workload scheduling, and whether to sell waste heat |
| The five meters | **Electricity, water, useful computation delivered, reliability (uptime promised and kept), heat recovered** |
| Interaction | Temperature set point is the master control. Raising it cuts water and enables heat sales; it also narrows the safety margin on hot days |
| Rules | **PUE and WUE are both shown and neither is scored.** The score is useful computation per unit of total resource, with the denominator visible and editable |
| Feedback | When the player optimises PUE alone, the game shows the water bill and the total, and asks which number they were told to improve |
| Progression | 1: one metric. 2: two conflicting. 3: add a heat customer who needs 60 °C. 4: a water-stressed site with a wet grid, where dry cooling loses |
| The trap | **Level 4 is winnable only by counting the power station's water.** A player who ignores it fails, and the game says exactly why |
| Understanding | **An efficiency ratio measures a boundary, and the boundary can be chosen to flatter** |
| Links | `D01` §3.3 principles 2–4; this case study §§2–4 |

**Feasibility: medium.** Five coupled meters, one dominant control, and a scenario that punishes the single-metric habit.

## 8. Open questions this case study produces

1. **What is the right denominator?** Electricity, water, carbon, land and materials do not convert into each other without a weighting, and every weighting is a value judgement.
2. **Does waste-heat reuse actually save primary energy**, or does it displace heat that was already low-carbon? The answer is local and I have not measured it.
3. **How much of the industry average gap is age, and how much is incentive?** A facility built in 2012 cannot be rebuilt cheaply. The policy question and the engineering question are different.
4. **What does PUE hide about the workload?** A facility running at 20% utilisation can have excellent PUE and terrible computation per joule.

**Question 4 is the one this Encyclopedia should keep asking.** Every efficiency metric in this file measures the machine and not the work.

## 9. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First case study: the objective ratio defined on both sides; PUE given with its eight-year plateau against a 1.08 frontier; the power-station water figure that reverses the dry-cooling claim; four cooling approaches compared with their costs and no winner declared; five `D01` principles applied; specification 04 built to punish single-metric optimisation |
