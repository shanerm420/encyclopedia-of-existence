# Ethics and privacy gates — reconstruction study v3

**Status of the study:** frozen. **Authorization:** 12 sessions, 10 screen and 2 control, unchanged. That
authorization is not permission to recruit. This document makes **no legal or ethics compliance claim**; it
records what is present, what is missing, and what would close each gate. A gate is **CLOSED** until
evidence in the repository or from an independent body opens it.

## 1. Gates

| # | Gate | Status | Evidence in the tree | What would close it |
| --- | --- | --- | --- | --- |
| G1 | Ethics basis for adult participation | **CLOSED** | Protocol §9 requires an independent human reviewer, not an ethics body. The pack's ethics line covers minors only (`learner-recruitment-pack.md` §3) | A written decision from a named body for the jurisdiction, with a date, filed with the study |
| G2 | Minors | **CLOSED** | Age floor 18 by default; guardian consent, assent and an ethics check exist on paper (pack §3) | The G1 decision plus a safeguarding process and a named lead |
| G3 | Consent content | **CLOSED** | Forms A, B and C exist; no form version or date (D-35) | Versioned forms, and a check that each participant signed the current text |
| G4 | Withdrawal reaches every copy | **CLOSED** | Protocol:440 and pack:183 delete "the record". Two marker copies exist (`marker-packet.md:15`). Consent forms carry name and pseudonym. Both are outside the retention table | A copy map, a recall instruction to both markers, a deletion check, and a log entry that shows verification |
| G5 | The "not identifiable" claim | **CLOSED** | Protocol:436 still says the data is not identifiable | Remove or qualify the claim (pack:60 already says only "pseudonym"), or show that free text cannot identify |
| G6 | Storage and access control | **CLOSED** | Pack §5 gives file naming and retention; no location, access list, encryption, backup or deletion proof | A storage map, an access list, encryption at rest, a backup rule, and a deletion record |
| G7 | Incident and breach procedure | **CLOSED** | Absent | A named route, a time limit, and a notification rule |
| G8 | Marker fairness and independence | **CLOSED** | Two humans required (protocol:57); arm blind; recognition rule exists | Marker recruitment, a conflict declaration, and a training check on the anchors |
| G9 | Disagreement handling | **CLOSED** | One value per session; third marker decides (protocol:378) | A named third marker and a rule for replacing one |
| G10 | Control condition validity | **CLOSED** | `control-pack.md` exists; never run | One dry run with a stand-in, recorded, showing the sheet gives something to react to |
| G11 | Participant burden | **CLOSED** | Protocol:426 says 20–30 minutes; pack:55 says 15–30 | One stated duration in both documents |
| G12 | Data minimisation | **CLOSED** | Every field is collected; no field-level necessity review exists | A field-by-field justification, and removal of fields not needed for scoring |
| G13 | Pressure or leading language | **CLOSED, with one residual** | Protocol §2 is neutral; no pre-announced error; debrief allows "nothing" | Re-check after any wording change; the residual is the reveal sequence (G13 note) |

## 2. Identifiability

The protocol tells the facilitator to say the data "is not identifiable" (protocol:436). On the evidence in
the tree, that is false as written.

1. **Free text.** The record keeps `why0`, `why1`, `missed` and `survived` verbatim. A participant can name a
   school, a teacher, a town or a personal event without being asked to.
2. **Time.** The record prints `Committed at` and `Finished at` to the second (`reconstruction.html:371`).
   A session at a known institution on a known day, with a known scenario, narrows the set sharply.
3. **Small sample.** Twelve sessions, drawn from one recruitment route. At that size a single unusual
   phrase can identify a person to anyone who arranged the session.
4. **The hash is not the problem.** FNV-1a over the record does not encode identity. It does, however, let
   anyone holding a copy confirm that another copy is the same record, which is useful for integrity and
   unhelpful for a withdrawal that is meant to be complete.
5. **The pseudonym is a key, not anonymity.** The consent form carries the name, the signature and the
   pseudonym on one page. Wherever that page is stored, a name-to-record link exists.

**Accurate description:** pseudonymous, with a separate name key. That is the phrase the pack already uses
(pack:60). The protocol's stronger phrase should be withdrawn or qualified.

## 3. Withdrawal reach

| Copy | Holder | Covered by the retention table? | Can a deletion request reach it? |
| --- | --- | --- | --- |
| Screen record / control transcript | Coordinator | Yes (pack §5) | Yes, if the coordinator still holds it |
| Marker packet, copy 1 | Marker 1 | **No** | **No step exists** |
| Marker packet, copy 2 | Marker 2 | **No** | **No step exists** |
| Consent form (name, signature, pseudonym) | Coordinator | **No** | **No rule exists** |
| Arm key | Coordinator | **No** | Not personal data by itself, but it links a session to an arm |
| Debrief answers | Coordinator | Yes, in the protocol | Yes, if filed with the record |
| Facilitator notes | Facilitator | **No** | **No rule exists** |

