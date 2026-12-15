# Verification records — specification under authorization

| Field | Value |
| --- | --- |
| Kind | Specification. Three record types, their fields, and worked examples |
| Status | `AUTHORIZED — ARCHITECTURE C. VOCABULARY ADDITIONS STILL NEED APPROVAL` |
| Origin | Shane Marshall's architectural ruling, 12 December 2026, decisions 1 to 3 |
| What it is not | Not a registry entry. Not a new identifier series. Not an approval of the result vocabulary in §5 |
| Identifiers | **None assigned.** Records are addressed by path |
| Revision | 2 |

## 1. What was authorized

| Decision | Ruling |
| --- | --- |
| 1. A separate linked verification record | **Authorized.** The claim keeps its identity, classification, source and history |
| 2. Six verification methods as an initial taxonomy | **Authorized and extensible.** Multiple methods may apply to one investigation |
| 3. Records for unsuccessful source searches | **Authorized.** A failed search is evidence about the investigation, not about the claim |

## 2. Three record types, not one

**The ruling requires a distinction that is easy to lose.** Three things get recorded, and they are different kinds of object.

| Type | What it records | What it may conclude |
| --- | --- | --- |
| **The claim** | What is asserted, its class, its source, its history | Nothing. It never changes because of a verification |
| **A verification record** | An attempt to test the claim, by a named method | Whether the test succeeded, failed, or was inconclusive |
| **A source-search record** | An attempt to locate a source | Whether a source was located **through that search** |

**A source-search record is not a verification record.** A search that finds nothing has verified nothing. **The two are separate because merging them would let "I could not find the source" become "the claim failed".**

## 3. The verification record, field by field

| Field | Content | Why it is required |
| --- | --- | --- |
| Claim | The claim as stated, with its location | The record must not paraphrase the claim it tests |
| Method | One or more of the six, named | "Verified" without a method is uncheckable |
| Procedure | What was actually done, in steps | So it can be repeated |
| Evidence used | The sources, data or computation the verifier relied on | Without this, the result has no basis |
| Independence | See §4 | The whole point of the record |
| Result | One value from §5 | A restricted field, because free text hides failure |
| Limitations | What the test could not reach | A test that does not state its limits overclaims |
| Author and date | Who, and when | Provenance |
| Prior attempts consulted | Which earlier records the verifier read | Sharing a prior conclusion is not sharing evidence, but it is not independence either |

## 4. Independence is demonstrated, not asserted

**Four fields, because "independent" is a claim and each part of it can be false.**

| Field | The question | Example of a failure it catches |
| --- | --- | --- |
| **Used** | Exactly what evidence the verifier used | The verifier used the first party's dataset |
| **Did not use** | Exactly what the verifier avoided | Nothing was avoided, so the attempt was not independent |
| **Shared dependencies** | Sources, datasets, instruments or code common to both attempts | Both used the same archive, and its error is invisible |
| **Prior conclusions** | Whether the verifier had read the earlier result | A verifier who saw the answer is not blind to it |

**The rule: an empty "did not use" field means the attempt is not independent, and the record must say so.**

**This is the project's own lesson, applied.** Two workstreams reading one relayed source looked like two confirmations. They were one.

## 5. The result field — proposed vocabulary, not authorized

| Proposed value | Meaning |
| --- | --- |
| `REPRODUCED` | The same procedure gave the same result |
| `NOT REPRODUCED` | The same procedure gave a different result |
| `REPLICATED` | An independent method reached the same result |
| `NOT REPLICATED` | An independent method did not |
| `CORROBORATED` | A separate source attests the same fact |
| `NOT CORROBORATED` | No separate source was found that attests it |
| `VALID` | The argument holds from its premises |
| `INVALID` | It does not, and the record names the step that fails |
| `INCONCLUSIVE` | The test could not decide |
| `PARTIAL` | Part of the claim holds and part does not, named |

**Status: proposed. Not applied to any record.** Nine values, and the negative forms are deliberate — **a system with no way to record failure will not record it.**

