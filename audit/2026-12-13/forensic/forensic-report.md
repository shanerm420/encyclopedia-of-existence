# Forensic change audit — 13 December 2026

**Assignment:** FREEBUFF MASTER ASSIGNMENT — forensic change audit.
**Mode:** investigation only. No source file, study document, participant record, consent text or
historical report was changed.
**Repository examined:** one Git repository at `/workspace/chats/85ebc9324b1bade1c808de38`.
**HEAD at audit:** `3cd708d9c5ab23bc96b736ae58b6b4f2f376e147` (`3cd708d`).
**Work products:** this report and 11 machine-readable files in this directory.

**What this audit did.** It read Git history, counted files at each reference commit, followed the
implementation paths, re-ran the safe gates, rebuilt the generated field in a disposable copy, and compared
the documents with the code. It did not run a session, did not open a browser today, and did not contact a
person.

---

# Deliverable A — Executive summary

## What was found

There is **one repository**, not two. The FreeBuff study and the Encyclopedia of Existence are two project
areas inside one Git history. They share one HEAD: `3cd708d`. The reported Encyclopedia baseline `4632b6b`
is an ancestor, not the current commit.

The repository has **20 commits in one linear chain**, **411 tracked files**, **no remote**, **two tags** and
**no submodules**. The work is real and committed. Nothing was pushed.

The FreeBuff study is **still frozen**. Its instrument builds and its component tests pass: **76 of 76**
screen tests. But the research release is **NOT READY**. Five ethics and privacy blockers remain open, and
no independent reviewer, marker or session exists.

The Encyclopedia of Existence passes its gates: **1681 package checks, 88 number checks, 20 of 20 mutations**,
and both 42-row outputs rebuild **byte-identically**. Its field register still reads **4 TESTED, 0
OBSERVATION, 38 QUESTION**. Its conceptual framework is still **0 of 13 defined**, with **144 of 156**
off-diagonal relationships unknown.

## What changed since the reported baselines

- Since the audited baseline `8cadd70`: **127 files added, 8 modified, 0 deleted, 0 renamed**.
- Since the closure state `49937cf`: **56 files added, 7 modified**.
- Since the reported Encyclopedia baseline `4632b6b`: two commits, which add the replay tool and correct
  one timing claim.
- Tracked files: 284 → 288 → 353 → 355 → 411. These are snapshots, not contradictions.

## The important discrepancies

1. **The two projects are not two repositories.** Their commits and test counts must be separated by area,
   not by repository path.
2. **The 13 names in the assignment are not the 13 labels in the register.** The register uses UNITY,
   DUALITY, TRIAD and others, and marks them as owner labels not present in the repository. Only
   "Universal Reconnection" overlaps. The traceability CSV uses the assignment's names as tags. Two
   vocabularies are in use.
3. **The counts in earlier reports are historical.** 41/41 was true at `528c41e`; 53/53 at `358f5f3`; 76/76
   now. 1664/0 was true at `4632b6b`; 1681/0 now. 288 and 355 were true at their own commits.
4. **The traceability register is stale.** It still records R20 (layout) as FAILED and R12 as 41/41, although
   both were later fixed. It records R11 as a 5-file sample, although a full sweep exists.
5. **The defect register conflicts with the repair log on D-29.** The repair log says PARTLY and unverified;
   the register says CLOSED. A later browser check supports closure in one engine only.
6. **Both science reviews are stale.** They were last changed at `8cadd70`. The diamond review says the
   mechanism is absent; the current screen states nucleation and interface movement.
7. **A Python build-cache file is tracked.** At the start of this audit the checked-out tree was missing
   `audit/2026-12-12/closure/tools/__pycache__/check_v3.cpython-312.pyc`, so the tree was dirty. Running the
   checker recreated it and the tree became clean. A cache file should not be in version control.
8. **The README is stale.** It says `research/` is empty. The tree has 54 Markdown files under `research/`.

## What is verified

- The full hash sweep: 283 of 283 manifest entries match at HEAD; 0 modified, 0 missing; the 283-vs-284
  difference is the manifest itself.
- All gate results listed in Deliverable H, run today at this HEAD.
- The field rebuild: both CSVs are byte-identical to the committed files.
- The commit chain and ancestry of every named commit.
- The study's implemented record fields and route branches in the current screens.

## What remains uncertain

- Whether a second copy of either project exists outside this workspace.
- Whether any work existed before the first import commit `e9cefd7`.
- Whether any participant contact occurred. No session artefact exists, but a repository cannot prove a
  negative about the world.
- The meaning of the 13 principality names, the six processes, the seven dimensions, the role of Time, and
  the Inside case. These are owner decisions, not audit findings.

---

# Deliverable B — Repository identity report

| Item | Value |
| --- | --- |
| Repository | `freebuff-study-and-encyclopedia` (descriptive name; the repository has no remote name) |
| Absolute path | `/workspace/chats/85ebc9324b1bade1c808de38` |
| Git root | same path; one `.git` directory; no nested `.git` |
| Branch | `freebuff/85ebc9324b1bade1c808de38` |
| HEAD | `3cd708d9c5ab23bc96b736ae58b6b4f2f376e147` |
| HEAD time (UTC) | 2026-12-13 07:37:28 +0000 |
| HEAD author | Buffy |
| Working tree | clean after the checks; one tracked cache file was missing at the start |
| Staged changes | none |
| Unstaged changes | none after the checks |
| Untracked | `audit/2026-12-13/` only (this audit) |
| Tracked files | 411 |
| Commits | 20, linear |
| Branches | `freebuff-base` at `e9cefd7`; the working branch at HEAD |
| Tags | `audit-baseline-2026-12-12` → `8cadd70`; `closure-start-2026-12-12` → `f12fbf8` |
| Remotes | none |
| Submodules | none |
| Worktrees | `/workspace/repo.git` (bare) and this chat worktree |
| Size | 8.3 MiB working tree; 6.73 MiB loose Git objects |
| Ignore file | none |

## Are there two repositories?

No. There is one Git root and one history. The two projects are areas:

| Area | Main paths | Evidence of identity |
| --- | --- | --- |
| FreeBuff research study | `research/architecture/`, `prototype/`, `audit/2026-12-12/` | learner protocol, screens, marker packet, defect register |
| Encyclopedia of Existence | `integration/`, `recovery/`, `registry/`, `framework/`, `src/framework/`, `content/principalities/` | 42-cell field, generators, principality register, recovery set |
| Shared | `audit/`, `corpus/`, `verified-corpus/`, root scratch files | used by both areas or by neither |

The identity test was content, not directory name: the study documents cite the screens; the field documents
cite the six-by-seven matrix; neither cites the other as a dependency. The audit map records that separation
explicitly (`system/07` §4: the framework and the study "do not depend on each other").

**Cannot determine:** whether another checkout or archived copy exists outside this workspace. No remote is
configured, so no server-side copy can be checked from here.

---

# Deliverable C — Git chronology

All six named reference commits exist. All are ancestors of HEAD. The history is linear: 19 commits have
one parent; one is the root.

```text
e9cefd7  Initial cloud project                      (empty tree)
49e4e8d  Import cloud project files                  (empty tree)
8cadd70  Fix the audit baseline in version control   (284 files; tag audit-baseline-2026-12-12)
528c41e  Repair the screen, the rubric, control arm  (288 files)
f12fbf8  Add the massive system audit...             (326 files; tag closure-start-2026-12-12)
7e3c383  Close the audit gaps...                     (353 files)
49937cf  Add the integrity report and work log       (355 files)
358f5f3  Recover the architecture...                 (370 files)
244bc25  Correct the recovery work log...
1e4b441  Integrate the architecture into one model   (387 files)
f52ae25  Audit the integrated model...               (398 files)
1cc7921  Close two defects...                        (405 files)
9234157  Correct the owner package...
d9c58b1  Record the owner's cell rule...             (406 files)
4770b81  Carry the provenance of every row label...
4973c40  Record that one of the seven definitions...
e294c07  Put the 42-cell field to work...            (409 files)
4632b6b  Test the register's own reliability...      (409 files)
fa0bfa2  Audit the four tested rows...               (411 files)
3cd708d  State the timing spread exactly...          (411 files; current HEAD)
```

