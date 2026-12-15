# Verification and mutation tests

**Scope.** The automated consistency tooling for the three study documents, and the question the owner
asked: do the tests detect meaningful defects, or only matching strings?

**Environment.** Linux workspace, Python 3.12.3, Node 24.22.0, repository at commit `49e4e8d` with all
study files untracked. No network. Commands were run from the repository root.

**Headline.** The canonical checker **fails on the unmutated documents** (38/40, exit 1), and the
canonical mutation runner **stops at its control step before testing a single mutation** (0 of 20
attempted). Both failures are defects in the tests, not in the documents. A second, normalisation-aware
harness was written; it passes 32/32 on the same documents and catches 11/11 new mutations.

**What this does not mean.** A passing checker says the documents contain the expected phrases. It says
nothing about whether the study is sound, whether the screens behave as described, or whether a learner
reconstructs anything. Section 7 lists the classes no text check can see.

---

## 1. Canonical checker

**Command.**

```
python3 audit/2026-12-12/tools/check_invariants.py research/architecture
```

**Result.** `38/40 invariants hold`, exit code **1**.

```
FAIL protocol never pools
FAIL minimum is 5 screen participants
...
38/40 invariants hold
exit=1
```

### 1.1 Why it fails, and why the documents are not at fault

| # | Check | What the check looks for | What the file contains | Verdict |
| --- | --- | --- | --- | --- |
| F1 | `protocol never pools` | the literal string `The two are never added` | `learner-test-protocol.md:298`–`:299`: "…their own denominator. The two" / "are never added." | False failure. The phrase is present, wrapped at a line break |
| F2 | `minimum is 5 screen participants` | `Fewer than 5` in the protocol **and** lowercase `fewer than 5` in the packet | packet `:87`: "**Fewer than 5** screen participants" — capital F | False failure. Case-sensitive match where case carries no meaning |

Both checks are logically satisfied by the documents. The checker is not. A reader who trusts the exit
code would conclude that v2 contradicts itself on pooling and on the minimum sample, which it does not.

### 1.2 A third defect: the check cannot tell a claim from a quotation

The check `v1 false claim absent` looks for `no score you can fail` anywhere in the three files. It
**passes** today only because `learner-recruitment-pack.md:10` quotes the removed v1 line as provenance,
wrapped as "…said \"there is no" / "score you can fail\"". The raw text therefore does not contain the
phrase, and the check passes.

Normalise whitespace, as the extended harness does, and the same check fails — on a legitimate quotation of
a line that was deliberately removed. The check has no model of speaker, quotation or section. Its current
pass is an accident of line wrapping.

**Consequence.** The checker cannot distinguish "the document asserts X" from "the document reports that X
was removed". Fixing F1 and F2 without fixing this would make the suite fail on a correct document.

---

## 2. Canonical mutation runner

**Command.**

```
python3 audit/2026-12-12/tools/run_mutations.py
```

**Result.**

```
CONTROL unmutated copy: exit 1 (expected 0)
[... the 38/40 list ...]
exit=1
```

No mutation line is printed. The runner copies the documents, checks the unmutated copy, sees exit 1, and
returns before the mutation loop.

**Therefore: 0 of 20 mutations were attempted.** This is not "20/20 caught" and not "20 missed". The
existing suite has no mutation evidence at all. Any claim that the canonical runner protects the documents
is unsupported.

---

## 3. What the canonical checker actually verifies

It is 40 boolean expressions over raw text: phrase presence, phrase absence, and three regular
expressions for `D1`–`D7` rows. It does not parse tables, compare relations, read numbers, or open the
prototypes.

Concrete documents that would pass, or fail, for the wrong reason:

| Case | What the text says | What the checker does | Why it is wrong |
| --- | --- | --- | --- |
| Negation | "D7 ≥ 2 is **not** required" | passes the `D7 ≥ 2` check | the claim is the opposite of the invariant |
| Defect list | a file listing all 40 phrases as "defects found" | passes most checks | presence is not meaning |
| Coordinated error | all three files say 14 sessions and 6 + 1 per scenario | passes the agreement checks; only the literal `12` strings fail | consistency is not correctness |
| Quotation | the pack quotes the removed v1 phrase | passes only because of a line break (F3) | speaker and section are not modelled |
| Missing arithmetic | "12 sessions, 5 screen + 1 control per scenario" with no total | passes | `5 + 5 + 1 + 1 = 12` is never computed |
| UI defect | screen tells a correct learner they were wrong | passes | the checker never reads `prototype/` |
| Blank document | a file containing only the 40 phrases in a code block | passes | a fence would not even be skipped; the checker has no fence model |

