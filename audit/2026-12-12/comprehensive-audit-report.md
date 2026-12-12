# Comprehensive audit report — reconstruction study

**Date:** 12 December 2026. **Object:** the reconstruction study in this working tree: protocol v2, the
recruitment pack, the marker packet, the two prototype screens, the supporting reviews, and the project
governance around them.

**Study state:** frozen. No session was run. No participant was recruited. No prototype, canonical study
document or script was edited. Nothing was committed. The 12-session authorization (5 screen + 1 control per
scenario) is unchanged.

**Verdict:** **NOT READY FOR HUMAN REVIEW.** Reasons and conditions are in `final-readiness-verdict.md`.

---

## 1. What was examined

| Area | Quantity | Method |
| --- | --- | --- |
| Repository | 216 Markdown files | Full tree listing; governance files read |
| Study instruments | 3 documents, 1 plan, 1 audit + errata | Read in full by at least one workstream and by synthesis |
| Screens | 2 HTML files, 15,764 and 16,112 bytes | Read in full; key branches re-read by synthesis |
| Research corpus | 57 files under `research/` (53 Markdown) | Inventoried and classified |
| Scripts and tools | 4 existing, 2 audit tools, 1 extended harness | Read and run |
| Audit workstreams | 6 in parallel, plus synthesis | Each wrote only its own files |
| Rubric cases | 22 scored records | Every anchor applied; arithmetic checked |
| Marker cases | 16 blind records | Scored from transcript only |
| Failure pathways | 20 false positive, 10 false negative | Each with mechanism, detection, mitigation |
| Participant-facing strings | 63 | Line-specific verdicts |
| Cross-project contradictions | 15 | Both sides cited |
| Software findings | 18 | Traceability matrix, 27 rows |
| Ethics findings | 16 | 8 questions block all recruitment |

**Checks run, with actual results.**

```
python3 audit/2026-12-12/tools/check_invariants.py research/architecture
40/40 invariants hold
exit 0

python3 audit/2026-12-12/tools/run_mutations.py
20/20 mutations caught
exit 0

python3 audit/2026-12-12/tools/run_mutations_extended.py
11/11 new mutations caught; 2/2 robustness controls pass
exit 0
```

At the start of the audit the same tools gave 38/40 and 0/20. The two failures were checker bugs, and the
runner aborted at its own control. Both were repaired **after** the workstreams reported, and the original
finding is preserved in `verification-and-mutation-tests.md` §6 and in D-38. No study document was changed
to make a test pass.

---

## 2. Method, and what it is not

The six workstreams are AI agents in the same project. They do not share a context window with each other,
but they share the project's frame, and the user's brief. **They are not independent human reviewers.** Their
value is coverage and cross-checking, not independence.

No browser was opened during this audit. The screens were read, not operated. No participant, marker,
facilitator, ethics body or lawyer was consulted. No external model was used. No primary scientific source
was opened; the science is checked against the project's own claim register, which is itself a summary.

Every score in the rubric and marker files is a hypothetical application of the published anchors. None is
evidence about a learner.

---

## 3. Headline

Three findings are CRITICAL.

1. **The screen manufactures the failure it measures.** The engine screen tells every participant "Your
   number is higher than the ceiling this pair allows" and asks which assumption failed. It does this after
   a correct prediction, after an under-ceiling prediction, and after a matched one (`reconstruction.html:74`
   with `:187`; `reconstruction-diamond.html:76`). The participant must then choose from a list that names
   the expected assumption, in a group labelled "A failed assumption — a reconstruction" (`:79–91`). A
   record produced this way cannot show whether the learner reconstructed or complied.
2. **There is no versioned object to review.** `git ls-files` returns 0. All 216 Markdown files, both
   screens and both scripts are untracked. `main` holds two commits with none of this content. Protocol v1
   is gone except for the lines quoted in the change log. A reviewer cannot verify that the files they read
   are the files that would run.
3. **No ethics or legal basis is recorded for adults.** The only gate covers 14–17-year-olds. An adult can
   be enrolled under the team's own judgement that no review is required.

The most useful single sentence: **the rubric was repaired, and the instrument was not.**

---

## 4. The rubric

The v2 rubric closes the v1 defect it was built to close. A confident, invented mechanism now fails: D7 is in
the pass condition, and the audit's "pressure debt in the piston seals" case scores 1 on D7 and fails
(`rubric-adversarial-tests.md` R01). That is a real improvement and it holds on the text.

