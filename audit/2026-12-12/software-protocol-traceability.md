# Software-to-protocol traceability

**Scope.** `prototype/reconstruction.html` (engine, 318 lines) and
`prototype/reconstruction-diamond.html` (diamond, 332 lines), read in full, against
`research/architecture/learner-test-protocol.md` v2 (§2, §3, §6, §7, and §10 where it bears on
recording) and `research/architecture/marker-packet.md` v2 (§1–§2).

**Method.** Static reading of the HTML, CSS and JavaScript. Line references are to the files as they
exist on 12 December 2026. No browser was opened for this review, no session was run, and no prototype
file was changed. Behaviour below is read from the code; where a browser would settle a question, that is
said.

**Verdict in one line.** The screens enforce a six-step shape and produce a readable transcript, but the
transcript is not the artifact the protocol assumes: it omits the evidence text, the timestamp, the screen
version and the participant identity, it cannot prove the prediction came first, and the screen itself
supplies the failed assumption it later asks the learner to name.

---

## 1. What each screen does

Both screens are one static page with seven sections. Sections 2–7 start with the class `locked`
(`reconstruction.html:27`, `reconstruction-diamond.html:26`), which sets `opacity:.35` and
`pointer-events:none`. JavaScript removes the class as each step is completed.

| Step | Engine | Diamond |
| --- | --- | --- |
| 1 Predict | numeric input 0–1 (`:54`), one-sentence reason (`:56`), commit (`:58`) | three-way select diamond / graphite / same (`:51`), reason (`:58`) |
| 2 Result | fixed 0.625 ceiling and a branch on the prediction (`:170`–`:190`) | three facts, including 2 kJ/mol, 6 GPa, nucleation and interface (`:186`–`:200`) |
| 3 Diagnose | select of two slips and three assumptions (`:79`–`:90`), free text (`:92`) | select of two slips and three assumptions (`:82`–`:93`), free text (`:97`) |
| 4 Rebuild | `why1` ≥ 20 chars, `missed` ≥ 40, `survived` ≥ 20 (`:106`–`:111`, `:241`–`:244`) | same three fields (`:111`–`:117`, `:257`–`:260`) |
| 5 New prediction | `newPred` ≥ 15 (`:123`, `:251`) | same (`:129`, `:267`) |
| 6 Refutation | `falsify` ≥ 15 (`:133`, `:258`) | same (`:139`, `:274`) |
| 7 Record | 15-line plain-text record (`:289`–`:303`), 7 checks (`:267`–`:276`) | same shape (`:303`–`:317`, `:281`–`:290`) |

The record is written into a `<pre>` and copied with `navigator.clipboard.writeText`
(`reconstruction.html:313`, `reconstruction-diamond.html:327`). There is no download, no storage, and no
autosave.

---

## 2. Traceability matrix

Mode: **A** automatic in software, **M** manual by a person, **P** partial, **X** absent.

