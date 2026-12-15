# Baseline verification — is the audited tree still the audited tree?

**Checked at** 2026-12-12T19:36:20Z. Method: compare the SHA-256 in `audit/2026-12-12/baseline-sha256.txt`
with the SHA-256 of the same path as committed at `8cadd70`, using
`git show 8cadd70:<path> | sha256sum`.

## 1. Identity of the baseline

| Check | Command | Result |
| --- | --- | --- |
| Tag resolves to the claimed commit | `git rev-parse audit-baseline-2026-12-12` | `8cadd702fb1edd06474fda18ba7c36ba32329369` |
| The repair is downstream | `git merge-base --is-ancestor 8cadd70 HEAD` | exit 0 |
| Manifest size | `wc -l baseline-sha256.txt` | 290 lines: 5 header lines, 1 blank, **283 file entries** |
| Manifest excludes itself | header says so; no self-entry | confirmed |
| Baseline files at `8cadd70` | `git ls-tree -r --name-only 8cadd70 \| wc -l` | **284** |

**Corrected 12 December 2026.** An earlier version of this file said 284 entries. The manifest holds
**283** entries: 284 baseline files minus the manifest itself, which was created after the file list. A
full sweep (`audit/2026-12-12/closure/tools/hash_sweep.py`) confirms the difference is exactly that one
path. The two counts measure the same tree; 283 + 1 = 284.

## 2. Sample verification

Five files were chosen to cover the study, the screens, the claim register and the audit record.

| File | Manifest match |
| --- | --- |
| `research/architecture/learner-test-protocol.md` | **OK** |
| `prototype/reconstruction.html` | **OK** |
| `prototype/reconstruction-diamond.html` | **OK** |
| `research/encyclopedia/claim-register.md` | **OK** |
| `audit/2026-12-12/defect-register.md` | **OK** |

## 3. What this proves, and what it does not

**Proves:** the five sampled files at the baseline commit are byte-identical to the bytes hashed into the
manifest. The tag points at the claimed commit. The repair commit descends from it.

**Does not prove:**

- that all 284 entries match. The check is a sample, not a full sweep. A full sweep would be
  `while read -r h p; do ...; done`, and it was not run.
- that the manifest was generated from the commit rather than from a working tree that already differed.
  It was generated from the index before the baseline commit, in the same command, so the risk is low but
  not zero.
- that the baseline is correct, only that it is fixed.

## 4. Preservation status

| Rule | Status |
| --- | --- |
| Baseline not overwritten | **Held**: `8cadd70` is unchanged; history is not rewritten |
| No evidence deleted | **Held**: nothing removed; failures and earlier reports remain |
| No push | **Held**: no remote exists |
| No study unfreeze | **Held**: no participant material, no session |
| No authorization change | **Held**: protocol §10 untouched by this audit |

## 5. Residual risk

The tag is lightweight, not annotated. A lightweight tag is a movable ref. Anyone with write access could
move it without a record. This is a minor integrity gap: an annotated tag, or the commit hash written into
the study record, would be stronger. It is recorded here as an observation, not repaired.
