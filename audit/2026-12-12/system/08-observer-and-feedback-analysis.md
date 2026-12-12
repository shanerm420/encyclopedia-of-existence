# Observer and feedback analysis

**Scope.** Written 12 December 2026 by an AI subagent. I read the protocol, marker packet, control pack, recruitment pack, defect register and repair log in full; I checked both screens and the test harness by `code_search` and targeted line reads, not a full read. I ran `node prototype/screen-tests.js`: **PASS 41 of 41, exit 0**, at 19:22 UTC. I did not open a browser and did not run a session. Claims are labelled ESTABLISHED, SUPPORTED, PROPOSED, INFERRED or UNKNOWN.

## 1. Which concepts apply

| Concept | Applies? | Why |
| --- | --- | --- |
| First-order cybernetics | Yes | The screen is a feedback machine: an answer changes the next step and the record. The marker is a controller. |
| Second-order cybernetics | Yes | The observer is inside the system. The auditors wrote parts of v3, so the audit is part of what it audits. |
| Reflexivity | Yes | The evaluation changed the instrument; the object under review is no longer the object reviewed. |
| Demand characteristics | Yes | The menu, the branching prompt and the debrief carry cues about an acceptable answer. |
| Experimenter expectancy | Yes, limited | The facilitator knows the arm and scenario; the markers do not. Tone can still leak. |
| Goodhart's law | Yes | The pass condition is a target for authors and markers. |
| Construct validity | Yes, central | "Reconstruction" is a construct; the rubric is its operationalisation. |
| Reproducibility | Yes, as a limit | One unadministered instrument cannot be replicated. Version control makes it inspectable, not validated. |
| Quantum measurement | **No** | No quantum system is measured. The effect here is social (cues, expectations), not physical. The analogy hides the mechanism. |
| Autopoiesis; "consciousness creates reality" | **No** | The study does not produce its own components, and there is no measurement problem. The observer changes behaviour, not physical outcomes. |

## 2. Six acts that are often called "observation"

| Act | FreeBuff instance | Evidence |
| --- | --- | --- |
| A. Observing | A marker reads a frozen record. | `marker-packet.md` §1–§2 |
| B. Interacting | A typed prediction changes the diagnosis prompt. | `reconstruction.html:184` (function), `:237` (call); diamond `:192`, `:235` |
| C. Measuring | D1–D7 and the gate score the text. | protocol §3–§4 |
| D. Changing by intervention | v2 → v3 rewrote the screens, rubric and record. | commit `528c41e`; protocol §11 |
| E. Changing interpretation | One text can pass the gate and fail a dimension. | protocol §4, "the gate is not the sum" |
| F. Changing because of the evaluation | The audit caused the repair; the repair changes the next audit. | `repair-log-2.md`; protocol §9 |

Even A is not pure: the record was built by B, selected by C and shaped by F. ESTABLISHED.

The distinction that matters: D and F are legitimate before the first session and illegitimate after it. The study is frozen, so v2 → v3 is D at design stage. The same change after data would break pre-registration.

## 3. The actors

| Actor | Dominant act | Consequence |
| --- | --- | --- |
| Learner | B, C, E | Orne's active participant: reads cues, revises, is scored, reinterprets in the debrief. |
| Interface | B, D | It measures input and intervenes by choosing one of three prompts. Its branch logic is tested only by a stub written by its author. |
| Scoring | C, D | It measures text and defines the target. The learner never sees the rubric; the marker lives inside it. |
| Human marker | A, E | The only number comes from reading a constructed record. Kappa is measured on five records per scenario (D-26 open). |
| Researcher | D, F | Designs, observes and intervenes. Protocol §7 names the authors' shared frame as "the single biggest threat". |
| Auditor | A, F | Inside the system: the audit produced v3, and sibling agents wrote parts of it. Not an outside reading. |
| Software | B | A deterministic state machine with three routes and eight checks. No reflexivity. |
| AI assistant | B, D | Generates text and code, cannot mark (protocol §1; marker packet §3 rule 8), cannot verify itself. |
| Project | F | Design → audit → repair → re-audit. The freeze is the containment that stops the loop becoming a treatment. |

## 4. Four findings

**O-1. The screen arm is three conditions, not one. ESTABLISHED (code); consequence PROPOSED.**
`diagnosisPrompt(v)` returns a different prompt for above, matched and below (`reconstruction.html:184`, called at `:237`; diamond `:192`, `:235`). Protocol §6 reports only per scenario. A rate of 3 of 5 can be 3 of 3 above-ceiling learners and 0 of 2 matched learners. The three prompts are different stimuli. One scenario rate mixes three treatments. No defect ID covers this. Smallest fix: report the branch split beside the rate.

