# Independent verification — P4, the property with no home

| Field | Value |
| --- | --- |
| Kind | Architecture proposal. It compares three ways to record independent verification |
| Status | `PROPOSED — NOT IMPLEMENTED. REGISTERS NO STATUS, CLAIM CLASS OR IDENTIFIER` |
| Origin | Shane Marshall's independent verification directive, 12 December 2026 |
| What it is not | Not an approved architecture. Not a new status. Not a change to any record |
| Identifiers | **None** |
| Revision | 1 |

## 1. The gap, stated exactly

The four evidence properties are independent:

| # | Property | The question | Has a home? |
| --- | --- | --- | --- |
| P1 | External origin | Where did it come from? | **Yes** — claim class |
| P2 | Source identified | Is the source named? | **Yes** — the source column |
| P3 | Source inspected | Was it opened, and how far? | **Yes** — the four marks in `10-source-ledger.md`, never applied to a framework record |
| P4 | Independently verified | Did someone else check it, by a stated method, and what happened? | **No** |

**P4 is not agreement.** Two people reading the same file are one inspection counted twice. Independence is a property of the **method and the evidence**, not of the person count.

## 2. Three architectures compared

| Criterion | **A. Metadata on the claim** | **B. A structured field** | **C. A separate record, linked** |
| --- | --- | --- | --- |
| Provenance | Weak. Who verified, when, by what method cannot all fit in a cell | Medium. Structured, but one value per record | **Strong.** The record holds method, evidence, result, authorship and date |
| Multiple attempts | **Cannot.** One claim row holds one answer | Poor. A second field is needed for a second attempt | **Native.** Each attempt is a record |
| Conflicting results | **Hidden.** The last edit wins | **Hidden** — a field holds one value | **Preserved.** Two records, two results, both readable |
| Reproducibility | Low. A cell does not say what to repeat | Medium | **High.** The method is written, so it can be re-run |
| Domain methods | Cannot hold them | Needs an enumeration, which will always be incomplete | **Native.** Free text plus a method class |
| Historical corrections | Lost | Lost | **Kept.** An attempt is never overwritten |
| Cross-domain integration | No | No | **Yes.** One claim, several verification records, different methods |
| Long-term scale | Degrades | Degrades | Scales, because it is append-only |

**A and B fail the same test: they can hold one answer, and verification produces several.** A field that holds the latest result loses the earlier ones, which is the propagation failure this project keeps finding.

### 2.1 Recommendation: C, with two constraints

**Verification is an activity, not an attribute.** It has a method, an evidence set, a result, an author and a date. That is a record, and it should be linked to the claim rather than stored inside it.

| Constraint | Why |
| --- | --- |
| The claim keeps its own classification unchanged | A verification attempt must not silently rewrite what was claimed |
| A verification record may fail | `NOT REPLICATED` and `NOT CORROBORATED` are results, not defects. A system that only records success cannot detect its own error |

**Minimum fields, for approval, not applied:** the claim or claim identifier; the method class; the method in words; the evidence used; the independence claim — what the verifier did **not** use; the result; the author; the date; the record's own location.

**"What the verifier did not use" is the field that makes independence checkable.** Without it, two verifiers who both used one source look like two verifications.

## 3. Six kinds, and they are not interchangeable

| Kind | What it means | What it does not mean |
| --- | --- | --- |
| **Reproduction** | The same computation or procedure was run again and gave the same result | That the procedure models anything real |
| **Replication** | An independent experiment or study reached the same result | That the first was correct in every respect |
| **Corroboration** | A separate source independently attests the same fact | That either source is right |
| **Documentary verification** | The primary document was read and says what is claimed | That the document is accurate |
| **Logical validation** | The argument is valid from its premises | That the premises are true |
| **Expert review** | A qualified person examined the work and found no fault | That the fault does not exist |

**The rule:** a verification record names its kind. "Independently verified" without a kind is not a claim this system can check.

## 4. Method by domain

**The method must fit the domain.** Laboratory replication is wrong for history, and documentary verification is wrong for mathematics.