**Inference.** The suite is a spelling test for one revision of one set of documents. It is useful as a
regression guard against accidental rewording; it is not evidence that the documents are consistent in
meaning, and it cannot detect the defects that matter most.

---

## 4. Extended harness

**File.** `audit/2026-12-12/tools/run_mutations_extended.py` (new; the canonical tools were not edited).

**Design.**

1. Normalise whitespace before matching, so a phrase wrapped by Markdown still matches (fixes F1).
2. Use case-insensitive matching where case carries no meaning (fixes F2).
3. Scope participant-facing checks to the script and information-sheet sections, so a quotation in a
   version note is not read as a claim (fixes F3).
4. Add 11 mutations aimed at defects the canonical runner does not cover.
5. Add two robustness controls that **must not** be reported as defects: a pure line-wrap change and a
   pure case change.

**Command.**

```
python3 audit/2026-12-12/tools/run_mutations_extended.py
```

**Result.** `BASE 32/32 invariants hold`; `11/11 new mutations caught`; `2/2 robustness controls pass`;
exit code **0**.

```
BASE 32/32 invariants hold (expected 32/32)
CAUGHT X01 rate relabelled confirmatory  [exploratory label]  failed: rate labelled exploratory
CAUGHT X02 packet calls it a full trial  [pilot labelling]  failed: packet labels the pilot
CAUGHT X03 arm rule replaced  [recorded arm draw]  failed: arm drawn for each of six positions
CAUGHT X04 packet evidence becomes a summary  [verbatim evidence]  failed: packet requires verbatim evidence
CAUGHT X05 packet minimum 5 -> 4  [NO RATE boundary]  failed: minimum 5 in packet
CAUGHT X06 packet pass rule drops D7  [D7 in the pass rule]  failed: D7 in packet pass rule
CAUGHT X07 protocol D1 threshold 2 -> 1  [D1 threshold]  failed: D1 threshold 2 in protocol pass rule
CAUGHT X08 guardian non-coaching weakened  [guardian non-coaching]  failed: guardian non-coaching condition
CAUGHT X09 record block loses What survived  [record field list]  failed: record block contains What survived
CAUGHT X10 packet gains a pooled-rate sentence  [no pooling]  failed: no pooled-rate sentence anywhere
CAUGHT X11 screen-version requirement removed  [LEGACY-INSTRUMENT versioning]  failed: screen version required (protocol)

PASS   C1 phrase wrapped across a line  (32/32 hold; must hold)
PASS   C2 phrase lower-cased  (32/32 hold; must hold)

11/11 new mutations caught; 2/2 robustness controls pass
exit=0
```

**What the mutations are.**

| ID | Mutation | Defect it plants |
| --- | --- | --- |
| X01 | "exploratory only" → "confirmatory only" | the study claims a result it cannot support |
| X02 | packet "is a pilot" → "is a full trial" | the marker is told to over-read the sample |
| X03 | arm draw replaced by assignment to the first position | allocation becomes predictable and unrecorded |
| X04 | packet evidence "printed verbatim" → "a summary" | the marker no longer sees what the learner saw |
| X05 | packet minimum 5 → 4 | NO RATE boundary silently relaxed in the marker's rules |
| X06 | packet pass rule drops D7 | evidence consistency disappears from marking only |
| X07 | protocol D1 ≥ 2 → D1 ≥ 1 | the primary outcome is weakened in one place |
| X08 | guardian "not to help" → "not to give the answers" | non-coaching condition weakened |
| X09 | record list loses "What survived" | D3's only input disappears |
| X10 | packet gains "may be combined into one rate" | pooling reintroduced in the marker's instructions |
| X11 | screen-version requirement removed | legacy records become unidentifiable |