It does not hold on the screen's output. Of 22 adversarial records, 8 pass. Three of those 8 are false
positives under the design's own intent:

- **R03** copies the displayed evidence into the revision and passes. The copy guard compares the revision
  with the learner's first explanation, never with the reveal (`reconstruction.html:261–265`). D4 = 2
  because the mechanism is new relative to what the learner wrote; D7 = 2 because it is compatible with the
  evidence by construction.
- **R17** records the false claim as "what survived" and passes, because the pass rule accepts D3 ≥ 1.
  Keeping the error has no state.
- **R22** is the same fabricated mechanism as R01, hedged, and passes. D7 rewards calibration; it does not
  measure support.

The false negatives are as damaging. **R02** is the honest answer: "the ceiling is 0.625; I cannot explain
why." It is gated CORRECT and cannot pass, while an invented mechanism can. **R21** is the participant who
predicted correctly, was told they were wrong, and had to invent a failed assumption. The gate calls that
NEITHER. **FN-03** is the learner whose first explanation was wholly wrong: D3 = 0 fails them, although
discarding the model was the correct act.

So the answer to "can the rubric separate accurate uncertainty from unsupported speculation" is **no, not
reliably.** It can separate confident contradiction from a hedge. It cannot separate a hedge from support,
or a copied mechanism from a generated one.

---

## 5. The screens and the record

The screens enforce length, order and a set of mechanical checks. They do not produce an auditable record.
Verified gaps:

- The record prints the scenario, the prediction, the explanation, the diagnosis, the revision, what was
  missed, what survived, the new prediction, the refutation and the check count. It does **not** print the
  evidence the learner saw, a screen version, a timestamp, an arm, or a hash (`:289–305`).
- `committedAt` is stored but never printed.
- "What survived" requires 20 characters and presupposes survival. "Nothing" is rejected by the validator
  (`:244`).
- The result panel and the diagnosis panel can contradict each other on the same screen.
- The copy button reports "Copied" without checking.

D7 is scored against evidence the record does not contain. A marker who wants to know whether a claim is
compatible with what the learner saw must reconstruct that from memory or from the packet. The packet
contains the evidence, but not what this learner was shown if the instrument changes.

---

## 6. Design, control and statistics

The 12-session authorization is arithmetically consistent: 5 screen + 1 control per scenario, 10 + 2 = 12.
The per-scenario rule is sound and the refusal to pool is the right call.

What the design can do: describe six possible counts per scenario (0–5), show whether the task is
attemptable without the screen, and generate hypotheses.

What it cannot do: estimate a rate, compare arms, attribute a difference to the screen, or support a claim
about learning transfer. One control per scenario cannot separate the screen from the prompts, the
facilitator, or the scenario's difficulty. The protocol says this. It is repeated here because the documents
also use phrases — "the control exists to answer one question" — that promise more than one person can
deliver.

Two mechanical gaps change verdicts:

- "Screen participants" is undefined (enrolled, completed, valid). The same data can produce a rate or NO
  RATE depending on the reading (`:311`).
- When two markers keep both scores, a disputed session has no defined contribution to 3-of-5
  (`marker-packet.md:119–124`).

The 2-of-5 "indeterminate" outcome has no authorised remedy. If it happens, the scenario ends without a
verdict.

---

## 7. Scenarios and neutrality

Both scenarios are honest about their limits in some places and not others.

The engine scenario is an illustrative 800 K / 300 K pair with a 0.625 ceiling. That is arithmetic, correctly
stated. The screen then treats the ceiling as the answer to a question the participant was never asked. The
participant is asked to predict an efficiency; the reveal says the ceiling; the diagnosis assumes the
prediction was above it.

The diamond scenario states three facts. Fact 3 is the contested mechanism (`C-CHEM-003`, register line 72:
**CONTESTED**), presented without its status. Protocol §5 lists only `C-CHEM-001` and `C-CHEM-002` as the
marker's facts, so the marker and the learner are working from different evidence. A learner who offers a
defensible different mechanism can be scored OVER-ADD against a claim the project itself has not settled.

Neutrality: 63 participant-facing strings were audited. The worst are not in the recruitment pack. They are
in the screens: the unconditional "higher than the ceiling" line, the labelled assumption menu, the 20-
character survival field, the hard-coded 0.75 in the slip message (`:199–201`), and the diamond subtitle
"Same six steps as the engine" (`diamond:40`), which discloses the other scenario that the facilitator is
forbidden to mention.

