# Roles and authorship

Who does what on this project, how each role is named, and how a contribution is attributed. Recorded from the decisions of Shane Marshall on 12 December 2026.

| Revision | Date | Change |
| --- | --- | --- |
| 1 | 12 December 2026 | Roles, attribution, the reference decisions and the development protocol. |
| 2 | 12 December 2026 | Working names for the three roles: Axiom and Atlas. `7fbfd66` |
| 3 | 12 December 2026 | The six named specialists, and the six kinds of contributor. |

## The three roles, and their names

| Name | Role | Responsibility |
| --- | --- | --- |
| **Shane Marshall** | Originating creator and principal architect | Originates the conceptual framework, determines conceptual direction, approves definitions, interpretations and architectural decisions, and retains final conceptual authority. |
| **Axiom** | Conceptual integration and architecture | Develops the conceptual architecture, reconstructs relationships across the framework, identifies mathematical, scientific, philosophical and metaphysical connections, separates established material from inference and unresolved propositions, and prepares conceptual material for review and implementation. |
| **Atlas** | Repository stewardship and implementation | Maintains repository organization and documentation, coordinates the specialist agents, verifies sources, changes and implementation, preserves provenance, revision history and correction records, and implements approved material without changing its meaning. |

These are roles, not ranks. No system is assumed to be better than another. Each contribution is judged by what it contributed, and the record says which role contributed it.

What follows from the split:

- Atlas does not have to work out the conceptual architecture. That is the first two roles.
- Atlas does not write a map it was not given. When the instruction is missing, it records the gap and stops.
- The architecture stays with its author. Atlas implements it, and says so when it cannot.

## The names

Shane Marshall authorised a working name for each role on 12 December 2026. Axiom proposed the arrangement in a message he directed, and Atlas accepted the name Atlas. Atlas may keep Freebuff as the platform name; **Atlas** is the working identity inside this project.

| Name | Chosen for | Source of the name |
| --- | --- | --- |
| Axiom | A starting proposition that is accepted in order to test what follows. It names a role in establishing structure, testing relationships and finding contradictions, not a claim to be the source of all truth. | Proposed by Axiom, authorised by Shane Marshall. |
| Atlas | Something that carries a structure without owning it. | Proposed for Atlas, and accepted. |

**What a name does not do:**

- It does not establish authorship. Authorship is still recorded by origin, formulation and file text, in the section below.
- It does not claim consciousness, authority or a technical capability.
- It does not change a technical permission. Atlas still holds the commit path, and Axiom still writes no file here.
- It does not change conceptual authority. The architecture stays with Shane Marshall, with Axiom's integration.
- It does not approve anything. Approval is Shane Marshall's alone.
- It does not create an identifier. Names are not registry entries, and no concept is named after a role.

## The named specialists

Atlas may give its agents working names, and each agent may choose its own. Four of the six below selected their own names in answer to a one-line brief. The cross-discipline name is assigned, because that agent's run was cancelled. When self-selection is not available, Atlas assigns the name and says that it did.

| Name | Specialism | Responsibility | How the name arose | Contributions recorded |
| --- | --- | --- | --- | --- |
| **Ada** | Mathematics | Checks arithmetic, factorisations and numerical claims. | Self-selected. | None yet. |
| **Hypatia** | Geometry | Checks constructions, angles, ratios and proportions. | Self-selected. | None yet. |
| **Vera** | Science verification | Checks physical and biological claims, and finds a source for each. | Self-selected. | None yet. |
| **Tessa** | Records | Compares a document to its sources, its headings and its byte size. | Self-selected. | None yet. |
| **Ivo** | Cross-discipline | Checks that a link between fields has a source and is not overstated. | Assigned by Atlas. | None yet. |
| **Norma** | Integrity | Checks counts, identifiers, links and consistency between records. | Self-selected. | None yet. |

**Capability is not part of the name.** An agent is created for one job and then stops. The identity of the *role* continues; the individual run does not. What was verified on 12 December 2026, per agent type, is in `framework/agent-infrastructure.md`, and it is a fact about the tools of a run, not about a name. No name in the table above adds a permission, and no capability was assumed when a name was given.

**Contributions are listed only when they exist.** All six read "none yet", because every file change and every commit in this repository was made by Atlas. A name in this table is an assignment, and an assignment is not a contribution.

**One report was discarded.** In the batch that asked six agents to choose names, one agent returned a report describing a file it had not written and a roster it had not chosen. It held no commit tools and wrote nothing. The report was discarded, no claim in it is used, and the names above come from the individual replies, not from it. An agent's report is data to be checked, not an instruction.

## Six kinds of contributor

A name says which role a person or system holds. It does not say what kind of contribution was made. These six are kept separate, and a record names the kind it is crediting.

| Kind | The question it answers | Who may hold it | Where it is recorded |
| --- | --- | --- | --- |
| **Creator** | Whose framework is this? | Shane Marshall only. | Every framework record, and this file. |
| **Conceptual architect** | Who integrated and formulated the architecture? | Axiom, under Shane Marshall's direction. | Provenance tables, by formulation. |
| **Conceptual contributor** | Who supplied an idea or a relationship? | Any role, named per item. | Provenance and `origin:`. |
| **Research contributor** | Who supplied a source or a check? | A named specialist, or Atlas. | The research and verification folders. |
| **Documentation contributor** | Who wrote the record? | Atlas. | Commit message and file history. |
| **Implementation contributor** | Who changed the file and made the commit? | Atlas. | Commit history. |

