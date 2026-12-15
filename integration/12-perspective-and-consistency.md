# 12. Perspective module and code–documentation consistency

**Depends on:** `06-time-perspective-control.md` §3; `11-mathematics-and-boundaries.md` §4;
`prototype/perspective.html`; `prototype/reconstruction.html`; `prototype/screen-tests.js`;
`audit/2026-12-12/system/10-defect-register.csv`; `audit/2026-12-12/closure/N-integration-report.md`.
**Feeds:** `14-unresolved-register.md`; `15-completion-assessment.md`.

---

## 1. The six things the module must keep apart

The educational purpose is one sentence: **two descriptions of one object can be reconciled without changing
the object.** The page is only useful if a reader can see which of six different things is doing the work in
each row. The previous cycle found four. This cycle keeps six, because "digital manipulation" and "mirror
transformation" are not the same act even though both are flips.

| # | Thing | What is changed | Where it happens | Shown on the page? |
| --- | --- | --- | --- | --- |
| 1 | the physical sheet | nothing | the object | yes, it is the sheet |
| 2 | the observer's viewpoint | the position, not the object | the observer | yes, "Look from the back" |
| 3 | the camera recording | a sample of the light at one position | the recording | yes, "As filmed" |
| 4 | a mirror transformation | one axis of the image | the optics or the edit | yes, "Mirror the footage" |
| 5 | the retinal image | the image on the retina is inverted | the eye | **no**, described only |
| 6 | digital image manipulation | pixels are remapped | the file | yes, the CSS transform |

The page's own table has four rows: as filmed, footage mirrored, seen from the back, and on the retina. It says
the retina is "not shown here". That is honest, and it is the reason the page cannot claim to demonstrate
retinal inversion.

### 1.1 A text defect found this cycle, and fixed

The closing panel said the page "demonstrates only the second, third and fourth as images". It does not. The
fourth is the retinal image, which the page explicitly does not show, and the page does show the first.

Corrected to: **"this page demonstrates only the first three as images. The retina is described, not shown."**

This is a description-versus-behaviour defect of exactly the kind the previous cycle fixed in the CSS. It is
small, and it matters for the same reason: a page that claims a demonstration must perform it. Found by reading
the table and the claim together; the screenshot alone would not show it, because the claim sits below the fold.

### 1.2 The both-controls state is physically coherent

Worth checking, because "both at once" sounds like a category error. It is not:

```text
stand behind a clear sheet   -> the writing is seen mirrored
record that view             -> the footage is mirrored
mirror the footage in edit   -> the writing is readable again
```

That is a real sequence: a viewpoint change followed by an image transformation. It is not one physical
observation, and the caption does not claim it is. So the fourth state is a valid composite, and it is the
clearest demonstration on the page of the module's one idea.

### 1.3 Transalignment, checked against the tests in `11` §4.2

The page says: moving from one description to the other is coordination, not change, and that operation is
**Transalignment**; the change of position is not a transformation of the sheet.

Apply the tests:

| Question | Answer | Type |
| --- | --- | --- |
| did the sheet change? | no | not T2 |
| did a capacity become expressed? | no | not T1 |
| did the space of descriptions expand? | no; both views were always available | not T3 |
| do two records agree afterwards, with neither erased? | yes; front and back views are both kept | **T4** |

So the page's use is consistent with the definitions, including the weakened exclusivity. One refinement: the
*change of position* is not a transformation of any of the four types applied to the sheet. It is a change of
the observer's coordinate. The page says this correctly; a reader should not read "not a transformation" as
"not one of the four", because the four describe changes to a unit, and the sheet is not changed at all.

## 2. The measurement, this cycle

The cloud browser offers no viewport control, and the Playwright runner in this environment stalled twice with
no output. So this cycle measures through `integration/tools/viewport-harness.html`: a page that loads the
screen in an iframe of an exact width, clicks both controls, waits 950 ms for the transition, and writes the
measurement as JSON next to the render. An iframe has its own viewport, so the layout inside it is the layout at
that width.

That harness is a measuring instrument, not a product page. It changes nothing in the screen.

| Check | 1440 × 900 | 390 × 844 |
| --- | --- | --- |
| viewport width inside the frame | 1440 | 390 |
| page title | Perspective: one sheet, three views | same |
| sheet width | 520 px | 277 px |
| `scrollWidth` | 1425 | 375 |
| horizontal overflow | no | no |
| both controls pressed | `true`, `true` | `true`, `true` |
| computed transform | `matrix3d(1,0,0,0, 0,1,0,0, 0,0,-1,0, 0,0,0,1)` | same |
| reading of the transform | x preserved, z reversed | same |
| caption | "Both at once … The writing is readable again, and the object never moved." | same |

