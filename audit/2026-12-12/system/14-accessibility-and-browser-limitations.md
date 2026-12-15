# Browser and accessibility audit — first real run

**Run at** 2026-12-12T19:40–19:45Z. Browser: Chromium through the chat's cloud browser, against the static
server on port 3000 through the chat's signed preview host. Two viewports: 1440×900 and 390×844.

**Why this document exists.** The previous report said 41 of 41 tests passed in a DOM stub and that **no
browser was opened**. This is the browser run that was missing. It confirms most of the stub results and
finds one defect the stub could not see.

## 1. What was possible

| Capability | Available? | How |
| --- | --- | --- |
| Load both pages over HTTP | **Yes** | Static server on 3000, preview host |
| Drive real clicks and typing | **Yes** | Playwright |
| Read the DOM after each step | **Yes** | `page.evaluate` |
| Keyboard Tab order | **Yes** | `page.keyboard.press("Tab")` |
| Desktop and mobile layout | **Yes** | viewport resize |
| Screenshots | **Yes** | saved under `system/browser/` |
| Console and network errors | **Yes** | browser logs |
| Screen reader | **No** | no AT in this environment |
| A real phone or tablet | **No** | viewport emulation only |
| Firefox, Safari, Edge | **No** | one engine only |
| Colour contrast measurement | **No** | not measured |
| Reduced-motion behaviour | **No** | not tested |

## 2. Results

| Check | Result | Evidence |
| --- | --- | --- |
| Page loads | **PASS** | HTTP 200, title "Reconstruction — Two Reservoirs" |
| Locked sections are inert before commit | **PASS** | `#s2` and `#s5` have `inert` |
| Focus cannot enter a locked section | **PASS** | `#newPred.focus()` leaves `activeElement` on `BODY` |
| Tab skips locked sections | **PASS** | before commit: `pred → why0 → commit → BODY`; no field from steps 2–7 appears |
| Commit unlocks result and diagnosis | **PASS** | both lose `inert`; `#s5` keeps it |
| Tab reaches the open step | **PASS** | after commit: `assume → diag → toRecon → BODY` |
| 0.625 is not called a failure | **PASS** | prompt begins "Your number matched the ceiling" |
| "Held" route is accepted | **PASS** | step 4 unlocks; prompt says "was not refuted" |
| "Nothing survived" is accepted | **PASS** | record shows `What survived: Nothing survived` |
| Record carries version, times, evidence, route, hash | **PASS** | record starts with all six |
| Eight mechanical checks | **PASS** | record: "8 of 8"; the list has eight items |
| Record prints 0.625, not 0.63 | **PASS** | `Original prediction: 0.625` |
| Diamond correct answer | **PASS** | prompt begins "Your answer matched the evidence" |
| Diamond reveal states CONTESTED | **PASS** | Fact 3 includes the status |
| No horizontal overflow at 390 | **PASS** | `scrollWidth = clientWidth = 375` on both pages |
| Console errors | **1 × 404** | almost certainly `favicon.ico`; no script error |
| Revised-explanation field shows its whole text | **FAIL** | see §3 |

## 3. The defect the stub could not see

The revised-explanation field is **84 px tall** but its content needs **117 px** for a normal two-sentence
answer. Measured after typing 129 characters:

```
clientHeight 82, scrollHeight 117, scrollTop 23
font-size 16px, line-height 24.8px
```

The browser scrolls the field to the caret, so the **first line is clipped**. The screenshot
`browser/section4-textarea.png` shows it. Nothing is lost — the field scrolls — but a learner cannot see the
start of their own explanation while finishing it, and anyone reading a screenshot of the session could
mistake the field for a shorter answer.

This is a layout rule, not a script bug: `textarea { min-height: 84px }` in both screens. The stub cannot
see layout at all, which is why 41/41 did not catch it.

**Severity:** LOW for data, MEDIUM for the learner experience and for any visual record of a session.
**Proposed fix:** `min-height: 140px` and `field-sizing: content` where supported. Not applied: it is a
participant-facing change and needs the owner's decision.

## 4. Accessibility findings

| Item | Status |
| --- | --- |
| Labels on all fields | **Present** (`<label for>` on every input and textarea) |
| Semantic sections and headings | **Present** |
| Focus style | **Present** (browser default, not removed) |
| Status not by colour alone | **Present** (PASS/FAIL are words) |
| Screen-reader announcement of new steps | **Absent**: no `aria-live` on `#result`, `#diagVerdict` or `#record` |
| Focus moved to the newly opened step | **Absent**: focus stays where it was |
| Validation feedback | `alert()`, blocking and not associated with the field |
| Reduced motion | `.smooth` scroll is unconditional |
| Copy button state | stays "Copied" forever, no reset |
| No-JavaScript fallback | none: the page is a dead form |

(LOW each; together they mean the instrument has not been shown to be usable with assistive technology.)

## 5. What this run does not establish

- It does not establish that the layout is right at 1440 or 390, only that it does not overflow and that one
  field is too short.
- It does not establish behaviour in Firefox or Safari, where `inert` is supported but history differs.
- It does not test a screen reader, a switch device, zoom above 100%, high-contrast mode, or reduced motion.
- It does not test a real participant. A five-minute click-through by the auditor is not a usability study.

## 6. Verdict on D-29

D-29 said locked steps were CSS only and the keyboard path was untested. The `inert` repair works in this
browser, and Tab order skips locked sections. **D-29 moves from PARTLY to CLOSED for this browser**, with the
cross-browser caveat above. The textarea defect is new and separate: **N8**.
