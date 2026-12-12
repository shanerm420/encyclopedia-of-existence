# Correction propagation — why the next 42 will happen, and how to stop it

| Field | Value |
| --- | --- |
| Kind | Analysis and mechanism. It finds propagation failures and specifies a check that needs no new tooling |
| Status | `COMPLETE — NINE FAILURES FOUND, ONE CHECK DESIGNED, NOTHING APPLIED` |
| Origin | Grand Execution Order 3, Command 12 |
| What it is not | Not a correction of any record. Every replacement below is proposed, not applied |
| Identifiers | **None assigned** |

## 1. What a propagation failure is

A **discovery failure** is a claim that was never checked. A **propagation failure** is a claim that was checked, corrected, and then left standing somewhere else.

The 42 defect is the second kind. The correction exists. It is recorded. It has a revision-history entry. And the false sentence is still in the file.

**The distinction matters because the repairs are different.** A discovery failure needs research. A propagation failure needs a step that runs after the research is done, and the project does not have one.

**The test I applied:** a correction exists in at least one record, and a dependent location either contradicts it or does not reflect it.

## 2. Method

I searched the 40-file working corpus at `verified-corpus/`, the seven research records at `research/`, and the twelve agent outputs at `out/`. I read the correction log, the registry at revision 6, the cross-reference index, and the four records that carry the 42 correction.

**One check found nothing, and I report it as a null result.** I looked for the Yanghai date asserted as fact anywhere. Every occurrence of "2700 BCE" is either a refutation or a correction-protocol example: `cannabis/06-hist.md` §1 names the conversion error and gives 2,700 BP ≈ 700 BCE; §4 quotes "Shen Nong wrote it in 2700 BCE" as a claim no Han-era text supports; `research-method.md` §11 shows it as a corrected claim; `quantitative-audit-01.md` §4.4 records both values as an unresolved pair.

**The Yanghai correction propagated.** It is the one case in this register that did.

## 3. The register

Nine failures. Each gives the source of truth, every dependent location, and the exact replacement.

### P-01 — 42 has a figurate reading

| Field | Content |
| --- | --- |
| Source of truth | `na-01-relationship-architecture.md` row C8: "42 has no triangular, square, hexagonal or centred figure… **Its only solid figurate reading is pronic, P(6) = 42**" |
| Corroboration | `na-01-structural-model.md` row G7; `github/research/model-check.md` line 413, which records the correction explicitly |
| Dependent location 1 | `numerical-geometry-foundations.md` §3.2, line 154 |
| Dependent location 2 | `numerical-geometry-foundations.md` §7.1, line 259 |
| Severity | **High** |

**The failure is worse than non-propagation. The file contradicts itself.** Line 63 says "42 = pronic(6) = 6·7". Line 105 says "42 is pronic". Line 224 says "42 = 6·7 is exactly a 6-by-7 grid, and pronic". Lines 154 and 259 say it has no regular figurate reading.

**Line 154 as written:**

> `- **42 has no regular figurate reading.** It is a rectangle, 6 by 7. It is not triangular (T(8) = 36, T(9) = 45) and not hexagonal (H(4) = 28, H(5) = 45).`

**Replacement:**

> `- **42 has no filled regular-polygon reading.** It is a rectangle, 6 by 7, and that rectangle is figurate: 42 is the 6th pronic number, P(6). It is not triangular (T(8) = 36, T(9) = 45) and not hexagonal (H(4) = 28, H(5) = 45).`

**Line 259 as written:**

> `4. **42 has no regular figurate figure.** Its only exact arrangement in the standard families is a 6-by-7 grid.`

**Replacement:**

> `4. **42 has no filled regular-polygon figure.** Its exact arrangement in the standard families is the 6-by-7 grid, which is the pronic reading P(6).`

**Why the original sentence was written at all:** it is true of *filled regular polygons* and false of *figurate numbers*. The author meant the first and wrote the second. **The repair is one qualifier, not a new claim.**

### P-02 — the four transformations have a status