The 1440 render shows `TIME, PLACE, NOW` readable with both controls on. At 390 the sheet drops to 277 px and the
text wraps onto two lines, and it is still readable with both controls on.

Re-measured this cycle: the both-controls state and the mirror-only state (`matrix(-1, 0, 0, 1, 0, 0)`). The
turn-only state was measured in the previous cycle and is **not** re-measured here; it is carried forward from
`06` §3.2 and marked as such.

### 2.1 What is not checked

- One browser. No second engine.
- No screen reader. The accessibility claim is semantic structure and `aria-pressed`, not an assistive test.
- No real sheet, camera or eye. The retina row is description.
- No learner. The page has not been used by anyone, so its teaching effect is untested.

## 3. Code and documentation consistency

### 3.1 The `longestRun` contract

| Place | Text | Accurate? |
| --- | --- | --- |
| `prototype/reconstruction.html:325-327` | "A run of 25 words is already far past the 6-word threshold, so the search stops there." | **yes**: the search stops, not the value |
| `prototype/reconstruction-diamond.html:326` | same | yes |
| `prototype/screen-tests.js:299` | "a 26-word run reports 26, then stops the search" | yes |
| `prototype/screen-tests.js:298` | "a 25-word run reports 25, at the cap" | **no**: "the cap" suggests the value is capped. Corrected to "at the early-stop threshold" |
| `recovery/00-index.md:49` | "early stop at 25 words" | yes |
| `audit/2026-12-12/system/10-defect-register.csv` row N10 | "25-word early stop" | yes |
| `07` §2.2 | "a wording defect in the previous report **and in the code comment**" | **no**: the code comment is accurate. Corrected in `07` |

Behaviour, measured: a 24-word run reports 24; 25 reports 25; 26 reports 26; 600 reports 600. The caller
compares against 6, so the decision is unchanged. The documentation now describes what the code does: the 25 is
where the **search** stops, not where the **value** stops.

### 3.2 The three defects

The directive asks whether each is genuinely resolved. None is, and this cycle does not close any of them.

| Id | Defect | Status | Evidence checked this cycle | Why not fixed |
| --- | --- | --- | --- | --- |
| N5 | Route C is too easy: "I do not know" plus a generic refutation can pass | **OPEN** | `audit/2026-12-12/system/00-executive-summary.md` says so; `N-integration-report.md` records that no test exercises Route C's decision logic | it changes participant-facing eligibility, and the study is frozen |
| N4 | `SCREEN_VERSION` is a literal, not a file hash or commit | **OPEN** | both screens: `const SCREEN_VERSION = "reconstruction-3"` and `"reconstruction-diamond-3"` | the fix is a build step (hash the page, substitute the constant) plus a test that a changed page rejects an old draft. That touches the restore path of a participant-facing screen while the study is frozen |
| I-01 | shared scoring code is duplicated between the two screens | **OPEN** | `jaccard` and `longestRun` are defined in both `reconstruction.html` and `reconstruction-diamond.html` | a shared module is a refactor with no behaviour gain; the duplicate is currently identical, so divergence is a future risk, not a present defect |

A code change exists for none of the three, so there is nothing here that could be mistaken for a closure. The
register keeps 48 rows, 21 closed, 23 open, 3 partly, 1 info.

### 3.3 The package count

`07` §3 reported **707** checks. The gate reports **708**. The table row was stale by one, from the check added
to the same run. Corrected in `07`. This is the smallest possible version of the same defect class as the
perspective caption: a number in prose that the tool contradicts.

### 3.4 A new gate check

The visualization in `13` carries its own graph data as JSON inside the page. `check_package.py` now parses it
and fails if a node id is used twice, if an edge points at a node that does not exist, if an edge has no
evidence class, or if a class in the graph has no legend entry. That is the same rule the rest of the package
keeps: no relationship without a class.

## 4. Verdict

The perspective module does what its caption says, at both widths, and one more text defect is fixed. The three
known software defects are open and honestly recorded. The `longestRun` documentation now matches the code, and
the previous correction's claim about the code comment was itself wrong and is corrected.

Nothing in this section is independent validation. One agent read the code and ran the page.
