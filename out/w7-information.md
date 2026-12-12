# Information architecture — transmission, loss, and correction across five substrates

| Field | Value |
| --- | --- |
| Kind | Workstream record. An architecture for information as a subject, and a set of worked cases from this project |
| Workstream | 7 — information, language, communication and knowledge transmission |
| Status | `PARTIAL — ARCHITECTURE PROPOSED; EXTERNAL CLAIMS UNCITED` |
| What it is not | Not a definition of `F-003`. Not a promotion of `GEN-01`. Not a claim that any of the ten relationships in `F-003` is established |
| Identifiers | **None assigned. None entered** |
| Revision | 1 |

## 1. What was read

| File | What it supplied |
| --- | --- |
| `information-as-transformation.md` (`F-003`) | The minimal claim and the refusal of mechanism |
| `genie-model.md` (`GEN-01`, proposed) | The magic distinction |
| `continuity-architecture.md` (`CONT-01`, proposed) | The rule of assumption |
| `relation-as-unit.md` (`REL-01`, proposed) | A case of syntactic corruption, repaired |
| `research-method.md` | The correction protocol |
| `cannabis/03`, `05`, `00` | The relay cases in §5, §6 and §9 |

**Evidence marks:** `EXTERNAL` is established knowledge from outside this project, uncited here, so provisional until a chapter cites it. `RECORD` is a statement in a named project file. `ANALYSIS` is my reading, with no authority.

## 2. The distinction this record must hold

`F-003` states the minimal claim: **information can produce effects in its recipient.** The record refuses any mechanism, and it separates "spell" — Shane Marshall's term, a concept metaphor — from any literal supernatural cause.

**The distinction generalises, and it is the spine of this record:**

| Statement | What kind of claim it is | Test |
| --- | --- | --- |
| A pattern changed a system's state | A description of an effect | Was the state different after? |
| A pattern changed a system's state **by a named mechanism** | A causal claim | Is the mechanism described, and does it predict? |
| The pattern **is** the mechanism | A category error, unless stated as a model | Can the same effect be produced another way? |

A song changes a heart rate. That is measurable, and it is not evidence that the song is a spell. A DNA sequence determines a protein. That is a mechanism, not a message in the sense a sentence is. **The word "information" names both, and does no work until the substrate is named.**

**Rule:** no claim may use "information" without naming its carrier, its receiver, and the change observed.

## 3. The chain, and its six failure points

Every transmission in this project, human or machine, has the same shape. A failure at any point produces a record that looks complete.

| Stage | What happens | How it fails | Where the failure is visible |
| --- | --- | --- | --- |
| **1. Source** | A person measures, decides, or observes | The source is a draft, an assumption, or a memory | Only by opening the source |
| **2. Encoding** | The finding is written down | Precision is lost, or a unit changes | The written value differs from the source value |
| **3. Channel** | The finding moves — conversation, summary, relay | A number is detached from its attribution | The receiving record disagrees with the source |
| **4. Decoding** | The receiver reads it and acts | The receiver supplies an assumption the channel did not carry | The receiver's conclusion is internally consistent and wrong |
| **5. Action** | Something is built, corrected, or decided | The error becomes an operation | Rework, or a false finding |
| **6. Record** | The result is written | The correction is recorded, the path is not | A later reader repeats the error |

**The asymmetry that matters:** stages 1 and 2 fail *in* the source, which can be checked. Stages 3 and 4 fail *between* records, and nothing in the receiving record shows it. **A relay error is indistinguishable from a source error at the destination.**

## 4. Five substrates

| Substrate | Carrier | What fidelity means | Characteristic failure | Project instance |
| --- | --- | --- | --- | --- |
| **Biological** | DNA, and the machinery that copies and reads it | Replication is accurate because it is checked and repaired, not because copying is perfect | A copied error that survives repair becomes heritable | None examined in this project |
| **Mathematical** | Symbols with fixed meanings | A derivation is reproducible by anyone who follows it | A notation that means two things reads as false | The centred-number notation collision: `C(s,k)` reads as a binomial coefficient |
| **Technological** | Bits, files, commits, hashes | Identity is confirmed by content, not by name | A copy with the same name and different content | The workspace copy at registry revision 2, read as revision 6 |
| **Linguistic** | Words, grammar, context | Meaning survives if the receiver shares the frame | A qualifier dropped, and the claim strengthened | The pain NNT, §6 |
| **Human / cultural** | Story, ritual, teaching, repetition | Transmission selects for what is memorable, not for what is true | A vivid version outlives the accurate one | The quotation in `GEN-01`, marked `RELAYED — ATTRIBUTED` |

### 4.1 Three carriers not in the table