| Check | Result |
| --- | --- |
| `8cadd70` exists | yes |
| `8cadd70` ancestor of HEAD | yes |
| `528c41e` ancestor | yes |
| `f12fbf8` ancestor | yes |
| `7e3c383` ancestor | yes |
| `49937cf` ancestor | yes |
| `4632b6b` ancestor | yes |
| Current HEAD later than `49937cf` | yes, by 13 commits |
| Current HEAD later than `4632b6b` | yes, by 2 commits |
| Rewritten history | no evidence; reflog is linear and matches the commit chain |
| Merge commits | none |
| Deleted files in the whole range | none |
| Renames | none |
| File modes | all 411 tracked files are regular mode 100644; 0 executable; 0 symlink; no mode change |

**Authorship.** The first five commits name `Freebuff`; the other 15 name `Buffy`. The repository records no
person as author. This audit does not attribute work to a person.

**Time.** Commit times run from 2026-12-12 00:32:29Z to 2026-12-13 07:37:28Z. The work-log documents record
short active intervals, not six-hour sessions. This audit makes no claim about time beyond the recorded
commit times.

**Full data:** `commit_chronology.csv` (20 rows, with parent, files, insertions, deletions and file
count), `commit_file_changes.csv` (480 per-commit path rows) and `event_ledger.csv` (25 events, with
source, evidence, test status, effect and confidence).

---

# Deliverable D — File change inventory

| Range | Added | Modified | Deleted | Renamed | Unchanged |
| --- | --- | --- | --- | --- | --- |
| `8cadd70..HEAD` | 127 | 8 | 0 | 0 | — |
| `49937cf..HEAD` | 56 | 7 | 0 | 0 | 72 |

The eight files modified since the baseline:

1. `audit/2026-12-12/defect-register.md`
2. `prototype/reconstruction-diamond.html`
3. `prototype/reconstruction.html`
4. `research/architecture/OWNERSHIP.md`
5. `research/architecture/learner-recruitment-pack.md`
6. `research/architecture/learner-test-protocol.md`
7. `research/architecture/marker-packet.md`
8. `research/architecture/protocol-revision-plan.md`

The seven modified since `49937cf`:

1. `audit/2026-12-12/closure/artifacts.sha256`
2. `audit/2026-12-12/system/10-defect-register.csv`
3. `audit/2026-12-12/system/tools/make_defect_csv.py`
4. `prototype/reconstruction-diamond.html`
5. `prototype/reconstruction.html`
6. `prototype/screen-tests.js`
7. `registry/principalities.json`

The inventory CSV is authoritative.

**Complete inventory:** `file_change_inventory.csv` (135 rows). Each row gives the path, the change since
the baseline, the change since `49937cf`, the category, the project area, whether it is tracked now, and
whether the hash sweep covers it. `commit_file_changes.csv` gives the per-commit file list (480 rows).

**Classification summary:**

| Category | Rows |
| --- | --- |
| Documentation (`.md`) | majority |
| Data (`.csv`, `.json`, `.txt`, `.sha256`) | registers, manifests, logs |
| Script (`.py`) | generators, checkers, replay tool |
| Code (`.js`, `.html`) | two screens, one harness, one architecture page, one perspective page |
| Image (`.png`) | browser evidence |
| Placeholder (`.gitkeep`) | empty surfaces |

**Untracked:** none at the start. This audit adds `audit/2026-12-13/` as untracked. It is deliberately not
committed.

**Added files that need a reviewer's attention:**

- `integration/tools/replay_tests.py` — holds the four test fixtures and appends the evidence log.
- `integration/field-tests/replay-log.txt` — append-only raw results; two blocks.
- `registry/principalities.json`, `registry/principality-matrix.csv` — generated registers.
- `recovery/browser/*.png` — browser evidence; binary, not re-checked today.
- `audit/2026-12-12/closure/tools/__pycache__/check_v3.cpython-312.pyc` — a build cache file in version
  control. This is a hygiene defect, not a source file.

**Missing files:** none from the baseline. Zero removed.

---

# Deliverable E — Hash reconciliation

**Command:** `python3 audit/2026-12-12/closure/tools/hash_sweep.py`
**Algorithm:** SHA-256.
**Manifest:** `audit/2026-12-12/baseline-sha256.txt`.
**Result at HEAD:** 283 match, 0 modified, 0 missing, coverage explained, exit 0.

```text
baseline files at 8cadd70: 284
manifest entries: 283
in baseline, not in manifest: ['audit/2026-12-12/baseline-sha256.txt']
in manifest, not in baseline: []
match: 283  modified: 0  missing: 0
added since 8cadd70: 127  removed: 0  changed: 8
coverage explained: True
sweep_exit=0
```

## The four counts, reconciled

| Count | What it measures | Commit | Arithmetic |
| --- | --- | --- | --- |
| **284** | tracked files at the audited baseline | `8cadd70` | base |
| **283** | manifest entries | `8cadd70` + manifest | 284 − the manifest itself |
| **288** | tracked files after the repair | `528c41e` | 284 + 4 repair files |
| **353** | tracked files after the closure pass | `7e3c383` | 284 + 69 added |
| **355** | tracked files after the integrity report | `49937cf` | 284 + 71 added |
| **69** | files added between baseline and closure | `7e3c383` | 353 − 284 |
| **127** | files added between baseline and HEAD | `3cd708d` | 411 − 284 |
| **411** | tracked files at HEAD | `3cd708d` | measured |

**Conclusion:** the figures are compatible. They are not five measurements of one snapshot. A report that
uses 288 or 355 as "the current count" is describing a past commit.

**Limit:** a matching hash proves that the bytes equal the manifest. It does not prove that the content is
correct, complete or well written.

**Side effect:** the sweep rewrites `hash-sweep.csv`. The rewritten file is byte-identical to the committed
file; `git status` stayed clean after the run.

---

# Deliverable F — FreeBuff study status

## The freeze

| Item | State | Evidence |
| --- | --- | --- |
| Study frozen | **yes** | protocol line 3; ethics status K |
| Participant contact | **no evidence** | no session record, no consent form, no data file |
| Sessions run | **0** | no record |
| Recruitment authorisation | **none** | protocol §10: "not permission to begin recruitment" |
| Sample authorisation | 12 sessions: 10 screen + 2 control | protocol §10, exact split |
| Ethics basis | **absent** | no file; `check_v3.py` R13 fails |
| Independent reviewer | **none** | no signature |
| Markers | **none** | no training, no kappa |

The absence of a session record is evidence about the repository, not proof about the world. A person could
have run a session without committing a record. No such record exists here.

## What is implemented in the screens

The current screens (`reconstruction.html`, `reconstruction-diamond.html`) implement:

