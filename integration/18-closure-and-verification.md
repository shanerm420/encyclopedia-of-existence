# 18. Closure and verification

**Depends on:** `16`; `17`; `11-mathematics-and-boundaries.md`; `12-perspective-and-consistency.md`;
`audit/2026-12-12/system/10-defect-register.md`; `audit/2026-12-12/closure/tools/`.
**Feeds:** `20-completion.md`.

---

## 1. Mathematics: what is proved, what is computed, what is refused

### 1.1 The definitions, written once

| Term | Definition |
| --- | --- |
| `T(n)` | the `n`-th triangular number, `1 + 2 + … + n = n(n+1)/2` |
| `H(n)` | the `n`-th **hexagonal** number, `n(2n−1)`. Not the centred hexagonal number |
| `CS(n)` | the `n`-th centred square number, `2n(n−1) + 1` |
| `P(n)` | the `n`-th pronic number, `n(n+1)` |
| perfect number | a number equal to the sum of its proper divisors |
| highly composite | a number with more divisors than any smaller number |

### 1.2 The identity

For every `n ≥ 1`, in two lines of algebra:

```text
T(2n − 1) = (2n − 1)(2n) / 2 = n(2n − 1)
H(n)      = n(2n − 1)
```

So `T(2n−1) = H(n)` **is an identity for every `n`**. It is true, and three consequences follow.

1. **91 is triangular and hexagonal for the same reason.** `2·7 − 1 = 13`, so `T(13) = H(7) = 91`. The two
   readings are one relation, not two confirmations.
2. **It selects nothing.** Because it holds for every `n`, it would also give `T(9) = H(5) = 45` and
   `T(5) = H(3) = 15`. A relation that every `n` satisfies cannot single out 91, or 7, or 13.
   `MATHEMATICAL`, and it is why V1 carries **no design information**.
3. **`91 = 7 · 13` is the same fact in another form.** For odd `n`, `T(n) = n · (n+1)/2` with `(n+1)/2` an
   integer, so `T(13) = 13 · 7`. The 7 in `91` is not independent evidence for a seven-part structure; it is
   `(13+1)/2`.

What is left standing: `91` is a perfect number of the triangular family and a hexagonal number at index 7, and
neither fact was chosen by the architecture. The number is correct; the inference from it is not available.

### 1.3 What the checks now do

| Check group | Count | What it establishes |
| --- | --- | --- |
| V1 to V8, incl. the identity at `n = 1 … 39` | 42 | `91 = T(13) = H(7)`; `365 = CS(14)`; `42 = 6·7`; `546 = lcm` |
| the figurate report for 42, 91, 365 | 3 | `42` is pronic only; `91` is triangular and hexagonal; `365` is a centred square |
| the ring construction and the generative form | 3 | `1 + 4·Σ(1..13) = 365`; `4·7·(6+7) + 1 = 365` |
| low-index matches and guards | 9 | each match is forced, and no formula is silently wrong |
| reversal fixed points, `n = 1 … 13` | 13 | `n` odd has one fixed point at `(n+1)/2`; `n` even has none |
| reversal, explicit cases | 4 | `6` has no centre; `7` has centre `4`; the two pair lists |
| **total** | **88** | every line passes, exit 0 |

Run: `python3 integration/tools/check_numbers.py`. Exit 0 means every line passed.

### 1.4 The refusals

| Refused | Why |
| --- | --- |
| `4 × 91 + 1 = 365` as evidence for four transformations | the identity holds for any `x`; `4x + 1` reconstructs `365` from `91` and from nothing else. It is arithmetic, not architecture |
| "13 rings are forced by CS(14)" as a discovery | the count follows from the construction. It is correct and it is not evidence |
| any value of `91` or `365` as an element | nothing in the record names a referent |
| the `H(7) = 91` claim | withdrawn; the value is `H(6)` |

`MATHEMATICAL` for §1.2 and §1.3. The refusals are `DERIVED`.

## 2. The defect register

### 2.1 `N4`: versions were not traceable to the file that produced them

| Item | Content |
| --- | --- |
| Reproduction | open the dashboard; the version string names a release, and no hash ties it to the file |
| Impact | a report can cite a version that does not match the file in hand |
| Root cause | the version line was maintained by hand |
| Correction | `prototype/stamp-version.py` computes the first 10 hex of a SHA-256 over the file with its own version line normalised, and writes `name+hash` |
| Evidence | `--check` passes on both screens: `reconstruction-3+000b35c061`, `reconstruction-diamond-3+9f53eb9a1a` |
| Acceptance | met: the string changes if any byte of the file changes, and `--check` fails if it does not match |
| Status | **CLOSED** |

### 2.2 `I-01`: the scoring function was duplicated in two screens

| Item | Content |
| --- | --- |
| Reproduction | the same word-overlap code existed inline in `reconstruction.html` and `reconstruction-diamond.html` |
| Impact | a fix in one screen would not reach the other; the two could report different values for one answer |
| Root cause | the screens were written separately |
| Correction | `prototype/score-core.js` holds `words`, `jaccard`, `MAX_RUN`, `longestRun`; both screens load it with `<script src="score-core.js">`; the inline copies are deleted; `screen-tests.js` loads the same module |
| Evidence | `node prototype/screen-tests.js` → **76/76**; in the browser, `typeof longestRun` is `function`, `typeof jaccard` is `function`, `longestRun('a b c d e f g', 'x a b c d e f g y')` returns `7`, and the page reports `reconstruction-3+000b35c061` |
| Acceptance | met: one implementation, both screens, tests and browser agree |
| Status | **CLOSED** |