| # | Protocol element | UI element | Record line | Marker sheet field | Mode | Gap |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Participant code (§8) | none | none | `Code` | M | Record has no ID; linkage depends on the file name |
| 2 | Scenario identity (§3) | page title | `Scenario:` `:290` / `:304` | `Scenario` | P | Free text, not a stable ID; no version |
| 3 | Screen version (§3, pack §5 `:180`) | none | none | none | X | Protocol requires a version the software never emits |
| 4 | Prediction before evidence (§2) | commit disables inputs (`:166`–`:168`) | none | — | P | `committedAt` is set but never printed (`:168`, `:268`) |
| 5 | Original prediction (§3) | `:54` / `:51` | `:291` / `:305` | `Original` | A | Engine rounds to 2dp; 0.625 becomes 0.63 |
| 6 | Original explanation (§3) | `why0` `:56` / `:58` | `:292` / `:306` | `Original` | A | — |
| 7 | Evidence shown (§3) | reveal block `:170`–`:190` / `:186`–`:200` | `:293` / `:307` | `Evidence` | P | Record keeps a summary, not the evidence text |
| 8 | Assumption identified (§3) | select `:79`–`:90` / `:82`–`:93` | `:294` / `:308` | D1 | P | Record stores the option slug, not the label |
| 9 | Diagnosis (§3) | `diag` `:92` / `:97` | `:295` / `:309` | D1, D2 | A | Minimum 12 characters |
| 10 | Revised explanation (§3) | `why1` `:106` / `:111` | `:296` / `:310` | `Revised` | A | — |
| 11 | What the old explanation missed (§3) | `missed` `:108` / `:113` | `:297` / `:311` | D2 | A | Minimum 40 characters |
| 12 | What survived (§3, D3) | `survived` `:111` / `:117` | `:298` / `:312` | `Survived`, D3 | P | Field is mandatory, so a zero-survival answer cannot be recorded |
| 13 | New prediction (§3) | `newPred` `:123` / `:129` | `:299` / `:313` | D5 | A | — |
| 14 | Refutation condition (§3) | `falsify` `:133` / `:139` | `:300` / `:314` | D6 | A | — |
| 15 | Word overlap (§3) | `jaccard` `:227`–`:235` | `:301` / `:315` | checks column | A | — |
| 16 | Longest copied run (§3) | `longestRun` `:239`–`:255` | `:302` / `:316` | checks column | A | Max of three fields, as protocol requires |
| 17 | Mechanical checks, 7 (§3) | `checks` `:267`–`:276` / `:281`–`:290` | `:303` / `:317` | `passed __ of 7` | A | Engine check 2 differs from diamond check 2 |
| 18 | Gate RECONSTRUCT/CORRECT/NEITHER (§4) | none | none | `Gate` | M | No software support; correct by design |
| 19 | D1–D7 (§4) | none | none | seven scores | M | No software support; correct by design |
| 20 | OVER-DISCARD / OVER-ADD (§5) | none | none | two flags | M | Correct by design |
| 21 | Arm, screen or control (§8) | none | none | `Arm` | M | Coordinator key only |
| 22 | Prior knowledge (§1) | none | none | `Prior knowledge` | M | No field anywhere |
| 23 | Debrief answers (§2) | none | none | `Debrief answer 2` | M | Separate paper, correct by design |
| 24 | Facilitator notes (§8) | none | none | last field | M | No template |
| 25 | Duration (§7) | none | none | none | X | Protocol asks the facilitator to note the time; no field |
| 26 | Control arm (§6 `:321`) | no control instrument exists | none | `Evidence`, `Arm` | X | No control text, form, or record template in the repository |
| 27 | Tamper evidence (project rule: a hash is authority) | none | none | none | X | Plain text, editable, no hash |

---

## 3. Findings

Severity is my judgement about effect on the study, not on the code. Observation, inference and
recommendation are separated in each entry.

### S-01. A correct prediction is told it was wrong, and must name a failed assumption — HIGH

**Observation.** Section 3 of the engine is static: "Your number is higher than the ceiling this pair
allows. **Which assumption of yours was wrong?**" (`reconstruction.html:74`). The result block above it
branches three ways and says "Your number matched" when the prediction is within 0.005 of 0.625
(`:180`–`:185`). The diamond does the same: "Something in the reasoning does not survive the result.
**Which assumption of yours was wrong?**" (`reconstruction-diamond.html:76`–`:77`) is shown even when the
reveal says "Your answer matched" (`:185`).

**Observation.** The Continue button refuses a slip (`reconstruction.html:197`–`:204`,
`reconstruction-diamond.html:213`–`:220`) and records any non-slip choice as the assumption
(`:194`, `:210`).

**Inference.** A participant who predicts 0.625, or chooses graphite, cannot proceed truthfully. The only
route to step 4 is to assert a failed assumption they did not have, or to abandon the session. Their D1,
D2 and D3 scores then describe a fabricated error. The screen manufactures the failure it measures.

**Consequence.** The primary outcome can be earned by a correct learner who complied with a false premise.
This is a false-positive pathway the rubric cannot detect, because the marker sees a coherent record.

### S-02. The record does not contain the evidence the learner saw — HIGH

**Observation.** The engine record prints `Actual ceiling: 0.625` (`reconstruction.html:293`). The reveal
also says the ceiling is "an upper bound for a reversible engine, not an efficiency any real plant
reaches" (`:186`–`:189`). That qualification is not in the record. The diamond record prints "Actual:
graphite is stable; diamond is metastable and persists" (`reconstruction-diamond.html:307`); the reveal
adds "roughly 2 kJ/mol", "above about 6 GPa", nucleation, interface movement, and "No rate is claimed here"
(`:188`–`:200`). None of that is in the record.

**Observation.** The marker packet requires "The evidence each participant saw, printed verbatim"
(`marker-packet.md:16`) and an `Evidence` field "verbatim" (`:50`).

**Inference.** The record cannot supply that field. The packet must be assembled from the prototype
source, which the packet also removes from the marker's materials (`:22`–`:31`).

