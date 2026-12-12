# Cross-domain integration studies 01

| Field | Value |
| --- | --- |
| Kind | Construction. Ten integration studies, each tested against the same nine fields |
| Status | `COMPLETE — TEN STUDIES, MIX AS REQUIRED, NO CATEGORY MANUFACTURED` |
| Origin | Grand Execution Order 2, workstream 14 |
| What it is not | Not a synthesis of the Encyclopedia. Not an approval. Not a claim that any project concept is integrated |

## 1. What counts as an integration here

An integration is a claim that **components work together**, not that they are mentioned together. This record tests ten candidates and asks, every time, whether the combination does something the parts do not.

**Nine fields, applied to every study:** A contributions, B independence, C relationships and interfaces, D conflicts, E assembly, F emergence and its grade, G unintended consequences kept separate from F, H the test of the whole, I what changed.

**Two rules govern the classification:**

1. **Different documents are not different evidence.** Two records citing one source agree with themselves.
2. **An unexpected outcome is not emergent.** Emergence needs the property absent in every component **and** evidence that interaction produces it. Surprise is evidence about the observer.

## 2. The mix, stated before the studies

**Two successful (1, 2). Four failed (3, 4, 5, 6). Two inconclusive (7, 8). Two emergent and supported (9, 10).** The requirement was eight studies with at least two of each. The imbalance toward failure is a selection effect: failure leaves a trace, and success leaves a working system that nobody writes about.

---

## 3. Study 1 — Mathematics, geometry and the numerical architecture

**Outcome: SUCCESS, with a hard limit.**

| Field | Content |
| --- | --- |
| A. Contributions | `foundational-numbers.md`, `numerical-geometry-foundations.md` and `architecture-working-map.md` state a set of identities over 6, 7, 13, 42, 91 and 365 |
| B. Independence | **The strongest in the set.** No external source is needed. Any person can recompute every line |
| C. Relationships | One variable structure. The generator is `T(2n−1) = H(n)`, with n = 7, so 13 = 2·7 − 1 |
| D. Conflicts | The record denies a figurate reading for 42. **42 = 6 × 7 is the 6th pronic number**, so the denial is false. The notation `C(s,k)` reads as a binomial coefficient in every instance |
| E. Assembly | **Yes as arithmetic.** Every identity is derivable from the definitions of triangular, hexagonal and pronic numbers |
| F. Emergence | **None claimed.** The coherence follows from 13 being odd, not from interaction |
| G. Unintended | The notation collision. Correct arithmetic in a symbol that means something else is rejected by the reader before it is checked |
| H. The whole | Recomputation in a separate program: 55 assertions, zero mismatches, including `T(2n−1) = H(n)` for n = 1…10 |
| I. Change | **42 moves from "no figurate reading" to "pronic".** The arithmetic is untouched. The denial must be corrected |

**What it produced:** one coherent system in which 91 is both the 13th triangle and the 7th hexagon **because** 6 and 7 are consecutive. That is a theorem, not a coincidence.

**What it did not produce:** any consequence for the architecture. Nothing in the arithmetic yields the principalities, the four transformations or the six processes. The identities constrain the numbers. They do not generate the structure.

---

## 4. Study 2 — Evidence classification and the cannabis audit

**Outcome: SUCCESS, and it reversed three published findings.**

| Field | Content |
| --- | --- |
| A. Contributions | The five evidence classes and the four evidence marks classify a claim by the strength of its support. The audit states numeric findings from those classes |
| B. Independence | **No.** Both workstreams drew on the project conversation. Their agreement was one source counted twice |
| C. Relationships | The interface is the evidence mark. A class may not exceed its mark |
| D. Conflicts | One row classed a conversation record as `DIRECT`. The class was stronger than the evidence |
| E. Assembly | **Only when the source was opened.** The classification alone did not correct anything |
| F. Emergence | None |
| G. Unintended | A correct classification of the wrong evidence looks verified. That is worse than no classification, because it stops the next reader |
| H. The whole | Eight of twelve package files opened and hashed. Six claims re-tested against them |
| I. Change | **Three audit findings withdrawn**: potency, the pain NNT, the Yanghai date. Two confirmed: water use, R² = 0.12 |

