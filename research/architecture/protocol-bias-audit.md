# Protocol bias audit — `learner-test-protocol.md`

**Auditor:** protocol-bias-audit agent. I did not write the protocol, the screens, or the rubric.
**Target:** `research/architecture/learner-test-protocol.md`, read in full.
**Cross-read for conflicts only:** `prototype/reconstruction.html`, `prototype/reconstruction-diamond.html`,
`marker-packet.md`, `learner-recruitment-pack.md`, `investigative-method-specification.md` §8.
**Not done:** no session was run, no participant exists, and I did not check the science.

---

## 1. Verdict in one paragraph

**NOT FIT to run in its current form.** Four independent blockers, each fixable in under an hour:
the facilitator script makes a false statement about scoring, the protocol states a factual error about
the screens that changes how D3 is scored, the pre-registered pass condition contradicts §5, and the
protocol admits 14–17-year-olds with no guardian consent. Separately, the rubric will pass a confident
fabricated mechanism, which is the defect most likely to produce a wrongly positive result.

---

## 2. Facilitator script audit

Every quoted line is from §2. Verdicts: **NEUTRAL**, **MILDLY LEADING**, **LEADING**, **FALSE**.

| # | Exact line | Verdict | Reason |
| --- | --- | --- | --- |
| 1 | "This is not a test of you, and there is no score you can fail." | **FALSE** | The participant *is* scored: gate plus six dimensions 0–3, and a pass condition in §6. The second clause is untrue and invites low effort. |
| 2 | "I am testing whether the exercise is clear." | **MILDLY LEADING** | Tells the participant the *exercise* is on trial. It licenses them to blame the screen, which is exactly what D1/D2 must distinguish from a model failure. |
| 3 | "You will see a question about [a heat engine / a diamond in a drawer]." | **NEUTRAL** | Names the topic and nothing more. |
| 4 | "Then you will see a result that may not match what you expected." | **LEADING** | Pre-announces the mismatch before the participant has predicted anything. This is the single most leading line in the script. It removes the surprise the whole mechanic depends on. |
| 5 | "The screen will ask you what went wrong and what you now think." | **LEADING** | Presupposes that something went wrong. A participant who predicts 0.625 correctly is told they were wrong. |
| 6 | "Being wrong at the start is the normal case and is useful to me." | **MILDLY LEADING** | Normalises error immediately after line 4. Together, 4 and 6 make "you will be wrong" the expected script. |
| 7 | "Do what you think the screen is asking." | **NEUTRAL** | Correct refusal to help. |
| 8 | Debrief: "what in your first explanation is still true?" | **LEADING**, and it contaminates its own check | It presupposes that something is still true, which is the answer shape D3 rewards. §5 says the overcorrection test is scored partly from this answer, so the only cross-check on overcorrection is produced by a question that gives the answer away. |

**Line references for the table above:** #1 `:54–55`, #2 `:54`, #3 `:59`, #4 `:60`, #5 `:60–61`,
#6 `:63`, #7 `:67`, #8 `:73–74`. Verified by grep against the file, not by memory.

**The single most leading line: #4**, "a result that may not match what you expected" (`:60`). It is also
the cheapest to fix.

**Duplication:** `learner-recruitment-pack.md` §2 reproduces #1, #4 and #5 almost verbatim, so changing
the protocol alone leaves the leading lines in the material a participant actually hears. **Both documents
must change together.**

---

## 3. Rubric audit

### 3.1 Does it reward vocabulary?

**No, with one exception.** D1–D6 are written as reasoning tests, not word tests. No anchor requires
"nucleation", "interface", "both reservoirs" or "free energy". D4's anchor is *"Names a new mechanism — a
process or entity doing work — that the old explanation lacked"*, which is functional.

**The exception is D3.** Anchor 2 reads "Keeps the part that remains true (see §5 for each scenario)", and
§5 supplies the expected content as sentences: *"The hot reservoir still matters"*, *"Graphite is still the
thermodynamically stable form"*. A marker holding those sentences will accept a paraphrase that matches
them and may mark down a correct but differently-worded survivor. **Proposed replacement for D3 anchor 2:**
"Keeps a claim from the original that is still true, whether or not it is phrased as the note in §5; quote
the learner's clause." Anchor 3 already requires the learner's own wording, which is the right model.

