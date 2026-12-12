# L. Independent verification package

**For a reviewer who did not build this.** Everything needed is in the repository. No private service, no
account, no credentials.

## 1. Checkpoint

| Item | Value |
| --- | --- |
| Branch | `freebuff/85ebc9324b1bade1c808de38` |
| Start of this mission | `f12fbf8b51ebb237d613a7fcaa8d67b1851de906` |
| Tag | `closure-start-2026-12-12` |
| Baseline | `8cadd70`, tag `audit-baseline-2026-12-12` |
| Closure commit | the commit that adds `audit/2026-12-12/closure/` and `registry/` (see `work-log.md`) |
| Working tree at handover | clean |

## 2. Manifests

| Artifact | Path | What it proves |
| --- | --- | --- |
| Baseline manifest | `audit/2026-12-12/baseline-sha256.txt` | 283 hashes of the 284 baseline files (itself excluded) |
| Full sweep | `audit/2026-12-12/closure/hash-sweep.csv` | path, size, expected, actual, status for 283 files |
| Source register | `audit/2026-12-12/closure/source-check.csv` | 36 URLs, status, final URL, title |
| Closure artifacts | `audit/2026-12-12/closure/artifacts.sha256` | hashes of every closure deliverable |
| Principalities | `registry/principalities.json` | 13 records, status each |
| Matrix | `registry/principality-matrix.csv` | 169 rows |

## 3. Reproduction

Run from the repository root. Expected output is exact.

```bash
# 1. Repository integrity: 283 hashes, coverage explained
python3 audit/2026-12-12/closure/tools/hash_sweep.py
# expected: match 283 modified 0 missing 0; coverage explained True; exit 0

# 2. v3 contract: 36 invariants, one intended failure (ethics gate)
python3 audit/2026-12-12/closure/tools/check_v3.py
# expected: invariants 36 failed 1 (R13); exit 2   [exit 2 is the pass condition for "gate closed"]

# 3. Mutation coverage: 20 breaks, 20 caught
python3 audit/2026-12-12/closure/tools/mutate_v3.py
# expected: mutations 20 caught 20; exit 0

# 4. Component tests
node prototype/screen-tests.js
# expected: PASS 41 of 41; exit 0

# 5. Source reachability (needs network; 2 minutes)
python3 audit/2026-12-12/closure/tools/check_sources.py
# expected: urls found 36; reachable 22-24 depending on publisher blocking

# 6. Matrix
python3 audit/2026-12-12/closure/tools/make_matrix.py
# expected: 169 rows; unknown 144; proposed 12; self 13
```

## 4. Browser reproduction

Serve the repository root on any static server and open `/prototype/reconstruction.html`. The signed
preview used here is not required.

Steps: enter `0.625`; commit; choose "held"; advance; type a 129-word answer in the revised explanation.
Measure `clientHeight` and `scrollHeight` of `#why1`. Expect **138 and 138**, `scrollTop 0`.

## 5. What the reviewer should try to break

1. Make the gate table say `RECONSTRUCT / CORRECT / NEITHER`; run step 2. It must fail.
2. Change `min-height` back to `84px`; the field must clip again.
3. Enter "nothing survived" in section 4; it must be accepted.
4. Reload mid-session; the session must be lost (known defect N9).
5. Paste 40,000 characters into both fields; time the finish step. Expect severe delay (N10).

## 6. Known defects and limits

- **25 open defects**, of which 1 CRITICAL (no ethics basis) and 8 HIGH.
- 12 principalities undefined, 1 proposed, 0 validated.
- 144 of 156 off-diagonal relationships unknown; 12 proposed; 0 supported.
- 2 of 36 sources checked against their claims.
- One browser engine; no screen reader; no second marker; no participants.
- The study is frozen and may not be run.

## 7. Role separation (honest)

| Role | Filled by |
| --- | --- |
| Author of the contract | the same agent, earlier turns |
| Implementer of the fix | the same agent |
| Test designer | the same agent |
| Test executor | the same agent |
| Independent reviewer | **nobody** |
| Release decision-maker | **the owner** |

**No independent reviewer has participated.** This package makes review possible; it does not constitute
review. That limitation is the package's headline, not its footnote.

## 8. Reviewer checklist

- [ ] Step 1 gives 283/283 and `coverage explained True`.
- [ ] Step 2 gives 36/1 and exit 2.
- [ ] Step 3 gives 20/20.
- [ ] Step 4 gives 41/41.
- [ ] The 129-word answer is fully visible at 1440 and 390.
- [ ] A reload loses the session.
- [ ] The ethics file is still absent.
- [ ] No participant data exists in the tree.
- [ ] Signature and date: ______________________