| Field | Content |
| --- | --- |
| Source of truth | `registry.md` revision 6, line 116: `NAME ONLY — DEFINITION NOT YET ESTABLISHED`, with four names recorded |
| Dependent location | `conceptual-integration-register.md` line 60 |
| Severity | **High** |

**As written:**

> `| `the-four-transformations` | The four transformations | `T-01` … `T-04` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | Named in `README.md`. Not defined here |`

**Replacement:**

> `| `the-four-transformations` | The four transformations | `T-01` … `T-04` | `NAME ONLY — DEFINITION NOT YET ESTABLISHED` | Four names recorded: Transformance, Transformation, Transcendence, Transalignment. Not numbered. Not defined |`

**This is a status that went backwards.** Revision 6 raised it from `UNKNOWN` to `NAME ONLY`. The register still carries the older, weaker value.

### P-03 — MX-42 has a status and a cell format

| Field | Content |
| --- | --- |
| Source of truth | `registry.md` line 119: `PROVISIONAL — UNDER DEVELOPMENT`; line 130: cell form `MX-42[FP-0n\|FD-0n]`, and the earlier form `MX-42[P-03\|P-07]` is **withdrawn** |
| Dependent location | `conceptual-integration-register.md` line 63 |
| Severity | **High** |

**As written:**

> `| `mx-42` | The 42-intersection matrix | `MX-42` | `UNKNOWN — PROJECT HISTORY NOT YET SUPPLIED` | **No cell is filled.** Not here, and not anywhere |`

**Replacement:**

> `| `mx-42` | The 42-intersection matrix: six processes by seven dimensions | `MX-42` | `PROVISIONAL — UNDER DEVELOPMENT` | Structure proposed; no cell filled. Cell form `MX-42[FP-0n\|FD-0n]` |`

**The cell format matters more than the status.** A reader who takes the withdrawn form from the register will try to fill a principality-by-principality cell, which revision 6 forbids.

### P-04 — the three continuities point at the wrong file

| Field | Content |
| --- | --- |
| Source of truth | `continuity-architecture.md` §1: the three continuities are **conceptual, operational, relational**, recorded as Shane Marshall's requirement A-25 |
| Second source | `record-statuses.md`: the three **records** are project history, repository history, publication status. The word "continuity" appears in that file zero times |
| Dependent location | `conceptual-integration-register.md` line 89 |
| Severity | Medium |

**As written:**

> `| `three-continuities` | Project, repository, publication, kept separate | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md`; `record-statuses.md` implements it |`

**Two faults in one row.** The name `three-continuities` is attached to the three *records*. And the citation order is reversed: the row names `continuity-architecture.md` first while saying `record-statuses.md` implements it.

**Replacement — two rows, not one:**

> `| `three-records` | Project history, repository history, publication status, kept separate | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/record-statuses.md` |`
>
> `| `three-continuities` | Conceptual, operational and relational continuity | Shane Marshall | `PROVISIONAL — UNDER DEVELOPMENT` | `ORIGINATED` | `RECORDED` | `framework/continuity-architecture.md` |`

**This is the only failure in the register where the repair adds a row.** The other eight replace text in place.

### P-05 — `UNRESOLVED SOURCE` is two different things

| Field | Content |
| --- | --- |
| Source of truth | `record-statuses.md`: six authorised status values, and `UNRESOLVED SOURCE` is not one of them |
| Second source | The evidence-class tables in five research records, where `UNRESOLVED SOURCE` **is** defined — as a claim class |
| Dependent locations | `fractoid.md` line 7; `fulcrumoid.md` line 7; `universal-frequency.md` line 7; `integrated-architecture.md` in nine places |
| Severity | **High** |

**The earlier finding was half right, and this is the correction to it.** `UNRESOLVED SOURCE` is not simply unauthorised. It is a **legitimate claim class** — defined in the evidence tables of `numerical-geometry-foundations.md`, `na-01-relationship-architecture.md`, `na-01-structural-model.md`, `unity-differentiation-reintegration.md` and `model-check.md` — that has also been used as a **status**.