| Repair | Implemented? | Evidence |
| --- | --- | --- |
| Result-dependent diagnosis | yes | three routes: HELD, UNCERTAIN, RECONSTRUCT |
| Above / matched / below paths | yes | branch text at 0.625, 0.75, 0.50; tests |
| Matched result not called a failure | yes | "Recorded"; explanation kept |
| "My explanation still holds" | yes | option `held` |
| "I am not sure" | yes | option `unsure` |
| "Nothing" accepted | yes | `isNothing()` |
| "Nothing survived" accepted | yes | `isNothing()` |
| Evidence text recorded | yes | `Evidence shown (verbatim)` |
| Screen version recorded | yes | `Screen version:` |
| UTC timestamps | yes | `Committed at`, `Finished at` |
| Route recorded | yes | `Route:` |
| Option label and slug | yes | `Assumption identified: label [slug]` |
| Typed number recorded | yes | `Original prediction` uses `predText` |
| Two copied-run counts | yes | from the original and from the evidence |
| Content hash | yes | FNV-1a 32-bit, labelled "not cryptographic" |
| Copy guard against the reveal | yes | `evRun < 6` check |
| CONTESTED claim marked | yes | diamond reveal text |
| Session survives refresh | yes | `sessionStorage` draft; restore; clear on copy |
| Large paste bounded | yes | indexed `longestRun`; early stop |

## What is not implemented in code

| Repair | Where it lives | Status |
| --- | --- | --- |
| CAUTIOUS gate | protocol §4, marker packet | text only; no scripted test |
| Route C | protocol §6 | text only; N5 says a blanket "I do not know" may pass |
| D3 ≥ 2 | protocol §4 | text only; no marker has applied it |
| OVER-KEEP | protocol §5 | text only |
| NOTHING-TO-KEEP | protocol §4 | text only |
| D4 cap at 1 | protocol §4 | text only; the screen records the run |
| Two human markers | protocol §1 | rule only; no humans |
| Third-marker dispute | protocol §6 | rule only; no pool |
| Denominator | protocol §6 | rule only; no analysis script |

This is the central distinction: **the software records; the humans score.** Passing screen tests do not test
the rubric.

## Test and status history

| Commit | Screen tests | Package checks | Event |
| --- | --- | --- | --- |
| `8cadd70` | — | — | audited v2 baseline, 284 files |
| `528c41e` | **41/41** | — | repair commit, 288 files |
| `7e3c383` | 41/41 | — | closure pass, 353 files |
| `49937cf` | 41/41 | — | integrity report, 355 files |
| `358f5f3` | **53/53** | — | N9/N10 fixes, 370 files |
| `1cc7921` | 76/76 (later) | — | version stamping; screens last changed |
| `4632b6b` | 76/76 | **1664/0** | field tests added |
| `3cd708d` | **76/76** | **1681/0** | current HEAD |

The historical counts were re-run in clean archives and confirmed at their own commits. They are not current
counts.

## The browser gap

The screens were checked in **one Chromium** at 1440×900 and 390×844 on 2026-12-12. The checks covered the
result branch, `inert`, focus, Tab order, field height, console errors and a 10,000-character paste. They did
not cover:

- a second browser engine (Firefox, Safari);
- a screen reader;
- a keyboard-only user who is not the operator;
- a real mobile device;
- zoom, high contrast or forced colours;
- more than two viewport sizes;
- long-term behaviour under repeated use.

The 76/76 harness runs the page script in a DOM stub, not a browser. It is a component test. It is not a
layout or accessibility test.

---

# Deliverable G — Defect register

Source: `audit/2026-12-12/system/10-defect-register.csv`, 48 rows.
History: `defect_history.csv`, 48 rows.

| Status | Count |
| --- | --- |
| CLOSED (plain or qualified) | 21 |
| PARTLY | 3 |
| OPEN | 23 |
| INFO | 1 |
| **Total** | **48** |

Open by severity: 1 CRITICAL, 8 HIGH, 9 MEDIUM, 5 LOW.

## The snapshots reconcile

| Time | Closed | Partly | Open | Info | Total |
| --- | --- | --- | --- | --- | --- |
| After `528c41e` (repair log) | 14 listed (+ D-38 tooling) | 4 | 18 | 1 | 38 register rows |
| After `7e3c383` (closure J/A) | 19 | 3 | 25 | 1 | 48 |
| After `358f5f3` (recovery 07) | 21 | 3 | 23 | 1 | 48 |

The counts are sequential, not contradictory. The register gained 10 new rows (N1–N10) during the audit
and closure.

## Key open defects, with the original wording

- **D-03, CRITICAL:** no ethics or legal basis is recorded for adults. The only ethics gate covers minors.
  Verified open: no ethics file exists.
- **D-07, HIGH:** the screen supplies the formula, the mechanism and the shape of the prediction and
  refutation. Open.
- **D-14, HIGH:** withdrawal cannot recall the two marker copies; consent forms and the name key are outside
  the retention table. Open.
- **D-15, HIGH:** free-text answers can identify a person, place or school; no redaction step exists. Open.
  Protocol line 436 still says "not identifiable".
- **D-16, HIGH:** no security or incident plan: plain-text records, no storage location, no access control,
  no breach procedure. Open.
- **D-17, HIGH:** both science reviews describe text no longer present. Verified open: both files last
  changed at `8cadd70`; the diamond review says the mechanism is absent, while the current screen states it.
- **N5, HIGH:** Route C can pass on a blanket "I do not know" plus a generic refutation. Open.
- **N4, MEDIUM:** `SCREEN_VERSION` is a literal string, not a file hash or commit ID. Open.
- **N3, N6, N7:** duration mismatch, one rate for three branches, and a worked example that predates
  OVER-KEEP and Route C. Open.

## Are any closures wrong?

No closure is proven false. Four closures are **documentary**, not verified by use:

| Defect | Closed as | Limit |
| --- | --- | --- |
| D-08 | control pack exists | never run, never reviewed |
| D-09 | NOTHING-TO-KEEP rule | no marker has applied it |
| D-10 | D3 ≥ 2 and OVER-KEEP | no marker has applied it |
| D-13 | two human markers required | no humans exist |

**D-29 is a register conflict.** `repair-log-2.md` says PARTLY and "unverified"; the CSV says CLOSED. The browser checks B2–B5 at 19:40–19:44Z tested `inert`, focus and Tab order in one engine. Closure F says CLOSED with
that limit. The closure is supported for one engine only. The two documents should agree.

---

# Deliverable H — Test and validation report

All commands below ran at HEAD in this session, before 16:41Z. Exact per-command clock times were not
captured; the order is the order shown. Historical checks ran in clean `git archive` copies.

| ID | Test | Command | Result | Exit |
| --- | --- | --- | --- | --- |
| T01 | Screen harness | `node prototype/screen-tests.js` | **PASS 76 of 76** | 0 |
| T02 | Package gate | `python3 integration/tools/check_package.py` | **checks 1681, failed 0** | 0 |
| T03 | Number gate | `python3 integration/tools/check_numbers.py` | **checks 88, failed 0** | 0 |
| T04 | Version stamp | `python3 prototype/stamp-version.py --check` | **2 stamps match** | 0 |
| T05 | v3 contract | `python3 audit/2026-12-12/closure/tools/check_v3.py` | **36 invariants, 1 failed** | **2** |
| T06 | Mutation test | `python3 audit/2026-12-12/closure/tools/mutate_v3.py` | **20 of 20 caught** | 0 |
| T07 | Full hash sweep | `python3 audit/2026-12-12/closure/tools/hash_sweep.py` | **283/283; 0 modified; 0 missing** | 0 |
| T08 | Matrix rebuild | `make_matrix.py` in a clean copy | **identical**, 42 rows | 0 |
| T09 | Register rebuild | `make_observations.py` in a clean copy | **identical**, 42 rows | 0 |
| T14 | Historical package | `check_package.py` at `4632b6b` | **1664/0** | 0 |
| T15 | Historical screens | `screen-tests.js` at `528c41e` / `358f5f3` | **41/41** / **53/53** | 0 |

