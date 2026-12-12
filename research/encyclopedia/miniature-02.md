# Miniature 02 — three connected domains

| Field | Value |
| --- | --- |
| Kind | Construction. `D02` and `D03` at chapter depth, 12 new relationships, two episodes, two game specifications, a source-verification record and the three-domain index |
| Status | `CONSTRUCTED — 3 of 12 domains. NOT APPROVED` |
| Origin | Shane Marshall's construction installment 02, 12 December 2026 |
| What it is not | Not a plan. The chapters, episodes and specifications are written |
| Identifiers | **None.** `D01` to `D03` are local names in this file |
| Revision | 2 |

## 0. Source verification first, because it changed two claims

**Two claims from `D01` were checked against located sources. Both were right in substance and wrong in framing.**

| Claim | Source, and whether opened | What it actually establishes | What it does not |
| --- | --- | --- | --- |
| The body turns over about **48 to 53 kg** of ATP a day | BioNumbers `BNID 105606`, citing Buono and Kolkhorst, *Adv Physiol Educ* 25:70–71, 2001. **Excerpt read; the article itself not opened** | The source reports 0.136 kg of ATP per litre of oxygen consumed, applied to 438 L. **That is the withdrawn basis: it assumes 36 ATP per glucose, and it yields about 59.5–60 kg, not 48–53 kg** | **Not a measurement of ATP.** The corrected range is a separate calculation: 29–32 ATP per glucose at the same oxygen volume gives 0.109–0.121 kg/L, hence 48–53 kg. See `ATP-RETRACTION-001` |
| The same, from clinical physiology | *StatPearls*, "Physiology, Adenosine Triphosphate", 2023. **Excerpt read** | "100–150 moles of ATP per day" — roughly 50 to 76 kg by molar mass | A different accounting reaching the same order. Neither source measured ATP directly |
| Maximum photosynthetic efficiency is near 4.6% for C3 and 6% for C4 | Zhu, Long and Ort 2010, **quoted in** *J Exp Bot* 72(17), 2021. The original not opened | The **theoretical maximum** at 30 °C and 380 ppm CO₂ | **Not the achieved value.** Crops reach about 2.4% (C3) and 3.7% (C4) over a season, and 3.5% / 4.3% briefly |
| The C4 advantage disappears as CO₂ approaches 700 ppm | Same secondary source | A **falsifiable prediction** | Not tested here |

**What this changed, and then changed again.** The ATP figure was marked `UNRESOLVED`, then `ESTABLISHED AS AN ESTIMATE`, and its 60 kg value was later withdrawn when the chemistry audit found the 36 ATP assumption outdated. **The current range is about 48 to 53 kg, in `miniature-01` revision 4.** This file keeps the history so the sequence stays visible.

```text
CORRECTION_RECORD
ID: ATP-RETRACTION-001
STATUS: WITHDRAWN
OLD_VALUE: 36 ATP per glucose, giving about 59.5–60 kg of ATP turnover per day
REASON: Outdated ATP-yield assumption. The conventional range is 29–32 per glucose
CORRECTED_CLAIMS: C-ENERGY-001, C-ENERGY-002
END_CORRECTION_RECORD
```

**A theoretical ceiling and an achieved yield differ by 1.92 for C3 and 1.62 for C4**, and the popular version of the photosynthesis number silently swaps them. *(Revision 3: replaces the superseded two-fold phrasing. See `C-ENERGY-005`.)*

## 1. `D02` — Matter and chemical change

### 1.1 Overview

Chemistry is the study of which rearrangements of atoms are possible, which are fast, and which release energy. Three questions are separate and are constantly confused: **is it allowed** (thermodynamics), **how fast** (kinetics), and **how far** (equilibrium).

### 1.2 Core concepts

| Concept | Definition | Class |
| --- | --- | --- |
| Atom | The smallest unit of an element that keeps its chemical identity | ESTABLISHED EXTERNAL — source not opened |
| Element | A substance of atoms with the same number of protons | ESTABLISHED EXTERNAL — source not opened |
| Molecule | Two or more atoms held together by chemical bonds | ESTABLISHED EXTERNAL — source not opened |
| Bond | An arrangement of electrons that lowers the energy of the joined atoms relative to the separate ones | ESTABLISHED EXTERNAL — source not opened |
| Reaction | A rearrangement in which atoms keep their identity and bonds change | ESTABLISHED EXTERNAL — source not opened |
| Activation energy | The energy barrier between reactants and products | ESTABLISHED EXTERNAL — source not opened |
| Catalyst | A substance that lowers the barrier and is not consumed | ESTABLISHED EXTERNAL — source not opened |
| Equilibrium | The state where forward and reverse rates are equal, so concentrations stop changing | ESTABLISHED EXTERNAL — source not opened |
| Mole | `6.02214076 × 10²³` entities, now a defined number | MATHEMATICAL, from the SI definition |