| Use | Legitimate? |
| --- | --- |
| In an evidence-class column, describing a claim | **Yes.** It is defined there and used consistently |
| In a `Status` field, describing a concept | **No.** The status vocabulary does not contain it |

**Replacement for the three framework records:**

> `| Status | `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY`. |`
>
> and a new line: `| Evidence class | `UNRESOLVED SOURCE` — the name is recorded; no definition has been supplied |`

**No new status is created, and no legitimate use is removed.** The term moves from the wrong field to the right one.

### P-06 — the index points at a revision that is not current

| Field | Content |
| --- | --- |
| Source of truth | `relation-as-unit.md` hashes to `b73a3ddd` |
| Dependent location | `concept-cross-reference.md` line 51, row S22 |
| Severity | Low |

**As written:** `` | S22 | `framework/relation-as-unit.md` | `eeeebd2` | ... ``
**Replacement:** `` | S22 | `framework/relation-as-unit.md` | `b73a3ddd` | ... ``

**Low severity, high diagnostic value.** The index records a hash for every source. That is a propagation check that already exists and is not being run. If it were, this row would have failed on the day the file changed.

### P-07 — one quantity, three values, no record saying which is which

| Field | Content |
| --- | --- |
| Source of truth | `03-chemistry-and-pharmacology.md` §1, rows 3 and 4 |
| Dependent locations | `quantitative-audit-01.md` §4.1; `evidence-recovery-01` §3.1; `checkpoint-01-02` §4.1 |
| Severity | Medium |

**Three numbers are in circulation for the potency trend:**

| Value | Where it comes from | What it measures |
| --- | --- | --- |
| **+0.29** points per year | Freeman et al. 2021, 95% CI 0.11–0.47, 66,747 samples, 1970–2017 | A pooled meta-analytic rate |
| **+0.3** points per year | `03-chem.md` line 15, citing the same study | The same rate, rounded |
| **0.444** points per year | Derived: 12 points over 27 years, from 4% (1995) to 16% (2022) | A different dataset over a different period |

**None of the three is wrong.** They are three estimands, and no record says so. The audit treated 0.444 against 0.29 as an inconsistency; the recovery called 0.29 a relay defect; the checkpoint called that correction half right.

**Replacement — one sentence added to `03-chem.md` §1:**

> `These are three different quantities and are not interchangeable: the pooled meta-analytic rate (+0.29 points per year, 1970–2017), its rounded form (+0.3), and the implied rate of the seizure series (12 points over 27 years, about 0.44). The seizure series and the meta-analysis use different samples and different periods.`

**This is the failure class the project has not named yet: not a wrong number, but three right numbers with no label.**

### P-08 — the newest corrections are invisible to the next worker

| Field | Content |
| --- | --- |
| Source of truth | The repository at branch tip |
| Dependent location | The working corpus at `verified-corpus/` and `research/` |
| Severity | **High** |

**Seven authoritative records are in the repository and absent from the working corpus:**

| Record | On disk? | In `verified-corpus/`? |
| --- | --- | --- |
| `integration-review-01` | No | No |
| `evidence-recovery-01` | No | No |
| `repository-integrity-01` | No | No |
| `defect-ledger` | No | No |
| `checkpoint-01-02` | No | No |
| `decision-dossier-01` | No | No |
| `grand-something` | No | No |

**Every agent in this operation read a corpus that did not contain the project's own newest corrections.** The five-cycle analysis, the continuity finding and the 42 correction were all produced by agents who could not see the defect ledger, the decision dossier, or the earlier reviews.

**This is the most dangerous failure in the register**, because it is invisible from inside. A worker who reads the corpus believes it has the whole record. It has the record as it stood before the last seven commits.

### P-09 — four copies of the registry, one of them stale

| Field | Content |
| --- | --- |
| Source of truth | The branch tree |
| Dependent locations | The workspace |
| Severity | **High** |