## The one failure

`check_v3.py` exits 2 because **R13 fails: the ethics basis file is absent**. This is the intended closed
gate. It is not a regression and it is not a green result. The suite has 36 invariants; 35 pass, 1 fails by
design.

## What was not run, and why

| Test | Why not |
| --- | --- |
| `replay_tests.py` | It appends to the evidence log. Re-running would add a block and change an evidence artifact. The log already records 3 reproduced, 1 recorded (timing), 0 contradicted. |
| `check_invariants.py`, `run_mutations.py`, `run_mutations_extended.py` | They encode the v2 design. They would test the wrong contract. |
| `scripts/test_consistency_check.py` | The corpus is not the study or the field; out of scope. |
| Browser checks today | No browser session was opened. The historical browser evidence is from 2026-12-12, one engine. |
| Screen reader, second engine, mobile | Not available in this environment. |
| Source re-check | No network re-check was done. The source register records 2 of 36 read, 34 unchecked, 12 blocked. The brief says 20 unchecked; that figure is not reconciled. |
| Independent review | No independent reviewer exists. |

## Reproducibility

The package, number, mutation and screen gates are deterministic and rerun to the same values. The field
rebuild is byte-identical. The timing row is explicitly **not** reproducible: its value belongs to the
machine and the moment.

---

# Deliverable I — Encyclopedia of Existence status

## History

The reported baseline `4632b6b` exists and is an ancestor. HEAD is `3cd708d`, two commits later. The
Encyclopedia area gained 56 files after `49937cf`, including the field report, the replay tool, the owner
recovery log, the principality register and the matrix.

## Field register

| Stage | Count | Meaning |
| --- | --- | --- |
| TESTED | 4 | a defined examination with a result and a limit |
| OBSERVATION | 0 | none held |
| QUESTION | 38 | the location exists; no example |
| **Total** | **42** | |

The four tested rows:

| Row | Examination | Result | Limit |
| --- | --- | --- | --- |
| `FP-03\|FD-02` | negation vs reworded denial | in-place negation fails; rewording passes | one claim, one gate |
| `FP-03\|FD-07` | timing at three sizes | milliseconds; no stable figure | one machine, shared load |
| `FP-04\|FD-07` | content identity | one byte changes the ID; a stamp rewrite does not | one tool |
| `FP-06\|FD-04` | rebuild | both outputs identical, 42 rows | stability is not correctness |

## Determinism

I copied HEAD with `git archive` into `/tmp/fr`, ran both generators, and compared SHA-256:

```text
IDENTICAL integration/04-matrix-42.csv e56a541f65ade6bf285db58bc02947a2339b5010d9285704a50f1420bcf8d7a5
IDENTICAL integration/05-field-observations.csv 9251c73e30592a39764dc09688a0a4fc5439098528effd2d76a275884eaf3fdb
43 lines each (header + 42 rows)
```

The repository copy was not touched.

## Are the outputs consumed by an application?

No runtime application reads them. The only reference is a source string in
`integration/13-unified-architecture.html`. The CSVs are stored artifacts and documentation inputs. This
matters: the gates prove the container is reproducible, not that a user sees the field.

## Did new changes alter the assumptions?

No. The row labels remain agent candidates (`label_origin` on every row); no owner name was adopted; no cell
was filled; no relation was asserted. The field is still a location register, not a law register.

## The framework

- 13 labels: 0 defined, 1 proposed (P-13), 12 unknown.
- 156 pair cells: 13 self, 144 unknown, 12 proposed, 0 supported.
- 42 cells: 4 tested, 0 observed, 38 questions.
- Seven foundations: all seven have working definitions; `Inside` is defeated by its membrane case; `Time`
  has three readings and is deferred.

## Other named concepts

| Concept | Record | State |
| --- | --- | --- |
| Fractoid | `corpus/fractoid.md`; `src/framework/fractoid.md` | documented; no test found |
| Fulcrumoid | `corpus/fulcrumoid.md`; `src/framework/fulcrumoid.md` | documented; no test found |
| Generative Arithmetic (`GA-01`) | registry | UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED |
| Recursive Arithmetic (`RA-01`) | registry | UNKNOWN |
| Zero and infinity | recovery/09 | owner-stated; not in the written architecture |
| Energy, existential and DNA potential | corpus and root notes | named; not tested in this audit |
| Twelve domains | recovery/06 | 3 of 12 domains have artefacts |
| 6 + 1 + 6 | audit documents only | not a project record |

This table is a map of what exists. It is not a claim that any of these concepts is true or tested.

---

# Deliverable J — Thirteen-principality audit

## First, the name conflict

The assignment lists 13 names: Potential, Activation, Expression, Interaction, Deconstruction, Reconstruction,
Filter, Differentiation, Integration, Emergence, Synchronization, Verification, Universal Reconnection.

The repository register lists: UNITY, DUALITY, TRIAD, STRUCTURE, HUMAN SCALE / UNRESOLVED ROLE,
RELATIONSHIP / PERFECT NUMBER, FOUNDATIONAL DIMENSIONS, RECURRENCE / BALANCE, THREEFOLD COMPLETION, DECAD /
DECIMAL COMPLETION, BEYOND TEN, ORDERED MULTIPLICITY, UNIVERSAL RECONNECTION.

Only **Universal Reconnection** matches exactly. The register marks every label
`OWNER_LABEL_NOT_IN_REPOSITORY` and says the repository records no names for P-01 to P-12. The traceability
CSV, written by the audit, uses the assignment's names as tags (`POTENTIAL`, `EXPRESSION`, `ACTIVATION`, and
so on). Two vocabularies are in use. This audit does not choose between them. The owner must.

## Status of each position

| # | Register label | Operational definition | Implementation | Test | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | UNITY | none | none | none | none | UNDEFINED |
| 2 | DUALITY | none | none | none | none | UNDEFINED |
| 3 | TRIAD | none | none | none | 3×3 arithmetic only | UNDEFINED |
| 4 | STRUCTURE | none | none | none | none | UNDEFINED |
| 5 | HUMAN SCALE / unresolved role | none | none | none | none | UNDEFINED |
| 6 | RELATIONSHIP / PERFECT NUMBER | none | none | none | 6 is perfect; not a definition | UNDEFINED |
| 7 | FOUNDATIONAL DIMENSIONS | none | none | none | seven names elsewhere | UNDEFINED |
| 8 | RECURRENCE / BALANCE | none | none | none | none | UNDEFINED |
| 9 | THREEFOLD COMPLETION | none | none | none | 3×3 arithmetic | UNDEFINED |
| 10 | DECAD / DECIMAL COMPLETION | none | none | none | none | UNDEFINED |
| 11 | BEYOND TEN | none | none | none | linguistic pattern | UNDEFINED |
| 12 | ORDERED MULTIPLICITY | none | none | none | divisibility facts | UNDEFINED |
| 13 | UNIVERSAL RECONNECTION | proposed: integration, recognition, evaluation, verification and recursive correction of consequences | none | none | one document, revision 2 | **PROPOSED** |

## Can the 13 be applied recursively?

Only P-13 claims recursion. It has a nine-step chain (intended → specified → understood → executed → actual
→ indirect → emergent → discovered → corrected). No artefact has been run through that chain. No boundary is
stated between P-13 and the six processes. The claim is not tested.

## How the framework is actually used

| Use | Present? | Evidence |
| --- | --- | --- |
| Classification system | weakly | labels tag requirements in the traceability CSV |
| Process model | no | no process is defined |
| Systems-analysis method | no | no method steps |
| Verification framework | no | no test uses a principality as a criterion |
| Knowledge architecture | partly | the 42-cell field is a checklist |
| Recursive feedback model | proposed only | P-13 text, no instance |

