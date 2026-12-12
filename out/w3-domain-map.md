# Workstream 3 — comprehensive knowledge-domain map

| Field | Value |
| --- | --- |
| Kind | Domain map. It states what the Encyclopedia intends to cover, and what this repository actually holds |
| Status | `COMPLETE — MAP AND COVERAGE`; the coverage is mostly absent, and this record says so plainly |
| Origin | Shane Marshall's Grand Execution Order, Workstream 3 |
| What it is not | Not a research programme. Not an approval. Not a claim that a listed domain is covered |
| Identifiers | **None assigned** |
| Revision | 1 |

## 1. What this map does, and the one rule it keeps

Shane Marshall asked for the full intended knowledge universe, and for an honest statement of how much of it exists.

**The rule:** listing a domain is not researching it. Every domain carries one of three statuses, and nothing else:

| Status | Meaning |
| --- | --- |
| `HAS RECORD` | A committed record studies this domain. It is named in the table. Narrow coverage is marked in the same cell |
| `NAME ONLY` | The repository names the subject, or an identifier for it, and supplies no study |
| `ABSENT` | No record addresses this domain. The absence is a finding, not a fault of the domain |

**A caution about method.** A keyword search is worthless here. The word "art" appears in "part" and "start"; "law" appears in "flaw"; "history" appears in "revision history". A first scan reported "history" in 42 files and "art" in 44. That is noise. This map was built from the **titles and stated purposes** of 39 records, and from the domain content of the records themselves.

## 2. The evidence base

| Item | State |
| --- | --- |
| Records examined | 39, hash-checked against branch `framework/unintentional-consequences` |
| Cannabis package | **8 of 12 files present.** `02`, `07`, `08`, `11` were not supplied to this workstream |
| Framework and research records | 31 |
| Records that study an external domain | **8** — the cannabis files `01`, `03`, `04`, `05`, `06`, and the numerical records `numerical-geometry-foundations.md`, `na-01-structural-model.md`, `na-01-relationship-architecture.md` |
| Records that study the project itself | 22 |

**The single most important number in this document:** of 39 records, **eight** study a subject outside the project's own architecture. The other 31 describe, register, correct or specify the project.

## 3. Group A — fundamental existence

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Existence and nonexistence | What it is for something to be, and the senses of "not" | Why is there anything rather than nothing | Logical argument; explicit premises | `ABSENT` | — |
| Being and becoming | The difference between what is and what changes | Is change a property of things, or a thing in itself | Philosophical analysis | `ABSENT` | — |
| Matter, energy, space, time | The physical furniture of the world | Are space and time substances or relations | Physical measurement | `ABSENT` | — |
| Potentiality and actuality | What can be, against what is | How does a capacity become a reality | Philosophical analysis with examples | `NAME ONLY` | `cannabis/09` §2 proposes links to `FD-05`, `FD-06`; neither is defined |
| Infinity, finitude, origins, endings | The limits of number, space, time and process | Does the series end | Mathematical proof; cosmological inference | `ABSENT` | — |
| Causality, probability, uncertainty | How one state produces another | Does causation reduce to probability | Controlled experiment; formal inference | `ABSENT` | — |
| Systems, relations, boundaries, emergence | Wholes, parts, and what a relation is | Is a relation a thing | Formal definition; worked cases | `HAS RECORD` | `relation-as-unit.md` — a framework proposal, not a survey |
| Unintended consequence | Outcomes not intended by a designer | Why do designed systems fail sideways | Documented case history | `HAS RECORD` | `unintentional-consequences.md` — twelve categories, no worked external case |

**Group-level notes.**

- **Competing theories:** substance ontologies against relational ones; Humean regularity against causal powers; reduction against emergence.
- **Why this group matters most:** every other group rests on the vocabulary fixed here. A project that cannot say what a relation is cannot compare domains.
- **Unresolved:** whether "relation as a unit" is a description rule or an ontological claim. The record states the former; the framework reads it as the latter in places.
- **Prerequisites:** none. This is the base.