A withdrawal therefore deletes one copy out of at least four. The claim "your record is deleted" cannot be
kept without a recall step and a verification line. This is D-14, and it is still open.

## 4. Timestamps, hashes and reidentification

- The timestamp is the strongest quasi-identifier in the record. It is not needed to score D1–D7.
- The hash is a link, not an identifier. It becomes a problem only if a copy circulates after a withdrawal.
- The route (`RECONSTRUCT`, `HELD`, `UNCERTAIN`) plus the prediction plus the scenario is a rare combination
  at n = 12. It should not be printed in any public extract.
- The option label and slug are low risk and are needed for marking.

**Minimisation candidate:** drop the seconds from the stored record, keep the date, and keep the full
timestamp only in the coordinator's session log. That preserves ordering without a precise time fingerprint.
This is a proposal, not a change.

## 5. Storage, access and incidents

Pack §5 specifies a plain-text file per session, a pseudonym in the filename, and destruction after the
write-up is reviewed. It does not specify:

- where the files live, or on whose device;
- who can read the directory;
- whether the files are encrypted at rest or in transit;
- how a backup is handled, and whether a backup survives a deletion;
- what happens if a file is lost, or a device is stolen;
- who is told, and how quickly.

Without those six items there is no security plan, only a file-naming convention. D-16 stays open.

## 6. Marker fairness

The rule that both markers are human is now written (protocol:57). That closes D-13 and nothing more.

- There is no marker recruitment route, no qualification check and no training on the anchors.
- There is no conflict-of-interest declaration beyond "if a marker recognises the writing".
- There is no named third marker, so the disagreement rule cannot fire on the day.
- Two humans who were present at the design can still share the authors' frame. Kappa measures agreement,
  not independence (protocol §9 says so).

## 7. Control validity

`control-pack.md` is a real document: script, two participant sheets, record template, validity checks. It has
never been read by a stand-in and never run. Protocol §6 makes an invalid control block a support claim for
that scenario, so the gate stays closed until one dry run is recorded.

## 8. Burden

The protocol says 20–30 minutes including debrief (protocol:426). The participant sheet says "about fifteen
to thirty minutes" (pack:55). The lower figure is not supported by the protocol. The sheet is
participant-facing, so this audit did not change it; the correction is proposed, not applied.

The response load is four long free-text fields, two short ones and a debrief. That is reasonable for 30
minutes, but it is not trivial, and the record now asks for more text than v2 (the evidence paragraph is
printed, not typed, so the burden there is on the page, not the participant).

## 9. Pressure and leading language

The script is neutral. It does not say the first answer will be wrong, does not call the exercise unclear,
and does not promise that nothing is scored. The debrief allows "nothing" and "none" (protocol §2).

One residual is structural, not verbal: the screen reveals the ceiling or the facts immediately after the
prediction. That is the intervention under test, not social pressure. It does mean a participant cannot
avoid learning the answer before the revision, which is a design limit recorded under D-07, not an ethics
defect.

## 10. Data minimisation

| Field | Needed for scoring? | Note |
| --- | --- | --- |
| Prediction | Yes (gate context) | Keep |
| `why0`, `why1` | Yes (gate, D1–D7) | Keep |
| `missed`, `survived` | Yes (D2, D3) | Keep |
| New prediction, refutation | Yes (D5, D6) | Keep |
| Evidence shown | Yes (D7 audit) | Keep |
| Route, label, slug | Yes (marking) | Keep |
| Exact UTC seconds | **No** | Candidate to drop |
| Scenario | Yes (per-scenario rate) | Keep |
| Debrief answers | No (not scored) | Keep only for the stated validity check; say so |
| Facilitator notes | No (not scored) | Keep, but define the form and the retention |

## 11. What would open the gates

1. **G1:** a written ethics decision from a named body, with the jurisdiction and the date.
2. **G3, G4:** a versioned consent form and a copy map with a recall step and a verification line.
3. **G5:** withdraw "not identifiable"; use "pseudonymous, with a separate name key".
4. **G6, G7:** a storage and access note, and an incident route with a time limit.
5. **G8, G9:** marker recruitment, a conflict form, and a named third marker.
6. **G10:** one recorded dry run of the control pack.
7. **G11:** one duration in both documents.
8. **G12:** a field-by-field necessity note, and a decision on the timestamp.

## 12. What I did not check

- I did not contact an ethics body, a data-protection adviser or a lawyer. No gate here is a legal opinion.
- I did not inspect any storage system, because none is described.
- I did not test a deletion, because no session exists.
- I did not read the consent forms as a participant would; I read them as text.
- I did not verify whether the institution or jurisdiction has a requirement; that is G1 and it is unknown.