Both science reviews are stale. The diamond review says nucleation is absent from learner-visible text; the
screen states it. The engine review describes wording that is no longer present. No current review covers
either screen.

---

## 8. Ethics and governance

The pack has the right forms and the wrong guarantees. It promises deletion on request, but the markers hold
copies. It promises non-identifiability, but the facilitator knows the participant and the answers are free
text. It says two people mark the writing, but nothing requires them to be human. It stores signed consent
forms outside its own retention table. It has no security plan, no incident route, no distress procedure, no
age verification, and no contact or complaints route.

Governance is inconsistent with the project's own rules. `CONTRIBUTING.md` requires front matter on every
document; 0 of 53 research files have it. `README.md` says `research/` is empty; it holds 57 files.
`OWNERSHIP.md` says a defect does not grant edit permission; the coordinator revised three agent-owned files
under the owner's instruction, and the revision is recorded — but the route is not in the rule. 42 basenames
appear in more than one place and 32 are byte-identical, with no canonical copy named.

None of this makes the study wrong. It makes it unauditable.

---

## 9. What the study does well

- The **claim register and correction history** are the strongest part of the project. Corrections are
  appended, not erased; statuses are explicit; the corpus checker fails closed; the correction records are
  machine-checked. That discipline is rare and it should be kept.
- The **refusal to pool** scenarios, and the NO RATE rule, are correct and were added before data.
- The **two overcorrection outcomes** (OVER-DISCARD and OVER-ADD) are a real conceptual improvement, even
  though the pass rule does not yet penalise the second.
- The **protocol states its own biggest threat** in plain words: the authors wrote the prompts, the rubric
  and the expected answers.
- The **screen's mechanical checks do not claim to score quality**, and the record says so.

---

## 10. Direct answers

1. **Strongest part:** the claim register and append-only correction discipline; within the study, the
   per-scenario rule and the separation of the two overcorrection outcomes.
2. **Most dangerous remaining weakness:** the instrument contradicts the protocol. A learner is told their
   model failed before they diagnose, and must name a failure from a list that contains the expected answer.
   The study measures compliance and calls it reconstruction.
3. **Most likely false positive:** a learner follows the screen — picks the expected assumption, copies the
   reveal's mechanism into the revision, fills the length rules — and passes without reconstructing.
4. **Most likely false negative:** accurate uncertainty, or a wholly wrong original correctly discarded.
   Both fail the pass rule.
5. **Can the rubric distinguish accurate uncertainty from unsupported speculation?** No. D7 separates
   confident contradiction from a hedge, not support from invention, and the copy guard cannot see the
   reveal.
6. **Can the control arm support the intended comparisons?** No. One person per scenario, no instrument, no
   defined denominator, no arm inference.
7. **Can another researcher reproduce the study from the repository?** No. Nothing is versioned; there is no
   data schema, assignment record, analysis script, evidence record or control pack.
8. **What must the independent reviewer examine first?** The two screens against the protocol: the
   diagnosis branch (`reconstruction.html:74`, `diamond:76`), the survived field (`:110`, `:244`), and the
   record block (`:289–305`).
9. **Before ethics review:** jurisdiction and legal basis; whether markers must be human; how
   "not identifiable" and withdrawal can be made true across the facilitator's file, both marker copies and
   the name key.
10. **Before recruitment:** every CRITICAL and HIGH defect that blocks C, plus a control pack, two human
    markers, a versioned tree, and a completed independent review.
11. **What stays frozen:** the prototypes, recruitment, sessions, and any canonical edit without
    authorisation.
12. **Single highest-value next action:** repair the two screen defects that manufacture the outcome — make
    the diagnosis conditional on the learner's own result, and accept "nothing survived" — then commit the
    tree so the repaired instrument has a version.

---

## 11. What this audit did not do

- It did not open a browser, run a session, or operate either screen. Behaviour findings are from source.
- It did not obtain a second marker. Every agreement claim is predicted, not measured.
- It did not consult an ethics body, a lawyer, or a jurisdiction.
- It did not open a primary scientific source; the science is checked against the project's register.
- It did not re-derive the corpus claims or run `scripts/consistency_check.py`.
- It did not fix any canonical defect. Fixes are proposed, with locations, in the workstream files and in
  the register.
- It is not independent human review, and it does not make the study ready for one.