## 4. Group B — mathematics and formal systems

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Arithmetic and number theory | Integers, divisibility, primes, figurate numbers | What structure do the integers carry | Proof | `HAS RECORD` | `numerical-geometry-foundations.md`, `foundational-numbers.md` — figurate numbers only |
| Algebra and geometry | Structure, transformation, space | What is invariant under change | Proof | `HAS RECORD` | the same two, restricted to centred and polygonal figures |
| Calculus and analysis | Change, limits, continuity | How does a quantity vary | Proof | `ABSENT` | — |
| Logic and set theory | Valid inference; collections | What follows from what | Proof and countermodel | `ABSENT` | — |
| Statistics and probability | Inference from incomplete data | What may be concluded from a sample | Study design; interval estimates | `ABSENT` | `quantitative-audit-01.md` applies arithmetic, not statistics |
| Computation and information theory | Machines, algorithms, information | What can be computed, and at what cost | Proof; measurement | `HAS RECORD` | `information-as-transformation.md` — a framework claim, not a treatment of the theory |
| Structures, proofs, paradoxes, limits | What mathematics can and cannot do | Where does a system break | Proof; independence results | `ABSENT` | — |
| Applied mathematics and modelling | Mathematics used on the world | When does a model apply | Prediction against measurement | `ABSENT` | — |

**Group-level notes.**

- **The one real strength:** the figurate material is verified. `T(13) = 91` and `H(7) = 91` hold because `13 = 2·7 − 1`, and that is a theorem rather than a coincidence. The audit found one false claim in circulation, `13 = C₄(3)`, and it is not in the repository.
- **The one real weakness:** a set of true identities is not a mathematics of existence. Nothing here treats proof, limit, or the reason a pattern is not a meaning.
- **Prerequisites:** arithmetic and proof before any applied use. The repository records neither as a prerequisite.

## 5. Group C — natural sciences

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Physics | Matter, force, fields, quanta | What are the basic constituents and laws | Measurement; prediction | `ABSENT` | — |
| Chemistry | Composition, reaction, bonding | What is a substance made of, and what does it do | Measurement; replication | `HAS RECORD` | `cannabis/03` — one plant's constituents only |
| Astronomy and cosmology | Stars, galaxies, the universe | How did the universe begin and evolve | Observation; model fit | `ABSENT` | — |
| Earth sciences | Rock, atmosphere, ocean, climate | How does the planet work | Field measurement | `ABSENT` | — |
| Biology | Life, cells, organisms, heredity | What distinguishes the living | Experiment; genomics | `HAS RECORD` | `cannabis/01` — one species, and its labels |
| Genetics and evolution | Inheritance and change over generations | How does heredity vary and drift | Genomic measurement | `HAS RECORD` | `cannabis/01` — one study, 137 samples, 116,296 SNPs |
| Ecology and environment | Organisms in systems | How do populations depend on each other | Field study; modelling | `ABSENT` | the only environmental figure is a provenance defect: 22.7 L per plant, from a 2010 ordinance draft |
| Neuroscience and cognitive science | Nervous systems and behaviour | How does a brain produce a mind | Imaging; pharmacology; lesion | `HAS RECORD` | `cannabis/04` — receptors and impairment only |

**Group-level notes.**

- **What the cannabis package demonstrates:** that this project can do domain research to a high standard. The water-use provenance defect and the "63%" abstract defect were caught inside the research, not after it.
- **What it does not demonstrate:** breadth. Four of eight natural-science domains are absent, and the four present cover one species.
- **Unresolved:** whether the three registers transfer to a domain with no subjective report, such as chemistry. `cannabis/12` §6 finds the registers failing at section level, twice.
- **Prerequisites:** measurement and uncertainty before any domain claim. Not recorded anywhere.