**Consequence.** D7 is scored against evidence the marker has to reconstruct from a second document. The
number caveats, which are exactly what D7 tests, are the parts most likely to be lost.

### S-03. "Prediction before result" is self-attested and not printed — HIGH

**Observation.** `state.committedAt = new Date().toISOString()` (`reconstruction.html:168`,
`reconstruction-diamond.html:173`). Check 1 tests `committedAt !== null` (`:268`, `:282`). The record
block (`:289`–`:303`, `:303`–`:317`) never prints `committedAt`, and there is no other time field.

**Inference.** The record looks identical whether the prediction was committed before the reveal or typed
after it by a participant who had already scrolled. The check is a boolean the software asserts about
itself, not evidence in the artifact.

**Consequence.** The study's central sequence claim cannot be audited from the record. A reviewer must
trust the software and the facilitator.

### S-04. No screen version and no hash — HIGH

**Observation.** Neither file declares a version constant, and neither record has a version line. The
protocol requires a version for LEGACY-INSTRUMENT handling (`learner-test-protocol.md:141`), and the
recruitment pack requires "Record the screen version with every session"
(`learner-recruitment-pack.md:180`).

**Inference.** The requirement cannot be met from the artifact. Two records made by different screen
revisions are indistinguishable.

**Consequence.** A mid-study fix to either screen is undetectable after the fact, and the protocol's own
rule for excluding legacy sessions cannot be applied. The project rule "a path is not authority, a hash
is" is not met by any record this software produces.

### S-05. The record is not tamper-evident — HIGH

**Observation.** The record is plain text in a `<pre>` (`:289`, `:303`), copied to the clipboard
(`:313`, `:327`). There is no hash, signature, read-only export, or write-once store.

**Inference.** Any copied record can be edited before it reaches a marker, and no later check can tell.

**Consequence.** For a study whose claim rests on verbatim learner text, the chain of custody is a text
file. The protocol's §7 "save the record verbatim" is an instruction, not a guarantee.

### S-06. The only copy can fail silently — HIGH

**Observation.** The copy handler is:
`navigator.clipboard.writeText($("record").textContent); $("copy").textContent = "Copied";`
(`reconstruction.html:313`–`:315`, `reconstruction-diamond.html:327`–`:329`). The promise is not awaited,
there is no `catch`, and the label changes regardless. There is no download, no `localStorage`, no print
view, and no autosave.

**Inference.** If the clipboard write is refused (permission, policy, context), the button still says
"Copied", and the only record is the DOM, which is lost when the tab closes.

**Consequence.** A session can produce no record while the facilitator believes it was saved. There is no
recovery path in the instrument.

### S-07. Locked steps are a CSS state, not a disabled control — MEDIUM-HIGH

**Observation.** `.locked { opacity:.35; pointer-events:none; }`
(`reconstruction.html:27`, `reconstruction-diamond.html:26`). Inputs inside locked sections are not given
the `disabled` attribute. A keyboard user can tab into them and type; `pointer-events:none` affects the
pointer only.

**Inference.** A participant can write the revision before the reveal. The record will not show it: state
is read on the button click, and no field records entry order.

**Consequence.** The sequence the design depends on is enforced visually, not structurally, and the
violation is invisible in the data.

### S-08. The diagnosis dropdown supplies the expected assumption — HIGH

**Observation.** The engine options include "Only the hot reservoir sets the limit" and "A good enough
engine has no limit" (`:86`–`:87`). The diamond options include "I assumed the more stable form is the one
that actually exists" and "I assumed a less stable form must convert quickly" (`:89`–`:92`). The free-text
field needs only 12 characters (`:195`, `:211`). D1 anchor 2 asks for an assumption "in the learner's own
words" (protocol §4).

**Inference.** The screen performs the identification step for the learner. Selecting an option is
recognition; copying its label into the text box satisfies the length check and can satisfy D1.

**Consequence.** D1 and D2 overstate what the learner did. The prompt is a demand characteristic: it names
the intended mechanism before the learner has written anything about it.

### S-09. The "what survived" field forbids the answer "nothing" — HIGH

**Observation.** The label asks "What was right in your first explanation, and still is?"
(`:111`, `:117`), the helper says "One wrong assumption does not make everything wrong. Name what
survives." (`:114`–`:115`, `:120`–`:121`), and the button requires at least 20 characters
(`:244`, `:260`). Check 5 is "Keeps what survived from the first explanation" (`:274`, `:288`).

**Observation.** The protocol treats D3 = 0 as a real outcome, OVER-DISCARD (protocol §5), and says the two
screens are supposed to prevent it.