## 6. The three negative distinctions

**Shane Marshall's requirement, and it is the sharpest test of whether this system is honest.**

| Situation | The record | What it does **not** establish |
| --- | --- | --- |
| **Not located** | A search record: scope, terms, places checked, date, result | That the source does not exist |
| **Not examined** | A claim marked `NOT OPENED` | Anything about the claim's truth |
| **Does not exist** | A search whose scope was sufficient to exclude it, with the reason | — and this is the hardest to establish |

**"Does not exist" requires an argument about the search's completeness.** "Not located" needs only an honest description of the search. **Confusing the two turns a limit of the investigator into a property of the world.**

## 7. Worked records

**Every record below declares its kind, because a plausible example is not an investigation.**

| Record | Kind | Counted as a performed verification? |
| --- | --- | --- |
| `V-01` | Actual investigation | **Yes** |
| `V-02` | Actual investigation | **Yes** |
| `V-03` | Actual investigation | **Yes** |
| `V-04` | Actual source search | No — a search, not a verification |
| `V-05` | Hypothetical claim | No |
| `V-06` | **Illustration** | **No** |

**Count of performed verifications in this document: three.** Only `V-01`, `V-02` and `V-03` are counted.

### 7.1 `V-01` — mathematics, successful

| Field | Content |
| --- | --- |
| Claim | 42 is the sixth pronic number |
| Method | Reproduction |
| Procedure | Evaluate `n(n+1)` for n = 1…10; check whether 42 appears, and at which index |
| Evidence used | The definition of a pronic number only |
| Did not use | The project record that states the result |
| Shared dependencies | None |
| Prior conclusions | **None consulted before computing** |
| Result | `REPRODUCED` — 6 × 7 = 42, index 6 |
| Limitations | Establishes the classification, not any significance of the number |

### 7.2 `V-02` — mathematics, a failed denial

| Field | Content |
| --- | --- |
| Claim | "42 has no regular figurate reading" |
| Method | Reproduction, plus logical validation |
| Procedure | Enumerate every polygonal and centred reading with index ≥ 3; test whether a filled rectangle is figurate |
| Evidence used | The standard definitions of polygonal and pronic numbers |
| Did not use | The file's own sentence |
| Result | **`INVALID` as written.** The only polygonal reading is `P(15,3)`, which the file's own degeneracy rule excludes; but a rectangle is figurate, so the word "figurate" makes the sentence false |
| Limitations | The intended meaning — "filled regular polygon" — is recoverable, and the repair is a qualifier, not a retraction |

**The failure is named at a specific word.** That is what `INVALID` should produce.

**This record has since been acted on.** The sentence was corrected at commit `dbf92a6`: two lines changed, blob `d57dd6e6`, verified against baseline `3c437d22`.

### 7.3 `V-03` — history, documentary, pending

| Field | Content |
| --- | --- |
| Claim | The Yanghai burial is dated to about 2,700 years before present, about 700 BCE |
| Method | Documentary verification |
| Procedure | Read the package's citation chain back to the excavation report |
| Evidence used | `06-history-culture-law.md` §1, and its cited literature |
| Did not use | Nothing yet. **The excavation report has not been read** |
| Result | **`INCONCLUSIVE` — the package's own statement is verified as present, and the primary source is not read** |
| Limitations | A later secondary source repeating the date is not corroboration |

**This record exists to show that a partial check is recorded as partial, not as success.**

### 7.4 `V-04` — a source search that failed

| Field | Content |
| --- | --- |
| Type | **Source search**, not a verification |
| Objective | Locate a provisional definition of Fractoid or Fulcrumoid |
| Date | 12 December 2026 |
| Scope | Every committed file on the branch; the verified corpus, 40 files; the twelve cannabis files; this conversation |
| Terms | The two names, and `FLC-01`, `FRC-01`, `fractal`, `fulcrum` |
| Result | **Not located.** The only occurrence of either name as a concept is the single instruction sentence that names them together |
| What this establishes | A definition is not in this repository, and was not in the material available here |
| What it does not establish | That no definition exists in project history. **The instruction assumes one, and the search could not reach project history** |
| Further investigation | Warranted, by Shane Marshall, who has access to that history |