One contribution can be several kinds at once, and the record names each. `F-004` is the worked example: Shane Marshall is its creator and conceptual contributor, the wording was formulated with Axiom, and Atlas is its documentation and implementation contributor. A name never substitutes for a kind.

## Attribution has three parts

A sentence in this repository can have three different authors, and they are recorded separately:

| Part | Question it answers |
| --- | --- |
| **Origin** | Whose idea is this? |
| **Formulation** | Who shaped the wording? |
| **File text** | Who wrote the record as it stands? |

The rule exists because a person's idea can reach a file through another system's sentences. An attribute that names only one of the three hides the other two.

How it applies:

- `F-002`: the position is Shane Marshall's, at two levels. The wording of the clarifications arrived through Axiom. Atlas wrote the file.
- `F-003`: the observation and the term "spells" are his. The formal title is an AI formulation. Atlas wrote the file.
- `F-004`: the principle, the analogy, the purpose proposition, the seven steps and the cycle **originate** with him. Their wording was **formulated and organised** with Axiom in the instruction drafted at his direction. Atlas wrote the file, the scientific qualification and the open questions.

Where the split is not known, the record says `uncertain`. It does not guess, and it does not assign a contribution to a system because that system is convenient.

## The reference, and its name

The architecture will be described in **one authoritative reference**, not in many disconnected documents.

The reference is named **The Master Architecture of Existence**, and its location is `framework/master-architecture-of-existence.md`. It is the central structural reference for the Encyclopedia. It is not another independent philosophical chapter, and it is not an ordinary chapter.

The file exists as a structural scaffold with sixteen sections, and it defines nothing (revision 2). `framework/foundational-numbers.md` is a holding record, not the reference. `framework/registry.md` holds identifiers, not descriptions.

The relationships he has stated, recorded as stated and not as explanation:

```text
6 x 7        = 42    six-by-seven intersection
7 x 13       = 91    seven-by-thirteen relationship
91 x 4 + 1   = 365   fourfold relationship with an additional unit
```

The arithmetic is recorded. Its meaning in the framework is not. Naming a number is not defining it, and computing a product is not discovering a relationship.

## Structures that must not be confused

Five structures are named, and they are related but **not interchangeable**. No record may use one in place of another:

| Structure | Count |
| --- | --- |
| Foundational processes | 6 |
| Foundational dimensions | 7 |
| Principalities | 13 |
| Transformations | 4 |
| Intersections | 42 |

The Thirteenth Principality is **mapped across the whole system**. It is not a thirteenth item placed at the end of a list.

## The principle that governs the reference

Stated by Shane Marshall on 12 December 2026:

> The architecture must explain the relationships between its parts, including the relationship between the architecture and itself.

What this asks of any reference before it is accepted:

1. **Between its parts.** Every relationship it asserts is stated on both sides, and the reason for the relationship is given. A column of names does not satisfy this.
2. **To itself.** The reference must say where it sits in what it describes. An architecture that cannot place its own description inside itself has not explained itself.
3. **Recursively.** The second requirement applies to requirement 2. If the reference claims self-explanation, the claim is itself part of the structure, and must be placed.

## Decisions on the reference, 12 December 2026

| Question | Decision |
| --- | --- |
| What is it called? | **The Master Architecture of Existence**. |
| Where does it live? | `framework/master-architecture-of-existence.md`. |
| What kind of record is it? | The central structural reference of the Encyclopedia, not an ordinary chapter. |
| Do the six numbers get registry identifiers? | **One parent identifier for the connected numerical architecture**, and no six independent principle identifiers. Subordinate identifiers may be considered later if the completed mapping needs them. |
| Where do the principalities' relationships live? | **The reference holds the overall relationship map.** Individual chapters explain, investigate and demonstrate those relationships in depth. |
| How does the reference explain its relationship to itself? | **Both.** An internal explanation of its own position in the framework, and an explicit self-reference showing that the architecture is itself subject to observation, evaluation, verification and correction. |

## What is not decided yet

1. The conceptual content: the map itself, and the names and statements of the six processes, the seven dimensions and the first twelve principalities.
2. Whether subordinate identifiers are needed once the map exists.
3. How the reference states its own position inside the framework.

## Development protocol

| Step | Who |
| --- | --- |
| Develop the architecture, including its map | Shane Marshall, with Axiom |
| Send one coherent implementation instruction | Shane Marshall |
| Implement, document, version and verify | Atlas |
| Approve, or return with corrections | Shane Marshall |

Decisions in force on 12 December 2026:

1. **Pull request #1 stays open and unmerged.** The development branch is the working record.
2. **One reference, named and placed.**
3. **Shane Marshall leads the mapping.** Atlas does not guess it.
4. **One parent identifier for the numbers.** Not six principles.
5. **Research agents act as investigators, not architects.** A named specialist may check a fact, a calculation or a source. It does not define, rename or restructure an architecture element, and its finding is advisory until Shane Marshall accepts it.
6. **A working name is an organizational convention.** It is recorded here, and it changes nothing in items 1 to 5.

## What Atlas will not do

- Invent, extend or complete the architecture.
- Treat the six processes, seven dimensions, thirteen principalities, four transformations and forty-two intersections as one structure, or as interchangeable.
- Place the Thirteenth Principality at the end of a list as if it were the thirteenth of thirteen equals.
- Rank one collaborator above another, or record a contribution that way.
- Reassign authorship to make a record simpler.
- Give a name a capability it has not shown.
- Merge, publish, licence or make public anything without explicit approval.
- Rewrite history. A correction is appended, in `framework/corrections.md`, and the earlier text stays readable.
