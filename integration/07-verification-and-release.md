# 07. Verification, sources, review and release status

**Depends on:** every other document in `integration/`; `audit/2026-12-12/closure/`.
**Feeds:** `08-completion.md`.

**Standing rule:** every test in this document was run by the implementing agent, on the implementing agent's
own code. None of it is independent validation. Independent validation needs a named person who did not write
the code, and no such person has run anything here.

---

## 1. The baseline, reproduced before any edit

Run at 2026-12-13T04:01:33Z on `244bc25`, tree clean apart from one deleted `__pycache__` file.

| Check | Command | Result |
| --- | --- | --- |
| Screen tests | `node prototype/screen-tests.js` | PASS 53 of 53 |
| Contract invariants | `python3 audit/2026-12-12/closure/tools/check_v3.py` | 36 invariants, 1 failed: R13 ethics basis absent (intended) — exit 2 |
| Mutation tests | `python3 audit/2026-12-12/closure/tools/mutate_v3.py` | 20 mutations, 20 caught |
| Hash sweep | `python3 audit/2026-12-12/closure/tools/hash_sweep.py` | 283 of 283 match; 0 missing; coverage explained |
| Arithmetic | `python3 integration/tools/check_numbers.py` | see §3 |
| Matrix build | `python3 integration/tools/make_matrix.py` | 42 rows written |

The four cycle-1 results reproduce exactly. The ethics failure is the same intended failure: the gate is
closed because no written ethics decision exists.

## 2. The new regression tests

### 2.1 What was added to `prototype/screen-tests.js`

23 assertions in five groups. The file now reports **76 of 76 pass**.

| Group | Assertions | What it pins down |
| --- | --- | --- |
| N10 boundaries | 13 | 24, 25, 26, 5 and 6-word runs; empty texts; punctuation only; digits; case; newlines; a 600-word repetition |
| N10 at scale | 4 | two texts of at least 40,000 characters with a planted 12-word run; the value found; the time; an identical pair |
| N9 storage failure | 3 | a storage object whose every method throws; storage absent; a full session completed without a draft |
| N9 damaged draft | 2 | invalid JSON ignored; a draft from another screen version ignored |
| N9 existing | 1 | copy still reports the clear |

### 2.2 A contract error the tests found, and corrected

The cycle-1 report said "25-word run cutoff". The tests show that this describes the **search**, not the
reported value:

- the inner scan runs to the end of a match;
- the search returns as soon as a match of 25 or more is found;
- so a 26-word match reports **26**, and a 600-word match reports **600**.

The caller compares the result against 6, so the decision is unchanged: every value ≥ 25 already fails the
"no run of 6 or more words" check. The cap bounds the number of starting positions explored, which is where
the cost was, not the length of one scan.

This is a wording defect in the previous report, **not in the code comment**: the comment says the search
stops there, which is accurate (`12` §3.1). One test name ("at the cap") did imply a value cap and has been
renamed. The tests now state the measured contract. No code change was made for it, because the behaviour is correct and the decision is unaffected.

Four assertions failed on the first run. Three were wrong expectations in the new tests (the cap value, the
600-word value, and a 40,000-character text that was only 24,449 characters). One was a test-harness
assumption (the draft note element does not exist when storage is absent, so it cannot hold text). None was a
screen defect. The tests were corrected, not weakened: each corrected assertion is stricter than the one it
replaced.

### 2.3 N10 performance, measured

| Measurement | Result |
| --- | --- |
| Two 40,000-character texts with a planted 12-word run | 4 ms in the final run (1–4 ms across three runs) |
| Identical 40,000-character pair | returns the full word count, measured inside the same run |
| 3,000-word unrelated pair (existing test) | under 800 ms, asserted; far under in practice |
| 600-word repetition | returns 600 and stops after one starting position |

The cycle-1 figure was 40,000 characters per field in 50 ms. The new measurement is lower, but it is a
different test: it plants a 12-word run instead of an unrelated pair, and it runs in the test harness rather
than a browser. **It does not supersede the browser measurement.** Both stand, and neither is independent.

### 2.4 N9 behaviour, tested

| Case | Result |
| --- | --- |
| Storage methods all throw | the session completes; copy reports the clear; no exception escapes |
| Authoring page has no storage | no draft is written, no note is created |
| Draft JSON is invalid | ignored; no note |
| Draft version differs from the screen version | ignored; no note |
| Draft from the current version | restored: answers, prompts, unlocked steps, disabled prediction, note |
| Copy | the saved session is cleared and the clear is stated |

The storage-failure path is safe because `draftable()`, `saveDraft()` and `clearDraft()` each wrap their
access in `try/catch`. That was verified by execution, not by reading.

## 3. The package gate