| Copy | Blob | State |
| --- | --- | --- |
| `verified-corpus/registry.md` | `601eed5b` | Current |
| `corpus/registry.md` | `601eed5b` | Current |
| `src/framework/registry.md` | `601eed5b` | Current |
| `framework/registry.md` | `1934d3b9` | **Stale — revision 2** |

**This is the root cause of `D-04`.** The stale copy is the one at the shortest path, so it is the one a reader finds first. The three current copies are all in directories whose names suggest they are secondary.

**The same pattern holds for the whole framework set:** `framework/` holds 6 records, `src/framework/` holds 19, `verified-corpus/` holds 40, `corpus/` holds 39, and `github/framework/` holds 12. **Five directories, five different vintages, no marker on any of them.**

## 4. The two structural causes

| Cause | Evidence | What it produces |
| --- | --- | --- |
| **No propagation step** | The correction log records *where* a correction went, in prose. Nothing checks that the location contains the corrected wording | P-01 to P-07 |
| **No single working copy** | Five directories with five vintages; the shortest path holds the oldest file | P-08, P-09 |

**The correction log is not the problem.** It is well built: eight entries, each with the original claim, what was wrong, how it was discovered, where it was corrected, and the corrected wording. **It records the correction and never verifies the destination.**

`C-04` is the proof. Its entry reads: "`F-004` was committed in `e562b14` but the registry was not updated. For that interval the registry was incomplete." **The project already found this exact failure class, wrote it down, and did not build the check.**

## 5. The mechanism

Plain Markdown, GitHub, no new tooling. Three parts.

### 5.1 A propagation block on every correction entry

The existing entry format stays. Three fields are added to each entry in `framework/corrections.md`:

| Field | Content | Why |
| --- | --- | --- |
| `Forbidden` | The exact string that must no longer appear anywhere | It is the error itself, so it is greppable |
| `Propagates to` | Every path and section that must carry the corrected wording | It is a list, not a sentence |
| `Check` | One command that must return zero matches | It can be run by hand in one second |

**Worked example, for the 42 correction:**

| Field | Content |
| --- | --- |
| `Forbidden` | `42 has no regular figurate` |
| `Propagates to` | `research/numerical-geometry-foundations.md` §3.2; §7.1 |
| `Check` | `grep -rn "42 has no regular figurate" . \| grep -v corrections.md` must return nothing |

**Why a forbidden string and not a corrected string:** the corrected wording may legitimately vary by context. The error does not. A forbidden string is the one thing that must be identical everywhere it is absent.

### 5.2 A status assertion table

Status drift (P-02, P-03) needs a different check, because the error is a stale value rather than a fixed phrase.

Add to `framework/registry.md` a table of **assertions**: for each identifier, the one string that must appear wherever the identifier is cited with a status.

| Identifier | Required string |
| --- | --- |
| `T-01` … `T-04` | `NAME ONLY — DEFINITION NOT YET ESTABLISHED` |
| `MX-42` | `PROVISIONAL — UNDER DEVELOPMENT` |
| `F-001` … `F-004` | `PROVISIONAL — UNDER DEVELOPMENT` |
| `NA-01` | `RESERVED — IDENTIFIER HELD, CONTENT PENDING` |

**Check:** for each row, `grep -rn "<identifier>" .` and confirm that every hit which states a status states the required one. Hits that cite the identifier without a status are allowed and are listed as exceptions.

### 5.3 One working copy, rebuilt and never edited

| Rule | Statement |
| --- | --- |
| **One corpus** | Exactly one directory holds the working corpus. It is rebuilt from the branch, never hand-edited |
| **Named by hash** | Its name carries the commit it was built from, for example `corpus-26ac8cc/` |
| **No second copy** | A second copy is deleted, not kept "just in case". The branch is the backup |
| **Stale is marked** | Any file that cannot be matched to the tree is marked `UNVERIFIED SOURCE` in its first line, or deleted |

