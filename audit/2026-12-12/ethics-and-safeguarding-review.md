# Ethics and safeguarding review — reconstruction study v2

**Status:** AI review of documents only. No participant, session or dataset exists. This is **not** ethics
approval, **not** legal advice and **not** an independent human review. The study is frozen
(`learner-test-protocol.md` §9, §10).

**Jurisdiction:** unknown. The repository names no country, institution or ethics body. **No legal
conclusion is drawn here.** Where a question depends on law, it is marked LEGAL-UNRESOLVED and sent to a
human reviewer.

**Evidence base:** `learner-test-protocol.md` (v2), `learner-recruitment-pack.md` (v2),
`marker-packet.md` (v2), `protocol-revision-plan.md`, `protocol-bias-audit.md`, `OWNERSHIP.md`, plus the
project's governance files. Line numbers were checked against the files on 12 December 2026.

---

## 1. What the documents actually promise

| Promise | Where | What the process can deliver |
| --- | --- | --- |
| "You will not receive a mark, and no result is reported back to you." | protocol `:69` | Yes, if no feedback is given. Consistent with the close at `:95`. |
| Answers are "not identifiable" | protocol `:368` | **No.** Pseudonymous to markers, but the facilitator knows who took part, and free text can identify. See E-03. |
| The record is "deleted on request" after withdrawal | protocol `:372`; pack `:179` | **Partly.** The facilitator's file can be deleted. Copies already given to two markers have no recall rule. See E-04. |
| Names are "never stored with the record … held separately or not at all" | pack `:173` | **Unclear.** "Held separately" has no storage, access or destruction rule. See E-05. |
| Records are kept "until the pilot is written up and the write-up is reviewed, then destroyed" | pack `:176` | **No end point.** No maximum period, no review date, no named person, no destruction check. See E-14. |
| "Two people mark the writing." | pack `:59` | **Not guaranteed.** No document requires markers to be human. See E-07. |
| A minor needs guardian consent, assent and a met ethics basis | protocol `:25`–`:35`; pack `:137` | **Self-certified.** The people running the study decide that the requirements are met. See E-02. |
| Quotes need a separate permission | pack `:94` (adult), §3 B (guardian), §3 C (assent) | **Only for adults.** No separate permission line exists for a minor. See E-11. |

---

## 2. Findings

Severity is about readiness for ethics review, not about whether a law is broken. **Blocks:** ALL = every
recruitment; MINORS = anyone under 18; NONE = fix before the relevant session but not a gate.

| ID | Severity | Finding | Evidence | Class | Blocks |
| --- | --- | --- | --- | --- | --- |
| E-01 | CRITICAL | No ethics approval, legal basis, data controller or jurisdiction is recorded for **adult** participants. The only ethics gate in the documents is the minors' line in pack §3. | protocol `:25`–`:35`; pack `:137` | LEGAL-UNRESOLVED + ETHICAL | ALL |
| E-02 | HIGH | The minors' gate is self-certified. The same team writes the ethics line, runs the session and marks it. No independent approver is named. | pack `:137`; protocol §1 | ETHICAL | MINORS |
| E-03 | HIGH | "Not identifiable" (protocol `:368`) is false as written. The facilitator knows the participant; free-text answers can name a school, place or person; no redaction step exists before records go to markers. | protocol `:368`; pack `:56`, `:173`; marker packet §1 | ETHICAL + LEGAL-UNRESOLVED | ALL |
| E-04 | HIGH | Withdrawal deletes the facilitator's file, but each marker holds a copy (marker packet §1 "one per marker, identical"). No rule recalls, destroys or logs those copies. Deletion after scoring is promised but not achievable across copies. | protocol `:372`; pack `:175`; marker packet §1 | ETHICAL | ALL |
| E-05 | HIGH | Signed consent and guardian forms contain names, signatures, relationship and date. The storage table covers "the record", not the forms. No retention, access or destruction rule exists for the name key either ("held separately or not at all", pack `:173`). | pack §3 A, §3 B; `:173`–`:176` | ETHICAL + LEGAL-UNRESOLVED | ALL |
| E-06 | HIGH | No security or incident plan. No document in `research/architecture/` mentions encryption, access control, storage location, backup, breach or incident handling. Records are plain text files. | search of `research/architecture/`; pack `:171`–`:172` | ETHICAL + LEGAL-UNRESOLVED | ALL |
| E-07 | HIGH | The information sheet says "Two people mark the writing" (pack `:59`). Nothing requires the two markers to be human, and the project uses AI agents as workers. If two instances of one model mark, the statement is false and the two scores are not independent. | pack `:59`; protocol `:56`; OWNERSHIP ledger | ETHICAL | ALL |
| E-08 | HIGH | No safeguarding or distress procedure. The script allows stopping, but there is no step for a participant who becomes upset, no referral route, no named safeguarding lead, and no rule for a disclosure by a minor. | protocol `:69`–`:95` | ETHICAL | MINORS |
| E-09 | MEDIUM | No age verification. The screening questions ask about exposure, not age; the consent forms carry no date of birth and no identifier check. | pack §1 screening, §3 A, §3 B | ETHICAL | MINORS |
| E-10 | MEDIUM | Facilitator qualifications are unspecified. The only restriction is that the facilitator is not the participant's parent, guardian or teacher. No training, no second adult, no background check, no supervision. | protocol §1 | ETHICAL + LEGAL-UNRESOLVED | MINORS |
| E-11 | MEDIUM | Quotation permission exists for adults (`:94`) but not for minors. The guardian form says quotes need a separate permission; no such line exists on the guardian or assent form. | pack `:94`, §3 B, §3 C | ETHICAL | MINORS |
| E-12 | MEDIUM | The information sheet and consent forms name no researcher, institution, contact, complaints route or data-protection contact. A participant has no way to ask a question or complain. | pack `:45`–`:66`, `:73`–`:140` | LEGAL-UNRESOLVED + ETHICAL | ALL |
| E-13 | MEDIUM | "Stop" and "withdraw" are not defined. Stopping keeps the record unless the participant asks for deletion; withdrawal deletes it. A participant who stops may not know that deletion needs a request, or by when. | pack §2 "Stopping"; `:178`–`:179`; protocol `:372` | ETHICAL | ALL |
| E-14 | MEDIUM | Retention has no maximum period, no review date and no named owner. "Until written up and reviewed" can mean indefinitely, and no destruction is verified. | pack `:176` | ETHICAL + LEGAL-UNRESOLVED | ALL |
| E-15 | LOW | No policy on payment, expenses or inducement. A payment could coerce participation; none is mentioned either way. | absent from pack §2, §3 | ETHICAL | NONE |
| E-16 | LOW | Consent forms carry no version number or date of the form. A participant could sign an older text than the one on file. | pack `:73`–`:140` | ETHICAL | NONE |