### 1.3 The governing principles

**1. Atoms are conserved.** A balanced equation is the statement that no atom appears or disappears. `2H₂ + O₂ → 2H₂O` has four hydrogen and two oxygen on each side.

**2. Energy is conserved and bonds account for it.** Breaking bonds costs energy; forming bonds releases it. A reaction is exothermic when the products' bonds are, in sum, stronger.

**3. Thermodynamics answers "allowed".** A reaction proceeds spontaneously if its free energy falls. It does not promise speed.

**4. Kinetics answers "how fast".** Rate depends on the barrier and the temperature. **A favourable reaction can be so slow it looks impossible, and an unfavourable one can proceed if it is driven.**

**5. Equilibrium is a balance of rates, not of amounts.** At equilibrium both reactions continue at equal rates. "The reaction stops" is false.

**Worked check: the mole.** 18 g of water is one mole, `6.022 × 10²³` molecules. Burning it back to hydrogen and oxygen would need energy; forming water released it. **Class: MATHEMATICAL.** The arithmetic is mine; the constant is defined.

### 1.4 Why carbon, and why water

| Fact | Why it matters | Class |
| --- | --- | --- |
| Carbon forms four stable bonds and bonds to itself | Chains, rings and branches are possible, so the number of distinct molecules is enormous | ESTABLISHED EXTERNAL — source not opened |
| Water is polar and hydrogen-bonds | It dissolves salts, holds heat, and is liquid over a wide range | ESTABLISHED EXTERNAL — source not opened |
| Ice floats | The solid is less dense than the liquid, so lakes freeze from the top and life survives below | ESTABLISHED EXTERNAL — source not opened |

### 1.5 Misconceptions

| Belief | Correction |
| --- | --- |
| "A catalyst makes a reaction happen that otherwise could not." | It changes the rate, not the destination. An impossible reaction stays impossible |
| "Equilibrium means equal amounts." | It means equal rates. The amounts can be very lopsided |
| "Chemical reactions destroy matter." | Atoms are conserved. Mass loss in an open vessel is gas leaving |
| "Natural chemicals are safer than synthetic ones." | The property belongs to the molecule, not to its origin. This is the same error as judging a claim by its source |
| "Diamonds are forever." | **Atmospheric-pressure diamond is metastable, not stable.** See §1.6: it is the clearest case in this chapter of thermodynamics and kinetics giving different answers |

### 1.6 Diamond and graphite — stability, persistence, and quasi-degeneracy

**Three statements that are often run together, and should not be.**

| Question | The answer at room temperature and atmospheric pressure | Class |
| --- | --- | --- |
| **Thermodynamic stability:** which form has the lower free energy? | **Graphite.** IUPAC defines diamond as "thermodynamically stable at pressures above 6 GPa at room temperature and metastable at atmospheric pressure" (Gold Book, entry `D01671`). The 2021 calorimetric study places graphite below diamond for all temperatures under 400 K at ambient pressure | **VERIFIED** — IUPAC Gold Book, *diamond*; White et al., *Angew Chem*, 2021, abstracts read |
| **Kinetic stability:** why does a diamond not turn grey on the shelf? | Because the rearrangement must nucleate and then advance an interface through the crystal, and low atomic mobility arrests it at room temperature. **The barrier is enormous, so the rate is negligible on any human timescale at room temperature.** Thermodynamics provides no timescale at all — this is a kinetic answer | **ESTABLISHED EXTERNAL for the mechanism; the rate is `NOT ESTABLISHED` here** |
| **How large is the difference?** | **Small.** The two forms are quasi-degenerate, roughly 2 kJ/mol apart in the commonly cited figures, which is within the range where a modest change of conditions can reverse the ranking | **QUASI-DEGENERATE — the exact value carries uncertainty between sources** |

**Why the third row matters.** Calling diamond "metastable" alone suggests a large energy penalty and a form clinging to existence. There is no large penalty. **Diamond is not far from stable; it is far from *converting*.** Those are different distances, measured in different units — joules per mole for the first, time for the second.

**The general shape of this case, which recurs across the Encyclopedia:** a substance can be thermodynamically disfavoured and practically permanent. **Any claim that something "cannot exist" because it is not the most stable form is wrong**, and any claim that it "must convert" because it is not the most stable form is also wrong.