## 6. Group D — life and human existence

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Human biology and development | The human body across a life | How does a person grow and decline | Clinical measurement | `ABSENT` | — |
| Psychology and behaviour | Mind, motive, action | Why do people do what they do | Experiment; observation | `NAME ONLY` | `cannabis/04` touches expectancy, as one variable |
| Perception and consciousness | Experience and its conditions | What is it like to be something | First-person report; neural correlate | `NAME ONLY` | `OBS-01` "the observer" and `FLT-01` "the filter" are `UNKNOWN` in the registry |
| Language and communication | Sign, grammar, meaning | How does a sign carry meaning | Linguistic analysis | `NAME ONLY` | `QL-01` is `NAME ONLY`; no record studies language |
| Social relationships | Family, group, institution | What holds a group together | Observation; survey | `ABSENT` | — |
| Culture and civilisation | Shared practice and its transmission | How does a culture persist | Historical and ethnographic record | `HAS RECORD` | `cannabis/06` — stigma, ritual and law |
| Anthropology and human history | Human societies over time | What happened, and how do we know | Document; excavation; dating | `HAS RECORD` | `cannabis/06` — Yanghai, Jirzankal, the 1961 Convention |
| Health, medicine, public health | Disease, treatment, population health | Does the treatment work | Randomised trial; meta-analysis | `HAS RECORD` | `cannabis/05` — one condition, one class of medicine |

**Group-level notes.**

- **The strongest single row in the repository is here:** the pain result carries its condition, comparator, both endpoints and its own caveat, "no high-quality evidence". That is what a domain record should look like.
- **The largest single absence:** consciousness. The project's central subject has no record, and its two identifiers are `UNKNOWN`.
- **Unresolved:** whether meaning can be measured without becoming a function claim. `cannabis/12` §6 records two sections where this fails.

## 7. Group E — human knowledge and civilisation

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Philosophy | Argument, ontology, epistemology | What can be known, and what is | Argument with stated premises | `HAS RECORD` | `master-architecture-of-existence.md`, `thirteenth-principality.md` — the project's own metaphysics, not a survey |
| Religion and comparative theology | Belief, practice, the sacred | What do people hold sacred, and why | Text; practice; history | `ABSENT` | — |
| Mythology and storytelling | Narrative form and its work | What does a story do that a fact cannot | Comparative narrative | `ABSENT` | `educational-access.md` names a "Story of Life" and supplies no narrative |
| History and archaeology | The human past and its evidence | What happened | Document; excavation; dating | `HAS RECORD` | `cannabis/06` |
| Politics and governance | Power, rule, collective choice | Who decides, and by what right | Institutional record | `ABSENT` | — |
| Law and justice | Rule, obligation, remedy | What is lawful, and what is just | Statute; case; treaty | `HAS RECORD` | `cannabis/06` — the 1961 Single Convention, Article 28(2) |
| Economics and trade | Production, exchange, value | How are scarce things allocated | Measurement; model | `ABSENT` | — |
| Education and learning | Transmission of knowledge | How is knowledge passed on, and how does it fail | Learning outcome | `HAS RECORD` | `educational-access.md` — five levels and a fidelity test, no curriculum |
| Ethics and moral systems | Right action | What ought to be done | Argument; case | `NAME ONLY` | the fidelity test implies an ethic; no record states one |
| Art, music, literature, design | Made things and their form | What does a made thing mean | Form; context; reception | `ABSENT` | — |

**Group-level notes.**

- **The asymmetry to notice:** the repository holds a metaphysics and a law record, and no economics, no politics and no art. A theory of existence that omits how societies allocate scarce things describes one kind of society.
- **Unresolved:** whether the project's framework counts as philosophy of the domain or as a primary source inside it. `roles-and-authorship.md` separates author from external knowledge, not framework from domain.

## 8. Group F — technology and applied systems

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Engineering | Designed systems under constraint | Will it hold, and at what cost | Test; tolerance; failure analysis | `ABSENT` | — |
| Computing and software | Machines that execute instructions | What can be made reliable | Test; proof; incident | `HAS RECORD` | `repository-validation-spec.md` — a spec for one checker, not a domain study |
| Artificial intelligence | Systems that infer and generate | What can a machine know | Benchmark; failure analysis | `HAS RECORD` | `genie-model.md` — the record's own words are "a functional and cultural analogy" |
| Robotics and automation | Machines that act | What may act without a person | Safety case | `ABSENT` | — |
| Telecommunications | Signal across distance | How is a message carried intact | Measurement; standard | `NAME ONLY` | `information-as-transformation.md` names the idea |
| Energy systems | Conversion, storage, delivery | Where does the power come from | Measurement; life-cycle | `ABSENT` | — |
| Transport | Movement of people and goods | How does a thing get there safely | Standard; incident | `ABSENT` | — |
| Architecture and construction | Shelter and built space | What makes a structure fit to inhabit | Code; load test | `NAME ONLY` | the word "architecture" here always means conceptual architecture |
| Manufacturing and materials | Making things at scale | How is a thing made repeatably | Process control | `ABSENT` | — |
| Agriculture and food production | Growing and processing food | How is a population fed | Yield trial | `HAS RECORD` | `cannabis/01` — cultivation of one crop |
| Mining and resource management | Extraction from the earth | What is taken, and what is left | Survey; regulation | `ABSENT` | — |
| Biotechnology | Engineered living systems | What may be altered | Trial; regulation | `ABSENT` | — |

