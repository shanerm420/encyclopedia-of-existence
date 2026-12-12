# Case study 01 — the data centre as an energy problem

| Field | Value |
| --- | --- |
| Kind | Research case study. `D01` applied to a real engineering system |
| Status | `RESEARCHED — figures quoted, not verified. Two claims withdrawn in revision 2` |
| Origin | Shane Marshall's data-centre directive, 12 December 2026 |
| Revision | 2 |

## 0. What revision 2 withdraws

| Revision 1 said | Why it was wrong | Now |
| --- | --- | --- |
| "The frontier is 1.41 times better than the average" | **PUE is not computational productivity.** 1.52 ÷ 1.08 compares facility overhead only. A facility at 1.08 with idle servers can deliver less useful work per joule than one at 1.52 running full | **Withdrawn.** The ratio describes overhead, not output |
| "Power stations use 12 times more water than the facility" | **Withdrawal and consumption are different quantities**, and the two figures may not share a boundary, period or definition | **Downgraded to `UNRESOLVED COMPARISON`** |
| "Five denominators" | The list separates into six dimensions | **Six, with visible weights and no forced score** |

## 1. The objective, stated as a ratio

**Useful computation ÷ total resources consumed.** Both sides need definitions before any two facilities can be compared.

| Term | Definition | What it excludes, and why that matters |
| --- | --- | --- |
| **Useful computation** | Standardised work delivered, meeting a stated quality, within a stated latency, at a stated reliability, over a stated window | **Capacity is not computation.** An idle server has infinite energy per useful operation |
| **Total resources** | Six dimensions, listed in §5 | Published metrics count the first and sometimes the second |

**The workload definition is not a detail. It is the measurement.** Two facilities can report the same PUE while doing work that differs by an order of magnitude in difficulty.

## 2. PUE, and exactly what it can support

**PUE = total facility energy ÷ IT equipment energy.** Introduced in 2007. It excludes water and IT efficiency by construction.

| Year | Industry average PUE |
| --- | --- |
| 2007 | 2.50 |
| 2014 | 1.65 |
| 2018 | 1.58 |
| 2021 | 1.55 |
| 2024 | 1.56 |
| 2026 | 1.52 |

| Operator | Fleet PUE | Period |
| --- | --- | --- |
| Meta | 1.08 | 2024 |
| Google | 1.09 | 2025, trailing twelve months |
| AWS | 1.14 | 2025 |
| Microsoft | 1.16–1.17 | FY24–FY25 |

**The rate of improvement collapsed.** From 2007 to 2014 the average fell 0.121 per year; from 2018 to 2026 it fell 0.008 per year — a factor of 16. Uptime Institute calls it "relative stasis".

### 2.1 The limit of the comparison, stated plainly

**A PUE of 1.08 means 8% of the energy is overhead. It says nothing about how much useful work came out.**

| Facility | PUE | Utilisation | Useful work per facility kWh |
| --- | --- | --- | --- |
| A | 1.08 | 15% | **Worse** — most IT energy goes to idle servers |
| B | 1.52 | 70% | **Better** |

**Facility A is the better engineering and the worse system.** This is the reason PUE cannot be the score, and it is why §1 defines the numerator first.

## 3. Water — the distinction that decides the claim

| Term | Definition |
| --- | --- |
| **Withdrawal** | Water taken from a source. Much of it may be returned |
| **Consumption** | Water not returned to the same watershed in usable condition, chiefly through evaporation |

**These are not interchangeable, and a comparison that mixes them is invalid.**

| Claim | Value | Status after review |
| --- | --- | --- |
| Water at power stations for US data-centre electricity, 2023 | about 800 billion litres | **Secondary source. Boundary unknown. Is it withdrawal or consumption? Unknown** |
| On-site data-centre water | about 67 billion litres | **Same problem. Operator figures usually report withdrawal** |
| Ratio | about 12 to 1 | **`UNRESOLVED COMPARISON`.** Not usable until both figures share a definition |

**What survives, and it is the useful part:** the upstream water in the electricity is plausibly **larger** than the water on site, by an unknown factor. **A facility that eliminates on-site water has not eliminated its water footprint**, and a facility reporting a falling WUE may still be consuming more. Google's on-site water rose 102% since 2022 while electricity rose 106% — the ratio held, the total did not.

**What does not survive:** the number twelve. I cannot support it, and I will not teach it.

## 4. Computational efficiency — what PUE cannot see

| Where the energy goes | The mechanism | Why it is often overlooked |
| --- | --- | --- |
| Processor | Switching and leakage. Leakage grows with voltage and temperature | Measured as a single package figure |
| **Data movement** | Charging wires and buses between chip, memory and network | **Often the largest single term in real workloads, and invisible in a PUE** |
| Memory | Refresh and access | Idle memory still draws power |
| Storage | Spinning media; flash erase blocks | Small per operation, large in bulk |
| Networking | Serialisation and switching | Grows with distributed designs |
| **Idle servers** | A powered server at low load still draws a large share of its peak | **The biggest single waste in most facilities** |
| Cooling | Fans, pumps, chillers | The only one PUE measures well |

**The central finding of this field, and it is uncomfortable:** moving data can cost more than computing on it. A calculation kept inside one cache is cheap; the same calculation spread across a network is not.

**Utilisation is necessary and not sufficient.** It raises useful work per facility kWh only if the work is the same work. Utilisation of the wrong workload is busywork.

## 5. Six resource dimensions, with visible weights

