# E. Existence reconstruction map

| Field | Value |
| --- | --- |
| Deliverable | E |
| Question | How do physical, chemical, biological, geological and cosmic structures combine into more complex organisations, without a false ladder? |
| Status | `RESEARCH RECORD — NOT APPROVED` |

## 1. What the map must not be

The directive lists twenty-eight levels from quantum fields to the universe. It also says: do not represent this as an oversimplified linear ladder.

The list is not a ladder, for five reasons:

1. **Levels overlap in scale.** A bacterium is one cell at about 1 µm and also an organism. A neuron can be a metre long. "Cell" and "organism" are not points on one axis.
2. **One object belongs to several levels at once.** A human is an organism, a population of cells, a tissue assembly, a collection of atoms, and a member of an ecosystem.
3. **Some items are kinds, not levels.** "Element" is a class of atoms defined by atomic number; "compound" is a class of substances. Neither is a part-whole container.
4. **Some items are two descriptions of one level.** A quantum field and its excitations are not two storeys. "Field" and "particle" are two languages for one stratum.
5. **Interaction is bidirectional.** Stars make the elements that chemistry uses; life changed the atmosphere; ecosystems build rock.

So the map below is a **directed graph with cycles**, not a ladder.

## 2. The levels, with scale and source

| Level | What it is | Scale (m) | Source |
| --- | --- | --- | --- |
| Quantum fields | Relativistic quantum fields with gauge group SU(3)×SU(2)×U(1) | — | PDG, *Review of Particle Physics* 2024 |
| Elementary particles | Six quarks, six leptons, gauge bosons, Higgs | — | PDG summary tables |
| Hadrons | Baryons (three quarks), mesons (quark–antiquark), exotics | 1.7×10⁻¹⁵ (proton) | PDG, *Naming Scheme for Hadrons* |
| Atomic nuclei | Bound protons and neutrons | 10⁻¹⁵–10⁻¹⁴ | PDG nuclear reviews |
| Atoms | Nucleus plus bound electrons | ~10⁻¹⁰ | OpenStax *Biology 2e*, fig. 4.6 |
| Elements | A **class** of atoms defined by `Z` | — | IUPAC periodic table |
| Molecules | "An electrically neutral entity consisting of more than one atom" | 10⁻¹⁰–10⁻⁸ | IUPAC Gold Book, `M04002` |
| Chemical compounds | Pure substances of two or more elements in fixed proportions | — | Standard chemistry |
| Macromolecules | High relative molecular mass, multiple repeating units | 10⁻⁹–10⁻⁶ | IUPAC Gold Book, `M03667` |
| Cells | Basic structural and functional unit of life | 10⁻⁷–10⁻⁴ | OpenStax *Biology 2e* 4.2 |
| Tissues | Groups of similar cells with related function | 10⁻⁶–10⁻² | OpenStax 1.2 |
| Organs | Collections of tissues with a common function | 10⁻³–10⁻¹ | OpenStax 1.2 |
| Organisms | Individual living entities | 10⁻⁶–3×10¹ | OpenStax 1.2 |
| Populations | Individuals of one species in an area | 10⁻²–10⁶ | OpenStax 1.2 |
| Ecosystems | Living things plus the abiotic environment | 10⁰–10⁷ | OpenStax 1.2 |
| Planets | IAU 2006: orbits the Sun, hydrostatic equilibrium, cleared neighbourhood | 10⁶–10⁸ | IAU Resolution B5 |
| Stars | Gravitationally bound balls of hot gas with core fusion | 10⁸–10¹² | NASA, *Star Basics* |
| Galaxies | Bound systems of stars, gas, dust and dark matter | 10²⁰–10²³ | NASA, *Large Scale Structures* |
| Galaxy clusters | Bound collections of galaxies | 10²²–10²⁴ | NASA, *Large Scale Structures* |
| Large-scale structure | Filaments, sheets and voids: the cosmic web | 10²⁴–10²⁶ | NASA, *Mapping the Cosmic Web* |
| Observable universe | The region whose signals could have reached us | 4.4×10²⁶ (radius) | Planck 2018 VI; Gott et al. 2005 |

