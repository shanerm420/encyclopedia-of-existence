# 07. Technical defect resolution — N9 and N10

**Both defects were reproduced, fixed, and re-measured.** Neither was closed by reading code.

## 1. N9 — a refresh destroyed the session

**Reproduced** 20:02Z: after commit, a reload left `pred`, `why0` and the result empty. Nothing was saved.

**Cause:** all state lived in one in-memory object. There was no draft and no unload handler.

**Fix, in both screens:**

- a `sessionStorage` draft is written at every completed step and on `beforeunload`;
- on load it is restored: field values, the rendered result and prompts, the unlocked steps, and the
  disabled prediction;
- a visible line says the session was restored **in this tab**, and that it was never sent anywhere;
- copying the record clears the draft, and says so.

**Why `sessionStorage` and not `localStorage`:** it is scoped to the tab, survives a reload, and dies with
the tab. No file, no cookie, no server. This matters because the answers can identify a person (D-15).

**Measured:**

| Check | Result |
| --- | --- |
| Draft written after step 4 | 1 key |
| After reload: `why1` restored | yes |
| After reload: step 4 unlocked | yes |
| After reload: prediction still disabled | yes |
| Restore note shown | yes |
| Copy clears the draft | 0 keys, "Saved session cleared." |
| Page errors | none |

Measured 20:29–20:31Z, before the check run at 20:31:51Z.

**Test:** 10 new assertions in `prototype/screen-tests.js`; 53/53 pass.

**Residual:** a shared device with the tab left open would still show the previous session. The note and the
copy-clear reduce that. A "start fresh" control is the next small addition.

## 2. N10 — the finish step scaled badly

**Reproduced** 20:02Z: 847 ms with 10,000 characters in each field. The cause was `longestRun`, which
compared every position pair and then walked each run.

**Fix:** positions are indexed by word, so only matching starts are compared; the search returns as soon as a
run of 25 words is found, which is far past the 6-word threshold.

**Measured in the browser, same host, new page:**

| Input | Before | After |
| --- | --- | --- |
| 10,000 characters per field | 847 ms | — |
| 40,000 characters per field, different text | not run | **50 ms** |
| 20,000 characters per field, identical text | would hang (cubic) | **36 ms** |

The identical-text case is the one that used to be worst; it is now the fastest, because the early exit
fires. The record is 67,393 characters at 40k per field.

**Bound:** a word repeated more than 500 times in the second text keeps only its first 500 positions. That
can under-report a copied run in degenerate text; it cannot freeze the screen. This is a deliberate trade
and it is written here so it is not discovered later as a surprise.

## 3. Test state

| Suite | Result |
| --- | --- |
| `prototype/screen-tests.js` | **53 of 53 pass** |
| v3 invariants (`check_v3.py`) | 36 invariants, 1 intended failure (ethics gate), exit 2 |
| v3 mutations (`mutate_v3.py`) | 20 of 20 caught |
| Hash sweep | 283/283, coverage explained |
| Browser, N9 | passed, see §1 |
| Browser, N10 | passed, see §2 |

The v3 checker still passes after the screen changes, including the new `isNothing(...) || length >= 20`
expression. That is the regression check for R02.

## 4. Register state

N8 was closed earlier by verified behaviour. N9 and N10 are now **CLOSED (verified in browser)**.

| Disposition | Count |
| --- | --- |
| CLOSED | **21** |
| PARTLY | 3 |
| OPEN | **23** |
| INFO | 1 |
| **Total** | **48** |

Open by severity: 1 CRITICAL (D-03), 8 HIGH, 9 MEDIUM, 5 LOW. The closure report J recorded 19 closed
and 25 open at 20:06Z; this is the later state, and the register is the single source.

## 5. What remains, in order

1. **D-03** — no ethics basis. CRITICAL. Not a software defect.
2. **D-14/D-15/D-16/D-17** — withdrawal recall, false identifiability claim, storage plan, stale reviews.
3. **N5** — Route C can pass on a blanket doubt. A design fix, needs the owner.
4. **N4** — `SCREEN_VERSION` is a literal, not a file hash.
5. **I-01** — the two screens duplicate their scoring code. A shared module is optional, and the risk is
   that a fix is applied to one screen only. This pass had to apply every fix twice.

## 6. Verdict

Two real defects are **fixed and verified**, with before/after measurements and regression tests. The
remaining blockers are not software defects; they are ethics, study design and review.
