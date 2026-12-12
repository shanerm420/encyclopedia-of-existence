# Method transfer study — design only

**Status: DESIGN. Not run. No subjects, no data, no result.**

This file specifies a study that could decide one question: **does the investigative
method serve learners better as a shared preface, or as its own separate division?**

It cannot be run from inside this project. It needs human learners and an
independent marker.

---

## 0. A constraint that must be settled before the study means anything

**The corpus does not define the method as a named procedure.**

What the corpus does contain, in `miniature-01.md`:

| Location | What it shows |
| --- | --- |
| §3.6 "Misconceptions, with the correction" | A belief is stated, corrected, and classified |
| §8 "Nothing is forced. Each framework concept is tested, and three are refused" | A test-and-refuse step, with three refusals out of seven |
| §9 "Status, stated plainly" | Claims marked true or false about this document itself |
| §11 Revision history | Changes recorded with reasons |

So a **procedural pattern is observable** in the document. It is not written down as a
sequence a learner is taught. There is no section titled "the method", and no numbered
steps.

**Consequence.** The study cannot compare two presentations of something that has no
operational definition. Step 0 is mandatory: write the method as a numbered sequence
with a test for whether a learner has applied each step. Until that exists, any
comparison measures the authors' prose, not the method.

This file assumes such a specification will exist and states where it is load-bearing.

---

## 1. Hypotheses

- **H1 (division).** Learners who meet the method as its own division transfer it to an
  unfamiliar domain more often than learners who meet it as a preface.
- **H0 (null).** There is no difference in transfer between the two presentations.

Directional prediction is stated because a two-sided test of "something might differ"
would not tell the project what it needs to know.

---

## 2. Outcome: transfer to an unfamiliar domain

**Transfer, not recall.** Recall would reward the division for containing more text. The
outcome is whether the learner uses the method where it was never demonstrated.

Three tasks, each scored 0–4 on the same rubric, total 0–12.

### Task A — Judge a disputed claim (new domain)

Learners receive a short passage from a domain not covered in their materials, with a
claim that is currently contested elsewhere. They must state whether the passage
establishes the claim, and name what evidence would settle it.

| Score | Descriptor |
| --- | --- |
| 0 | Accepts or rejects the claim with no reason |
| 1 | Gives a reason, but it is not evidence-based |
| 2 | Separates the claim from the evidence offered |
| 3 | Names the kind of evidence needed to settle it |
| 4 | Does 3, and states what result would count against the claim |

### Task B — Find the missing step (new domain)

Learners receive a short worked example with one step omitted and one step unjustified.
They must identify which is which.

| Score | Descriptor |
| --- | --- |
| 0 | Finds neither |
| 1 | Finds one, mislabels it |
| 2 | Finds the omitted step only |
| 3 | Finds the unjustified step only |
| 4 | Finds both and says why each matters |

### Task C — Repair a broken chain (new domain)

Learners receive a three-step derivation with a wrong intermediate value. They must
locate the failure and say whether the conclusion survives.

| Score | Descriptor |
| --- | --- |
| 0 | Does not locate the failure |
| 1 | Locates it, but by luck of the last number |
| 2 | Locates it and gives the correct value |
| 3 | Does 2, and says the conclusion does not survive |
| 4 | Does 3, and says what would have to change for the conclusion to survive |

**Marker agreement.** Two markers score a 20% sample blind. Report raw agreement and
Cohen's kappa per task. **A task with kappa below 0.6 is not a usable outcome** and must
be revised before the study runs.

---

## 3. Arms

| Arm | What learners receive |
| --- | --- |
| **A — Preface** | The method as a 2–3 page introduction, then the domains. No separate division |
| **B — Division** | The method as its own division, with the same content, then the domains |
| **C — Control** | The domains only. The method is demonstrated but never named or taught |

**Content is held constant.** Arms A and B receive identical method text. The only
difference is position and framing. If B wins, the win is attributable to division
status, not to extra words.

Arm C exists to answer a separate question the project cannot otherwise answer: **does
naming and teaching the method add anything at all?** If C matches A and B, the division
question is moot and the project should not spend a division on it.

### Allocation

Cluster randomisation by class or cohort, not by individual. Individual randomisation
would leak: learners talk, and a shared room cannot hold three presentations of the same
material.

**Minimum clusters:** 4 per arm. Fewer than that cannot separate arm from instructor.

### Size

For a 1-point difference on the 0–12 total, SD ≈ 3, alpha 0.05, power 0.80, a two-arm
comparison needs about **142 learners per arm**; three arms about **426**. These are
arithmetic, not a claim about what is achievable.

**A pilot of 30 per arm is underpowered for that effect** and should be reported as a
pilot only. It can size the variance, and nothing else.

### Blinding

Markers score anonymised scripts with arm labels removed. **Learners cannot be blinded** —
they see the material. This is a single-blind design and must be reported as such.

---

## 4. Controls and confounders

| Confounder | Control | Residual risk |
| --- | --- | --- |
| Prior domain knowledge | Short pre-test on the unfamiliar domains; entered as a covariate | Pre-test itself teaches something |
| Reading time | Same total text length; same session length | Arm B may read the method twice |
| Instructor effect | Same instructor across arms, or randomised with cluster | Unremoved if one instructor delivers all |
| Novelty of the unfamiliar domain | Three tasks from three different domains | Three is not a sample of domains |
| Order effects | Task order counterbalanced within arm | Small n per cell |
| Motivation and drop-out | Report completion per arm | Drop-out may differ by arm |
| Test familiarity | Same task format across arms | Format may favour arm B |

**At least one confounder stays unremoved in any feasible version.** The instructor
effect is the largest.

---

## 5. Pre-registration, written before feasibility

This section is fixed before any discussion of who could run it.

**Would support the division.** Arm B beats Arm A on the pre-registered primary outcome
(total transfer score) by at least 1 point, with a confidence interval excluding zero,
after covariate adjustment for pre-test score. Arm C must not match B.

**Would support the preface.** Arm A is not worse than B by more than 0.5 points. In that
case a division costs prominence it has not earned, and the method should stay a preface
with its exercises distributed through the domains.

**Would be inconclusive.** A difference between 0 and 1 point, or a difference that
vanishes once pre-test score is entered, or marker kappa below 0.6 on the primary task.

**Would make the division unnecessary.** Arm C matching A and B. If naming and teaching
the method adds nothing measurable, the project should stop arguing about where to put
it and instead ask whether the method is teachable at all.

---

## 6. Feasibility, limits, ethics

**Minimum viable version:** one cohort, three arms, 30 learners per arm, one transfer
task, pre-registered. It can size variance and test the rubric. **It cannot decide the
question.**

**What this study cannot show:**

- That the twelve domains are the right domains. It measures method transfer only.
- That thirteen books is better than twelve. A division is not a book.
- Anything about learners outside the sampled population.
- That a method which transfers well is a method that produces true claims. Transfer and
  correctness are different outcomes.

**Ethics:** learners are taught material of unknown value. The control arm receives no
named method, which may disadvantage them if the method works. A deferred-teaching
design — the control gets the method after measurement — is the minimum mitigation.

**Practical constraint, stated plainly:** this project has no access to learners, no
instructor, and no independent marker. The study is designable now and runnable only by
someone outside it.

---

## 7. What would settle this without the study

If the method cannot be written as a numbered sequence that a marker can score, **the
division question is premature**. That is a writing task, not an experiment, and it comes
first.
