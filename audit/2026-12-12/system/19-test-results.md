# Test results — what was run, when, and what it showed

Every row is a command or a script that ran in this session. Nothing here is projected or inferred. A test
that was not run is in §3, not in the pass table.

## 1. Automated checks

| # | Test | Command | Time (UTC) | Result |
| --- | --- | --- | --- | --- |
| T1 | Screen harness, first run | `node prototype/screen-tests.js` | 19:14:21 | **PASS 41/41**, exit 0 |
| T2 | Screen harness, independent re-run by a workstream | same | 19:22 (reported) | **PASS 41/41**, exit 0 |
| T3 | Screen harness, third run | same | 19:29:58 (reported) | **PASS 41/41**, exit 0 |
| T4 | Screen harness, fourth run | same | 19:34 (reported) + 19:36 | **PASS 41/41**, exit 0 |
| T5 | Arithmetic of 1–13 and the seven equations | `python3 audit/2026-12-12/system/tools/numbers_check.py` | reported by workstream | exit 0; all eight equations true |
| T6 | Baseline sample: 5 files, manifest vs commit | `git show 8cadd70:<path> \| sha256sum` | 19:36:20 | **5/5 OK** |
| T7 | Tag and ancestry | `git rev-parse`, `git merge-base --is-ancestor` | 19:36:20 | **PASS** |
| T8 | Tracked count | `git ls-files \| wc -l` | 19:14:21 | **288** |
| T9 | Working tree clean | `git status --porcelain \| wc -l` | 19:14:21 | **0** |

## 2. Browser checks

| # | Test | Time (UTC) | Result |
| --- | --- | --- | --- |
| B1 | Engine page loads | 19:40:42 | **PASS**, HTTP 200 |
| B2 | Locked sections carry `inert` | 19:40:41 | **PASS** |
| B3 | Focus blocked from a locked field | 19:40:41 | **PASS**, active element is `BODY` |
| B4 | Tab order before commit | 19:44 | **PASS**, `pred → why0 → commit → BODY` |
| B5 | Tab order after commit | 19:44 | **PASS**, `assume → diag → toRecon → BODY` |
| B6 | 0.625 branch says "matched" | 19:40:42 | **PASS** |
| B7 | Held route, "nothing survived" | 19:40:51 | **PASS** |
| B8 | Record fields and 8 of 8 | 19:40:51 | **PASS** |
| B9 | Diamond correct branch | 19:40:56 | **PASS** |
| B10 | No horizontal overflow at 390 px | 19:41:04 | **PASS**, 375 = 375 |
| B11 | Revised-explanation field fits its text | 19:45 | **FAIL**, client 82 / scroll 117 |
| B12 | Console errors | 19:45 | **1 × 404** (likely favicon) |

Screenshots: `system/browser/engine-0625-1440.png`, `engine-record-1440.png`, `engine-record-390.png`,
`diamond-record-1440.png`, `diamond-record-390.png`, `section4-textarea.png`.

## 3. Not run, and why

| Test | Why not |
| --- | --- |
| `check_invariants.py` (40 checks) | It encodes the v2 design. Running it after the v3 rubric change would test the wrong contract. A v3 invariant set is proposed, not written |
| `run_mutations.py`, `run_mutations_extended.py` | Same reason: their mutations target v2 strings |
| `scripts/test_consistency_check.py` | Not in scope; the corpus is not the study |
| Screen reader, zoom, high contrast | No assistive technology in this environment |
| Firefox, Safari | One browser engine available |
| Refresh-loss test | Observed by reading the code; no draft exists. A test would only confirm the absence |
| Large-paste performance | Not run; the risk is inferred from the algorithm's complexity |
| Ethics, human review, participant session | Not authorised, and the study is frozen |

## 4. Meaning of the results

The 41/41 result is reproducible and stronger than before, because the browser run confirms the branch text,
the `inert` behaviour and the Tab order. It is still **not** a validation of the instrument:

- All 41 assertions and the page code come from the same context.
- The browser run was done by the same auditor.
- One layout defect was found in five minutes, which suggests the layout has not been reviewed at all.
- No participant, marker or human reviewer has touched the instrument.

**Count:** 9 automated checks, 12 browser checks. 19 passed, 1 failed, 1 warning (404). Two suites were
deliberately not run.