## Problems found

- **Circularity:** P-13 "integrates the system" and is also one of the 13. Its relation to itself is not
  defined.
- **Unmeasurable terms:** 12 of 13 have no function, boundary or test.
- **Forced fit:** the 6×7 grid is definitional arithmetic. No cell has a stated relation, so the grid cannot
  yet show that the world has 42 parts.
- **Same word, different meanings:** "Filter" is an architecture element (`FLT-01`, UNKNOWN) in one place
  and a process name in the assignment's list; "Transformation" is one of the four transformations and also a
  candidate process name. "Universal Reconnection" is both a principality label and a proposed function.
- **Sub-components not in the record:** the assignment says Filter includes Enlightenment, Observation and
  Inference. "Enlightenment" appears only in an audit document, not in the framework. Filter itself is
  UNKNOWN.

**Verdict:** the 13 are a set of labels with one written proposal. They are not yet a system.

---

# Deliverable K — Numerical research audit

## Established arithmetic (independently calculated)

| Claim | Result | Status |
| --- | --- | --- |
| 6 × 7 = 42 | 42 | true |
| 42 is triangular | false (T8=36, T9=45) | false |
| 7 × 13 = 91 | 91 | true |
| 1 + 2 + … + 13 = 91 | 91 = T13 | true |
| 4 × 91 + 1 = 365 | 365 | true |
| 7 × 52 + 1 = 365 | 365 | true |
| 13² + 14² = 365 | 365 | true, not in the assignment |
| 13 = 6 + 7 | true | definitional |
| 42 + 49 = 91 | true | 49 = 7² |
| 13 × 28 = 364 | true | same fact as 4×91 and 7×52 |
| 9 = 3 × 3 | true | arithmetic |
| 6 is perfect | true (1+2+3) | arithmetic |
| Tetractys 1+2+3+4 | 10 | true |

**Dependent evidence:** 4×91 and 7×52 are one fact written twice, because 4×13=52 and 7×13=91. Counting them
as two confirmations double-counts.

## Historical and linguistic research

The repository holds a 36-entry bibliography and a careful note. Its classes:

- **ESTABLISHED:** the English -teen pattern; eleven/twelve as "one left" and "two left"; tetractys form and
  sum; twelve's divisors and abundance; thirteen prime and Fibonacci; the calendar identities as arithmetic.
- **SUPPORTED:** the Proto-Germanic reconstruction; Babylonian zodiac from a 12-month calendar; Egyptian
  star clocks; Roman law and fractions; Hebrew textual counts; Mesoamerican 13-day periods; the late date of
  Friday-the-13th superstition.
- **PROPOSED:** that a grouping encodes a doctrine; that equal gematria is theological identity; that the
  modern 13-principality framework is ancient.
- **CONTRADICTED:** a single ancient numerical system; universal unluckiness of 13; a causal link between
  English irregularity and sacred numerology.

## Interpretations (not established)

- Thirteen as culmination and return.
- Zero as potential rather than absence.
- Infinity as continuation, not a number in the sequence.
- Six negative / seven positive polarity. The owner states this; it is `ORIGINATED`, not proved.
- 6 + 1 + 6 as an arrangement. It appears only in audit documents, not in `src/framework` or `framework`.
  It is an audit-side description, not a project record.

## Unresolved

- The meaning of 5. The assignment says it is unresolved. The register gives P-05 the label "HUMAN SCALE /
  UNRESOLVED ROLE". No definition is invented here.
- The 2:1 slope. No value, axes or source in the repository. `UNRESOLVED`.
- Whether 91 and 365 have a structural counterpart. The record says they do not.
- Whether the six and seven are the right cut of thirteen. `WORKING HYPOTHESIS`.

**Verdict:** the arithmetic is correct and mostly follows from 13 = 6+7 and 91 = T13. The historical research
is honest about its limits. The interpretations are proposals. No number is evidence of a law.

---

# Deliverable L — Systems and observer audit

## The system map that exists

`system/07` maps 12 subsystems (framework prose, corpus, protocol, marker packet, control pack, recruitment
pack, screens, harness, audit, corpus checker, version control, publications). It records data flow from
participant to screen to record to two markers to one value to a per-scenario count. It records the audit
flow from baseline to repair to tests to defect register to verdict.

Its strongest structural finding: **the framework and the study do not depend on each other.** The study cites
no framework artefact; the framework cites no study artefact. They share a repository and a vocabulary, not
an architecture.

## The observer

`system/08` applies second-order cybernetics. It treats the observer as inside the system and names the
mechanisms:

- the screen's menu and branching prompt are cues;
- the facilitator knows the arm; the markers do not;
- the auditors wrote parts of v3, so the audit is part of what it audits;
- two markers who share the authors' frame can agree without being independent;
- kappa measures agreement, not independence.

It explicitly rejects the claim that consciousness changes physical reality. It labels quantum measurement,
autopoiesis and "consciousness creates reality" as **not applicable**. That is the correct boundary.

## The feedback loop

```text
Observer → observation → interpretation → model → decision → action → system response → new observation
```

The study has this loop in design: screen → record → marker → count → report. The audit has it in practice:
audit → repair → re-audit. The freeze is the containment that stops the loop from becoming a treatment.

## Can the project evaluate its own evaluation?

Partly. It has a written critique of its own audit method (`15`, chain 5), and it preserves the first failed
checker run (38/40, then 40/40). It does not have an evaluator who did not write the instrument. Every check
is performed by the same context that built the thing checked. That is the missing node.

## Weaknesses

- The screen arm is three conditions (above, matched, below), but the protocol reports one rate per scenario.
  The three prompts are different stimuli. No defect ID covers this (O-1).
- The primary outcome now holds two constructs: reconstruction (Route R) and calibrated uncertainty (Route C).
  A pass no longer means "reconstructed" (O-3).
- No measure of facilitator tone, demand characteristics or marker independence.

---

# Deliverable M — Consequence and failure-propagation audit

## What exists

`framework/unintentional-consequences.md` (F-001) records the owner's principle "we need to understand not
only what we create, but also what our creations create." It contains:

- twelve consequence categories;
- eleven distinctions to investigate;
- a recursive consequence cycle;
- eight safeguards;
- five distinctions that must not collapse;
- the Alexa observation, with the cause explicitly unverified.

`system/15` adds five failure chains and a reverse-propagation example:

1. manufactured diagnosis → false claim about learning;
2. copied mechanism → false claim about reconstruction;
3. kept error → intervention built on a misconception;
4. unrecallable record → false deletion promise;
5. self-verifying audit → false "verified" label.

It also records reverse propagation: a flawed conclusion creates a requirement, the requirement changes
code, the change invalidates a test.

## What is missing

There is no machine-readable consequence model, no register of actual consequences, and no requirement that
a change record its indirect or delayed effects. The propagation model is **prose only**. It is a proposal,
not an implemented system.

The distinction between intent, specification, interpretation, actual behaviour, immediate result and
long-term consequence is stated in F-002's nine-step chain, but no artefact has been run through it. So the
project can describe the distinction; it cannot yet demonstrate it.

---

# Deliverable N — Documentation consistency report