**Group-level notes.**

- **Twelve domains, one narrow record.** This is the emptiest group and the one with the most public consequence.
- **A trap worth naming:** "architecture" in this repository means the conceptual architecture. A reader searching for the built environment finds 30 records and none about buildings.

## 9. Group G — practical knowledge

| Domain | What it studies | Fundamental question | Evidence standard | Status | Record |
| --- | --- | --- | --- | --- | --- |
| Trades and crafts | Skilled making by hand | How is a skill acquired and judged | Apprenticeship; output | `ABSENT` | — |
| Repair and maintenance | Keeping a system working | What fails first, and how is it restored | Service record | `ABSENT` | — |
| Cooking and nutrition | Preparing food; what the body needs | What should be eaten, and how is it made | Trial; dietary study | `NAME ONLY` | nutrition appears only as a cannabis effect |
| Gardening and cultivation | Growing plants at home and at scale | What does a plant need | Yield; observation | `HAS RECORD` | `cannabis/01` — one species, commercial scale |
| Construction and fabrication | Building and making directly | Will it stand, and can it be built | Code; practice | `ABSENT` | — |
| Environmental management | Stewardship of land and water | How is a resource sustained | Monitoring | `ABSENT` | — |
| Business and entrepreneurship | Enterprise, risk, organisation | How does an enterprise survive | Accounts; case | `ABSENT` | — |
| Personal and community skills | Everyday competence and mutual aid | What must a person be able to do | Demonstration | `ABSENT` | — |
| Safety, risk, emergency preparedness | Preventing and surviving harm | What is the acceptable risk | Incident data; standard | `ABSENT` | — |

**Group-level notes.**

- **This group is the one most often left out of an encyclopedia of existence, and it is the one most people live in.** A theory of existence with no account of repair, cooking or risk describes a life nobody leads.
- **The project already has the matching instinct:** `educational-access.md` argues that knowledge is not removed for age, only re-presented. No record makes the same argument for practical knowledge.

## 10. Relationships between the groups

| Relation | Statement | Where it is recorded |
| --- | --- | --- |
| A to all | Group A supplies the vocabulary every other group uses | nowhere; assumed |
| B to C, F | Measurement and modelling depend on mathematics | nowhere |
| C to D | Biology and neuroscience are prior to psychology and medicine | implied in `cannabis/04` |
| D to E | Human history and law rest on human biology and culture | `cannabis/06` |
| E to G | Practical knowledge is transmitted culturally | nowhere |
| F to G | Tools and trades co-develop | nowhere |
| G to D | Health, safety and food are practical and biological at once | nowhere |

**The finding:** the relationships are plausible and **none of them is recorded**. Seven relations, zero records. That is the structural gap this map exposes.

## 11. Unresolved questions that block whole groups

| # | Question | Blocks |
| --- | --- | --- |
| 1 | What is a relation, formally | Group A, and every comparison between groups |
| 2 | Can meaning be measured without becoming a function claim | Groups C, D, E |
| 3 | What counts as evidence in a domain with no experiment | Groups A, E |
| 4 | Does the three-register method transfer to a domain with no first-person report | Group C, and all of F and G |
| 5 | What is the unit of a domain record: one subject, one question, or one claim | every group |
| 6 | Is the project's framework a subject inside philosophy, or the method above all domains | Group E, and the project's self-description |

## 12. Subjects that are hard to represent responsibly

The execution order asks for regulated, dangerous, contested and technically complex subjects, and asks that arbitrary exclusion be distinguished from legitimate constraint.