### 1.7 Open questions

1. **How to predict a catalyst from first principles.** Design is still largely empirical.
2. **How far the periodic table extends** before nuclei fall apart.
3. **Whether every stable molecule that could exist has been described.** The space is enormous and mostly unmapped.
4. **The exact free-energy difference between diamond and graphite at ambient conditions**, and how it varies with temperature. The 2021 work revised the values; a reader should not treat any single number as settled.

## 2. `D03` — Life: cells, inheritance, evolution

### 2.1 Overview

Life is chemistry that copies itself, with errors that are sometimes inherited. Three claims carry the domain: **cells are the unit**, **inheritance is chemical**, and **selection acts on variation.**

### 2.2 Core concepts

| Concept | Definition | Class |
| --- | --- | --- |
| Cell | A membrane-bounded unit that maintains itself far from equilibrium | ESTABLISHED EXTERNAL — source not opened |
| Metabolism | The set of reactions that harvest energy and build material | ESTABLISHED EXTERNAL — source not opened |
| Gene | A segment of DNA that is transcribed, or that regulates transcription | ESTABLISHED EXTERNAL — source not opened |
| Mutation | A change in the sequence, from copying error or damage | ESTABLISHED EXTERNAL — source not opened |
| Allele | One variant of a gene at a locus | ESTABLISHED EXTERNAL — source not opened |
| Selection | A difference in survival or reproduction that correlates with variation | ESTABLISHED EXTERNAL — source not opened |
| Genetic drift | Change in frequency by chance, independent of fitness | ESTABLISHED EXTERNAL — source not opened |
| Species | A group that exchanges genes with itself and not with others — **an operational rule with many exceptions** | **CONTESTED** |

### 2.3 Governing principles

**1. Membranes make an inside.** A lipid bilayer separates a controlled chemistry from a hostile one. Without it there is no "self" to maintain.

**2. Energy is coupled.** `ATP` is recharged by a flow of protons across a membrane. **The cell does not store much energy; it stores the ability to make more.**

**3. Information is copied with error.** DNA is copied by pairing rules. Errors occur at a measurable rate, and the rate itself is an evolved property.

**4. Selection needs variation, inheritance and differential success.** Remove any one and evolution by selection stops. **This is a mechanical condition, not a philosophical one.**

**5. Drift is not a smaller selection.** In small populations, chance can fix a variant that is neutral or even slightly harmful. **Neutral change is not adaptation.**

### 2.4 Evolution, stated carefully

| Claim | Status |
| --- | --- |
| Populations change over generations | ESTABLISHED EXTERNAL — source not opened |
| All living things share common ancestors | ESTABLISHED EXTERNAL — source not opened |
| Selection is one mechanism among several | ESTABLISHED EXTERNAL |
| Evolution has a direction or a goal | **REFUTED.** No mechanism supplies one |
| "Survival of the fittest" means the strongest | **REFUTED.** Fitness is reproductive success in an environment, nothing more |
| Evolution explains the origin of life | **No.** It explains change in things already reproducing |

### 2.5 Misconceptions

| Belief | Correction |
| --- | --- |
| "Humans evolved from monkeys." | Humans and monkeys share an ancestor. Neither is ancestral to the other |
| "Evolution is random." | Mutation is undirected; selection is not random |
| "Individuals evolve." | Populations evolve. An individual's genes do not change in response to need |
| "If it is complex, it must be designed." | Complexity can arise without a designer, given variation and selection. **The argument is about mechanism, not about the conclusion's comfort** |
| "Natural selection always improves." | It improves local fit. It cannot plan, and it can trap a population in a poor solution |

### 2.6 Open questions

1. **How life began.** The chemistry is plausible in parts; no complete pathway is established.
2. **How much of a complex trait is drift versus selection.** Disputed per trait.
3. **Where the species boundary genuinely fails.** Horizontal transfer makes the tree partly a web.

## 3. Twelve relationships (`R17` to `R28`)