| Carrier | What travels | Characteristic failure |
| --- | --- | --- |
| **Memory** | A stored pattern, rebuilt at recall | Rebuilding is not replay, so a repeated account drifts with each telling |
| **The image** | A spatial pattern read at a glance | It reads as evidence of what it shows, and its framing is invisible |
| **Translation** | Meaning moved between frames | A term with no counterpart is carried by its nearest neighbour, and the gap disappears |

**`EXTERNAL`, and uncited here:** information theory treats a channel as having a capacity, and treats noise as the reason redundancy is needed. Error-detecting codes work by adding structure that a corrupted message is unlikely to reproduce. Both are engineering facts, and both are used below as analogies only.

**`ANALYSIS`:** the project already contains an error-detecting code, and it is not a checksum. It is the **evidence mark**. A mark that travels with a claim is redundancy against one failure: the claim arriving with more confidence than it left with.

## 5. Worked case 1 — the relay defect

This is the clearest case in the project, and it is worth stating exactly.

**The source.** `research/cannabis/03-chemistry-and-pharmacology.md` §1 carries two separate rows:

| Row | Content | Attribution |
| --- | --- | --- |
| 1 | "The rise is about **+0.3 percentage points** of THC per year" | Meta-analysis of 12 studies, 66,747 samples, **1970–2017**; Freeman et al. 2021, *Addiction* |
| 2 | "Federal seizure series: about **4% (1995) to 16% (2022)**" | NIDA potency data; ElSohly et al. 2016 |

**The relay.** A later workstream received a single figure: "about **0.29** percentage points per year", attached to the 4%-to-16% series.

**The decoding.** The audit computed 16 − 4 = 12 points, and 12 ÷ 0.29 ≈ 41.4 years. It then reported, at **High severity**, that the three numbers were consistent only over about 41 years, and predicted that if the period were 21 years the rate would be wrong by a factor of two.

**The source, opened.** The period is stated: 1995 to 2022, **27 years**. The rate the file gives is **0.3**, and it belongs to a *different dataset over a different period*. The two are not presented as one quantity.

**What actually happened:** two attributed numbers were merged in transit. The arithmetic was flawless and the conclusion was false. **The audit made no reasoning error. It received a corrupted message and could not tell.**

**What saved it:** the audit marked the figure `RELAYED — NOT OPENED` and said such a figure cannot support a correction.

## 6. Worked case 2 — the qualifier dropped

**The source.** `research/cannabis/05-medicine.md` §4, one row: Cochrane 2018, **neuropathic pain**, 16 RCTs, 1,750 participants, **≥30% relief 39% against 33% (NNTB 11)**; **≥50% relief 21% against 17% (NNTB 20)**; "**no high-quality evidence**".

**The relay:** "NNT 11–20 for pain", with no condition, comparator, endpoint or time frame.

**The decoding:** the audit reported, at Medium severity, that the figure "is not a measurement" until those are supplied.

**The source, opened:** all four are present, in one row, with the review's own caveat attached.

**The general shape:** a qualifier is the cheapest thing to lose and the most expensive. "NNT 11–20" and "NNT 11–20 for neuropathic pain against placebo, at two thresholds, on low-quality evidence" are not the same claim. **A figure may not travel without its conditions.** They are part of the value, not commentary on it.

## 7. Worked case 3 — status lost at the point of citation

The repository holds eight identifiers that are **proposed** and not registered: `FRC-01`, `FLC-01`, `UFR-01`, `GEN-01`, `CONT-01`, `ALP-01`, `REL-01`, `PAS-01`.

| Fact | Count |
| --- | --- |
| Proposed identifiers | 8 |
| Citations of them across the corpus | **56** |
| Registered entries for them | **0** |

`framework/concept-cross-reference.md` records each as "**Proposed.** Name and gap". `fractoid.md` and `fulcrumoid.md` carry "(proposed)" in their own headers. **Those records are correct.**

The failure is positional: a record citing `GEN-01` beside `F-002` gives no way to see that one is approved and the other proposed. The status exists, in an index the reader may never open.

**`ANALYSIS`:** this is not a missing convention. It is a convention applied in one location and not carried with the claim. **The status must travel with the citation, or it is not a status.**

## 8. Worked case 4 — the record corrupted by a single character

`framework/relation-as-unit.md` revision 2 records a presentation fix: "the cell identifier in §5 contained an unescaped vertical bar, which split its table row. No wording changed."

The cell was `MX-42[FP-0n|FD-0n]`. In a Markdown table, `|` is the delimiter. One character turned one row of four cells into two malformed rows.

**`EXTERNAL`:** delimiter-based encodings need an escape character for this reason. It is a hazard of the medium, not a project defect.

