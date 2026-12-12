# Game 04 — claim-dependency audit

Release gate on learner-facing content. Owner: coordinator. Date: 12 December 2026.

**One-sentence verdict: Game 04 does not depend on the withdrawn 12x water ratio, it depends only on the existence of upstream water use — so it may be shown with one labelling condition, not with a number.**

## 0. Where the game actually is

The audit brief said `miniature-01.md`. **That is wrong.** Game 04 is specification 04 in `case-study-01-data-centres.md`, §8, lines 138-158. `miniature-01.md` holds Game 01 only.

| Artifact | File | Lines |
| --- | --- | --- |
| Game 04 "The Facility" | `case-study-01-data-centres.md` | 138-158 |

## 1. Every quantitative assertion in the specification

| # | Assertion | Line | Governing claim | Register status | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | "30 simulated days" | 146 | none — design parameter | — | **ILLUSTRATIVE** |
| 2 | "six meters" | 148 | none — design parameter | — | **ILLUSTRATIVE** |
| 3 | "a heat customer needing 60 °C" (level 3) | 152 | none — design parameter | — | **ILLUSTRATIVE** |
| 4 | "Levels 3+ include a burst" | 147 | none — design parameter | — | **ILLUSTRATIVE** |
| 5 | "No PUE and no WUE is ever scored" | 150 | `C-DATA-004` | `ANALYTIC` | **ACTIVE** |
| 6 | "the power station's water" (level 4 trap) | 153 | `C-DATA-002` in intent; see §2 | `WITHDRAWN` | **CONDITIONAL** |
| 7 | "A PUE of 1.08 … says nothing about useful work" (elsewhere in file) | 53 | `C-DATA-004` | `ANALYTIC` | **ACTIVE** |

**No figure from the register appears in the game specification at all.** There is no `1.52`, no `1.08`, no `12x`, and no Google percentage inside Game 04. The specification is a design document, and design parameters are not empirical claims.

## 2. The special focus: does level 4 depend on `C-DATA-002`?

The trap reads, verbatim:

> | The trap | **Level 4 is winnable only by counting the power station's water** |

The register says:

> | `C-DATA-002` | Upstream water is 12x on-site water | **Retracted: withdrawal and consumption were mixed** | `WITHDRAWN` |

**These are not the same dependency.** The trap needs one premise: *upstream water exists and is material*. The retracted claim asserted a second, stronger thing: *the ratio is 12 times*.

The retraction removed the magnitude, not the phenomenon. The same file records what survives, line 77:

> the upstream water in the electricity is plausibly **larger** than the water on site, by an unknown factor

And line 15 downgrades the 12x figure to `UNRESOLVED COMPARISON`, explicitly because withdrawal and consumption were mixed.

**So the allegation fails as stated.** Level 4 does not require the withdrawn ratio to be true. It requires the upstream term to be non-zero, and that survives the retraction.

## 3. What is still at risk

The design is sound; **the play materials are not yet safe.** Three exposures:

| Risk | Why it matters |
| --- | --- |
| A prototype that shows "12x" to make level 4 hard | Would teach a withdrawn figure. The specification does not forbid it |
| A player asking "how much water?" and a facilitator answering with a number | No supportable number exists in this corpus |
| The surviving premise is itself thin | Line 77 rests on an LBNL estimate the file says reached it second-hand, and line 162 confirms it was not opened |

## 4. Verdict

**YES WITH LABELLING.** Game 04 may be shown to a learner under one condition:

> The upstream water term is presented as a quantity of **unknown magnitude**, never as a ratio. The player counts it; the game does not name it.

Concretely, the specification should gain one line:

> **Upstream water:** a term of unknown magnitude, shown as an unnamed cost. It must never be given a number in play, because the ratio once used here was withdrawn.

## 5. What the corpus must not say

| Statement | Status |
| --- | --- |
| "Power stations use 12 times more water" | **Forbidden.** Withdrawn `C-DATA-002` |
| "Upstream water is larger, by an unknown factor" | Permitted, with the `UNRESOLVED` label |
| "The facility is 1.41 times worse than the frontier" | **Forbidden.** Withdrawn in revision 2 |

## 6. What this audit did not do

- Did not open the LBNL estimate or the Uptime reports.
- Did not inspect any play-test material, because none exists in the corpus.
- Did not change any corpus file.
- Did not verify the 60 °C level-3 figure against any heat-recovery source; it is marked ILLUSTRATIVE because no claim governs it.

**Open question for the owner:** level 4's difficulty currently rests on an unquantified term. A player may find it either trivially easy or arbitrary, and no test has been run.
