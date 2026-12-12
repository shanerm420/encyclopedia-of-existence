# B. Repository integrity report

**Measured at** 2026-12-12T20:10Z.

| Item | Value |
| --- | --- |
| Branch | `freebuff/85ebc9324b1bade1c808de38` |
| HEAD before closure | `f12fbf8b51ebb237d613a7fcaa8d67b1851de906` |
| Closure commit | `7e3c3833e5a2a6b2dbbcdf510e3b5b60003af54a` |
| Baseline | `8cadd70`, tagged `audit-baseline-2026-12-12` |
| Ancestry | baseline is an ancestor of HEAD: **yes** |
| Tracked files at baseline | 284 |
| Tracked files at `f12fbf8` | 326 |
| Tracked files at `7e3c383` | 353 |
| Working tree | clean at `7e3c383` |
| Remote / push | none |

## 1. The full sweep

`tools/hash_sweep.py` reads `baseline-sha256.txt`, hashes every listed path at HEAD, and compares. It also
compares the manifest's path set to `git ls-tree 8cadd70`, so coverage is proved rather than assumed.

```
baseline files at 8cadd70: 284
manifest entries: 283
in baseline, not in manifest: ['audit/2026-12-12/baseline-sha256.txt']
in manifest, not in baseline: []
match: 283  modified: 0  missing: 0
added since 8cadd70: 69  removed: 0  changed: 8
coverage explained: True
```

**Every baseline file that the manifest lists still has its recorded content.** No file was modified or
lost. The CSV at `hash-sweep.csv` holds path, size, expected hash and actual hash per row.

## 2. The 283/284 discrepancy: resolved

The manifest lists 283 files. The baseline tree has 284. The difference is exactly one path:
`audit/2026-12-12/baseline-sha256.txt` itself. It was created after `git ls-files` produced the list, so it
could not include its own hash.

The previous audit's `02-baseline-verification.md` said "284 file entries". That was wrong and has been
corrected in place, with a dated note. The count is **283 entries = 284 files − the manifest**. Nothing is
missing, and the sweep now fails if any other path differs (`coverage explained: True`).

## 3. Changes since the baseline

| Change | Count | Notes |
| --- | --- | --- |
| Added | 69 | 42 in the audit commit, 27 in the closure commit |
| Modified | 8 | three study docs, both screens, `OWNERSHIP.md`, `protocol-revision-plan.md`, `defect-register.md` |
| Removed | 0 | — |

The three study documents are `learner-test-protocol.md`, `marker-packet.md` and
`audit/2026-12-12/repair-log-2.md`. Their changes are verified in `D-study-document-verification.md`: gate
table, packet flags, baseline-count wording. No participant-facing text changed.

## 4. Exclusions

| Excluded | Why |
| --- | --- |
| `__pycache__/` | build cache; removed and never committed |
| The closure `artifacts.sha256` | a manifest cannot hash itself |
| Nothing else | the sweep covers every path in the baseline manifest |

No `node_modules`, no virtual environment, no generated build output in the tree.

## 5. Preservation

- The original audit at `f12fbf8` is untouched and is the parent of the closure commit.
- The original `02` claim is corrected in place with a dated note rather than deleted.
- `defect-register.csv` is regenerated from its source; its earlier state is in `f12fbf8`.
- No history was rewritten, no force-push, no remote.

## 6. Verdict

**Repository integrity: VERIFIED for the baseline population.** 283 of 283 hashes match, the one-file
coverage difference is explained and enforced, additions and modifications are counted separately, and the
baseline is an ancestor of HEAD. This is a complete sweep, not a sample.