**Reference values.** Planck length `1.616255(18)×10⁻³⁵ m` (CODATA 2022). Proton charge radius `0.84075(74) fm` (CODATA 2022). Earth mean radius `6.371×10⁶ m` (NASA Earth Fact Sheet).

**The number to notice.** The map spans about 61 orders of magnitude in length, and the biological levels occupy only about 8 of them, near the middle. A ladder drawing gives biology a prominence it does not have in scale, and hides the fact that most of the range is a near-vacuum with a few structures in it.

## 3. The graph: branching, convergence and feedback

```text
quantum fields
   |
   +--> elementary particles --> hadrons --> nuclei --> atoms
   |                                |                    |
   |                                |                    +--> elements --> molecules --> compounds
   |                                |                                          |
   |                                +--> (early-universe nucleosynthesis)      +--> macromolecules --> cells
   |                                                                                     |
   |                                                                                     +--> tissues --> organs --> organisms
   |                                                                                                            |
   |                                                                                                            +--> populations --> ecosystems
   |
   +--> (gravitational sector: general relativity, not the Standard Model)

stars --(nucleosynthesis)--> elements
planets --(geology, chemistry)--> minerals, sediments
ecosystems --(biogeochemistry)--> atmosphere, rock
```

Four features matter, and each one breaks the ladder:

1. **Nuclei have two sources.** Big-bang nucleosynthesis makes the light nuclei; stellar nucleosynthesis makes the rest. The arrow into "elements" is not a single route.
2. **Molecules have two sources.** Interstellar and atmospheric chemistry make molecules with no biology. Biology makes molecules too. Chemistry is not downstream of life.
3. **Life feeds back into geology and atmosphere.** The Great Oxidation Event is the standard case. Biology is not a terminal branch.
4. **Stars produce the raw material for chemistry.** The arrow from stars to elements is a *cycle*, not a sequence, because stars are made of the elements of earlier stars.

**Class: `ESTABLISHED`** for the arrows that are standard physics, chemistry and biology. The graph's *shape* is `INFERENCE`: no source draws this exact figure.

## 4. Kinds, levels and descriptions, separated

This table is the map's most important discipline. Three different things are often written as if they were levels of size.

| Item | What it is | Not |
| --- | --- | --- |
| Element | A class of atoms with a given `Z` | A composite object made of atoms |
| Compound | A class of substances; may be molecular or ionic | Necessarily made of discrete molecules |
| Field / particle | Two descriptions of one stratum | Two strata |
| Organism | A functional category spanning 10⁻⁶ to 3×10¹ m | A size class |
| Ecosystem | A functional unit with a boundary chosen by the observer | A physical container |
| Planet | A definition fixed by an IAU resolution | A natural kind independent of convention |

`ESTABLISHED`. The IUPAC definitions of molecule and macromolecule, and the IAU definition of planet, are conventions with stated criteria, not discoveries of natural joints.

## 5. Cross-scale mechanisms: what is established, what is analogy

The directive asks whether common principles can be found across levels "without assuming that all physical systems operate identically". Four candidates survive, and one does not.

| Candidate | Status | What it actually says |
| --- | --- | --- |
| Thermodynamics | `ESTABLISHED` | Energy conservation and entropy production constrain every level; the second law is not scale-specific |
| Symmetry breaking | `ESTABLISHED` | A symmetric description can have an asymmetric ground state; this is the standard mechanism for new levels of organisation (Anderson 1972) |
| Renormalisation and universality | `ESTABLISHED` | Integrating out short scales gives an effective description; different microphysics can share a fixed point and critical exponents (Wilson 1971) |
| Selection | `ESTABLISHED` in biology; `HYPOTHESIS` elsewhere | Variation plus differential retention. Applying it to physics or cosmology is an analogy unless a mechanism is stated |
| "Information storage at every level" | `HYPOTHESIS` | DNA stores information; whether a nucleus or a galaxy does requires a stated encoding, a reading mechanism and an error rate |
| "Everything is a fractoid" | **Rejected as stated** | No definition, no measurement, and a universal claim that cannot fail is not a claim |

