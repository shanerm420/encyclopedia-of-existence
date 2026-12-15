# Scientific evidence audit — 12 December 2026

**Scope.** The study's science as it stands at commit `528c41e`. One file was created (this one); no other
repository file was changed, no claim was renumbered, no status was altered, and the study remains frozen.

**Status of this audit.** Produced by an AI in this project. It is not independent human review, and it is
not a science review. It checks whether the project's own evidence records support the labels the project
puts on them.

**Access date for every external check:** 12 December 2026. **Files read:** `research/encyclopedia/claim-register.md`
(all), `research/architecture/learner-test-protocol.md` §5, both science reviews, both screens (current
head), `scripts/consistency_check.py` (read, not run for this audit).

## 1. Method

The register's own definitions are the standard applied:

- `VERIFIED` — "a source was inspected and establishes the claim as scoped".
- `QUOTED` — "a figure is reported from a source not inspected".
- `ANALYTIC` — "true by definition, arithmetic or theorem. Needs a calculation record, not a source".
- `CONTESTED` — "credible sources or methods disagree".

Each claim gets one disposition:

| Disposition | Meaning here |
| --- | --- |
| **SUPPORTED** | The record is adequate for the stated status: the arithmetic was recomputed, or the status honestly reports a limitation |
| **OVERSTATED** | The status claims more than the record shows |
| **UNSOURCED** | No source or record is named, so the claim cannot be checked |
| **NEEDS RECHECK** | A source is named, but no title, date, URL or record allows the check |
| **CONTESTED** | The record correctly reports genuine disagreement; not a defect |

## 2. Claim-by-claim result (22 claims)

| ID | Claim (short) | Status | Source or record given | Supports the status? | Disposition |
| --- | --- | --- | --- | --- | --- |
| `C-ENERGY-001` | ATP yield 29–32 per glucose | CONTESTED | "conventional range" | No source named | **NEEDS RECHECK** |
| `C-ENERGY-002` | ATP turnover 48–53 kg/day | ESTIMATE | `C-REC-001` | Arithmetic recomputed: 47.9–52.9 kg | **SUPPORTED** |
| `C-ENERGY-003` | Photosynthesis ceiling 4.6% / 6.0% | QUOTED | "original not opened" | Status honest; no source named | **UNSOURCED** |
| `C-ENERGY-004` | Achieved 2.4% / 3.7% | QUOTED | "no source opened" | Status honest; no source named | **UNSOURCED** |
| `C-ENERGY-005` | Ratios 1.92 and 1.62 | ANALYTIC | `C-REC-002` | Recomputed: 1.9167, 1.6216 | **SUPPORTED** |
| `C-ENERGY-006` | Carnot ceiling `1 − Tc/Th` | ANALYTIC | none ("—") | True; but ANALYTIC requires a calculation record and there is none | **SUPPORTED**, record missing |
| `C-ENERGY-007` | US fuel-to-electricity ≈ 37% | VERIFIED — EIA | no title, date or URL | Cannot audit | **NEEDS RECHECK** |
| `C-ENERGY-008` | T&D losses ≈ 5% | VERIFIED — EIA | no record | Cannot audit | **NEEDS RECHECK** |
| `C-ENERGY-009` | Li-ion above 150 Wh/kg | VERIFIED — NASA excerpt | an excerpt, not the source | Status stronger than the record | **OVERSTATED** |
| `C-ENERGY-010` | Efficiency = 3,412 ÷ heat rate | VERIFIED — EIA | no record | Cannot audit | **NEEDS RECHECK** |
| `C-CHEM-001` | Graphite stable below 400 K at ambient pressure | VERIFIED — IUPAC; White 2021 abstract | 400 K is not in the IUPAC entry I opened; White was read as an abstract | Status stronger than the record | **OVERSTATED** |
| `C-CHEM-002` | Forms ≈ 2 kJ/mol apart | QUOTED — PCCP 2019 abstract | abstract | Status honest | **SUPPORTED** |
| `C-CHEM-003` | Nucleation and interface, arrested by low mobility | CONTESTED | revision-2 correction | Status honest | **SUPPORTED** |
| `C-CHEM-004` | Catalysts change rate, not equilibrium | ANALYTIC | definitional | True by definition | **SUPPORTED** |
| `C-DATA-001` | PUE 1.52 | QUOTED — Uptime 2026 | survey named, no title or URL | Cannot audit | **UNSOURCED** |
| `C-DATA-002` | Upstream water 12× | WITHDRAWN | reason given | Correctly withdrawn | **SUPPORTED** |
| `C-DATA-003` | Google water +102%, electricity +106% | QUOTED — company-reported | no report named | Cannot audit | **UNSOURCED** |
| `C-DATA-004` | PUE is not useful computation | ANALYTIC | definitional | True by definition | **SUPPORTED** |
| `C-REL-014` | Climate contributes to dynastic collapse | CONTESTED | none | Status honest | **SUPPORTED** |
| `C-REL-023` | Combustion and respiration share the reaction | VERIFIED — stoichiometry only | no source | Cannot audit | **NEEDS RECHECK** |
| `C-REL-024` | DNA is a code | CONTESTED | none | Status honest | **SUPPORTED** |
| `C-REL-026` | The species concept | CONTESTED | none | Status honest | **SUPPORTED** |