| Kind of difficulty | Example already in the repository | What responsible treatment requires | What exclusion would cost |
| --- | --- | --- | --- |
| Regulated substance | cannabis, `cannabis/06` | Separate the composition claim from the legal classification, because two jurisdictions can classify one substance differently and both be correct | The reader cannot tell a fact about a plant from a decision about a person |
| Risk of harm to the reader | impairment, `cannabis/04` | State the dose, the condition and the measured effect; do not convert a population statistic into personal advice | The knowledge exists anyway, without the caveat |
| Contested interpretation | potency and outcomes, `cannabis/03` | Record the competing reading, and say which one the evidence supports and which it does not | One confident sentence substitutes for a live dispute |
| Culturally sensitive | ritual use, `cannabis/07`, not supplied here | Attribute the practice to its practitioners; do not explain it away | The subject becomes a curiosity rather than a practice |
| Politically charged | prohibition and arrests, `cannabis/06` | Give the figure, its source and its period, and no moral | The number disappears and the argument with it |
| Technically complex | pharmacology, `cannabis/03` | Supply the model assumption, such as the 0.877 factor assuming complete conversion | Simplification becomes a false mechanism |

**The argument the repository already makes, and should keep:** `educational-access.md` separates the body of knowledge from its presentation. **The subject is not removed; the presentation changes.** Danger, regulation and controversy are conditions on *how* a subject is taught, tested or used, not reasons to delete it from the map.

## 13. Domains beyond the briefed list

The list in the execution order is not closed. These appear missing from it and from the repository.

| Candidate domain | Why it is not a subdivision of an existing group |
| --- | --- |
| Uncertainty and ignorance studies | Group A covers probability; the study of what is not known, and of how ignorance is produced, is separate |
| Measurement and metrology | Every group depends on it and no group contains it. The water-use defect is a metrology failure |
| Failure and accident analysis | `unintentional-consequences.md` touches it; engineering, medicine and law each hold half |
| Comparison and classification | The identity question lives here, distributed across three records |
| Death and ending | Absent from every group, and central to any account of existence |
| Sleep, rest and recovery | Absent; it falls between biology, psychology and practical knowledge |
| Play and leisure | Absent; the educational system depends on it and no record studies it |
| Conflict and cooperation | Absent; politics and economics both assume it |
| Quantity as lived | Measurement, money, time-keeping; it sits between B and G |

## 14. Coverage, counted

| Group | Domains | `HAS RECORD` | `NAME ONLY` | `ABSENT` |
| --- | --- | --- | --- | --- |
| A fundamental existence | 8 | 2 | 1 | 5 |
| B mathematics | 8 | 3 | 0 | 5 |
| C natural sciences | 8 | 4 | 0 | 4 |
| D life and human | 8 | 3 | 3 | 2 |
| E knowledge and civilisation | 10 | 4 | 1 | 5 |
| F technology | 12 | 3 | 2 | 7 |
| G practical knowledge | 9 | 1 | 1 | 7 |
| **Total** | **63** | **20** | **8** | **35** |

**How to read this table.** `HAS RECORD` means a record exists, not that the domain is covered. Seven of the 20 rows rest on one species, one condition, one treaty and one set of figurate identities. **Thirty-five of 63 domains have no record at all.**

## 15. What this map does not do

- It does not claim a domain is researched because it is listed.
- It does not define any `FD-`, `OBS-`, `FLT-` or `QL-` identifier.
- It does not assign a principality cell, an identifier, or a status to any concept.
- It does not open `cannabis/02`, `07`, `08` or `11`, which were not supplied.
- It does not survey the literature of any domain. It maps the repository against the intended universe.
- It does not propose that every domain receive equal depth. It records what is missing and leaves priority to Shane Marshall.

## 16. What I could not verify

| Item | Why |
| --- | --- |
| `cannabis/02`, `07`, `08`, `11` | Not in the supplied corpus. Any claim about post-harvest, ritual, crosswalk or open questions is unverified here |
| `README.md` | Not in the supplied corpus. The project's own statement of scope was not readable, so the intended universe is taken from the execution order, not from the repository's own description |
| `life-as-exploration.md` scope | Read here as metaphysics; its title also implies a biology-of-life claim |
| External domain literature | Not surveyed. This is a map of the repository, not of the fields |