**Inference.** A learner who believes nothing survived cannot say so. They must write something, and the
prompt tells them that something was right.

**Consequence.** OVER-DISCARD is structurally suppressed. The instrument biases against the outcome it was
built to detect, and compliance can be scored as preservation.

### S-10. The scenarios are not procedurally equivalent — HIGH

**Observation.** Diamond step 4 tells the learner both facts to reconcile: "Build an explanation that
accounts for both facts: graphite is the stable form, and the diamond is still there"
(`reconstruction-diamond.html:107`–`:109`). Engine step 4 says only "Build an explanation that accounts
for the result and for what your old one missed" (`reconstruction.html:100`–`:102`).

**Observation.** The prediction is a number in one screen (`:54`) and a three-way choice in the other
(`reconstruction-diamond.html:51`). Check 2 is weaker in the engine: it accepts any non-empty assumption
with 12 characters (`:269`), while the diamond explicitly excludes a slip (`:283`–`:284`). The diamond
reveal is longer and names the mechanism in ordinary words (`:188`–`:200`); the engine reveal gives a
formula and a bound (`:174`–`:190`).

**Inference.** The diamond prompt hands over more of the answer structure than the engine prompt. The two
rates measure different amounts of support.

**Consequence.** A difference between scenario rates cannot be attributed to the mechanic, and a *lack* of
difference cannot be attributed to transfer. Reporting the scenarios separately is necessary but not
sufficient; the prompts are not the same task.

### S-11. Predicting the exact ceiling is recorded as 0.63 — HIGH

**Observation.** The record prints `state.pred.toFixed(2)` (`reconstruction.html:291`). Node 24.22.0 gives
`(0.625).toFixed(2) === "0.63"`. The reveal treats 0.625 as matched (`:180`–`:185`).

**Inference.** The record shows a prediction above the ceiling, next to a screen that says it matched. A
marker reading only the record sees a contradiction; an analyst reading only the record sees a wrong
prediction.

**Consequence.** Data integrity defect at the exact value the task is about. The same rounding turns 0.805
into 0.81 and 0.615 into 0.61, so any analysis of the recorded number is 2-decimal, not the participant's
answer.

### S-12. The record stores option slugs, not displayed labels — MEDIUM

**Observation.** `Assumption identified: ` + `state.assume` prints `one-reservoir` or `stable-persists`
(`:294`, `:308`). The readable label exists only in the `<option>` (`:86`, `:89`).

**Inference.** The record is not self-describing. A reader needs the source file to know what the learner
chose, and the mapping breaks if options are renamed.

**Consequence.** Auditability and long-term interpretability. The marker sheet asks for the assumption,
but the record gives a code.

### S-13. The control arm has no instrument — HIGH

**Observation.** The protocol requires a control with "the same evidence text, the same response fields
and the same rubric" (`learner-test-protocol.md:321`). The marker packet expects "the control's
information sheet" (`marker-packet.md:16`). The repository contains two prototypes and no control
document, no control record template, and no control evidence text.

**Inference.** The control would be built ad hoc by each facilitator, from the protocol's description.

**Consequence.** The arm comparison is not reproducible, and the control's validity test ("can it reach
the failure condition?") has nothing to test. This is the defect the owner called out as a blocker.

### S-14. "No model is scored against an answer key" is not true — MEDIUM

**Observation.** The note under the record says "No model is scored against an answer key"
(`reconstruction.html:307`, `reconstruction-diamond.html:321`). The protocol gives markers the established
facts (protocol §5) and D7 requires the marker to name the evidence item a claim conflicts with.

**Inference.** The statement is false in the sense that matters: there is no single model answer, but there
is a standard the marker applies.

**Consequence.** Participant-facing honesty. It may also encourage invention, which D7 then penalises.

### S-15. Accessibility and keyboard path are untested and partly risky — MEDIUM

**Observation.** No `aria-live` region exists in either file (search returns no match). Validation uses
`alert()` (`:161`, `:166`, `:241`–`:244`, and the diamond equivalents). Locked sections are not
`aria-hidden` and their inputs are not disabled. Labels are present and associated with fields; body text
is 16px serif on `#faf9f7` with `#666` muted text.

**Inference.** A screen-reader user may not be told that the reveal appeared, because the DOM changes
without a live region. The modal alerts interrupt but do convey text. Locked fields are reachable by
keyboard (S-07).

**Consequence.** The sample can be skewed by disability, and the protocol cannot claim the procedure is
equally followable. I did not test with a screen reader or an automated accessibility tool, so the severity
is provisional.

