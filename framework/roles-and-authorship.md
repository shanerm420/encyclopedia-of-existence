# Roles and authorship

Who does what on this project, and how a contribution is attributed. Recorded from the decisions of Shane Marshall on 12 December 2026.

## The three roles

| Role | Responsibility |
| --- | --- |
| **Shane Marshall** | Originating creator and principal architect. Conceptual direction, conceptual decisions, and approval. |
| **ChatGPT** | Conceptual integration, mathematical analysis, cross-disciplinary connections, architecture, and consistency checking. |
| **Freebuff** | Repository management, documentation, version control, implementation, and verification. |

These are roles, not ranks. No system is assumed to be better than another. Each contribution is judged by what it contributed, and the record says which role contributed it. A contribution is not stronger because of the system that made it, and not weaker for the same reason.

What follows from the split:

- Freebuff does not have to work out the conceptual architecture. That is the first two roles.
- Freebuff does not write a map it was not given. When the instruction is missing, it records the gap and stops.
- The architecture stays with its author. Freebuff implements it, and says so when it cannot.

## Attribution has three parts

A sentence in this repository can have three different authors, and they are recorded separately:

| Part | Question it answers |
| --- | --- |
| **Origin** | Whose idea is this? |
| **Formulation** | Who shaped the wording? |
| **File text** | Who wrote the record as it stands? |

The rule exists because a person's idea can reach a file through another system's sentences. An attribute that names only one of the three hides the other two.

How it applies:

- `F-002`: the position is Shane Marshall's, at two levels. The wording of the clarifications arrived through ChatGPT. Freebuff wrote the file.
- `F-003`: the observation and the term "spells" are his. The formal title is an AI formulation. Freebuff wrote the file.
- `F-004`: the principle, the analogy, the purpose proposition, the seven steps and the cycle **originate** with him. Their wording was **formulated and organised** with ChatGPT in the instruction drafted at his direction. Freebuff wrote the file, the scientific qualification and the open questions.
- The scientific qualification in `F-004` Part 2 is Freebuff's, with no source cited yet. It stays provisional for that reason.

Where the split is not known, the record says `uncertain`. It does not guess, and it does not assign a contribution to a system because that system is convenient.

## The architecture and its one reference

Standing decision: the architecture will be described in **one authoritative reference**, not in many disconnected documents. The numerical architecture, the geometry, the principalities, the dimensions, the processes and the transformations will connect through that one reference.

No such reference exists yet. `framework/foundational-numbers.md` is a holding record, not the reference. `framework/registry.md` holds identifiers, not descriptions.

Shane Marshall leads the mapping. Freebuff implements it, and verifies that the implementation matches the instruction.

The relationships he has stated, recorded as stated and not as explanation:

```text
6 x 7        = 42    six-by-seven intersection
7 x 13       = 91    seven-by-thirteen relationship
91 x 4 + 1   = 365   fourfold relationship with an additional unit
```

The arithmetic is recorded. Its meaning in the framework is not. Naming a number is not defining it, and computing a product is not discovering a relationship.

## The principle that governs the reference

Stated by Shane Marshall on 12 December 2026:

> The architecture must explain the relationships between its parts, including the relationship between the architecture and itself.

What this asks of any reference before it is accepted:

1. **Between its parts.** Every relationship it asserts is stated on both sides, and the reason for the relationship is given. A column of names does not satisfy this.
2. **To itself.** The reference must say where it sits in what it describes. An architecture that cannot place its own description inside itself has not explained itself.
3. **Recursively.** The second requirement applies to requirement 2. If the reference claims self-explanation, the claim is itself part of the structure, and must be placed.

Requirements 2 and 3 are hard. They are recorded here so that a later reader can check the reference against them, not to settle them now.

## Development protocol

| Step | Who |
| --- | --- |
| Develop the architecture, including its map | Shane Marshall, with ChatGPT |
| Send one coherent implementation instruction | Shane Marshall |
| Implement, document, version and verify | Freebuff |
| Approve, or return with corrections | Shane Marshall |

Decisions in force on 12 December 2026:

1. **Pull request #1 stays open and unmerged.** The development branch `framework/unintentional-consequences` is the working record. The architecture is checked before anything reaches `main`.
2. **One authoritative reference**, as above.
3. **Shane Marshall leads the mapping.** Freebuff does not guess it.

## What Freebuff will not do

- Invent, extend or complete the architecture.
- Rank one AI collaborator above another, or record a contribution that way.
- Reassign authorship to make a record simpler.
- Merge, publish, licence or make public anything without explicit approval.
- Rewrite history. A correction is appended, in `framework/corrections.md`, and the earlier text stays readable.

## Open questions for the architect

1. What is the reference called, and where does it live? `framework/architecture-reference.md` is a suggestion, not a decision.
2. Do the six numbers take identifiers in `framework/registry.md`, or stay outside the identifier scheme?
3. Do the principalities' own relationships belong in the one reference, or in the chapter folders that will cite it?
4. Does requirement 2 above mean the reference must contain a statement about itself in its own vocabulary, or a note about the document beside the structure?