**O-2. Route C can be performed without understanding. PROPOSED, not reproduced.**
Route C needs CAUTIOUS, D7 ≥ 2 and D6 ≥ 2 (protocol §6). The gate requires that the learner "mark the gap as unknown" (protocol §4 step 6). It does not require the uncertainty to be specific, and D6 anchor 2 assumes a model that an observation could contradict. A learner who writes "I do not know why; an engine above 0.625 would settle it" may satisfy the letter with no model at all. This is a Goodhart risk created by the repair for D-12. It needs a marker test, not a code change.

**O-3. The primary outcome now holds two constructs. ESTABLISHED from protocol §6.**
The protocol says Route C "is not a reconstruction" and also makes it a route to passing the primary outcome. A pass therefore no longer means "reconstructed". The label does not disclose this. Either rename the outcome or report R and C as co-primary.

**O-4. Post-repair documentation drift. ESTABLISHED.**
`learner-test-protocol.md:166` lists the gate as RECONSTRUCT / CORRECT / NEITHER while step 6 adds CAUTIOUS; `marker-packet.md:114` is headed "Two flags" over three rows; `repair-log-2.md:14` says `git ls-files` = 284 while the tree has 288. None changes a verdict; all three mislead a reviewer.

## 5. Validity, bias, independence

- **Construct validity.** The construct is a changed explanation used to re-explain the breaking case. The operationalisation is a gate plus seven dimensions. There is no external criterion: no transfer task, no delayed test. The study can show a text was scored as a reconstruction; not that the learner reconstructed. ESTABLISHED as a limit.
- **Reactivity.** v3 removed the forced failure. It added a menu that names "my explanation still holds" and "I am not sure". Those are legitimate answers and cues that holding or uncertainty is acceptable. The control has no menu (`control-pack.md` §5), so the arms differ in cue structure too. The pack calls this a known confound.
- **Expectancy.** The facilitator knows the arm; the markers do not. Nothing measures tone or emphasis. ESTABLISHED as an uncontrolled channel; no evidence of an effect.
- **Confirmation.** The authors wrote the prompts, rubric and expected answers. Two markers who share that frame will agree with each other. Kappa measures agreement, not independence (protocol §7).
- **Reproducibility.** The baseline commit, tag and manifest make the instrument inspectable. The record hash is FNV-1a and says so (`reconstruction.html:391`). No browser run exists.
- **Independence.** None. Protocol §9 is the only planned node and has not run. The 41 assertions were written by the same agent that wrote the code.

## 6. What would show this analysis is wrong

- A browser run shows a matched-ceiling learner still meets a prompt saying a failure occurred.
- Two markers pass a blanket "I do not know" transcript on Route C.
- A control transcript scores at least as well as a screen transcript on D1, D2 and D4.

## 7. Conclusion

The strongest observer finding is O-1. The repair removed a demand characteristic by making the interface respond to the learner's result. That responsiveness turned one condition into three, and the protocol still reports one rate per scenario. The fix changed the object of measurement.

The second finding is structural: every check is performed by the same context that built the thing checked. Version control and the preserved failures are the only external anchors. The missing node is a reviewer who did not write the prompts and anchors.

## Sources

- Scott, B. (2004). Second-order cybernetics: an historical introduction. *Kybernetes*, 33(9–10), 1365–1378. https://doi.org/10.1108/03684920410556007
- von Foerster, H. (2003). Cybernetics of Cybernetics. In *Understanding Understanding*. Springer. Copy: https://sites.ufpe.br/ixsimpa/wp-content/uploads/sites/49/2021/10/Ciber-4a-12-e-19-nov-Heinz-Von-Foerster-Understanding-Understanding-Essays-On.pdf
- Orne, M. T. (1962). On the social psychology of the psychological experiment. *American Psychologist*, 17(11), 776–783. https://doi.org/10.1037/h0043424
- Rosenthal, R., & Rubin, D. B. (1978). Interpersonal expectancy effects: the first 345 studies. *Behavioral and Brain Sciences*, 1(3), 377–386. https://doi.org/10.1017/S0140525X00075506
- Strathern, M. (1997). 'Improving ratings': audit in the British University system. *European Review*, 5(3), 305–321. https://doi.org/10.1017/S1062798700002660
- Goodhart, C. (1975). Problems of monetary management: the U.K. experience. *Papers in Monetary Economics*, 1. Reserve Bank of Australia. **Citation only; not read.** https://www.econbiz.de/Record/problems-of-monetary-management-the-u-k-experience-goodhart-charles/10002525062
- Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin*, 52(4), 281–302. https://doi.org/10.1037/h0040957
- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251). https://doi.org/10.1126/science.aac4716

All sources accessed 2026-12-12.