| # | From | To | Type | Connection | Limit | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R17 | `D01` | `D02` | Mechanistic | Bond energy is the accounting for reaction energy | Does not give rates | Established |
| R18 | `D02` | `D03` | Mechanistic | Metabolism is a network of catalysed reactions | Explains no inheritance | Established |
| R19 | `D01` | `D03` | Mechanistic | Proton flow across a membrane stores energy in a form ATP synthesis can use | The coupling details are bacterial and mitochondrial, not universal | Established |
| R20 | `D02` | `D03` | Functional | Water's polarity lets ions move, which is what a nerve impulse is | Says nothing about what a thought is | Established |
| R21 | `D01` | `D03` | Mathematical | The efficiency ceiling applies to every metabolic step, so no organism escapes it | Does not say how close real organisms get | Established |
| R22 | `D03` | `D01` | Historical | Photosynthesis rebuilt the atmosphere and filled it with an energy source | The timing is debated | Established, timing contested |
| R23 | `D02` | `D01` | Functional | Combustion is the same chemistry as respiration, at a different rate | A fire and a cell share the reaction, not the machinery | **Stoichiometry verified (`C-REL-023`); the analogy is not established** |
| R24 | `D03` | `D02` | Analogical | "Genetic code" borrows the idea of a code | A code needs an encoder and a decoder. **Here they are the same chemistry** | **Analogical. Contested when pushed** |
| R25 | `D01` | `D02` | Historical | The steam engine came before thermodynamics, and the theory was built to explain it | The direction is not universal: some chemistry led theory | Established |
| R26 | `D03` | `D03` | Contested | The species concept | Ring species and horizontal transfer break it | **Contested** |
| R27 | `D02` | `D02` | Contested | Whether a catalyst can be fully designed | Largely empirical today | **Hypothetical** |
| R28 | `D01` | `D03` | Contested | Whether life can be defined by energy flow alone | Metabolism without replication is fire; replication without metabolism is a crystal | **Insufficient alone** |

**Two examined for failure, as required:**

- **`R23` fails as an explanation.** "The body burns food like a fire" is correct chemically and misleading mechanically. A fire releases energy as heat in one step; a cell releases it in steps, captures part of it, and would be destroyed by the fire's temperature. **A relationship that is true and still misleads is the most dangerous kind.**
- **`R24` fails when pushed.** In a telephone code, the message means something to a receiver. In DNA, the "meaning" is whatever the ribosome does, and nothing reads it for significance. Calling it a code is useful shorthand and a false picture of what is doing the work.

## 4. Story of Life — episode 02

**Title: The Bond That Holds and the Bond That Lets Go**

**Objective:** the learner can say why breaking a bond costs energy and forming one can pay it back.

---

Sena's brother is trying to burn a sugar cube with a match. It will not light.

He is furious. "Sugar is fuel. It burns. I have seen it."

Sena takes the cube and crushes it to powder. Still nothing.

Their mother, who has been listening, takes the sugar and a spoon and holds it over the stove until it melts, then browns, then blackens, then catches.

"So it *does* burn," the brother says.

The mother says: "The match was never the problem. The match had enough to start it. The sugar had more than enough to keep going. Between the two there was a wall, and the match was too small to climb it."

Sena gets it before her brother does, and says the line the episode exists for:

> "Burning isn't *getting* energy. The energy was always there. Burning is letting it out faster than it leaks."

Her brother objects: sugar in a bowl does not leak energy.

It does. Very slowly. Over years. The bowl of sugar is not stable; it is slow.

**Last scene.** The mother holds the blackened spoon. "Your body does the same thing to the same sugar, and it never gets above a temperature you could hold in your hand. That is the trick you should be asking about."

**Continuity:** the wall between the match and the sugar is the same wall the refrigerator's pump climbed in episode 01. In episode 03 the wall has a name.

| Taught | Not taught |
| --- | --- |
| Energy is released, not created | Activation energy as a formula |
| Barriers decide speed, not possibility | Arrhenius |
| Slow is not the same as stable | Entropy accounting |

## 5. Story of Life — episode 03

**Title: The Copy That Was Not Perfect**

**Objective:** the learner can say that copying has errors, that errors are inherited, and that the outcome depends on the environment rather than on the error's intent.

---

Sena is copying out a page of text by hand for a school assignment, because the printer is broken.

She makes a mistake on line four. She notices, and corrects it. Then she makes one on line eleven and does not notice.

Her brother copies *her* copy. He makes two more.

By the fourth copy, the page has five differences from the original, and nobody made any of them on purpose.

Sena is annoyed. Her mother is delighted. "You have just done the most important thing in biology, and you did it badly, which is the correct way."

She explains. A copy that were perfect could never change. A copy that were careless would be garbage in a few generations.

"So the mistake has to be rare, and it has to be kept."

**The scene turns on a question the brother asks:** "Is the mistake good for the page?"

The answer is the whole episode: **the mistake is not good or bad. It is only a difference.** Whether it helps depends on what the page is for. If it is a spelling test, the copy is worse. If the original had a wrong date on it, the fourth copy has a right one.

**Last scene.** She finds the mistake on line eleven. She leaves it in. She writes in the margin: *kept on purpose, to see what happens.*