**This is `AC-9` applied to directories instead of files.** AC-9 says a file without a hash check supports no claim. The same rule at directory level would have caught P-08 and P-09 before any agent started work.

### 5.4 The pre-commit check, as one block

Five checks, each printing PASS or FAIL. It runs by hand before a commit, and it needs nothing but `grep`.

```bash
#!/bin/sh
# propagation check — run from the repository root
fail=0

# 1. forbidden strings from the correction log
for s in "42 has no regular figurate"; do
  n=$(grep -rn --include='*.md' "$s" . | grep -v 'framework/corrections.md' | wc -l)
  [ "$n" -eq 0 ] && echo "PASS forbidden: $s" || { echo "FAIL forbidden: $s ($n)"; fail=1; }
done

# 2. status assertions
n=$(grep -rn --include='*.md' 'T-01' . | grep 'UNKNOWN — PROJECT HISTORY' | wc -l)
[ "$n" -eq 0 ] && echo "PASS status: T-01" || { echo "FAIL status: T-01 ($n)"; fail=1; }

# 3. blob pointers in the index
for f in framework/*.md; do
  h=$(git hash-object "$f" | cut -c1-7)
  grep -q "$h" framework/concept-cross-reference.md || echo "WARN pointer: $f is $h, not in the index"
done

# 4. table shape
awk '/^[[:space:]]*\|/{line=$0; gsub(/\\\|/,"",line); c=gsub(/\|/,"|",line);
  if(inblk && c!=pc) print "FAIL table " FILENAME ":" FNR; inblk=1; pc=c; next}
  {inblk=0; pc=0}' $(find . -name '*.md' -not -path './corpus*/*')

# 5. corpus freshness
for f in research/integration-review-01.md research/defect-ledger.md; do
  [ -f "$f" ] || { echo "FAIL corpus: $f missing from the working copy"; fail=1; }
done

exit $fail
```

**Check 3 is the one that already existed and was never run.** The index stores a hash for every source. Comparing the stored hash to the actual hash is a complete propagation check for pointers, and it costs one line.

## 6. What this would have caught

| Failure | Which check | Would it have fired? |
| --- | --- | --- |
| P-01, 42 | 1, forbidden string | **Yes**, on the day the correction was made |
| P-02, T-01 | 2, status assertion | **Yes** |
| P-03, MX-42 | 2, status assertion | **Yes** |
| P-04, continuities | none | **No.** A wrong citation is not a string error. It needs a reader |
| P-05, `UNRESOLVED SOURCE` | none | **No.** It is a field misuse, not a value |
| P-06, blob pointer | 3, pointer | **Yes** |
| P-07, potency | none | **No.** Three right numbers cannot be caught by grep |
| P-08, corpus | 5, freshness | **Yes** |
| P-09, stale copy | 5, freshness | **Yes** |

**Six of nine are machine-catchable. Three are not, and I will not pretend otherwise.** P-04, P-05 and P-07 need a reader who knows what the field is for. **A check that claims to catch everything catches nothing, because nobody trusts it.**

## 7. Limits

- I did not apply any correction. Every replacement is proposed.
- I could not verify whether `numerical-geometry-foundations.md` is tracked at the branch. All three copies on disk hash to `3c437d22`, and the earlier checkpoint recorded it as possibly workspace-only. **If it is untracked, P-01 lives outside version control and the fix must go wherever the tracked copy is.**
- The pre-commit block is written but not run. It is a proposal, and the first run will probably need one adjustment per check.
- I did not search the twelve `out/` deliverables for propagation failures. They are new and have no dependents yet.
- The forbidden-string approach catches a phrase, not a meaning. A future author who writes "42 has no figurate reading" without the word "regular" will pass the check and repeat the error. **The check reduces the class; it does not close it.**

## 8. What I would do first

**P-08 before P-01.** The 42 sentence is one wrong line in a file. The corpus gap means every worker in the next operation starts from a record that is seven commits out of date. **Fixing the sentence while the corpus is stale repairs a file nobody is reading.**
