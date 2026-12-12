# Software engineering audit — the two screens

**Scope:** `prototype/reconstruction.html`, `prototype/reconstruction-diamond.html`,
`prototype/screen-tests.js`, at commit `528c41e`. Read line by line, and run in a real browser for the first
time on 12 December 2026 (see `14-accessibility-and-browser-limitations.md`).

**What this is not.** Not a security certification, not a penetration test, not a performance benchmark.

## 1. Components

| Component | What it does | Inputs | Outputs | Depends on |
| --- | --- | --- | --- | --- |
| Engine screen | Six-step reconstruction task, two reservoirs | Typed prediction, text, menu choice | A record, a hash | Browser DOM, no network |
| Diamond screen | Same structure, carbon scenario | Same | Same | Same |
| Screen harness | Runs each page script in a DOM stub | The two HTML files | 41 assertions, exit code | Node, no dependency |
| `fnv1a()` | 32-bit content hash | Record text | 8 hex characters | `Math.imul` |
| `longestRun()` | Longest shared word sequence | Two texts | Integer | None |
| `jaccard()` | Word-set overlap | Two texts | 0–1 | None |

Both screens are self-contained: no script tag points outside the file, no network call, no storage, no
cookie. That is a strength for a study instrument and it limits what can be verified remotely.

## 2. Control flow, and where it can be bypassed

The intended order is: commit prediction → result → diagnose → revise → new prediction → refutation →
record. Three mechanisms enforce it:

1. `.locked` on sections 2–7 (opacity and `pointer-events` only).
2. `inert` on the same sections (focus and interaction blocked).
3. Each handler sets the state that the next handler validates.

**Invalid states found by reading the code:**

| # | Invalid state | Reachable? | Effect |
| --- | --- | --- | --- |
| S1 | `state.pred` is `null` when `finish` runs | No: `#s6` cannot unlock without passing through `toPred`, which needs `commit` | Record would throw on `state.predText` |
| S2 | A learner edits `why0` after commit with developer tools | Yes, by devtools | The record shows a different original; no defence exists |
| S3 | A learner reloads the page mid-session | Yes, easily | **Everything is lost.** No draft, no warning, no resume |
| S4 | A very large paste into a textarea | Yes | `longestRun` is cubic in the worst case and is called four times on finish; a 50,000-character paste can freeze the tab |
| S5 | The system clock is wrong | Yes | The record's UTC times are wrong; they are client-supplied, not trusted |
| S6 | Clipboard write fails (insecure context, permission denied) | Yes | The button says "Copied" only after success? No: it sets the label unconditionally after `writeText`, which may reject |
| S7 | `parseFloat("0.625abc")` | No: `type=number` blocks the value in the UI | Would parse as 0.625 |
| S8 | A hash collision | Feasible at 32 bits | A changed record can keep the same hash; ~77,000 records give a 50% birthday collision |

S3 and S4 are the two that can destroy a real session. S3 is the more serious: a 30-minute session can be
lost with one refresh, and nothing in the protocol says what to do.

## 3. Validation rules

| Rule | Engine | Diamond | Comment |
| --- | --- | --- | --- |
| Prediction required | number 0–1 | one of three | Different types; the control must match both |
| Why ≥ 8 characters | yes | yes | Very weak; one short clause passes |
| Diagnosis ≥ 12 characters | yes | yes | Weak |
| `why1` ≥ 20 characters | yes | yes | Weak |
| `missed` ≥ 40 or "nothing" | yes | yes | "nothing" is now accepted |
| `survived` ≥ 20 or "nothing" | yes | yes | Now accepted |
| New prediction ≥ 15 | yes | yes | Weak |
| Refutation ≥ 15 | yes | yes | Weak |

The thresholds are length checks. They cannot tell a sentence from a repetition of the question. A learner
who types "I do not know what to write here" (31 characters) passes three of them.

## 4. Data handling

- **No storage.** Nothing is written to `localStorage`, `sessionStorage`, a cookie or a file. The record
  exists only in the DOM until copied.
- **No network.** No fetch, no image, no font. A record cannot leak by itself.
- **No injection found.** User text is assigned with `textContent` in the record and with fixed strings in
  `innerHTML`. Option labels are the only dynamic HTML and come from the page itself. The audit found no
  path from user input to `innerHTML`.
- **No sanitisation needed for the same reason**, but any future feature that prints a learner's text as
  HTML would create one.

## 5. Accessibility, from the code

Present: `<label for>` on every field, a real `<select>` with `<optgroup>`, semantic sections, a visible
focus style inherited from the browser (no `outline: none`), no colour-only status (PASS/FAIL are words).

Missing: no `aria-live` on `#result`, `#diagVerdict` or `#record`; a screen-reader user is not told that a
step unlocked or that a verdict appeared. Validation uses `alert()`, which is blocking and disorienting.
Focus is not moved to the new section. `scroll-behavior: smooth` ignores `prefers-reduced-motion`. The copy
button never resets from "Copied". No `<noscript>` message: with JavaScript off the page is a blank form
that does nothing.

## 6. What the harness does and does not cover

`screen-tests.js` runs the real page script in a stub and checks 41 behaviours. It catches handler
regressions, wrong branch text, missing record fields, the "nothing" paths and the evidence-copy guard.

It does not test: layout, real `inert`, keyboard order, screen readers, refresh loss, large inputs, clipboard,
browser differences, or the 32-bit hash collision. Those gaps are why this audit opened a browser.

## 7. Priority fixes, proposed only

| Priority | Fix | Why |
| --- | --- | --- |
| 1 | Warn before unload once a prediction is committed, and keep a draft in `sessionStorage` | S3 loses a whole session |
| 2 | Cap each textarea (e.g. 4,000 characters) and cap `longestRun` input | S4 can freeze the tab |
| 3 | Replace FNV-1a with SHA-256 and print the commit and file hash | S8; D-06 stays partly open |
| 4 | Add `aria-live="polite"` and move focus on unlock | Accessibility |
| 5 | Handle clipboard rejection and reset the button | S6 |
| 6 | State the validation limits in the protocol | The thresholds are not documented as such |

None of these is applied. They change participant-facing behaviour, so they need the owner's decision.
