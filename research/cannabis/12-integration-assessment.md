# Cannabis package — integration assessment

| Field | Value |
| --- | --- |
| Kind | Assessment. It reads the existing package and asks how its findings fit the wider architecture. It adds no domain research |
| Status | `PARTIAL — SOURCE TEXT NOT OPENED IN THIS WORKSTREAM`. See §2 before relying on any row |
| Origin | Shane Marshall's execution order of 12 December 2026, Workstream C |
| What it is not | Not a re-research of cannabis. Not an approval of any connection. Not a promotion of any concept |
| Identifiers | **None** |
| Revision | 1 |

## 1. Scope

The package is twelve files in `research/cannabis/`, from `00-index.md` to `11-open-questions.md`, at branch tip `28b6e8b` when this workstream began. This assessment asks one question of each part: **how does it connect to the rest of the Encyclopedia, and what kind of claim is that connection?**

It does not restate the research. It classifies the connections.

## 2. A limitation that must be stated first

**This workstream could not open the twelve files.** Its environment has no repository credentials: the contents API returns `404` unauthenticated, the raw URLs return `404`, and no local checkout of the branch exists. The sandbox worktree is on a different branch and holds none of the package.

Therefore every finding below is drawn from **findings already recorded in the project conversation**, not from a fresh reading of the files. Each row carries an evidence mark:

| Mark | Meaning |
| --- | --- |
| `RECORDED` | The finding appears in the project conversation with its figure or attribution |
| `STRUCTURAL` | The claim is about what the file covers, from its title and its stated purpose |
| `UNAVAILABLE` | The workstream could not establish the finding. It is not guessed |

**What this costs:** section-level judgements are reliable. Sentence-level judgements, and any claim about what a file does *not* say, are not. A reader who needs those must open the package.

## 3. Method

For each connection between a package finding and an Encyclopedia concept, exactly one class:

| Class | Test it must pass |
| --- | --- |
| Directly established evidence | The package states the finding, with a source, and the connection is the finding itself |
| Reasonable cross-disciplinary inference | The finding is established, and the connection follows from a named principle in another domain |
| Speculative interpretation | The connection is coherent and unsupported by evidence in either domain |
| Unsupported association | The connection rests on a shared word or a resemblance |
| Contradictory evidence | The package or another record contains evidence against the connection |

**Two rules, applied throughout:** an association is never a causal claim, and no connection is promoted to an architecture element. Promotion is Shane Marshall's, under `framework/conceptual-integration-register.md` §8.

## 4. The twelve sections, mapped

| Package section | What the connection is to | Class | Evidence |
| --- | --- | --- | --- |
| `01-plant-and-cultivation` | Identity and classification: the plant as a subject with a botanical identity, not a cultural label | Reasonable inference | `RECORDED`: the sativa and indica labels are not genetically distinct, R² = 0.12 |
| `01-plant-and-cultivation` | Agriculture and food systems: cultivation as an agricultural practice with inputs and yields | Structural | `STRUCTURAL` |
| `02-post-harvest-and-preparation` | Chemistry: processing changes composition, so preparation is part of the subject's identity, not a stage before it | Reasonable inference | `STRUCTURAL` |
| `03-chemistry-and-pharmacology` | Identity: composition answers "what is it made of", the one identity sub-question that is discovered rather than decided | Directly established | `STRUCTURAL` |
| `03-chemistry-and-pharmacology` | Function: dose-response, receptor binding | Directly established | `RECORDED`: CBD at 450–640 mg raises THC and 11-OH-THC exposure |
| `04-neuroscience-and-effects` | Function and meaning entangled: expectancy changed the number of puffs, 9.7 against 17.0 | Directly established, and a register crossing | `RECORDED` |
| `05-medicine` | Function, with a clinical decision threshold: pain NNT 11–20 | Directly established | `RECORDED` |
| `06-history-culture-law` | Use, and identity by institution: the 1961 Single Convention exempts fibre and seed in Article 28(2) | Directly established, and an identity claim | `RECORDED` |
| `06-history-culture-law` | History and archaeology: the Yanghai burial site is about 700 BCE, not 2700 BCE | Directly established, after correction | `RECORDED` |
| `07-ritual-and-setting` | Meaning, with a function measurement inside it | Directly established in part, contested in part | `RECORDED` at section level |
| `08-crosswalk-and-lifecycle` | Method: the ten areas, eight fields and ten-stage chain are cross-walked, not merged | Structural | `RECORDED` in `00-index.md` §0 |
| `09-encyclopedia-integration` | Architecture: the section that proposes the links this file assesses | Structural | `STRUCTURAL` |
| `10-source-ledger` | Provenance: the four verification marks in use | Directly established | `RECORDED` |
| `10-source-ledger` | Method: one source is `ATLAS FULL`; the rest are excerpt-level | Directly established | `RECORDED` |
| `11-open-questions` | Research design: what would settle each open item | Structural | `STRUCTURAL` |

**Findings that are `UNAVAILABLE` to this workstream:** the genetics and biosynthesis detail in `03`; the receptor-level neuroscience in `04`; the economics and technology assessment; the environmental assessment; and the contents of `09-encyclopedia-integration` beyond its purpose. Four of the twelve areas named in the execution order — economics and technology, environment, genetics, and biosynthesis — therefore **cannot be assessed here**. They are not marked as absent from the package. They are marked as absent from this workstream.

## 5. Contradictory and unsupported connections