**What the extended run shows.** A checker that normalises text and scopes its claims detects these
eleven defects. Three of them (X04, X05, X10) exist only in the marker packet and would be invisible to a
protocol-only check.

**What it still does not show.** That the documents are right. The invariants were written by the same
person who wrote the mutations, and both were written after reading the documents. This is a test of the
test, not an independent review.

---

## 5. Mutation results, side by side

| Suite | Base result | Mutations attempted | Caught | Verdict |
| --- | --- | --- | --- | --- |
| `check_invariants.py` | 38/40, exit 1 | — | — | fails its own control |
| `run_mutations.py` | control exit 1 | **0/20** | not measurable | aborts before the loop |
| `run_mutations_extended.py` | 32/32, exit 0 | 11 | **11/11** | detects the 11 planted defects |

---

## 6. Recommended repair — PROPOSED, NOT APPLIED

The canonical tools were not edited. If the owner authorises a repair, the smallest correct change is:

1. Normalise whitespace and case before every phrase match.
2. Scope each check to the section or speaker it is about, and exclude quotations.
3. Add an arithmetic check: `screen + control` per scenario equals the total in §7 and §10.
4. Make the runner execute the control and the mutations in one pass, and fail loudly if the control
   fails; a control failure must block all mutation results.
5. Add a positive control document that must pass, and a nonsense document that must fail.

Until then, the canonical green result should not be quoted as evidence that the documents are consistent.

---

## 7. What no text check can detect

| Class | Example from this study | Why text checks cannot see it |
| --- | --- | --- |
| Semantic contradiction | A screen tells a correct learner their number was too high (S-01) | the checker does not read the prototypes or branch on values |
| Forced response | "What survived" requires 20 characters, so "nothing" cannot be recorded (S-09) | the defect is in a length rule, not a phrase |
| Record integrity | no timestamp, version or hash in the record (S-03, S-04, S-05) | the record is generated at run time |
| Marker judgement | two markers score D7 differently | requires two people and a script |
| Sampling and inference | 5 per scenario cannot estimate a rate | requires data and statistics |
| Consent validity | whether a guardian understood the form | requires the person, not the text |
| Tampering | a record edited after the session | requires a signature or a trusted store |
| Behaviour | whether a participant reads the reveal or clicks through | requires observation |

**A pass is not evidence of scientific validity.** The suite can show that a phrase was deleted. It cannot
show that the study measures reconstruction, that the control is fair, or that a marker's score is right.

---

## 8. Statement of limits

- Two of the three suites are new work written for this audit, by the same agent. They test the study
  documents against each other; they are not an independent review.
- The mutation set is not exhaustive. It covers the eleven defects named in the assignment plus two
  robustness controls, not every way the documents could be wrong.
- The canonical checker's two failures were not repaired, because the assignment forbids editing it.

---

## Appendix — post-audit repair (coordinator)

**Added after this report was written. The findings above are unchanged and stand as the audit record.**

After the six workstreams returned, the coordinator repaired the two canonical tools and re-ran them. No
study document was changed to make a test pass.

**Checker (`check_invariants.py`).** Phrase matches now run on a whitespace-flattened copy, so a line wrap
is not a failure. The two neutrality checks are scoped to the session script and the information sheet,
because the pack quotes the removed v1 phrases on purpose. The D7 check now requires the definition row,
not any row containing `D7`. The minimum-sample check also requires that `fewer than 3` is absent. The NO
RATE check requires the bold form in the protocol.

**Runner (`run_mutations.py`).** One mutation targeted a phrase split across a line break; it now targets a
single-line phrase. One threshold mutation occurs twice; it is now applied to both.

**Actual results after repair.**

```
check_invariants.py research/architecture   40/40 invariants hold   exit 0
run_mutations.py                            20/20 mutations caught  exit 0
run_mutations_extended.py                   11/11 caught, 2/2 controls pass, exit 0
```

**What the repair does not change.** The checker still matches phrases. It cannot see D-01 (a false premise
in a branch), D-05 (a 20-character rule), D-06 (a record that omits evidence), or any semantic defect. A
green suite is evidence that named phrases are present or absent. It is not evidence that the study
measures reconstruction.
- No participant, marker or browser was involved. Every result above is a text operation.