**What it produced:** the marks did their job. The audit wrote `RELAYED — NOT OPENED` and said it could not support a correction. It was right, and the finding was withdrawn rather than the file being "fixed".

**The failure inside the success:** the correction was then overstated. The rate 0.29 was called a relay defect. Freeman et al. 2021 reports +0.29 points per year over 66,747 samples. The file does not print it, the source does.

---

## 5. Study 3 — Shannon entropy and thermodynamic entropy

**Outcome: FAILED.**

| Field | Content |
| --- | --- |
| A. Contributions | Shannon: `H = −Σ p log₂ p`, in bits, a functional of a probability distribution over messages. Boltzmann: `S = k_B ln W`, in joules per kelvin, a state function of a physical system |
| B. Independence | **Different domains, different evidence, and this is the point.** One is a theorem in communication theory. The other is a law of thermodynamics |
| C. Relationships | **The expressions have the same form.** That is the whole of the interface |
| D. Conflicts | **Units.** Bits are dimensionless; entropy is J/K. A compressed file does not have lower thermodynamic entropy. A hot gas does not contain more information in Shannon's sense |
| E. Assembly | **No, not as one quantity.** Jaynes (1957) identifies thermodynamic entropy with the Shannon entropy of a maximum-entropy distribution. That is an **interpretation with a physical premise**, not a derivation that the two are one thing. Landauer (1961) links bit erasure to `k_B T ln 2` dissipation, but only for a physical implementation |
| F. Emergence | None |
| G. Unintended | The shared word licenses claims that are dimensionally false, and they read as profound |
| H. The whole | Dimensional analysis. The integration fails at the first test |
| I. Change | None. The failure is the finding: two quantities, one name, a narrow documented bridge |

**The bridge, stated precisely:** assign a distribution to the microstates and require it to be the maximum-entropy one consistent with the measured macroscopic constraints. The resulting expression then equals the thermodynamic entropy up to `k_B`. That is conditional on a physical premise. It is not an identity of concepts.

---

## 6. Study 4 — Engineering, software and the Therac-25

**Outcome: FAILED.**

