# F. Browser and accessibility report — defect fixed and new tests

**Run:** 2026-12-12T20:02–20:03Z, same signed preview host, Chromium. Before-evidence is
`audit/2026-12-12/system/browser/section4-textarea.png`; after-evidence is
`audit/2026-12-12/closure/browser/section4-after-1440.png` and `-390.png`.

## 1. The textarea defect: cause and fix

**Measured before:** `clientHeight 82`, `scrollHeight 117`, `scrollTop 23`. The browser scrolled to the
caret, so the first line of the answer was clipped.

**Root cause.** `textarea { min-height: 84px }` and no growth. At `16px/1.55` (24.8 px per line) a 129-word
answer needed 117 px. The field was not too small for every answer; it was too small for an ordinary one.
`overflow` and the container were not the cause.

**Fix.** `min-height: 140px` in both screens, with a comment that records the measurement. Five lines at
24.8 px = 124 px, plus padding fits in 140 px. Nothing else in the layout changed.

**Measured after:**

| Viewport | clientHeight | scrollHeight | scrollTop |
| --- | --- | --- | --- |
| 1440 × 900 | 138 | 138 | **0** |
| 390 × 844 | 138 | 138 | **0** |

No horizontal overflow at 390 (`scrollWidth = clientWidth = 375`).

## 2. Favicon warning

**Before:** one console error, `404`.
**Cause:** a browser request for `/favicon.ico`; the page has no icon.
**Fix:** `<link rel="icon" href="data:,">` in both heads. No network request, no file.
**After:** console is empty; the only network requests are the page and the host's injected Cloudflare
beacon. The 404 is gone. It was a harmless request, but it was a real missing resource, so it is fixed.

## 3. New tests

| Test | Result | Evidence |
| --- | --- | --- |
| Short answer fits | **PASS** | 138 = 138 |
| Long answer (129 words) fits | **PASS** | 138 = 138, scrollTop 0 |
| Pasted 10,000 characters in `why0` and `why1` | **PASS, 847 ms** | record 21,394 chars |
| Refresh after commit | **FAIL by design** | all fields empty; no draft |
| Favicon request | **PASS** | no 404 |
| Mobile layout | **PASS** | no overflow |
| Second browser (Firefox/Safari) | **NOT RUN** | only one engine available |
| Screen reader | **NOT RUN** | no assistive technology |
| Thirty rubric cases | **NOT RUN** | needs two human markers; not a browser test |
| Identical 10,000-character texts | **NOT RUN** | cubic `longestRun`; running it could hang the tab |

## 4. Residual risks

| ID | Risk | Severity | Status |
| --- | --- | --- | --- |
| N9 | A refresh destroys the whole session: no draft, no warning, no resume | MEDIUM | **OPEN** |
| N10 | No input cap; 847 ms at 10k, and the cost grows faster than linear. A much larger paste can freeze the tab | LOW | **OPEN** |
| — | `inert` and the Tab order checked in one engine only | LOW | documented |

N9 is the one to fix before any session: a 30-minute session can be lost with one key press. A
`beforeunload` warning plus a `sessionStorage` draft would fix it. Both are participant-facing changes and
are **proposed, not applied**.

## 5. Verdict

The verified UI defect is **fixed and verified** in a real browser at two viewports. D-29 remains closed.
N8 is **closed**. N9 and N10 are new and open. The accessibility gap is unchanged: no screen reader test,
no second engine, no keyboard-only user.