### S-16. Identity, time and arm are all external to the record — MEDIUM

**Observation.** The record has no participant code, date, duration, arm, prior-knowledge flag, or
facilitator name (`:289`–`:303`, `:303`–`:317`). All appear on the marker sheet (`marker-packet.md:45`–`:55`)
or in the pack's storage rules.

**Inference.** Every linkage is manual. Two participants with the same prediction and similar text produce
indistinguishable records apart from the file name.

**Consequence.** Record-to-sheet mismatches are possible and undetectable after the session.

### S-17. "Screen version" and "scenario" are not stable identifiers — LOW-MEDIUM

**Observation.** The protocol's record list names "Actual ceiling (engine) / the evidence text (diamond)"
(protocol §3), while the software prints `Actual ceiling:` and `Actual:`. The scenario line is prose
(`:290`, `:304`), not a key.

**Inference.** A parser cannot reliably separate scenarios or versions from the record.

**Consequence.** Any later re-analysis is manual, and a schema change is silent.

### S-18. No injection or data-loss risk from user text — INFORMATIONAL

**Observation.** The reveal uses `innerHTML` only with fixed strings and `v.toFixed(2)`
(`:171`–`:190`); learner text is assigned with `textContent` (`:289`–`:303`). No learner text reaches
`innerHTML`.

**Inference.** No script injection from participant input. This part is sound.

---

## 4. Proposed changes — PROPOSED, NOT APPLIED

Nothing below was implemented. Each item is a software or document change that needs the owner's approval,
and none may be applied while the freeze holds.

| # | Proposal | Fixes | Type |
| --- | --- | --- | --- |
| P-01 | Branch step 3 on the prediction: when it matched, ask "What, if anything, in your reasoning was wrong?" and allow "nothing". Never assert a failed assumption the learner did not have | S-01 | software + protocol |
| P-02 | Print the full reveal text in the record as an `Evidence shown:` block, per scenario | S-02 | software |
| P-03 | Print `committedAt`, plus a step log with a monotonic counter, in the record | S-03 | software |
| P-04 | Add `SCREEN_VERSION` and a SHA-256 of the record text; print both at the end | S-04, S-05 | software |
| P-05 | Replace clipboard-only export with a download, keep the clipboard, and report failure in the button text | S-06 | software |
| P-06 | Use the `disabled` attribute on inputs in locked sections; re-enable on unlock | S-07 | software |
| P-07 | Remove the assumption menu, or add "I cannot tell / nothing was wrong" as a non-blocking option | S-08 | software + protocol |
| P-08 | Add an explicit "nothing survived" control; require 20 characters only when text is offered | S-09 | software + protocol |
| P-09 | Make step 4 wording equivalent across scenarios, or record the difference and treat the rates as non-comparable | S-10 | software + protocol |
| P-10 | Print the option label beside the slug, e.g. `one-reservoir — Only the hot reservoir sets the limit` | S-12 | software |
| P-11 | Add code, date, duration, arm placeholder and prior-knowledge flag to the record header | S-16 | software + protocol |
| P-12 | Build the control pack: evidence text, response form, record template, field order | S-13 | document |
| P-13 | Remove "No model is scored against an answer key", or say "no single wording is required" | S-14 | software |
| P-14 | Add `aria-live="polite"` to the result and validation areas; replace alerts with inline text | S-15 | software |
| P-15 | Replace prose scenario lines with `Scenario: engine-v2` / `scenario: diamond-v2` | S-17 | software |

**Consequence of applying any of these now.** Every applied change to a screen invalidates comparison with
records made before it, because no record carries a version (S-04). A change freeze is therefore correct
until a version field exists.

---

## 5. What this review did not do

- It did not open the screens in a browser. The keyboard-focus finding (S-07) is read from CSS and DOM
  structure, and should be confirmed with a real Tab key.
- It did not test with a screen reader or an accessibility checker (S-15).
- It did not measure how often a participant predicts the ceiling. S-01 is a possible path, not a
  measured rate.
- It did not check the scientific claims in either reveal. Those are reviewed elsewhere
  (`reconstruction-science-review.md`, `diamond-scenario-science-review.md`).
- It did not change any prototype file, and it does not recommend changing one before an independent
  reviewer has seen the protocol.

A passing record and a readable screen are not evidence that the study measures learning. The strongest
thing that can be said from this trace is that the screens produce a transcript with a fixed shape, and
that the transcript is missing the fields a reviewer would need to trust it.
