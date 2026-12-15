# 00. Gap-to-action map

**What was already complete, what was partial, what was outstanding — and what happened to each.**

| Deliverable | Before this pass | Now | File | Grade |
| --- | --- | --- | --- | --- |
| A. Executive summary | 23-doc audit summary | rewritten for closure | `A-updated-executive-summary.md` | written |
| B. Repository integrity | 5-file sample; 283/284 unexplained | **283/283, explained, scripted** | `B-repository-integrity.md` | **TESTED** |
| C. Source register | 1 of 36 checked | **36 enumerated; 2 claims read** | `C-source-verification-register.md` | **PARTLY** |
| D. Study-doc verification | 3 changes noted, not verified | **verified; 4 edits; no participant text** | `D-study-document-verification.md` | **TESTED** |
| E. V3 test package | v2 suite, wrong contract | **36 invariants; 20/20 mutations** | `E-v3-test-package.md` | **TESTED, not validated** |
| F. Browser and accessibility | textarea open; 10/12 checks | **fixed; re-measured; 2 new defects** | `F-browser-and-accessibility.md` | **TESTED (one engine)** |
| G. Principality definitions | none | **13 records: 12 UNDEFINED, 1 PROPOSED** | `G-...md`, `registry/principalities.json` | **MEASURED** |
| H. Relationship matrix | none | **169 cells: 144 unknown, 12 proposed** | `H-...md`, `registry/principality-matrix.csv` | **MEASURED** |
| I. Maths and geometry | 8 equations verified | **categorised; slope UNRESOLVED** | `I-mathematical-analysis.md` | **PARTLY** |
| J. Defect register | 46 rows, 18 closed | **48 rows, 19 closed, 25 open** | `J-...md`, `system/10-defect-register.csv` | **RECONCILED** |
| K. Ethics status | 4 gates closed | **unchanged, freeze intact** | `K-ethics-status.md` | **UNCHANGED** |
| L. Verification package | none | **runnable by a stranger** | `L-...md` | **READY FOR REVIEW** |
| M. Completion spec | none | **two releases, stop rule** | `M-completion-specification.md` | **WRITTEN** |
| N. Integration report | none | **14 rows; 3 breaks named** | `N-integration-report.md` | **WRITTEN** |
| O. Verdict | NOT READY | **NOT READY, with evidence** | `O-readiness-verdict.md` | **DECIDED** |

## Real progress vs paperwork

**Real (behaviour changed or measurement newly possible):**

- textarea fixed and re-measured; favicon fixed; console empty;
- hash sweep runs and explains its own coverage;
- v3 checker catches 20 deliberate breaks;
- defect register regenerated from its source, one verified closure, two new findings;
- principality and relationship registers exist and can be counted.

**Paperwork only (and labelled as such):**

- G and H do not define anything; they measure the absence;
- C does not verify 34 of 36 sources;
- M does not release anything; it defines when release could be considered;
- N connects what exists and names what does not.

## Explicitly not done

- No principality invented. No definition moved off UNDEFINED without a source.
- No participant contact, no recruitment, no session.
- No consent, eligibility, allocation or authorization change.
- No push, no remote.
- No v2 suite run, because it tests the old contract.
- No second browser, no screen reader, no markers: unavailable, recorded as blocked.
- The 30 rubric cases: not run, needs two humans.
- The slope: UNRESOLVED, no value assigned.