| # | Document | Problem | Severity |
| --- | --- | --- | --- |
| N-1 | `README.md` | says `research/` is empty; 54 Markdown files exist; says no chapter exists, which is true, but the empty-folder list is false | MEDIUM (D-22 open) |
| N-2 | `CONTRIBUTING.md` | requires `origin`, `ai_systems`, `status`, `reviewed_by`; 0 of 54 research files has `origin:` or `reviewed_by:` | HIGH (D-23 open) |
| N-3 | repository-wide | 44 duplicate basenames; 31 byte-identical; no canonical copy marked | HIGH (D-24 open) |
| N-4 | `16-requirement-traceability.csv` | R20 still FAILED although N8 is fixed; R12 says 41/41; R11 says a 5-file sample | HIGH (stale) |
| N-5 | `repair-log-2.md` vs register | D-29 PARTLY vs CLOSED; repair log not updated after the browser check | MEDIUM |
| N-6 | `reconstruction-science-review.md` | describes "steam plant" and "measured ceiling"; current screen says "illustrative" and "ideal ceiling" | HIGH (D-17 open) |
| N-7 | `diamond-scenario-science-review.md` | says the mechanism is absent; current screen states nucleation and interface movement | HIGH (D-17 open) |
| N-8 | `system/08` §5 | says "No browser run exists"; `system/19` records 12 browser checks | MEDIUM (internal contradiction) |
| N-9 | `closure/B` | names `repair-log-2.md` as a modified study doc; the modified file is `learner-recruitment-pack.md` | LOW (the substance holds: only a version note changed) |
| N-10 | `closure/M` and `recovery/09` | quote 41/41 and 53/53; current is 76/76 | LOW (historical, but unlabelled) |
| N-11 | `system/07` | says 41 tests and browser-run once; current is 76 tests and several runs | LOW |
| N-12 | principality names | register labels and assignment labels differ; traceability CSV mixes them | HIGH |
| N-13 | D-22/23/24 counts | 53 and 42 are stale; current 54 and 44 | LOW |
| N-14 | `recovery/09` | says 355 files at `49937cf`; true there, not current | LOW |
| N-15 | `system/08` | says no browser run, but 19 records browser checks; also says "no browser run" as a reproducibility limit | MEDIUM |

**No document was found that authorises recruitment.** Protocol §10 says the 12-session figure is "not
permission to begin recruitment." The recruitment pack says "prepared, not used."

---

# Deliverable O — Provenance and traceability

## The chain that exists

`16-requirement-traceability.csv` holds 20 requirements. Each row has an origin, a component, an
implementation file, a test ID, an evidence reference, a status and a limit. The chain is real for the
software requirements.

## The chain that is broken

| Requirement | Break |
| --- | --- |
| R05 CAUTIOUS | text only; no scripted test |
| R06 D3 truth check | text only; no marker |
| R07 two markers | no humans |
| R08 one value | no third marker |
| R09 denominator | no analysis script |
| R10 control arm | pack exists, never run |
| R13 ethics | absent |
| R14 withdrawal | absent |
| R15 identifiability | false as written |
| R16 storage | absent |
| R17 science reviews | stale |
| R18 claim statuses | 4 unsourced, 2 overstated, 5 recheck |
| R19 principalities | 0 of 13 defined |

## Field-row traceability

For each of the four TESTED rows, the record has:

- an input (stored in `replay_tests.py` or the generators);
- a procedure (the tool and the command);
- a raw result (the append-only log);
- a stored artefact (`replay-log.txt`, plus the generators);
- a stated limit (in `22-field-report.md` §3).

The log summary is **3 reproduced, 1 recorded (timing), 0 contradicted**. The timing row is not reproducible
by design; its value belongs to the machine and the moment.

## Report-to-commit links

There is no machine link from a report to a commit. The mapping is by hand in prose. A reviewer must read the
report date and the commit date to connect them. This is a provenance gap, not a false claim.

## Independent reconstruction

Another reviewer can reconstruct the gates from the commands in this report. They cannot reconstruct the
browser checks without a browser, the marker scores without markers, or the ethics decision without an
authority.

---

# Deliverable P — Security, privacy and ethics

**No participant data exists in the repository.** No session was run. The review is therefore about the
planned handling, not about a breach.

## Open risks

| Risk | Evidence | Status |
| --- | --- | --- |
| No ethics basis for adults | D-03; no file | OPEN, CRITICAL |
| "Not identifiable" is false for free text | protocol line 436; D-15 | OPEN |
| Withdrawal cannot recall both marker copies | D-14; packet | OPEN |
| No storage, access or incident plan | D-16 | OPEN |
| No age verification | D-30 | OPEN |
| No distress or safeguarding procedure | D-31 | OPEN |
| Consent forms carry no version or date | D-35 | OPEN |
| No payment or inducement policy | D-36 | OPEN |
| Two marker copies and a name key sit outside the retention table | D-14 | OPEN |
| The record hash is 32-bit FNV-1a, not cryptographic | D-06 / N4 | documented |
| A shared device with the tab open can show the previous session | N9 residual | documented |

## What is protected

- The draft uses `sessionStorage`, scoped to one tab, and dies with the tab.
- Copying the record clears the draft.
- No server, cookie, file or network send is used by the screens.
- The arm stays with the coordinator; the marker copy omits it.
- The participant is told two people read the answers; the protocol now requires both to be human.

## What this audit cannot say

It cannot say the study is ethical, legal or safe. It cannot claim anonymity. It cannot claim ethics
approval. It cannot verify that no paper copy exists. It cannot verify that no participant was contacted
outside the repository.

---

# Deliverable Q — Regression report

**No code regression was found.** Every suite that passed at an earlier commit still passes at HEAD, or has
grown:

| Check | Earlier | Now | Verdict |
| --- | --- | --- | --- |
| Screen tests | 41/41 at `528c41e` | 76/76 | no regression |
| Package checks | 1664/0 at `4632b6b` | 1681/0 | no regression |
| Number checks | 88/88 | 88/88 | no regression |
| Mutations | 20/20 | 20/20 | no regression |
| Hash sweep | 283/283 | 283/283 | no regression |
| Field rebuild | identical | identical | no regression |
| v3 contract | 35/36 + 1 ethics fail | 35/36 + 1 ethics fail | unchanged by design |

**One operational regression:** the tracked `.pyc` is removed when the workspace is restored. The tree then
shows a deletion until a Python check recreates the cache. This is a repository-hygiene defect, not a code
regression.

**Documentation regression:** the traceability CSV, the README, the science reviews and the D-29 status were
not updated when the code changed. This is the main record-level regression.

**No files were deleted or renamed** in the whole range. No commit was rewritten. No branch was reset. No
remote was added.

---

# Deliverable R — Missing work report

## Conceptual (owner)

- The six process names. `FP-01`…`FP-06` are unnamed. Two agent candidate sets exist and are labelled as
  agent proposals.
- The seven dimension names. `FD-01`…`FD-07` are unnamed.
- Definitions for P-01…P-12. 0 of 12 exist.
- The role of Time. Three readings; deferred.
- A ruling on the Inside membrane case.
- Whether a cell may record an observation, and in what form.
- Which 13-name set is canonical.

## Research (external)

- A written ethics decision for adult participation.
- A retention and withdrawal map that reaches both marker copies and the name key.
- A corrected identifiability statement, or a redaction step.
- A storage, access and incident plan.
- Re-reviews of both science reviews against the frozen screens.
- One independent reviewer who did not write the code.
- Two trained human markers; a kappa result; the 30 rubric cases.
- A second browser engine and a screen reader.

## Technical

- N5: Route C can pass on a blanket "I do not know".
- N4: `SCREEN_VERSION` is a literal, not a content hash or commit.
- N6: one rate for three result branches.
- N7: the worked example predates OVER-KEEP and Route C.
- N3: duration mismatch (15–30 vs 20–30 minutes).
- An analysis script for the 3-of-5 rule. The traceability register records that none exists.
- The old v2 invariant and mutation suites are obsolete; no v3 equivalent of the 40-invariant set exists
  beyond the 36-invariant closure checker.

## Documentation

