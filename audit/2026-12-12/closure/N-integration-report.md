# N. Integration report

**Question:** do the parts operate as one system, or as thirteen documents that mention each other?

## 1. The chain, row by row

| Requirement | Form that carries it | Test | Evidence | Status |
| --- | --- | --- | --- | --- |
| R01 a learner reconstructs, not confirms | screens: seven sections, inert until commit | 41 component tests; browser walk | screenshots, records | **CONNECTED** |
| R02 "nothing survived" is a valid answer | `isNothing(...) || length >= 20` in both screens | screen tests; v3 invariant + mutation | 41/41; 20/20 | **CONNECTED** |
| R03 a record can be identified | `SCREEN_VERSION` + FNV hash line | v3 invariant | text check | **PARTLY** — literal version, not a file hash (N4) |
| R05 gate has four outcomes and two routes | protocol §4–§6; packet Route column | v3 invariants R05; mutations | 36/1; 20/20 | **CONNECTED (text only)** |
| R06 three flags incl. OVER-KEEP | protocol §5; packet table | v3 invariants R06 | text check | **CONNECTED (text only)** |
| R07 two human markers | protocol §8; packet | v3 invariant | text | **NOT EXERCISED** — no markers exist |
| R08 third marker decides | protocol §8 | v3 invariant | text | **NOT EXERCISED** |
| R09 denominator fixed before data | protocol §9 | v3 invariant | text | **NOT EXERCISED** |
| R10 control pack ready | control pack, two scenarios | v3 invariant | text | **NOT RUN** — pack never used |
| R13 ethics gate | no file | `check_v3` fails | exit 2 | **BROKEN BY DESIGN (gate closed)** |
| R18 contested claim shown | diamond reveal | v3 invariant | text | **CONNECTED** |
| Architecture: 13 principalities | 0 definition files | none | register | **NO IMPLEMENTATION** |
| Numerical claims | prose and equations | calc checks in 04/06 | arithmetic | **CONNECTED to prose, not to software** |

Eleven of fourteen rows connect. Three do not: ethics, principalities, and the marker-dependent rules that
no test can exercise without humans.

## 2. Contradictions found

| # | Contradiction | Resolution |
| --- | --- | --- |
| 1 | Audit said 284 manifest entries; the file holds 283 | **fixed**: 284 files minus the manifest itself; sweep now proves it |
| 2 | Protocol gate table lacked CAUTIOUS; packet said two flags | **fixed** earlier; now enforced by v3 invariants and mutations |
| 3 | Science reviews describe v2 screen text | **OPEN** (D-17); cannot be fixed without a reviewer |
| 4 | Route C can pass on a blanket doubt plus generic refutation | **OPEN** (N5); a design fix, needs owner |
| 5 | A refresh destroys a session, but nothing in the protocol says so | **OPEN** (N9); no requirement covers it |

## 3. Missing connections

- **No requirement covers session durability.** N9 exists because the system has no answer, not because a
  requirement was missed.
- **No test exercises Route C's decision logic.** The text is checked; the judgement is not.
- **The architecture does not reach the software.** No screen section is generated from a principality, a
  process or a dimension. The six-by-seven grid appears in documents, not in code.
- **The numerical model is not represented in the implementation.** No screen displays 42, 91 or 13 as a
  structural quantity. That may be correct; it means the maths is a separate artefact, not an integrated one.

## 4. Duplication

The two screens duplicate the scoring functions inline: `longestRun`, `jaccard`, `isNothing` exist twice.
Both had to be fixed for the textarea and the favicon. This is a real maintenance risk: a fix applied to one
screen can silently miss the other.

**I-01 (risk, not a defect):** shared behaviour is duplicated rather than imported. Severity LOW. A shared
module would fix it, but it is an optional enhancement, not a release blocker.

## 5. Implementation without requirement

- The favicon link serves no requirement; it removes a console error. Harmless.
- `SCREEN_VERSION` exists but is a literal string; the hash line is generated. The requirement (identify
  the exact form) is only partly met.

## 6. Verdict

The software, its tests and its evidence form a chain that holds for the screen behaviour. The study pack
forms a separate chain that is text-checked but not exercised. The architecture forms a third chain that is
not implemented at all. **Integration is real at the software layer and absent at the architecture layer.**
That is the accurate description, and it is why the verdict cannot be "ready".