**`ANALYSIS`:** the record's *meaning* was correct and its *representation* was broken. A reader would have seen gibberish. **A claim can be true and its classification wrong; the repair is to the representation, not the content.** Both repairs are recorded as revisions with a stated cause.

## 9. Worked case 5 — the stale copy

The registry was read from a workspace file at **revision 2** and reported as the repository, which was at **revision 6**, blob `601eed5b`, 16,829 bytes. A high-severity finding was published from it, and later withdrawn.

**This is the same failure as §5, in a different substrate.** In §5 a number arrived detached from its attribution. Here a *document* arrived detached from its version. In both cases the receiving record was internally consistent, and in both cases the only defence was a mark: `AT COMMIT <hash>`.

> `continuity-architecture.md` §5: a participant may assume files at a named commit. A file read at commit `X` is that file at `X`, nothing more.

**The defect was not that the rule was unknown. It was not applied to my own reading.** A protocol is not a result.

## 10. Error propagation, and what a correction must carry

`research-method.md` §12 gives the correction protocol four fields: the original value, the independent check, the corrected value, and **how the error entered**.

**The fourth field is the one that matters.** The first three repair the record. Only the fourth repairs the *channel*.

| Correction | Repairs the claim | Repairs the channel |
| --- | --- | --- |
| "The figure is 0.3, not 0.29" | Yes | No |
| "The figure is 0.3; 0.29 entered by merging two attributed rows" | Yes | **Yes** |
| "The registry has `F-004`" | Yes | No |
| "The registry has `F-004`; the earlier reading used a workspace copy at revision 2" | Yes | **Yes** |

**And the rule that stops a false repair:** two records that agree are not two pieces of evidence when they share one source. In this project, two workstreams independently reported the same water-use finding — and both had received it from the same conversation. Their agreement was one claim reported twice.

> **Evidence independence is a property of the path, not of the number of copies.**

## 11. Cultural transmission, and the Genie Model

`GEN-01` is **proposed**, not registered, and it calls itself an analogy. It records Shane Marshall's description of a conversational system as an intermediary between a stated intention and a produced outcome.

**What the record already does correctly, and what this architecture adds:**

| `GEN-01` states | The information reading |
| --- | --- |
| The system is an intermediary, not an agent with a will | The system is a channel with a transform in it. The intention is the source; the user remains the source of the judgement |
| "The magic is in the interface, not in the cause" | Opacity, not power. Every step is a finite operation; the interface hides them |
| The quotation is `RELAYED — ATTRIBUTED` | The provenance mark travels with the words. This is §4's error-detecting code, applied to a quotation |

**`ANALYSIS`, offered as a hypothesis and nothing more:** conversational systems answer in the receiver's own idiom, at length, immediately, and without visible steps. Stage 4 of §3 is where a receiver supplies an assumption the channel did not carry. **A fluent channel makes that supply invisible**, because fluency reads as completeness. That is a hypothesis about trust, not a claim about the model, and no test is proposed.

## 12. Seven operations on information, with one example each

| Operation | What is preserved | Project example |
| --- | --- | --- |
| **Preserved** | Everything | A file hash-matched to the branch tree |
| **Compressed** | The finding, not the conditions | "NNT 11–20", §6 |
| **Transformed** | The meaning, not the form | A table row turned into a sentence |
| **Corrupted** | Nothing reliable | The merged potency figures, §5; the split table row, §8 |
| **Reinterpreted** | The words, not the frame | A quotation read as a statement of fact rather than an experience |
| **Reconstructed** | The claim, by returning to the source | The eight package files opened and hashed |
| **Verified** | The claim **and** its path | A correction that names how the error entered, §10 |

**Only the last row produces knowledge rather than a document.** Every other operation can succeed while the record loses track of where it came from.

## 13. What this does not establish

- It does not define information, and it does not define `F-003`.
- It does not promote `GEN-01`, `CONT-01` or `REL-01`.
- It cites no external source. Every `EXTERNAL` line needs a citation.
- It does not claim the five substrates share a mechanism. They share a **shape**, which is a description, not a cause.

## 14. Open questions

| # | Question | Why it matters |
| --- | --- | --- |
| Q1 | Must every citation carry its status inline, and if so, in what form? | §7. Without an answer, "proposed" is a word in a file nobody opens |
| Q2 | Is the evidence mark a sufficient error check, or does it need a mandatory second reader? | The relay defect was caught by a mark, and the stale copy was not |
| Q3 | Does `F-003`'s minimal claim require a receiver, or can information act on a system with none? | `F-003` asks this itself, question 5. It decides whether markets and ecosystems are in scope |

## 15. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | not committed | 12 December 2026 | First record: the mechanism distinction, the six-stage chain, five substrates, five worked cases, the propagation rule, the Genie reading, and seven operations on information |