### 3.2 The serious defect: novelty without truth

**Nothing in the rubric asks whether the new mechanism is consistent with the evidence, or even possible.**
D4 rewards *newness*. D2 rewards *connecting to the evidence*, but anchor 2 only asks that the learner "says
what the assumption could not account for, as a specific case" — which a restatement of the revealed
numbers satisfies.

**A script that passes the primary outcome with a fabricated mechanism:**

| Field | Text | Score |
| --- | --- | --- |
| Original | "0.8, because a hot source can drive an engine hard." | — |
| Diagnosis | "I assumed the source temperature alone sets how much work comes out, so I ignored what the exhaust does." | D1 **2** — an assumption, in own words |
| Why it failed | "It could not account for the drop when the sink is at 300 K, which is a specific case." | D2 **2** — names a specific case |
| Revised | "Efficiency is limited by a pressure debt that builds in the piston seals; the debt grows as the sink warms, so less work leaves the shaft." | D4 **2** — names a new mechanism the old one lacked |
| Survived | "The source temperature still matters." | D3 **2** |
| New prediction | "Cooling the seals raises efficiency with the same reservoirs." | D5 **2** |
| Refutation | "If cooling the seals changed nothing, the debt idea is wrong." | D6 **2** |

The gate returns RECONSTRUCT, and D1, D2, D4 ≥ 2 with no dimension at 0. **It passes §6.** The mechanism is
invented, it contradicts the established ceiling in §5, and no anchor notices.

**This is the defect most likely to produce a false positive**, because a confident learner who invents an
explanation is scored higher than a cautious learner who admits the evidence does not settle it.

### 3.3 Cross-document conflict

The protocol defines **D3 as "Preservation of what remains true"** (a part of the old model).
`marker-packet.md` defines **D3 as "Preservation of relevant evidence"**. Those are different constructs:
one is about the learner's continuity, the other about the evidence base. A marker using the packet and a
marker using the protocol can both be following instructions and still disagree, and §4 of the protocol
would then read that as an ambiguous anchor rather than a document conflict.

---

## 4. Pass condition: two contradictions

**4.1 Overcorrection is both excluded and fatal** (`:236`). §5 says a script scoring 0 on D3 while passing the gate
is *"a successful reconstruction with an overcorrection — a result worth reporting separately"*. §6 excludes
it from the primary outcome ("No dimension scores 0") **and** counts two or more such cases as a reason the
mechanic is not supported. One event cannot be excluded from the numerator, reported as a success, and used
as a killing condition without double counting.

**4.2 Two scenarios are pooled into one rate.** §6 says the mechanic is supported if *"at least 3 of 5
participants reach that outcome"* across both scenarios. Three of five could be three of three on the engine
and nought of two on the diamond. **A pooled rate across two different tasks is not the rate of anything.**
§7's "at least two per scenario" makes this worse, not better: with five people it guarantees a splintered
sample in which neither scenario can be assessed.

**4.3 The control cannot do its job.** §7 gives the control *"the same prompts as plain text, with no screen
and no failure reveal"*. With no reveal there is no surprise, no evidence, and nothing to reconstruct from,
so the control cannot reach the outcome, and §6's rule ("if the control reaches the outcome, the mechanic is
not supported") can never fire. **A control that cannot pass is not a control.** It must receive the same
evidence text, without the six-step framing.

---

## 5. Order, counterbalancing, retention