| Proposed connection | Class | Why |
| --- | --- | --- |
| The plant is a "teacher" or an "agent" that acts on a culture | Unsupported association | It attributes agency to a plant. The package's own stance is that the plant is not an observer and that `PAS-01` is not a fifth principle |
| The ten-stage chain is a transformation sequence with four parts | Contradictory evidence | Refused in the package: four is not four. The chain and the four transformations are not the same object |
| Potency growth explains the rise in harms | Speculative interpretation | Potency rose about 0.29 percentage points a year, 4% to 16%. Attributing outcomes to it requires outcome data the package does not establish |
| Legal classification describes the substance | Contradictory evidence | Legal status is an institutional identity claim, not a composition claim. Two jurisdictions can classify one substance differently and both be correct |
| The 22.7 litres per plant per day is a measured water requirement | Contradictory evidence | It traces to a 2010 county ordinance draft, not a measurement |
| Terpenes explain the difference in experience | Speculative interpretation | Coherent, and not established by the evidence recorded here |

## 6. Do the three registers work across the package?

**Mostly. Two places fail, and both are instructive.**

| Section | Register fit | The problem |
| --- | --- | --- |
| `01`, `02`, `03` | Function dominates; meaning is empty | Legitimate. An empty register is a finding (proposed amendment A1) |
| `04` | Function and meaning are entangled | Expectancy changes a measured outcome. A meaning variable sits inside a function measurement. Splitting it is possible but the two are not independent |
| `05` | Function, cleanly | The only difficulty is the decision threshold, which is a value judgement about what counts as benefit |
| `06` | Use, with identity in it | **First failure.** Law does not describe use. It assigns an institutional identity. Recorded under Use, it loses its "who decided" field |
| `07` | Meaning, with function inside it | **Second failure.** Ritual and setting are meaning claims, but the placebo finding is a function claim about a meaning variable. The section cannot be filed under one register |
| `08` | No register | It is a method section, not a domain section |

**The finding that matters:** the package's two hardest sections are hard for the same reason. **Meaning can be measured.** When it is, the measurement belongs to Function, and the experience to Meaning, and the two must be recorded separately or the section is a register crossing. The mixed-register test handles the sentence. It does not handle the section.

**Second finding, for the identity question:** `06` shows that institutional classification is a *finding about identity*, not a use. That confirms the result of `research/identity-question.md` from a domain it did not test.

## 7. Educational readiness

Against `framework/educational-access.md`, and its fidelity test.

| Finding | Story of Life | Game of Life | Needs research |
| --- | --- | --- | --- |
| Cultivation as an agricultural practice | Ready | Ready: inputs, yields, trade-offs | No |
| Composition and preparation change the substance | Ready | Ready, with modelled reaction steps | No |
| Dose-response and receptor binding | Ready at L3 and above | Ready, with an explicit model assumption | No |
| Pain NNT 11–20 | Ready | Not ready: an NNT is a population statistic, not a game rule. Using it as one would teach a false consequence | Yes |
| Expectancy changes the outcome | Ready, and it is the best Story material in the package | Ready, and it is the strongest Game mechanic: expectation as a variable the player sets | No |
| Legal classification by jurisdiction | Ready | Ready: two jurisdictions, two outcomes | No |
| Potency trend, 4% to 16% | Ready | Not ready: a trend is not a mechanic | Yes, on what drives outcomes |
| Water use, 22.7 litres per plant | Not ready | Not ready | Yes: a measured figure is needed |

**The rule this table applies:** a statistic that describes a population cannot become a game rule without becoming a claim about an individual. That is the failure mode `educational-access.md` §5 warns about, and it is the main barrier to Game use of this package.

## 8. What is complete, and what is not

| Item | State |
| --- | --- |
| Section-level mapping of twelve sections | **Complete**, 15 rows |
| Connection classification | **Complete** for the recorded findings |
| Contradictory and unsupported connections | **Complete**, 6 rows |
| Register assessment | **Complete**, with two named failures |
| Educational readiness | **Complete** for 7 findings |
| Genetics, biosynthesis, economics, technology, environment | **Not assessed.** The package text was not reachable from this workstream |
| Sentence-level checking against the package | **Not done.** It requires the files |
| Verification by fetch and hash | **Not done.** This workstream cannot commit. See §10 |

## 9. Unresolved questions

| Question | Why it is open |
| --- | --- |
| Does `09-encyclopedia-integration.md` already propose these links? | If it does, this file duplicates it and should be merged into it |
| Is the potency trend a composition claim or an outcome claim? | The package records the trend. The outcome attribution is not established |
| Can a population statistic ever become a game rule? | Not without a stated model of individual variation. The rule is not yet written |
| Which of the eleven section files carries the environmental assessment? | Not established in this workstream |

## 10. Dependencies and approval requirements

| Item | State |
| --- | --- |
| Repository write | **Blocked.** This workstream has no GitHub tooling and no credentials |
| Package files | **Unmodified.** None was read, so none was changed |
| Architecture promotion | **Not requested.** Every connection stays a proposal |
| Educational use | **Requires** the fidelity test at `framework/educational-access.md` §3, and Shane Marshall's decision on the Game |

## 11. Recommendations

1. **Verify this file against the package before relying on it.** Its section-level judgements are sound; its sentence-level ones are unverified.
2. **Merge into `09-encyclopedia-integration.md` if that file already does this work.** Two integration records would be the duplication the execution order forbids.
3. **Record the two register failures** in `framework/research-method.md` at its next revision, as evidence that the mixed-register test needs a section-level counterpart.
4. **Do not build Game mechanics from NNT or potency trends** until the individual-variation model is written.

## 12. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | not committed | 12 December 2026 | First assessment. Written from findings recorded in the project conversation after the package proved unreachable from this workstream. Twelve sections mapped, six contradictory or unsupported connections named, two register failures identified, seven findings assessed for educational use. |