**This is the record the ruling was written for.** It is evidence about a search. It is not evidence about a concept.

### 7.5 `V-05` — religion, a method that does not apply

| Field | Content |
| --- | --- |
| Kind | **Hypothetical.** The claim is stated to show a refusal, not to be tested |
| Claim | A tradition holds that a text was revealed |
| Method | **None of the six applies to the claim as stated** |
| Procedure | Record what the tradition holds, and by what transmission |
| Result | `INCONCLUSIVE` as a truth claim; `CORROBORATED` as a claim about what the tradition holds |
| Limitations | Independent reading can establish what is held. **It cannot establish the revelation** |

**This is the refusal the domain table requires.** Applying "replication" here would manufacture a finding.

### 7.6 `V-06` — engineering, **ILLUSTRATION, not a verification**

| Field | Content |
| --- | --- |
| Kind | **`ILLUSTRATION`. Not an actual investigation.** |
| Claim | A cable sized by current capacity also satisfies the voltage-drop limit |
| Method | **None performed.** Reproduction of the calculation would be the method |
| Procedure | **Not performed.** No calculation was run |
| Evidence used | **None.** No table, standard or design document was opened |
| Result | **None. No result was produced.** Revision 1 showed `PARTIAL`, and that value was not computed |
| What it illustrates | The shape of a `PARTIAL` record, and how a limitation is stated |
| Limitations | **It is not evidence about cables.** It must not be counted among performed verifications |

**This record was mislabelled in revision 1.** It showed a `PARTIAL` result for a calculation that was never run. The error is corrected here and the record is kept, not deleted, so that the mistake stays visible.

**A plausible result is not a measured result.** That is the rule this record exists to enforce, and revision 1 broke it.

## 8. The relationship model

```text
CLAIM  (identity, class, source, history — never rewritten by a verification)
  |
  +-- V-01  reproduction      -> REPRODUCED
  +-- V-02  reproduction      -> INVALID  (acted on: dbf92a6)
  +-- V-03  documentary       -> INCONCLUSIVE
  +-- S-04  source search     -> NOT LOCATED
  +-- V-05  hypothetical      -> no verification performed
  +-- V-06  ILLUSTRATION      -> no result, not counted

Every record carries: method, procedure, evidence used, evidence not used,
shared dependencies, prior conclusions, result, limitations, author, date.
Each is independently readable. None overwrites another.
```

## 9. Vocabulary additions required

| Addition | Purpose | Authorized? |
| --- | --- | --- |
| Ten result values (§5) | To record success **and** failure | **No — proposed** |
| Two record types: verification, source search | To keep the three distinctions in §6 | **Yes, by decision 1 and 3** |
| Four independence fields (§4) | To make independence checkable | **Yes, as an architectural requirement** |

**No status, claim class or identifier is created by this document.**

## 10. What is not done

- The result vocabulary in §5 is not applied anywhere.
- No verification record has been created as a separate repository file yet. The six in §7 are examples inside this specification.
- Seven stale-output audits and ten artifacts remain.
- The Fractoid and Fulcrumoid definitions are still not located. The proposed status correction to `UNKNOWN` is not prepared for authorization.

**Done since revision 1:** the 42 correction was applied at commit `dbf92a6`, blob `d57dd6e6`, two changed lines verified against baseline `3c437d22`. The earlier note here that it was "still not applied" was correct when written and is now stale; it is replaced rather than removed.

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `e0c0b0b` | 12 December 2026 | First specification under authorization: three record types, the field set, four independence fields, ten proposed result values, the three negative distinctions, and six worked records including one failed verification and one failed source search |
| 2 | this commit | 12 December 2026 | `V-06` relabelled `ILLUSTRATION` and excluded from the count of performed verifications; a kind table added to §7; `V-05` marked hypothetical; `V-04` numbered as a source search in §8; the stale 42 note replaced with its verified commit |