`integration/tools/check_package.py` checks this package as a package, not as prose:

| Check | Result |
| --- | --- |
| All documents present | 9 of 9, plus the csv and `relations.json` |
| Each document states what it depends on and what it feeds | 8 of 8 secondary documents |
| The overview carries all 22 deliverable rows | 22 of 22 |
| 42 cells, unique ids, one per slot-aspect pair | 42 of 42, 6 slots × 7 aspects |
| Every cell has a question, a failure mode, two existing dependencies | 42 of 42 |
| Every relation carries a class and evidence that resolves | 34 of 34 |
| Every file name cited in the package exists | all resolve |
| The relation index in `01` matches `relations.json` | 34 of 34 |
| Arithmetic claims recomputed | 71 checks, 0 failed |
| Cycle-3 additions: the 84-statement audit, the six model candidates, the nine polarity domains, the seven event cases, the ten boundary cases, the twenty unresolved questions, and the diagram graph (nodes, edges, classes, explained absences) | all pass |
| **Total** | **1305 checks, 0 failed** |

Two gates caught real errors during construction.

1. The arithmetic checker failed on the draft text's claim that 42 is figurate "nowhere". 42 is pronic at 6,
   which is `6 × 7` restated. The document and the checker now agree.
2. The package gate failed on a class list that had drifted between `relations.json` and the checker, and on
   two evidence paths that named a file in `src/framework/` without its directory. Both were corrected in
   the checker or the data, not by weakening the assertion.

That is the value of a gate: it fails on a claim written by the same agent that wrote the checker.

## 4. Sources

`python3 audit/2026-12-12/closure/tools/check_sources.py`, run 2026-12-13:

| Measure | Value |
| --- | --- |
| URLs found in the corpus | 36 |
| Return a response | 24 |
| Do not respond (403, 429, URLError) | 12 |
| Content verified against the claim | **2 of 36** |

Reachability is not verification. Two of the responses in an earlier pass were block pages that returned 200
("Request Rejected", a bot check). The 12 failures are listed by the tool: Britannica (4), Chabad (2),
Etymonline (4), a Harvard chapter URL, a journal download, and a Met Museum page (429).

**No source was newly verified in this cycle.** A 200 is not evidence that the page says what the claim says.
The register stays at 2 of 36, and no claim in this package rests on an unverified source: where a claim is
textbook, it says so and points here.

## 5. Independent technical review

The package for a reviewer is `audit/2026-12-12/closure/L-independent-verification-package.md`. It asks for
four commands and a signature:

```text
node prototype/screen-tests.js
python3 audit/2026-12-12/closure/tools/check_v3.py
python3 audit/2026-12-12/closure/tools/mutate_v3.py
python3 audit/2026-12-12/closure/tools/hash_sweep.py
```

This cycle adds two:

```text
python3 integration/tools/check_numbers.py
python3 integration/tools/check_package.py
```

| Field | Value |
| --- | --- |
| Reviewer named | no |
| Reviewer run | no |
| Signature | none |
| Verdict that may be claimed | **READY FOR INDEPENDENT TECHNICAL VALIDATION** |
| Verdict that may not be claimed | "independently validated", "reviewed", "approved" |

The distinction is the same one cycle 1 drew, and it has not moved.

## 6. Ethics and research release

The study is frozen. No recruitment, no session, no participant contact, no consent, eligibility or
allocation change, and no ethics claim.

| Blocker | Status |
| --- | --- |
| G1–G4 ethics gates | open |
| `D-03` | open, critical; no owner decision |
| `D-14`–`D-17` | open |
| Written ethics decision | none |
| Two human markers, kappa, 30 rubric cases | none |
| Second browser, screen reader | none |

The defect register stands as regenerated in cycle 1: 48 rows, 21 closed, 23 open, 3 partly, 1 info. Nothing
in this package closes a defect. The N10 wording correction is recorded here and does not change a row's
status, because the behaviour was already correct.

## 7. The two verdicts, kept apart

| Release | Verdict | Basis |
| --- | --- | --- |
| Technical package | **READY FOR INDEPENDENT TECHNICAL VALIDATION** | reproducible commands, known defects, a package gate, no unlabelled claims |
| Research release | **NOT READY** | five ethics and privacy blockers open, no written decision, no two-marker result, `D-03` open |

Merging them into one "ready" would be false in the direction that matters. The software can be reviewed. The
study cannot be run.

## 8. What I could not check

- A second browser. One cloud browser, two viewports.
- A screen reader. The accessibility claim is structural, not tested with assistive technology.
- A real device. No phone, no tablet, no console.
- Any source's content beyond the two already recorded.
- Any claim in the study design. No session was run.
- Independent review. No reviewer exists.
- The 30 rubric cases. They need two people.