**The honest position.** Thermodynamics, symmetry breaking and universality are real cross-scale principles with mathematics behind them. Selection is real in biology. Information storage is real where a code is specified. None of them is the fractoid, and none of them requires it.

## 6. Where a fractoid could sit, if the owner defines it

This is `PROPOSAL`. It tests the concept against each level rather than asserting it.

| Level | What a fractoid role would require | Verdict |
| --- | --- | --- |
| Quantum fields | A scale-invariant structure in the field content | `HYPOTHESIS`. Renormalisation already describes scale dependence. No fractoid needed |
| Particles | A constituent with a composition law | `HYPOTHESIS`. Brey's algebra could model composition; it says nothing about mass or charge |
| Atoms and molecules | A shell or bonding pattern across scales | `HYPOTHESIS`. No measurement proposed |
| Cells and organisms | A recursive organisational unit | `HYPOTHESIS`. Development is recursive in a plain sense; the fractoid adds nothing measurable |
| Ecosystems | A scale-invariant abundance or network pattern | `HYPOTHESIS`. Testable: measure whether a stated invariant is constant across scales |
| Cosmology | A scale-invariant matter distribution | **`ESTABLISHED` that it is not exactly scale-invariant.** The cosmic web has a characteristic scale; the correlation function is not a pure power law at all scales |
| The architecture itself | A unit of decomposition with a composition law and an invariant | `PROPOSAL`. This is `UFF-1` in `B` §6 |

**The negative result in row 6 is worth keeping.** The universe is not self-similar at all scales. If the fractoid is meant as a cosmology, the data are against the strong form. If it is meant as a formal device, the data are irrelevant. The two readings must be kept apart.

## 7. The observer

The map has an observer, and the observer is inside it. Three consequences, all `ESTABLISHED` as statements about physics:

| Consequence | Content |
| --- | --- |
| Measurement is physical | An observation costs energy and produces entropy (Landauer 1961); it is not free |
| There is no consensus interpretation | Unitary evolution and single outcomes do not fit in one description; decoherence suppresses interference but does not select an outcome (Zurek 2003) |
| The map is drawn from inside | The observable universe is a sphere around the observer, not the whole of existence |

**What the map does not do.** It does not place consciousness in the hierarchy. No level in §2 requires it, and adding one would be a claim with no measurement. That is `Q-19`.

## 8. What is not known

| Question | Status | Why it is not answered here |
| --- | --- | --- |
| Quantum gravity | `QUESTION` | The Standard Model excludes gravity; no accepted theory joins them |
| Origin of life | `QUESTION` | No established mechanism from chemistry to the first cell |
| Consciousness | `QUESTION` | No accepted physical criterion |
| Dark matter and dark energy | `QUESTION` | They are inferred from dynamics; their nature is unknown |
| Beyond the observable universe | `HYPOTHESIS` | Inflation and multiverse proposals are model-dependent and not testable in practice |
| Whether the hierarchy has a bottom | `QUESTION` | "Fundamental" is model-relative; an effective field theory is compatible with a deeper level |

## 9. Verdict

The reconstruction is a **graph of effective descriptions**, not a ladder and not a single chain. It has branching, convergence, feedback and cycles. Its cross-scale principles are thermodynamics, symmetry breaking and universality, with selection in biology. It contains no fractoid, and it does not need one to be correct.

A fractoid could be added as a **description** of scale-invariant organisation at a named level, with a stated invariant that can be measured. That is a testable proposal. A fractoid as a **constituent of matter** is not supported by anything in this map.