**Continuity:** the margin note is what a mutation is. In episode 04 the copy has a reader, and the reader is not neutral.

| Taught | Not taught |
| --- | --- |
| Copying has a measurable error rate | Mutation mechanisms |
| Errors are inherited, and are blind to need | Selection coefficients |
| Fitness depends on environment, not on the error's character | Population genetics |

## 6. Game of Life — specification 02

**Title: Climb the Wall**

| Element | Specification |
| --- | --- |
| Objective | The learner predicts that a barrier controls rate while energy difference controls possibility |
| Mechanic | Place molecules above a hill. Give them random thermal energy. A reaction happens only when a molecule collects enough to cross |
| Interaction | Drag a catalyst onto the hill to lower it. Adjust temperature with a slider |
| Rules | Crossing probability falls sharply as hill height rises. Lowering the hill raises the rate and **does not change the energy of the products** |
| State | Hill height, temperature, reacted count, time |
| Feedback | Two readouts: **rate** and **final energy**. After a catalyst is added, the rate jumps and the final energy does not move |
| Progression | 1: climb the hill. 2: a catalyst. 3: an impossible reaction — the game **refuses** to let it proceed and says why |
| Difficulty | By barrier height and by the number of competing paths |
| Understanding | **A catalyst changes the path, never the destination** |
| Links | `D02` §1.3 principle 4; episode 02's wall |

**Feasibility: high.** A random walk with a threshold. No chemistry engine needed.

## 7. Game of Life — specification 03

**Title: The Margin Note**

| Element | Specification |
| --- | --- |
| Objective | The learner sees that undirected variation plus differential survival produces non-random change |
| Mechanic | A population of 40 strings. Each generation: copy with a small error rate, then keep a fraction defined by a hidden environment rule |
| Interaction | The player cannot choose the mutation. The player may change the environment between rounds |
| Rules | Errors are blind to the environment's rule. Selection keeps strings that match it better. Population size is adjustable, and small populations visibly drift |
| State | Strings, generation, population size, environment rule, match score |
| Feedback | At the end, the game shows **the mutations that helped and the mutations that were neutral and vanished anyway** |
| Progression | 1: fixed environment. 2: environment changes mid-run. 3: small population, where drift beats selection |
| Difficulty | By error rate, population size and speed of environmental change |
| Understanding | **Direction appears without being intended, and chance can beat selection when populations are small** |
| Links | `D03` §2.3 principles 4 and 5; episode 03's margin note |

**Feasibility: high.** Strings and a scoring rule. Level 3 is the one that teaches the most and is the one most likely to be left out.

## 8. The three-domain index

```text
                    D01  ENERGY
                   /     |      \
              R17 /  R19  |  R21   \ R22
                 /        |         \
          D02 MATTER ----+---- D03 LIFE
                 \   R18  |  R20   /
                  \       |       /
                   \  R23 | R24  /
                    (both contested as explanations)

Entry points: kitchen (D01) -> wall (D02) -> copy (D03)
Pathways:     energy -> chemistry -> life -> information (D04, not yet built)
```

| Domain | Built | Chapter sections | Episode | Game | Sources inspected |
| --- | --- | --- | --- | --- | --- |
| `D01` Energy | Yes | 7 | 01 | 01 | 7 claims |
| `D02` Matter | Yes | 7 | 02 | 02 | **1 claim** (diamond) |
| `D03` Life | Yes | 6 | 03 | 03 | **1 claim** (ATP yield) |

**Domains built: 3 of 12. Relationships: 28 of 50. Episodes: 3 of 12. Games: 3 of 12.**

## 9. What is not done

| Item | Status |
| --- | --- |
| Independent quality review (Workstream 7) | **Not done.** No reviewer has seen this file |
| Source inspection for most `D02` and `D03` claims | **Not done.** One claim each |
| Nine domains, 22 relationships, 9 episodes, 9 games | Named, not written |

**`D02` and `D03` remain mostly uninspected.** Two claims do not make a chapter verified.

## 10. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `b00628d` | 12 December 2026 | Second installment: `D02` and `D03` at chapter depth, 12 new relationships with two failed as explanations, episodes 02 and 03, game specifications 02 and 03, and a source record |
| 2 | this commit | 12 December 2026 | **Diamond corrected from a one-line misconception to §1.6: thermodynamic stability, kinetic persistence and quasi-degeneracy separated, with IUPAC and the 2021 study cited.** Three accidental characters removed: the Chinese characters `复杂` in the `D03` misconceptions table and a soft hyphen inside "Population". The ATP row now records that its 60 kg value was withdrawn |
