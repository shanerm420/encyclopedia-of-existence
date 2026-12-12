# Repository current state — start of the massive audit

**Measured at** 2026-12-12T19:14:21Z, and again at 19:36:20Z. Every value below came from a command in this
session, not from a previous report.

## 1. The six reference points, checked

| Claim from the previous report | Check | Result |
| --- | --- | --- |
| Baseline commit `8cadd70` | `git rev-parse audit-baseline-2026-12-12` → `8cadd702fb1edd06474fda18ba7c36ba32329369` | **TRUE** |
| Baseline tag `audit-baseline-2026-12-12` | `git tag --list` | **TRUE**, the only tag |
| Repair commit `528c41e` | `git rev-parse HEAD` → `528c41e4dd0c5b89b0914d29d0606fdcec95b189` | **TRUE** |
| 288 tracked files | `git ls-files \| wc -l` | **TRUE** |
| 41 of 41 screen tests pass | `node prototype/screen-tests.js` | **TRUE**, exit 0, twice: 19:14Z and 19:29:58Z |
| 14 closed, 4 partly, 18 open | `repair-log-2.md` table, recounted | **TRUE** by count |

`git merge-base --is-ancestor 8cadd70 HEAD` exits 0: the repair commit is a descendant of the baseline.

## 2. Working tree

| Item | Value |
| --- | --- |
| Branch | `freebuff/85ebc9324b1bade1c808de38` |
| HEAD | `528c41e4dd0c5b89b0914d29d0606fdcec95b189`, 2026-12-12 19:05:15 +0000 |
| Parent | `8cadd70` Fix the audit baseline in version control |
| Status at start | **clean**, 0 entries |
| Untracked at start | **0** |
| Remote | none |
| Tags | 1 |

The repository has **not changed** since the repair commit. The only difference from the previous report is
the audit material this session creates.

## 3. What exists

| Category | Count or path | Note |
| --- | --- | --- |
| Markdown | 236 files | 57 under `research/`, 38 in `research/architecture` |
| HTML | 2 files | `prototype/reconstruction.html`, `prototype/reconstruction-diamond.html` |
| JavaScript | 1 file | `prototype/screen-tests.js` (the harness, not page code) |
| Python | 7 files | `scripts/` 2, `tools/` 2, `audit/2026-12-12/tools/` 3 |
| JSON, CSV, shell scripts | 0 | no machine-readable register, no CI, no build |
| Package manifest | none | no `package.json`, no lockfile, no dependency |
| Licence | none | deliberate, per README |
| Dev server | none | the screens are opened as files or over a static server |

**Top level:** `README.md`, `CONTRIBUTING.md`, `CAPABILITIES.md`, `assets/`, `audit/`, `content/`, `corpus/`,
`framework/`, `glossary/`, `github/`, `out/`, `prototype/`, `publications/`, `research/`, `scripts/`,
`sources/`, `src/`, `tools/`, `verified-corpus/`, `website/`, plus 17 loose files at the root
(`a1.md`, `a2.md`, `after-42.md`, `baseline-42.md`, `d2.txt`, `d42.txt`, `mini*.md`, `s23.md` and others).

**Scripts that exist and what they do:**

| Path | Purpose | Tested this session? |
| --- | --- | --- |
| `prototype/screen-tests.js` | 41 assertions against both screens in a DOM stub | **Yes**, 41/41 |
| `scripts/consistency_check.py` | corpus record checker (D-33: spec says not built) | No |
| `scripts/test_consistency_check.py` | its tests | No |
| `tools/make_correction_history.py` | correction history builder | No |
| `tools/make_patch.py` | consolidated patch builder | No |
| `audit/2026-12-12/tools/check_invariants.py` | 40 audit invariants | No (design changed since) |
| `audit/2026-12-12/tools/run_mutations.py` | 20 mutations | No (design changed since) |
| `audit/2026-12-12/tools/run_mutations_extended.py` | 11 more mutations | No (design changed since) |
| `audit/2026-12-12/system/tools/numbers_check.py` | arithmetic of 1–13 | **Yes**, exit 0 |

## 4. Documentation state

- `README.md` is **stale** (D-22). It says no chapter exists, one framework addition, and `research/` is
  empty (`:63–66`). The tree holds 236 Markdown files and 19 files in `src/framework/`.
- `CONTRIBUTING.md` requires front matter with `origin`, `ai_systems`, `status` and `reviewed_by`. **0 of 53
  research Markdown files complies** (D-23).
- 42 basenames appear in two or more places, 32 byte-identical (D-24). `README.md` itself exists at the root
  and in `github/`.
- The audit directory `audit/2026-12-12/` holds 17 reports, 2 repair logs, 2 CSVs of tools and this new
  `system/` subdirectory.

## 5. What changed since the previous report

Nothing in version control. The study is still frozen, the branch is unchanged, and no participant
material exists. The repair commit remains the newest study change.

One change was made **during** this audit by a drafting workstream: three documentation drifts were
corrected in `learner-test-protocol.md:166`, `marker-packet.md` (flag heading, worked example, reporting
skeleton) and `repair-log-2.md:14`. Each aligns text with a rule already agreed in v3. None changes
authorization, consent, eligibility, allocation, study conditions or participant-facing text. They are
listed in `10-defect-register.md` as N1 and N2.

## 6. Discrepancies that matter to a reviewer

1. **No machine-readable defect register or traceability matrix** existed before this audit. Both are
   created here.
2. **No browser has ever run either screen**, so the 41/41 result is a script-level result.
3. **No analysis script exists.** The 3-of-5 rule is prose only.
4. **The README and the tree disagree**, and the tree is right.
5. **Root-level scratch files are tracked.** They are part of the baseline and were not moved.
