# Human review brief

**For:** the independent reviewer
**Study state:** frozen. No session will run until you finish.
**What you are not being asked to do:** approve ethics, approve recruitment, or run a participant.

---

## What you are reviewing

Three documents and two screens:

- `research/architecture/learner-test-protocol.md` (v2)
- `research/architecture/learner-recruitment-pack.md` (v2)
- `research/architecture/marker-packet.md` (v2)
- `prototype/reconstruction.html`
- `prototype/reconstruction-diamond.html`

Supporting: `research/architecture/protocol-revision-plan.md` (change log),
`research/architecture/protocol-bias-audit.md` (the earlier audit and its errata),
`research/architecture/investigative-method-specification.md` §8 (expected explanations), and
`research/encyclopedia/claim-register.md`.

**The audit you are holding is AI work, not independent review.** Six agents in this project wrote it. It is
useful as a map of defects. It is not a substitute for you, and it does not satisfy the protocol's own §9.

---

## First 40 minutes: five checks you can run yourself

Do these before reading any audit file. They are the fastest way to see whether the instrument is the one
the protocol describes.

1. **Engine, three predictions.** Open `prototype/reconstruction.html`. Enter 0.75, then 0.50, then 0.625,
   each on a fresh load. At step 3, read the first sentence. Write down what it says for each.
   *Question: does the screen tell a correct predictor that they were wrong?*
2. **Diamond, a correct prediction.** Open `reconstruction-diamond.html`. Predict graphite. At step 3, read
   the first sentence.
   *Question: is a failed assumption still asserted?*
3. **The survival field.** At step 4 on either screen, type "Nothing survived" and continue.
   *Question: can a learner record that nothing was right?*
4. **The record.** Complete step 6 and read the record text. List what it does **not** contain.
   *Question: can a marker check D7 against the evidence the learner saw?*
5. **Screen text against protocol §2 and §3.** Read the screen's diagnosis copy, field labels and alerts
   beside the protocol's script and record list.
   *Question: which sentences in the screen would a participant hear as "you were wrong"?*

If check 1 or 3 produces a defect, stop and report it. It blocks the study regardless of the rest.

---

## Then, in this order

1. **Protocol §4–§6.** The seven anchors, the gate, the pass rule. Read cases R02 and R17 in
   `audit/2026-12-12/rubric-adversarial-tests.md`. R02 is accurate uncertainty that cannot pass. R17 is a
   false claim kept as "what survived" that does pass. Decide whether either is acceptable to you.
2. **D7.** Is it measuring whether the revision is *supported*, or whether the learner sounds *calibrated*?
   The audit's R01 and R22 are the same mechanism, confident and hedged. One fails, one passes.
3. **The marker packet.** Read §2 and §4. Ask whether two competent markers could score the same transcript
   the same way, and what happens to a disputed session's contribution to 3-of-5.
4. **The control arm.** Read protocol §6–§7. There is no control pack. Decide what the control must contain
   before it can test anything.
5. **Consent and retention.** Read pack §2, §3 and §5. Check the promises against the process: deletion,
   non-identifiability, and the two marker copies.

---

## Five questions only you can answer

1. Does the screen's forced diagnosis invalidate the reconstruction construct, or can it be repaired without
   changing what the study measures?
2. Is D7 measuring evidence support, or only calibration? If only calibration, what should it measure?
3. Is "nothing survived" a valid outcome that the instrument must record, or an edge case?
4. What must participants be told about who or what marks their writing?
5. Does the diamond evidence overstate a contested mechanism, and should the learner see its status?

---

## What not to trust

- **The audit's scores.** They are hypothetical applications of the anchors by an AI. No learner exists.
- **The two science reviews.** They describe earlier versions of the screens. No current review covers
  either screen.
- **`README.md`.** It says `research/` is empty. It holds 57 files.
- **Any claim of a passing check before today.** The invariant checker and the mutation runner were both
  defective at the start of this audit. They were repaired and re-run; the original failure is recorded in
  `verification-and-mutation-tests.md` §6.
- **The word "blind".** The marker packet withholds the documents that state the expected answer. The
  diamond evidence itself states the expected mechanism.

---

## What to return

1. A list of required changes, each with `file:line` and the smallest wording or behaviour change that
   would satisfy you.
2. A yes/no on whether the study may proceed to ethics review.
3. A note of anything you could not check, and why.

Do not edit the frozen files. Do not run a participant. Your review is the next gate, not a repair pass.