### 2.3 `N5`: a learner can answer "I do not know" without naming what they do not know

| Item | Content |
| --- | --- |
| Reproduction | Route C accepts a blanket declaration plus a generic refutation |
| Impact | a response can pass while showing no knowledge of the specific uncertainty |
| Root cause | the rubric rewards the *form* of uncertainty, not its object |
| Proposed correction | require at least one specific evidence item in the response |
| Why it is not applied | it changes eligibility. The study is frozen, and eligibility is one of the frozen items |
| Status | **OPEN — proposal prepared, not applied** |

### 2.4 The `N5` proposal, with its cost

| Version | Requirement | Effect on a learner |
| --- | --- | --- |
| A (current) | a blanket "I do not know" plus one generic refutation | passes now |
| B | the blanket statement **and** one named evidence item | passes if the learner can name one thing they would check |
| C | one named evidence item **and** one reason it is the strongest | passes only if the learner can rank two options |

Proposal: **B**. It closes the defect without adding a ranking skill the session does not teach. C would raise
the bar beyond the session's content and change who is eligible, which the freeze forbids.

Effect: B changes eligibility for anyone who cannot name one item. That is the reason it stays a proposal and
not a change.

## 3. Accessibility and browser validation: the plan

The technical package has one browser, no screen reader, no real device and no independent reviewer. That is a
limit, not a defect, and none of these validations has happened.

| # | Validation | Method | Time | What it would catch |
| --- | --- | --- | --- | --- |
| 1 | second browser | load the three screens in Firefox and Safari (or Playwright's WebKit) at 1440 and 390 | 30 min | a transform or `backdrop-filter` that fails outside Chromium |
| 2 | screen reader | NVDA on Windows, VoiceOver on macOS; read the reconstruction screen top to bottom | 45 min | canvas-only content, unlabelled controls, focus order |
| 3 | real device | one phone at 390 CSS px, one tablet | 20 min | touch targets under 44 px, pinch behaviour |
| 4 | independent reviewer | a person who has not seen this conversation runs §3.1's five commands and reads `12` | 2 h | assumptions that only this package makes |

§3.1:

```text
node prototype/screen-tests.js
python3 integration/tools/check_numbers.py
python3 integration/tools/check_package.py
python3 prototype/stamp-version.py --check
python3 audit/2026-12-12/closure/tools/check_v3.py     # exits 2 on purpose
```

The four items are ordered by cost, and the first two find the most. The package may be handed to a reviewer
before any of them is done; the reviewer must be told which are outstanding.

## 4. Sources

### 4.1 The register, re-run

`audit/2026-12-12/closure/tools/check_sources.py`:

```text
urls found: 36     reachable: 24     not reachable: 12
```

All 12 failures are HTTP 403, HTTP 429 or a TLS error from the site, not a missing page. A reachable page is not
a verified claim, as `11` §6 says.

### 4.2 Content checks added this cycle

Two claims were read against their sources, not just fetched.

| Claim | Source | What the content says | Verdict |
| --- | --- | --- | --- |
| ten is a completion, `1 + 2 + 3 + 4` | Britannica, *Pythagoreanism*, "The harmony of the cosmos" | "The sacred decad (the sum of the first four numbers) has a cosmic significance in Pythagoreanism: its mystical name, *tetraktys* … implies 1 + 2 + 3 + 4 = 10" | **supports `P-10 DECAD`** |
| eleven and twelve are "beyond ten" | Etymonline, *twelve* | Old English *twelf* "twelve", literally "two left" (over ten); *eleven* "leave one"; the same formation appears in Lithuanian up to nineteen | **supports `P-11 BEYOND TEN`** |

The first source also lists the triangular numbers as 6, 10, 15, 21. It supports `P-06` only as *triangular*, and
does **not** say that 6 is a perfect number. The perfection of 6 is arithmetic (`1 + 2 + 3 = 6`), verified by
`check_numbers.py`, not by this source.

Content-checked in total: **4 of 24 reachable** (2 from earlier cycles, 2 here). The other 20 remain
`UNRESOLVED`, and no architectural claim rests on them.

### 4.3 Why the score does not change

The 20 unchecked sources are historical context. The architecture's claims now rest on the owner's words, on
arithmetic, and on the built software. A context source cannot make an architectural claim true, so leaving 20
unchecked costs the architecture nothing it was entitled to.

## 5. Independent review: the preparation

| Item | State |
| --- | --- |
| the five commands | §3.1, each with an expected result |
| the claims a reviewer can check without the owner | `12` §1–§5 |
| the claims only the owner can settle | `19`, four questions |
| what a reviewer must not be told | that any of §3 has been done; that the study is released |
| the ethics gate | `check_v3.py` exits 2 by design until an ethics basis exists. A reviewer must see that failure and not "fix" it |

### 5.1 What an independent reviewer would most likely find

Stated in advance, so the result can be compared:

1. That the ordinal reading is the strongest available and still an inference.
2. That `P-05` is the weakest row.
3. That the 42 cells cannot be filled and the package says so.
4. That the event model describes a situation better than an event, which §2 of `17` now concedes.
5. That the technical package is sound and the research release is not authorised.

If a reviewer finds something outside this list, that finding is the valuable one.

## 6. Verdict for this document

Two defects are closed with evidence from a test and a browser. One stays open because closing it would change a
frozen eligibility rule. The mathematics is corrected where it was wrong, including a withdrawn identity and a
withdrawn value. Four of 36 sources are content-checked and the rest are honestly labelled. The four outstanding
validations are planned, costed and not claimed.