| Field | Content |
| --- | --- |
| A. Contributions | Software: PDP-11 assembly, one developer, no specifications and no test plan (AECL's own response to the FDA). Hardware: turntable, target, bending magnets, three microswitches. Procedure: a terminal, an operator, a "P" key |
| B. Independence | **Yes.** Leveson and Turner (1993), the FDA, and the hospital physicist's independent reproduction |
| C. Relationships | Two tasks shared one state variable. `Datent` and `Magnet` both read and wrote `Tphase`. Setting the magnets took about 8 seconds |
| D. Conflicts | The manufacturer's model said an overdose was impossible. The reproduced fault falsified that model |
| E. Assembly | **No.** Each part was tested. The configuration was not |
| F. Emergence | **Refused.** Every fault was in a component. The harm was in the configuration. Calling that emergent would be exactly the confusion the framework forbids |
| G. Unintended | Removing the hardware interlocks of earlier models reduced nuisance shutdowns and made safety depend on a race condition. Operators had learned that "Malfunction 54" was routine — one clinic logged 40 dose-rate malfunctions on some days — and pressed P to proceed |
| H. The whole | The Tyler physicist reproduced it with a phantom and measured the dose: about 25,000 rads, over 100 times the prescription |
| I. Change | Hardware interlocks restored. The case became the standard teaching example |

**The mechanism, in order.** The operator typed X-ray, corrected it to electron, and pressed Enter **within the 8 seconds** the bending magnets took to set. The screen showed the corrected prescription. The hardware did not take the edit. The target was withdrawn, and the beam ran at X-ray intensity. Nothing in the display was wrong about the machine's state, because the display was never told.

**Six accidents, June 1985 to January 1987.** Yakima had a different cause: a one-byte counter wrapped at 256 and skipped a position check. Two faults, one system, no shared root cause — which is why integrated testing alone would not have found them.

---

## 7. Study 5 — History, governance and economics: firm risk and system risk

**Outcome: FAILED.**

| Field | Content |
| --- | --- |
| A. Contributions | Institution-level value-at-risk models, rating models, capital rules, and a mortgage chain that distributed credit risk |
| B. Independence | **No, and this is the mechanism of the failure.** Institutions used similar models on the same data. "Verified by many" was one model replicated |
| C. Relationships | The interface is the assumption set: house-price correlation, liquidity, and the belief that risk could be distributed without being created |
| D. Conflicts | **Firm solvency and system stability are different quantities.** A firm can be prudent while the system is fragile, and the models had no term for the second |
| E. Assembly | **No.** Correlated exposures plus procyclical deleveraging gave a system-level loss that no firm-level model showed |
| F. Emergence | **Refused.** Systemic risk is a composition effect with a known mechanism: correlation. It is not a novel property arising from interaction in a way no component could show |
| G. Unintended | Capital rules calibrated to firm risk **increased** system risk. A rule that makes each firm safer in isolation makes all firms sell at once |
| H. The whole | The crisis. Then the Financial Crisis Inquiry Commission (2011) |
| I. Change | Macroprudential regulation. The firm-versus-system distinction became explicit |

**Why it is the strongest failure case here:** every component was correct in its own frame, every institution passed its own test, and the integrated result was a global contraction. That is the exact shape of "A was right, B was right, and A+B is wrong".

---

## 8. Study 6 — Education, simulation and a population statistic

**Outcome: FAILED. This one is the project's own.**

| Field | Content |
| --- | --- |
| A. Contributions | The pain NNTB: 11 for 30% relief and 20 for 50% relief, from 16 randomised trials and 1,750 participants, against placebo (Cochrane 2018, neuropathic pain). The Game of Life mechanic design. The fidelity test in `educational-access.md` §5 |
| B. Independence | **Yes.** The trial evidence is external and independent of the educational design |
| C. Relationships | The interface is the **unit of the claim**: the NNT is a property of a population, and a mechanic acts on an individual |
| D. Conflicts | 1 in 11 is not "this learner has a 9% chance". The NNT says nothing about any individual, and nothing in the record supplies individual variation |
| E. Assembly | **No.** The transfer requires a model of individual variation that does not exist |
| F. Emergence | None |
| G. Unintended | A mechanic built on the NNT would teach false individual probability — the precise distortion the fidelity test exists to prevent |
| H. The whole | The education workstream's four-part transfer test. The NNT fails at part 2 |
| I. Change | The NNT stays in the Story as a population statement. It is barred from the Game until a model of individual variation exists |

**The general rule this study yields:** a statistic that describes a population cannot become a rule that acts on an individual without a stated model of the individual. This is a **fidelity** rule, and it applies to any simulator, not only this project.

---

## 9. Study 7 — Biology and computing: the genetic code and digital code

**Outcome: INCONCLUSIVE.**

| Field | Content |
| --- | --- |
| A. Contributions | The standard genetic code: 64 codons to 20 amino acids plus stop, read by ribosomes. Digital code: fixed-width and variable-width encodings, addressable memory, stored programs |
| B. Independence | **Yes.** Molecular biology and computer science are separate traditions with separate evidence |
| C. Relationships | Real isomorphisms: a symbolic mapping read by machinery; redundancy under error (degeneracy, wobble at the third position); repair machinery |
| D. Conflicts | Real disanalogies: **no separation of storage and execution**; no addressable memory; the "program" is chemistry with an energy cost; transcription and translation are physical, not logical |
| E. Assembly | **Partly.** The analogy generates questions — is the code error-minimising, and by how much — that can be tested |
| F. Emergence | None claimed |
| G. Unintended | Over-literal use produces claims that a genome can be "patched" or that it has a syntax in the formal sense |
| H. The whole | **No decisive test exists.** The debate over whether the code is optimised for error minimisation is unresolved |
| I. Change | None. The analogy is retained and marked as analogy |

---

## 10. Study 8 — Language, cognition and memory

**Outcome: INCONCLUSIVE.**

| Field | Content |
| --- | --- |
| A. Contributions | Compositionality: the meaning of a whole from parts and rules. Working-memory limits. Cultural transmission. Each has independent support |
| B. Independence | **Yes**, but the load-bearing premise is disputed inside linguistics itself |
| C. Relationships | The candidate interface is recursion as the mechanism that builds unbounded structure from finite means |
| D. Conflicts | Universal grammar against usage-based accounts. The Pirahã reports dispute universal recursion, and the dispute is unresolved |
| E. Assembly | **Cannot be decided.** The disputed premise is load-bearing, so the integration claim inherits the dispute |
| F. Emergence | **Refused, and this is the important part of the study.** It is tempting to call compositionality an emergent property of language. No demonstration exists that the property is absent in every component and produced by their interaction. Under the rule, it is not emergent. It is unexplained |
| G. Unintended | None identified |
| H. The whole | None available |
| I. Change | None. Recorded as inconclusive |

**Why this study is included:** it is the case where a careful reviewer would most want to claim emergence, and where the evidence does not reach it. The refusal is the result.

---

## 11. Study 9 — Software supply chain: the XZ Utils backdoor

**Outcome: EMERGENT, supported.**

| Field | Content |
| --- | --- |
| A. Contributions | `liblzma` 5.6.0 and 5.6.1: a compression library with no network surface. `systemd`: its `libsystemd` links `liblzma`. `sshd`: unmodified, but distribution builds use systemd notification, so the sshd process loads `libsystemd` and therefore `liblzma` |
| B. Independence | **Yes.** Tarball analysis by multiple distributions, LWN, the oss-security thread, and the upstream incident record |
| C. Relationships | The interface is **process memory**. A library loaded into a process can act on that process's function resolution |
| D. Conflicts | None at the component level. The conflict is between what each component is **for** and what the combination does |
| E. Assembly | **Yes.** The build hook decoded a "test" file into a script, extracted `liblzma_la-crc64-fast.o`, and hooked function resolution so that `RSA_public_decrypt` could be replaced inside sshd |
| F. Emergence | **Yes, defensible, and at weak grade.** Pre-authentication remote code execution existed in **no component**: not in liblzma, which has no network exposure; not in sshd, whose source the attacker never touched; not in systemd, which was never modified. Remove the tainted tarball, the systemd linkage, or the distributor build path, and the property is gone. It is derivable in principle — which is why it was found by measurement, not by reasoning |
| G. Unintended | Kept separate from F: the build system accepted a tarball that differs from the git tree, and nothing checked the difference. That is a **governance** gap, not an emergent property. Also unintended: the discovery depended on one maintainer's unpaid curiosity about a 500 ms delay |
| H. The whole | Exploitation required the intersection of four conditions: a tainted source artifact, a compatible build path, an affected package, and runtime reachability from sshd. **The affected set was much narrower than "any system with xz 5.6.1"**, and that narrowness is itself evidence that the property is configurational |
| I. Change | Tarball-versus-git divergence and reproducible builds became standard checks. A practice changed, not a theory |

**The emergence test, applied explicitly.** Property: pre-auth command execution on a host running a standard sshd. Absent in every component. Present in the configuration. Removing any one component removes it. **Grade: weak** — derivable in principle by simulating the loader, which is exactly what the discoverer did.

---

## 12. Study 10 — Biology: the UCYN-A nitroplast

**Outcome: EMERGENT, supported.**

| Field | Content |
| --- | --- |
| A. Contributions | UCYN-A, a nitrogen-fixing cyanobacterium with a genome reduced by at least three quarters against free-living relatives. Its host, the haptophyte alga *Braarudosphaera bigelowii* |
| B. Independence | **Yes.** Three methods: proteomics, soft x-ray tomography, and comparative genomics, reported across two 2024 papers |
| C. Relationships | The interface is **protein import**. Host-encoded proteins carry a targeting label and are imported into the symbiont |
| D. Conflicts | None at the factual level. The interpretive question is a threshold: when does an endosymbiont become an organelle |
| E. Assembly | **Yes.** Around half of UCYN-A's proteins are host-encoded and imported, including more than 350 enriched in the organelle, covering pathways the symbiont cannot complete alone |
| F. Emergence | **Yes, defensible.** The property — nitrogen fixation as an integrated function of a eukaryotic cell — exists in neither partner alone. The symbiont cannot make several amino acids and nucleotides without imported proteins. The host cannot fix nitrogen. The property depends on the interaction: gene loss, protein import, and division control. **Grade: weak**, not strong, because it is derivable in principle from the parts plus the import mechanism |
| G. Unintended | None identified. A real risk is interpretive: "organelle" is a category threshold, so the claim is about a boundary, not a binary |
| H. The whole | Two independent methods agreeing: coordinated division under tomography, and host-encoded protein import under mass spectrometry. The symbiont also lacks `fmt`, as mitochondria and chloroplasts do |
| I. Change | The endosymbiont-to-organelle transition became directly observable, where before it was inferred from two ancient events |

---

## 13. What the ten studies have in common

### 13.1 Four failure modes, and they are not the same

| Mode | Mechanism | Studies |
| --- | --- | --- |
| **One word, two referents** | A shared name licenses an identity that the quantities do not have | 3, and the project's own "three continuities" |
| **Component verification standing in for configuration verification** | Every part passes its own test; the interactions are untested | 4, 5, and the project's workstream C |
| **A shared source counted as independent confirmation** | Many verifiers, one model | 5, and the project's C against E |
| **A population claim transferred to an individual** | A statistic becomes a rule without a model of the individual | 6 |

**Only the fourth is specific to education.** The first three recur across engineering, finance and this project's own records, which is the strongest argument that they are structural and not local.

### 13.2 What does not appear

**No study produced strong emergence.** Both emergent cases are weak: derivable in principle, found by measurement. That is the same conclusion the earlier Grand Something report reached from a different sample.

**Three of five candidates were refused.** Therac-25 is a configuration failure, not a new property. Systemic risk is a composition effect with a known mechanism. Language does not reach the evidence. **Three refusals out of five is the ratio worth noting.**

### 13.3 The integration test that actually works

The test that caught the most is **not** a review of the documents. It is one of these three:

1. **Recompute from the definitions** in a separate program — found the 42 error and confirmed 55 identities.
2. **Open the source the claim rests on** — reversed three findings and confirmed two.
3. **Reproduce the failure** in the configuration where it occurs — the Tyler physicist with a phantom, the discoverer with a timing measurement.

Everything else in this set is description. **Those three are the only tests that produced a change.**

## 14. What remains unresolved

| Question | Why it is open |
| --- | --- |
| Is the project's numerical architecture a success or an inconclusive? | **Success as arithmetic, inconclusive as architecture.** Both are true and no single label covers it |
| Does the project have one cycle or five? | Not testable from this set. The five records were not compared against these ten domains |
| Should systemic risk be called emergent after all? | **I refused it.** A reviewer who accepts composition effects as emergence would grade it differently, and the disagreement is about the definition, not the facts |
| Is the "organelle" threshold applicable outside biology? | Unknown. The threshold is graded and domain-specific. **Using it on the project's principality concept would be an analogy, and this record does not make that move** |
| Can the XZ emergence claim be tested rather than observed? | Only by simulation. No one has published a simulation that predicts the property from the components |

**No integration in this record is approved by it, and none proposes a change to the project's architecture. Study 1 requires one correction to an existing record: the denial of a figurate reading for 42.**