| Domain | The method that counts | A second method that also counts | What is *not* verification here |
| --- | --- | --- | --- |
| **Mathematics** | Independent recomputation from the definition | Independent formal proof | Agreement that the result looks right |
| **Natural sciences** | Independent replication of the measurement | Reanalysis of the same data, declared as such | Citation of a review |
| **Social sciences** | Independent replication, or a separate dataset reaching the same result | Pre-registered reanalysis | One more paper citing the first |
| **History** | Independent primary-source reading | A second independent archive | A later secondary source repeating it |
| **Engineering** | Independent test of the built artefact | Independent calculation of the same design | A design review by the same team |
| **Medicine** | Independent trial or systematic review | Independent reanalysis | A single case report |
| **Computing** | Independent implementation, or a proof of correctness | Independent test suite on the same specification | The same code passing its own tests |
| **Philosophy** | Logical examination by a second party | Independent reconstruction of the argument | Persuasion |
| **Religion and cultural interpretation** | Independent reading of the same text or practice, in its own context | A second tradition's independent account | Treating a tradition as evidence of its own truth |
| **Practical knowledge** | Independent execution of the procedure by a competent person | Independent measurement of the outcome | Instruction from the person who wrote it |

**The failure that this table prevents:** applying "replication" to a historical date, or treating a second citation as corroboration. **A method applied outside its domain manufactures confidence.**

## 5. The eight `ESTABLISHED EXTERNAL` uses, audited

Each row preserves the ledger ID from `research/evidence-properties-01.md`. **No classification is upgraded and no source is invented.**

| ID | The external claim | Source named? | Opened? | What would verify it |
| --- | --- | --- | --- | --- |
| `E01` | The endocannabinoid system: CB1, CB2, anandamide, 2-AG, enzymes | **No** | **No** — "not opened in this session" | Documentary verification of a physiology text; then a second text |
| `E02` | The same line, in the package copy | **No** | **No** | Same. **The two copies are one claim, not two** |
| `E04` | That a named mechanism in the genie model is externally established | **No** | **No** | Documentary verification of each mechanism named, one at a time |
| `E07` | That stored capacity in a physical system is measurable | **No** | No | Documentary verification of a physics text; the measurement is standard |
| `E08` | That a genome's expressible content is partly measurable | **No** | No | Documentary verification; the "partly" needs an argument, not a citation |
| `E09` | That physical frequency is measurable in hertz | **No** | No | Documentary verification of a metrology source, for example the SI definition |
| `E12` | That a physical reading of "frequency" exists and is measurable | **No** | **No** — "no source cited yet" | Documentary verification; the record already states the requirement |
| `E13` | That frequency is a rate of repetition in hertz | **No** | **No** | Documentary verification of the same metrology source |

**Two findings from the audit:**

1. **`E01` and `E02` are one claim in two files.** They are not independent, and the ledger already counts them separately only to be complete.
2. **`E09`, `E12` and `E13` are the same claim, three times** — that frequency is measurable in hertz. One documentary check would settle all three.

**So the eight uses are four distinct external claims**, and one of them is standard enough to verify in a single pass.

## 6. What this proposal does not do

- It registers no status, claim class, identifier or record type.
- It changes no existing row from `ESTABLISHED EXTERNAL`.
- It does not claim that any of the four claims has been verified.
- It does not decide where a verification record would live, which is an implementation question.
- It does not apply the 42 correction. That is a separate commit with its own diff test.

## 7. What would authorize it

| Question | Owner |
| --- | --- |
| Is a verification record a new record type, or a table inside an existing record? | Shane Marshall |
| Does the method class need an authorised list, and if so who writes it? | Shane Marshall |
| May a verification record exist for a claim that has no source named — for example "no source was located"? | Shane Marshall |

The third question matters: **a record that says a search found nothing is evidence.** Without it, "no source located" stays invisible, and invisible failure looks like absence of need.

## 8. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First P4 proposal: three architectures compared on eight criteria, C recommended with two constraints; six verification kinds distinguished; method by ten domains with what does not count; the eight uses audited into four distinct claims |