- Update README, CONTRIBUTING compliance, duplicate-copy authority, traceability statuses, D-29 status,
  science reviews, and the 53/42 counts.

---

# Deliverable S — Current project readiness

## FreeBuff research study

**Research release: NOT READY.**

Evidence: D-03 (no ethics basis), D-15 (false identifiability claim), D-14 (withdrawal cannot recall both
copies), D-16 (no storage plan), D-17 (stale science reviews), N5 (Route C loophole), no independent
reviewer, no markers, no second browser, no screen reader. Any one of the first five blocks release.

**Technical review package (R1): READY WITH DOCUMENTED LIMITATIONS.**

Evidence: 76/76 screen tests, 20/20 mutations, full hash sweep, reproducible commands, known defects recorded.
Limits: one browser engine, no screen reader, no independent reviewer, the rubric is text-only.

These are two different verdicts for two different releases. They must not be merged.

## Encyclopedia of Existence

**READY WITH DOCUMENTED LIMITATIONS.**

Evidence: 1681/0 package, 88/0 numbers, 20/20 mutations, byte-identical 42-row rebuild, 4 tested rows with
inputs and logs. Limits: 0 of 13 principalities defined, 144 of 156 relationships unknown, 38 of 42 cells are
questions, no independent review, and the generated outputs are not consumed by a runtime application.

This verdict is readiness for the next **internal** step. It is not a claim that the framework is true.

---

# Deliverable T — Recommended next actions

Ordered by the assignment's priority.

## 1. Data integrity

1. **Remove the tracked `.pyc` from version control** and add an ignore rule. Evidence: one tracked cache
   file; the tree was dirty at audit start until a check recreated it.
2. **Reconcile D-29** in the repair log and the register. Evidence: PARTLY vs CLOSED.
3. **Re-run the hash sweep after any change** and keep the append-only replay log. Evidence: both already
   work; the risk is silent drift.

## 2. Safety and ethics

4. **Obtain a written ethics decision for adult participation, or keep the study frozen.** Evidence: D-03;
   `check_v3.py` R13 fails by design.
5. **Write the withdrawal and retention map**, covering both marker copies, consent forms and the name key.
   Evidence: D-14.
6. **Correct the identifiability claim or add a redaction step.** Evidence: D-15; protocol line 436.

## 3. Broken functionality

7. **Fix N5 (Route C blanket doubt).** Evidence: a learner can satisfy the letter without a model.
8. **Fix N4 (version is a literal).** Evidence: `SCREEN_VERSION` is not tied to bytes or a commit.

## 4. Missing verification

9. **Get one independent reviewer to run package L and sign it.** Evidence: R1.8 is the only unmet R1
   criterion.
10. **Run the browser checks in a second engine and with a screen reader.** Evidence: one engine only.
11. **Recruit and train two human markers; measure kappa; run the 30 rubric cases.** Evidence: none exist.

## 5. Regression repair

12. **Update the traceability CSV** for R11, R12 and R20. Evidence: they are stale.
13. **Update the README and CONTRIBUTING compliance record.** Evidence: D-22, D-23.

## 6. Documentation

14. **Re-review both science reviews against the frozen screens.** Evidence: D-17.
15. **Publish one canonical 13-name register** and remove the mixed vocabulary from the traceability file.
    Evidence: two name sets in use.

## 7. Architecture

16. **Do not build more architecture until the owner supplies the six process names, the seven dimension
    names and the 12 definitions.** Evidence: 0/13 defined; 144/156 unknown.
17. **Record the Inside ruling and the role of Time.** Evidence: both are owner decisions.

## 8. New development

18. None recommended. The stop rule in `M` says do not start a lower class while a higher one is open. The
    higher classes (ethics, independent review) are open.

---

# The 30 questions, answered directly

1. **What is the actual current HEAD of the FreeBuff repository?**
   `3cd708d9c5ab23bc96b736ae58b6b4f2f376e147`.

2. **What is the actual current HEAD of the Encyclopedia repository?**
   The same commit. There is no separate Encyclopedia repository.

3. **Are these separate repositories?**
   No. One repository, two project areas. A separate external copy may exist; it cannot be seen from here.

4. **Which historical commits exist?**
   All named ones: `8cadd70`, `528c41e`, `f12fbf8`, `7e3c383`, `49937cf`, `4632b6b`, plus 14 others. All are
   ancestors of HEAD.

5. **What is the actual ancestry of the reported commits?**
   One linear chain from `e9cefd7` to `3cd708d`:
   `e9cefd7 → 49e4e8d → 8cadd70 → 528c41e → f12fbf8 → 7e3c383 → 49937cf → 358f5f3 → 244bc25 → 1e4b441 →
   f52ae25 → 1cc7921 → 9234157 → d9c58b1 → 4770b81 → 4973c40 → e294c07 → 4632b6b → fa0bfa2 → 3cd708d`.

6. **What changed after the last known baselines?**
   After `8cadd70`: 127 added, 8 modified. After `49937cf`: 56 added, 7 modified. After `4632b6b`: two
   commits, adding the replay tool and correcting the timing spread.

7. **How many files were added, modified, deleted, renamed, untracked?**
   Since baseline: 127 added, 8 modified, 0 deleted, 0 renamed. Untracked at start: 0. This audit adds one
   untracked directory.

8. **Why do the previous file counts differ?**
   They are snapshots at different commits, plus one manifest that excludes itself. 284 + 4 = 288;
   284 + 69 = 353; 284 + 71 = 355; 284 + 127 = 411; the manifest has 283 entries because it cannot hash
   itself.

9. **Are the previous hash results still reproducible?**
   Yes. 283/283 match, 0 modified, 0 missing, coverage explained, exit 0.

10. **Which reported repairs remain implemented?**
    All the code-level repairs: result branches, held/unsure options, "nothing" acceptance, record fields,
    route, label/slug, typed number, two copied-run counts, content hash, evidence-copy guard, CONTESTED
    marker, session draft, bounded paste. The marker-side rules exist in text only.

11. **Which repairs were never completed?**
    D-07, D-14, D-15, D-16, D-17, D-22–D-26, D-30–D-36, N3, N4, N5, N6, N7. D-04, D-06, D-19 and D-29 are
    partial or conflicted.

12. **Which defects remain open?**
    23: 1 CRITICAL, 8 HIGH, 9 MEDIUM, 5 LOW. D-03 is the critical one.

13. **Which defects were incorrectly considered closed?**
    None is proven false. Four closures are documentary, not verified by use: D-08, D-09, D-10, D-13. D-29
    has conflicting statuses.

14. **Which tests pass now?**
    Screen 76/76; package 1681/0; numbers 88/0; mutations 20/20; hash sweep 283/283; version stamps 2/2;
    both rebuilds identical.

15. **Which tests fail now?**
    `check_v3.py` fails 1 of 36 invariants: the ethics basis is absent. Exit 2. This is intended. No other
    failure.

16. **Which results have never been independently verified?**
    All of them. The same context wrote the code, the tests and the reports. No independent reviewer has
    signed anything.

17. **What remains untested in an actual browser?**
    Second engine, screen reader, keyboard-only user, real mobile device, zoom/high contrast, more viewports,
    and long repeated use. The 76/76 harness is a DOM stub, not a browser.

18. **Is the FreeBuff study still frozen?**
    Yes, by its documents. No session record exists. A repository cannot prove that no contact occurred
    outside it.

19. **Does any document incorrectly suggest that recruitment is authorized?**
    No. Protocol §10 says the 12-session figure is "not permission to begin recruitment." The pack says
    "prepared, not used."

20. **Does the Encyclopedia repository still reproduce its reported 42-row outputs?**
    Yes. Both CSVs rebuild byte-identically, 42 rows each.