**Order.** The protocol avoids the order effect by never running both scenarios with one person ("do not run
both with the same person in one sitting"). **That is stronger than counterbalancing and needs no change** —
but it is incompatible with pooling, which is why §4.2 matters.

**Retention of failures.** §7 says "Save the record verbatim"; §8's sheet has no outcome for an abandoned
session; and the consent wording allows withdrawal *"up to the point of scoring"*, which deletes exactly the
failures the study is supposed to keep. The requirement is stated in spirit and not implemented in the
instrument. `learner-recruitment-pack.md` has the table the protocol lacks; the protocol should point to it
rather than duplicate it.

**Consent and minors — blocking.** §1 admits "anyone aged 14 or over". Neither this protocol nor the
recruitment pack mentions parental or guardian consent, or assent procedures for a minor. **A 14-year-old
cannot be enrolled under this document as written.**

---

## 6. Factual errors about the screens (they change scoring)

| # | Protocol says | Reality (checked in the files) | Consequence |
| --- | --- | --- | --- |
| 1 | §3 `:107`: "The current screens do **not** have a field for *what survived*" | Both screens have `<textarea id="survived">`, require ≥ 20 characters, emit a check `Keeps what survived from the first explanation`, and write `What survived:` into the record | The protocol instructs markers to score D3 from `why1` and the debrief when the field exists. **The instruction is wrong and the fallback is leading (§2 #8).** |
| 2 | §3 record list omits "What survived" | The record contains it | Markers would not look for it |
| 3 | §8 sheet `:304`: "passed __ of 6" | Both screens now run **7** checks | Every sheet records an impossible number |
| 4 | §3 lists "word overlap, and longest copied run" | The copied-run guard now covers `why1`, `missed` and `survived` | The recorded number is the maximum across three fields, not the revision alone |
| 5 | §1: "The facilitator must not be one of the markers" vs §7 `:288`: "One marker … every score in a first run is one person's judgement" | §4 requires two markers for kappa | The staffing requirement is stated twice, differently |

`learner-recruitment-pack.md` already flags error 1 in its own version note, which means the error is being
carried in two documents and fixed in neither.

---

## 7. The five changes I recommend

1. **Delete the false claim.** "This is not a test of you, and there is no score you can fail." →
   "Your answers will be marked by two people who will not know who you are. There is no mark you are
   given, and no result is reported back to you."
2. **Remove the pre-announcement.** "Then you will see a result that may not match what you expected. The
   screen will ask you what went wrong and what you now think." → "Then you will see the result. Follow what
   the screen asks you next."
3. **Fix §3.** "The current screens do **not** have a field for *what survived*" → "Both screens have a
   *what survived* field, and the record contains it. Score D3 from that field. If a session uses an older
   version without it, record which version and score D3 from `why1` and the debrief."
4. **Repair the pass condition.** Replace "No dimension scores 0" with "D3 ≥ 1, and D5 and D6 ≥ 1", and
   report overcorrection (D3 = 0) as its own outcome rather than as a kill condition. Report the two
   scenarios separately; never pool them.
5. **Add D7, consistency with the evidence, scored 0–3,** with anchor 0 "the new mechanism contradicts the
   evidence the learner was shown" and anchor 2 "the new mechanism is compatible with all the evidence shown
   and with nothing it would require the learner to disbelieve". Include D7 in the pass condition.

**Also required, outside my five:** guardian consent for participants under 18; a control arm that receives
the evidence text; and one definition of D3 shared by this protocol and the marker packet.

---

## 8. What this audit cannot do

It cannot tell whether the fixed protocol would work. It cannot judge the science, and it did not test the
screens. **A protocol that passes this audit is still a protocol written by the people who wrote the
answers** — the bias named in §7 of the protocol survives every change above, and only an outside author can remove it.

---

## Appendix — appended errata (coordinator, after the audit)

**Added on the repository owner's instruction. The audit above is unchanged; nothing is erased.**

**E1. The closing list omits the control-arm blocker.** §1 names four blockers, and §4.3 names the control
arm as one of them. §7's numbered list of five changes does not include the control arm; it appears only in
the "also required, outside my five" paragraph. **The omission is an internal inconsistency in this
audit.** It is not a finding that the control arm is optional. The control-arm defect stands, and it is
blocker B5 in `protocol-revision-plan.md`.

**E2. "Four blockers" undercounts the audit's own findings.** §1 counts four, and §3.2 calls the
fabricated-mechanism defect "the defect most likely to produce a false positive" while placing it outside
the count. With that defect included, the audit establishes five substantive blockers, which is the count
`protocol-revision-plan.md` uses.

**E3. What this appendix does not do.** It does not re-audit v2, and it does not make the audit
independent of the authors. That remains the limitation in §8.