### The two findings that matter most

**E-01.** The design has a minors' ethics gate but no adults' gate. Protocol §9 requires an independent
human reviewer for the *instrument*, not an ethics approval for *participants*. Those are different. Until
the applicable requirements are written down, no adult can be enrolled without the team deciding for itself
that none apply.

**E-07.** The claim "two people mark the writing" is participant-facing and factual. If markers are AI
agents, the claim is false, and the design's own rule that agents in this project cannot be participants
(protocol §1) has no matching rule for markers. Independence between two agents of the same model is not
established by kappa.

---

## 3. Data lifecycle gaps

| Stage | What exists | What is missing |
| --- | --- | --- |
| Collection | Typed answers, prediction, seven scored fields, debrief answers; no audio or video | Field-level justification; a rule against collecting identifying detail in free text |
| Identifiers | Pseudonym on the record; name on consent forms | Rule for the name key: where, who, how long, when destroyed |
| Access | "Two markers and the facilitator" (pack `:174`–`:175`) | Access list by role, least-privilege rule, log of who opened what |
| Transfer | Record "copied out" by hand (protocol §7) | Method, encryption, and whether email or a shared drive is used |
| Storage | One plain text file per session (pack `:171`–`:172`) | Device, location, encryption at rest, backup, retention of backups |
| Deletion | File deleted and logged (pack `:176`–`:179`) | Deletion of marker copies, consent forms, name key and backups; verification |
| Incident | None | Definition, reporting route, containment, participant notification, log |

**Not a finding, but worth stating:** data minimisation is otherwise reasonable. The study does not record
audio, video, location or health data, and it separates quotation consent from participation.

---

## 4. Minors: what would have to be true

The documents allow 14–17-year-olds if three conditions hold: guardian consent, assent, and a met ethics
basis. Each has a gap.

1. **Guardian consent** is a signature on a form with no contact details, no copy-for-guardian rule, and no
   statement of who to contact with a concern.
2. **Assent** is a signature, but the assent form does not mention quotation, deletion or who will see the
   answers.
3. **Ethics basis** is a blank line to be filled by the team (`pack :137`). There is no independent
   approval, no named committee, no reference number and no expiry.
4. **Safeguarding** has no procedure at all: no named lead, no second adult, no disclosure route, no
   distress protocol. A study that asks a young person to write down a wrong belief and then confronts it
   with evidence can produce embarrassment or distress; the documents have no response to that.
5. **Power** is only partly addressed. A teacher of the participant is excluded, but a teacher at the same
   school, a youth-group leader or a family friend is not. For a minor, that is the relationship that
   matters most.

**Conclusion for minors:** not ready for ethics review on the current documents. The gate exists on paper
and is self-certified in practice.

---

## 5. Questions a human ethics reviewer must answer

**Blocking all recruitment (adults included)**

1. Which jurisdiction and which ethics requirements apply to this study, and who has confirmed that?
2. Is ethics review required for a study with no institution, no funding and no identifiable data? If it is
   not, what written basis records that decision?
3. Who is the data controller, and what is the lawful basis for holding signed consent forms and
   pseudonymised records?
4. What is the maximum retention period, who owns destruction, and how is destruction verified across the
   facilitator's file, both marker copies, the name key and any backups?
5. What security measures are required for plain-text records and signed forms, and what is the breach
   procedure?
6. Can the claim "not identifiable" be defended for free-text answers, or must the wording change and a
   redaction step be added?
7. Must markers be human? If AI markers are permitted, what must participants be told, and how is marker
   independence established?
8. What contact, complaints and withdrawal route must participants be given, and by when can they withdraw
   after marking?

**Blocking minors only**

9. Which body approves research with 14–17-year-olds, and what is the approval reference?
10. What safeguarding policy applies: named lead, second adult, disclosure route, distress protocol, and
    background checks for anyone working with minors?
11. Is guardian consent sufficient, or is the minor's school or another gatekeeper also required?
12. How is age verified, and what happens if a participant's age is uncertain or misstated?
13. Who can give permission for quotation of a minor's words, and on what form?

---

## 6. What this review did not do

- It did not contact an ethics body, a lawyer or a participant.
- It did not read any jurisdiction's statute. No legal conclusion is drawn.
- It did not test whether the information sheet is understood. That needs a reader, not a review.
- It did not verify the study's science. That belongs to the scenario review.
- It did not resolve any question by guessing what the author meant. Where the documents are silent, the
  finding says "absent".

**Bottom line:** the study is not ready for ethics review. It is not because the design is careless; the
consent and minimisation work is better than average for a pilot. It is because the ethics gate covers
minors only, the data-protection layer is absent, and several participant-facing promises cannot be kept by
the process as written.