**Counts:** SUPPORTED 11 (one with a missing calculation record), OVERSTATED 2, UNSOURCED 4, NEEDS RECHECK 5.
No claim in the register is `CONTRADICTED` by anything I checked.

## 3. The two load-bearing claims

### `C-ENERGY-006` — the ceiling

The identity is correct. `1 − 300/800 = 0.625`, and the protocol, both screens and the tests use 0.625. The
claim is `ANALYTIC`, so no source is needed; it needs a calculation record, and the register gives none. The
sum is trivial and repeated elsewhere, so this is a bookkeeping gap, not a risk to the number.

The risk is the **scope note**: "and the example is under review". The review that says so
(`reconstruction-science-review.md`) is itself stale (see §5), and no later record approves the 800 K / 300 K
example. So the identity is verified and the example's approval is unknown. The screen currently presents
the example to a learner only if a session is run, and none is authorised, so this is a gate, not a live
error.

### `C-CHEM-003` — the mechanism

The status is `CONTESTED`, the screen now says so at `reconstruction-diamond.html:170`, and protocol §5
allows a learner to accept or reject it. That is the right handling of an unsettled claim: report the
disagreement, do not score rejection as invention.

Two limits remain. The marker must apply the D7 rule, and no marker has been trained or tested. And the
contested note is inside the evidence the learner reads, so the learner is told which mechanism is
disputed — honest, but it also flags the expected answer. That is D-19, still partly open.

## 4. The external check I could make

**IUPAC Gold Book, entry D01671, "diamond"** — `https://goldbook.iupac.org/terms/view/D01671`, accessed
12 December 2026; the archived copy at `https://www.old.goldbook.iupac.org/html/D/D01671.html` gives the
figures the current page renders without them. Text: diamond is "thermodynamically stable at pressures above
6 GPa at room temperature and metastable at atmospheric pressure".

- **Supports** the screen's Fact 2 (`6 GPa`) and the metastability half of `C-CHEM-001`.
- **Does not state** the 400 K threshold. That figure belongs to White 2021, which the register says was read
  as an abstract.
- The source is a 1995 IUPAC recommendation, last updated 2014. It is a stable reference, not a current
  research finding. That is acceptable for a definition and not acceptable as the sole basis for a
  temperature-scoped claim.

I did **not** open White 2021, PCCP 2019, any EIA page, the Uptime survey, the Google report or the NASA
item. The register gives no URL for any of them.

## 5. Are the science reviews current? No.

Both reviews describe earlier versions of the screens. The mismatch is not cosmetic: one review's central
finding is false against the current file.

| Review statement | Current file | Verdict |
| --- | --- | --- |
| "A steam plant takes heat from a hot reservoir at 800 K" (`reconstruction-science-review.md:26`, `:85`) | "An illustrative heat engine takes heat from a hot reservoir at 800 K" (`reconstruction.html:211`) | **Stale.** The word "steam" is gone |
| "Your number and the **measured ceiling** disagree" (`:48`, `:76`) | Step 3 says "Your number was above the ceiling", "matched", or "below" (`reconstruction.html:220–235`). No "measured ceiling" in either screen | **Stale and now wrong as a description** |
| W3 asks for "an upper bound for a reversible engine, not an efficiency any real plant reaches" (`:95–100`) | Present at `reconstruction.html:233` | **Recommendation already applied; review not updated** |
| "A search of the file for `nucleation`, `interface` … returns zero hits" (`diamond-scenario-science-review.md:35–36`) | "needs a start (nucleation) and then an interface that moves through the crystal" (`reconstruction-diamond.html:170`) | **Contradicted by the file.** The review's main finding is false against the current screen |
| "The screen never mentions 6 GPa" (`:84`) | "It is the stable form at high pressure, above about 6 GPa" (`:169`) | **Contradicted by the file** |
| The 2 kJ/mol figure is "presented with no such qualification" (`:60`) | "Sources differ on the exact value, so treat the number as an order of magnitude" (`:168`) | **Recommendation already applied** |
| Line references 189–192 | The facts now sit at `:168–170` | **Drifted** |