| # | Dimension | Unit |
| --- | --- | --- |
| 1 | Electricity | kWh, by carbon intensity |
| 2 | Water withdrawal | litres from a named source |
| 3 | Water consumption | litres evaporated |
| 4 | Land | m², and its prior use |
| 5 | Embodied materials | kg, and embodied carbon |
| 6 | Heat rejected or recovered | kWh, **and its temperature** |

**No combined score is offered here.** A combined score requires weights, and weights are value judgements. **When a simulation combines them, it must display the weights and let the learner move them** — otherwise the game smuggles a decision into a formula.

## 6. Heat recovery — exergy, not kilowatt-hours

**Waste heat at 30 °C is abundant and nearly useless. At 60 °C it heats buildings. Same joules, different answer.**

| Requirement | What it means numerically |
| --- | --- |
| Temperature lift | A heat pump raising 30 °C to 60 °C needs work. Its coefficient of performance might be 3 to 4, so **1 unit of work moves 3 to 4 units of heat** |
| Exergy | The useful part falls as the source temperature falls toward ambient |
| Distance | Heat cannot be shipped cheaply. The customer must be near, or the pipe losses eat the gain |
| Seasonality | Heating demand is winter; waste heat is year-round. Without storage, most is rejected |
| **Theoretically recoverable ≠ recovered** | The gap is the whole engineering problem |

**This is why coolant temperature is the master variable.** Higher coolant temperature widens dry-cooling conditions **and** raises the exergy of the recovered heat. That is one knob changing three outcomes — and it is a `D01` result, not a vendor claim.

## 7. Cooling compared, without a winner

| Approach | Strength | Cost | Fails when |
| --- | --- | --- | --- |
| Air | Simple, no water on site | Needs a large temperature difference | Density rises |
| Economiser | Free cooling for much of the year | Climate-dependent | Hot, humid seasons |
| Evaporative | Cheap rejection in dry air | **Consumes water**, up to 2.5 L/kWh | Water-stressed regions |
| Rear-door heat exchanger | Retrofit with no plumbing to the chip | Limited by rack density | Very dense racks |
| Direct-to-chip | High coolant temperature; enables reuse | Fluid at the machine | Rejection still needed |
| Immersion | Highest density; quiet | Fluid cost and maintenance access | Serviceability |

**Published WUE spans 0.12 to 0.91 L/kWh among major operators, and up to 2.5 for evaporative systems.** The range is twenty-fold and reflects climate and set points, not virtue.

**The one general mechanism:** a higher server-side heat-transfer coefficient allows a higher coolant supply temperature for the same chip limit, widening the conditions where heat is rejected without evaporation. **An enabling condition, not a determinant.**

## 8. Game of Life — specification 04

**Title: The Facility**

| Element | Specification |
| --- | --- |
| Objective | The learner can improve one metric while damaging another, and can state why no single number decides |
| Core mechanic | Operate a facility for 30 simulated days across six meters and a workload |
| The control that matters | **Coolant supply temperature.** Raising it cuts water, enables heat sales, and narrows the safety margin on a hot day |
| Workload | A queue with a stated latency and reliability requirement. **Levels 3+ include a burst the facility must survive** |
| Meters | Electricity, water withdrawal, water consumption, useful work delivered, uptime, heat sold |
| Scoring | **No PUE and no WUE is ever scored.** The score is useful work ÷ weighted resources, **with the weights visible and adjustable by the player** |
| Feedback | When the player optimises PUE alone, the water and total bills are shown, with the question: which number were you told to improve? |
| Progression | 1: one meter. 2: two conflicting. 3: a heat customer needing 60 °C. 4: a water-stressed site on a wet grid, where dry cooling loses |
| The trap | **Level 4 is winnable only by counting the power station's water** |
| Understanding | **An efficiency ratio measures a boundary, and the boundary can be chosen to flatter** |
| Links | `D01` §3.3; this file §§2–6 |

## 9. What I did not do

| Item | Status |
| --- | --- |
| Open the Uptime Institute reports | **No.** Figures come from published summaries |
| Open the LBNL water estimate | **No.** It reached me second-hand |
| Establish withdrawal versus consumption for either water figure | **No.** This is why the ratio is withdrawn |
| Audit any operator's self-reported figures | **No** |
| Measure anything | **Nothing in this file is my measurement** |
| Compare on a common workload | **No** |

**Every number here is quoted. The two withdrawn claims show why that label matters.**

## 10. The principle this case study produces

**Efficiency must be measured by the useful outcome, not by the activity of the system producing it.**

| System | Activity, wrongly measured | Outcome, correctly measured |
| --- | --- | --- |
| Data centre | PUE | Useful work delivered per resource |
| Power plant | Generation capacity | Useful energy delivered at the time it is needed |
| Hospital | Procedures performed | Health outcomes |
| School | Hours taught | Learning achieved |
| **This Encyclopedia** | **Pages written** | **Understanding produced and tested** |

**The last row is the one to keep.** By the activity measure, this project is doing well. By the outcome measure, three domains of twelve exist, one has inspected sources, and none has been independently reviewed.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `a2a4edb` | 12 December 2026 | First case study: objective ratio, PUE plateau, the water comparison, cooling options, specification 04 |
| 2 | this commit | 12 December 2026 | **The 1.41-times claim withdrawn** — PUE is not computational productivity, and an idle efficient facility loses to a busy average one; **the 12-times water claim downgraded to `UNRESOLVED COMPARISON`** because withdrawal and consumption were mixed; six dimensions replace five, with weights exposed; computational efficiency, data movement and idle power added; heat recovery treated with exergy and coefficient of performance |