21. **Are the 13-principality definitions consistent across the project?**
    No. Two name sets are in use. 0 of 13 are defined; 1 is proposed; 12 are unknown.

22. **Which parts of the numerical framework are established mathematics?**
    6×7=42; 7×13=91; 1+…+13=91; 4×91+1=365; 7×52+1=365; 13=6+7; 42+49=91; 13×28=364; 9=3×3; 6 is perfect;
    1+2+3+4=10. 42 is not triangular.

23. **Which parts are historical interpretations?**
    The cultural readings: thirteen as unlucky or sacred in different traditions; twelve as a calendar, law
    or measure grouping; the tetractys as Pythagorean doctrine; gematria as theology. The claim that the
    modern framework is ancient is not supported.

24. **Which parts are still hypotheses?**
    Thirteen as culmination; zero as potential; infinity as continuation; the 6/7 polarity; the 6+1+6
    arrangement (an audit-side description, not a project record); that the 42 cells are the right cut; that
    six and seven are the right division of thirteen; that 91 and 365 have structural counterparts; that the
    geometry maps to the process architecture; that Route C measures a valuable behaviour.

25. **Does the systems model account for the observer and evaluator?**
    Yes in the audit documents (`07`, `08`). No in the framework register: `OBS-01` is UNKNOWN. The observer
    is analysed, not implemented.

26. **Does it account for unintended consequences?**
    Yes in prose: F-001 and five failure chains. No in a formal or machine-readable model.

27. **Can the project's own evaluation process be evaluated?**
    Partly. It critiques its own audit method and preserves failed runs. It has no evaluator independent of
    the authors. That is the missing node.

28. **What changed that we did not previously notice?**
    One repository, not two; 411 files now, not 355; 13 commits after `49937cf`; the 13-name conflict; the
    stale traceability CSV; the D-29 conflict; the tracked `.pyc`; the stale README; the stale science
    reviews; 1664 → 1681 and 41 → 53 → 76.

29. **What did previous reports get wrong or leave out?**
    They used 288 and 355 as if current; used 41/41 as if current; implied two repositories; did not
    reconcile the two 13-name sets; left the traceability CSV stale; left D-29 inconsistent; named the
    wrong file in closure B's modified-doc list; and `system/08` says no browser run exists while
    `system/19` records one.

30. **What is the single most important next action?**
    **Keep the study frozen and obtain the written ethics decision.** No technical change can move the
    research verdict while D-03 is open. The second action is to publish one canonical 13-name register, so
    the next audit does not measure two different frameworks under one word.

---

# Evidence appendix

## Commands

```bash
# identity and history
git rev-parse HEAD
git branch -avv
git remote -v
git tag -n
git log --all --pretty=format:'%h|%H|%ad|%an|%s' --date=iso
git rev-list --parents HEAD | awk '{print NF-1}' | sort | uniq -c
git cat-file -t 8cadd70   # and 528c41e, f12fbf8, 7e3c383, 49937cf, 4632b6b
git merge-base --is-ancestor 8cadd70 HEAD

# counts
git ls-files | wc -l
for c in 49e4e8d 8cadd70 528c41e f12fbf8 7e3c383 49937cf ... 3cd708d; do
  git ls-tree -r --name-only "$c" | wc -l
done

# changes
git diff --name-status 8cadd70..HEAD
git diff --name-status 49937cf..HEAD

# gates
node prototype/screen-tests.js
python3 integration/tools/check_package.py
python3 integration/tools/check_numbers.py
python3 prototype/stamp-version.py --check
python3 audit/2026-12-12/closure/tools/check_v3.py
python3 audit/2026-12-12/closure/tools/mutate_v3.py
python3 audit/2026-12-12/closure/tools/hash_sweep.py

# deterministic rebuild in a disposable copy
rm -rf /tmp/fr && mkdir -p /tmp/fr
git archive HEAD | tar -x -C /tmp/fr
cd /tmp/fr
python3 integration/tools/make_matrix.py
python3 integration/tools/make_observations.py
sha256sum integration/04-matrix-42.csv integration/05-field-observations.csv

# historical checks in clean archives
git archive 4632b6b | tar -x -C /tmp/fr4632
(cd /tmp/fr4632 && python3 integration/tools/check_package.py)
git archive 528c41e | tar -x -C /tmp/fr528
(cd /tmp/fr528 && node prototype/screen-tests.js)
git archive 358f5f3 | tar -x -C /tmp/fr358
(cd /tmp/fr358 && node prototype/screen-tests.js)
```

## Key results

```text
screen:   PASS 76 of 76
package:  checks: 1681  failed: 0
numbers:  checks: 88  failed: 0
stamp:    2 stamps match
v3:       invariants: 36  failed: 1  (R13 ethics basis absent)  exit 2
mutation: mutations: 20  caught: 20
sweep:    match 283  modified 0  missing 0  coverage explained True
rebuild:  both CSVs identical, 42 rows each
history:  1664/0 at 4632b6b; 41/41 at 528c41e; 53/53 at 358f5f3
```

## Files in this audit

| File | Contents |
| --- | --- |
| `repository_inventory.json` | repository identity, paths, HEAD, tags, areas |
| `commit_chronology.csv` | 20 commits, parents, authors, file counts |
| `file_change_inventory.csv` | 135 changed paths, classification and coverage |
| `commit_file_changes.csv` | 480 per-commit file rows |
| `event_ledger.csv` | 25 events with source, evidence and confidence |
| `hash_reconciliation.json` | 284/283/288/353/355/69/127/411 |
| `defect_history.csv` | 48 defects, repair status and current status |
| `test_inventory.csv` | 15 test entries, commands, results, limits |
| `test_results.json` | today's results and the preserved failure |
| `claim_evidence_register.csv` | 33 claims with a class and evidence |
| `requirement_traceability.csv` | 20 requirements with current status |
| `project_status.json` | the two verdicts, separated |
| `unresolved_questions.csv` | 16 owner or reviewer questions |

---

# Work log

| From (UTC) | To (UTC) | Work |
| --- | --- | --- |
| 16:36 | 16:38 | repository discovery; git identity; ref commits; ancestry; counts |
| 16:38 | 16:40 | read integrity, defect, protocol, recovery and systems documents |
| 16:40 | 16:41 | run package, screen, number, stamp, v3, mutation, sweep; rebuild in `/tmp` |
| 16:41 | 16:42 | generate the 11 machine-readable tables |
| 16:42 | 16:51 | verify historical counts at their commits; read science reviews; write, check and index this report |
| **Total** | | **about 15 minutes of wall clock in this session** |

This is the interval of recorded actions, not an estimate of thinking time. It does not include any time
before the first command or after the last. No six-hour claim is made.

---

# Limits of this audit

1. No browser session was opened today. Browser statements are historical.
2. No screen reader, second engine or mobile device was available.
3. No participant, marker or reviewer was contacted.
4. No external source was re-checked. The source register's 34 unchecked / 12 blocked figures are carried,
   not verified. The brief's "20 unchecked" is not reconciled.
5. The replay tool was not re-run, to preserve the append-only log. Its existing log was read.
6. The old v2 invariant and mutation suites were not run; they target a superseded contract.
7. No work before `e9cefd7` can be recovered from this repository.
8. A repository cannot prove that no participant contact occurred outside it.
9. The 13-name conflict cannot be resolved without the owner. This report does not choose.
10. The "two repositories" question is answered for this workspace only. An external copy may exist.

**Final statement:** the repository is more coherent than the earlier reports implied, and less finished
than a green test count suggests. The code is reproducible. The research is not ready. The framework is not
defined. The study must stay frozen until a person with authority says otherwise.