**Consequence.** A reader who trusts either review is reading a different instrument. The engine review's
verdict "YES WITH CHANGES" cannot be used as approval of the current screen, because the changes it asked
for were partly made and never re-reviewed. The diamond review would send an editor to add a mechanism and a
pressure boundary that are already there, while missing the real remaining issue (D-19: the expected
mechanism is inside the evidence).

D-17 is therefore **confirmed open**, and its severity is higher than "stale": the diamond review is
misleading about the artifact it claims to review.

## 6. Protocol §5 against the register

| §5 row | Register | Match? |
| --- | --- | --- |
| Engine: 1 − 300/800 = 0.625, upper bound, `C-ENERGY-006` (ANALYTIC) | Same | **Yes** |
| Diamond: graphite stable below 400 K, ≈2 kJ/mol, `C-CHEM-001`, `C-CHEM-002` (`VERIFIED`, `QUOTED`) | Same statuses | **Yes**, but both inherit `C-CHEM-001`'s overstatement |
| Diamond contested: nucleation/interface `C-CHEM-003` (CONTESTED), reveal says so | Same | **Yes**, and the reveal does say so at `:170` |

The table is aligned. Its weakness is inherited, not local: it repeats `VERIFIED` for a claim whose
temperature scope rests on an abstract.

## 7. Citation-chain defects (new findings from this pass)

| # | Finding | Evidence | Effect |
| --- | --- | --- | --- |
| S1 | No claim in the register carries a title, year, DOI or URL for its source | `claim-register.md` §3–§6: 15 of the 18 science claims have no record at all; the other three point to internal calculation records, and `C-REC-001` uses the ATP yield it is meant to support as an input | `VERIFIED` and `QUOTED` cannot be audited by a second reader |
| S2 | `ANALYTIC` claims need a calculation record; `C-ENERGY-006` has none | `claim-register.md:60`; compare `C-ENERGY-005`, which has `C-REC-002` | Bookkeeping gap; the arithmetic is nevertheless correct |
| S3 | Six defect dispositions and the revision-3 row say "commit pending" | `claim-register.md:125`, `:127`, `:137` | The tree is committed at `8cadd70` and `528c41e`; the register misstates its own state |
| S4 | The register says "Revision 3 … commit pending" | `:137` | Same; a reader cannot tell whether revision 3 is in force |
| S5 | Neither science review has a date, a reviewer identity or a screen version | both review headers | A review cannot be tied to the artifact it judged. This is the root cause of D-17 |

## 8. The claim I can least support

**`C-CHEM-001` as scoped: "graphite is more stable than diamond below 400 K at ambient pressure".**

The only source I could open gives a **pressure** criterion — metastable at atmospheric pressure, stable
above 6 GPa — and no 400 K threshold. The 400 K figure comes from White 2021, recorded as an abstract. Two
things could be true: White 2021 may state it exactly, and the register may quote it correctly. I cannot
confirm either from the record. Under the register's own definition, that makes the claim `VERIFIED` on the
strength of a source that was not fully inspected, which is what `QUOTED` is for.

This matters beyond bookkeeping. `C-CHEM-001` is one of the two facts the diamond scenario is built on, and
protocol §5 repeats it to the marker as established.

## 9. What would change this verdict

1. **A source record per claim:** authors, title, journal or publisher, year, DOI or URL, access date, and
   the exact sentence relied on. One row each. Without this, no `VERIFIED` label is reproducible.
2. **Re-review both screens as they stand**, with the screen file hash and the claim IDs in front of the
   reviewer. Retire the two existing reviews as historical, or mark them "v2 only".
3. **Resolve the `C-CHEM-001` scope:** either narrow the claim to "atmospheric pressure, room temperature"
   (which IUPAC supports) or keep 400 K and cite White 2021 in full.
4. **Record the approval of the 800 K / 300 K example**, or withdraw it. The register's "under review" note
   has been open since revision 3.
5. **Fix the "commit pending" rows** so the register describes the committed tree.

None of these changes a study condition. All five are documentation and review actions, and all five must
close before a human reviewer can check the science.

## 10. Limits

- I opened one external source. Everything else is judged against the project's own records.
- I did not run `scripts/consistency_check.py` for this audit; its status is reported elsewhere.
- I did not assess whether the screens teach well, only whether their science claims are supported.
- I did not change any claim status, and I make no claim that the register is now correct.
