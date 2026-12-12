# Corpus authority and the 42 reconciliation

| Field | Value |
| --- | --- |
| Kind | Control record. It names the authoritative copy of each contested file, and settles one mathematical question |
| Status | `COMPLETE — FOUR REGISTRY COPIES IDENTIFIED, ONE AUTHORITY NAMED, 42 SETTLED` |
| Origin | Shane Marshall's next construction wave, priorities 1, 3, 6 and 7 |
| What it is not | Not a deletion of any copy. Not a change to the registry. Not an approval |
| Identifiers | **None** |
| Revision | 1 |

## 1. The four registry copies, measured

Every `registry.md` on disk was hashed. The result is not what the earlier report assumed.

| Path | Blob | Bytes | Revision | State |
| --- | --- | --- | --- | --- |
| `verified-corpus/registry.md` | `601eed5b` | 16,829 | 6 | **Current** |
| `corpus/registry.md` | `601eed5b` | 16,829 | 6 | **Current** |
| `src/framework/registry.md` | `601eed5b` | 16,829 | 6 | **Current** |
| `framework/registry.md` | `1934d3b9` | 10,935 | **2** | **STALE** |

**Three of the four are correct.** The stale copy is not hidden in a scratch folder. **It sits at `framework/registry.md` — the shortest path, the one a reader or an agent would try first.**

**That is the whole of `D-04`.** I read the shortest path, and the shortest path was four revisions behind. The other three copies were right the whole time.

### 1.1 The authority rule

| # | Rule |
| --- | --- |
| **A-1** | The authoritative copy of any file is the one whose blob matches the branch tree at the current tip. **A path is not authority. A hash is.** |
| **A-2** | A copy that does not match is `SUPERSEDED COPY` and may not be cited. It is kept, not deleted, so the history stays readable |
| **A-3** | Every agent assignment names the corpus revision and the registry blob it was given. An assignment without both is not valid |
| **A-4** | A freshness check runs before any research or integration pass: hash the working corpus, compare to the tree, and stop on a mismatch |

**Why not delete the stale copy:** it is the only local record of revision 2, and rule 2 of the registry keeps earlier wording readable. **Why not leave it unmarked:** it is at the path that gets used. **The fix is a marker, not a deletion.**

**Proposed marker, for approval — one line at the top of `framework/registry.md`:**

> `SUPERSEDED COPY — revision 2. The authoritative registry is framework/registry.md at the branch tip, blob 601eed5b, revision 6. Do not cite this file.`

**This is not applied.** It changes a file that Shane owns.

## 2. The 42 reconciliation, with the construction shown

Shane Marshall asked for the exact geometric interpretation and the definition being used before any wording changes. Here it is, computed rather than asserted.

### 2.1 Two different families

| Family | Definition | Is 42 in it? |
| --- | --- | --- |
| **Pronic** (oblong, rectangular) | `n(n+1)` — a filled rectangle of `n` by `n+1` points | **Yes.** 6 × 7 = 42, the 6th pronic number |
| **Polygonal** | `P(s,k) = ((s−2)k² − (s−4)k)/2` — a filled regular `s`-gon of side `k` | **Only degenerately.** `P(15,3) = 42` |
| **Centred polygonal** | `Cen(s,k) = s·k(k−1)/2 + 1` — a centred `s`-gon | **Only degenerately.** `Cen(41,2) = 42` |
| **Triangular** | `T(n) = n(n+1)/2` | **No** |
| **Square** | `n²` | **No** |

**The computation, run for this record:** the only polygonal reading of 42 with `k ≥ 3` is `P(15,3)`, and the only centred reading is `Cen(41,2)`.

### 2.2 What the record already guards against

`numerical-geometry-foundations.md` §5 states the **degenerate-index test**: every multiple of 3 is a third polygonal number, so `P(15,3) = 42` is forced and is not a finding.

**So the record's own rule excludes the only polygonal reading of 42.** That is why the sentence was written.

### 2.3 The exact defect and the exact repair

| Statement | True or false |
| --- | --- |
| "42 has no regular figurate reading" | **False if "figurate" includes pronic.** A rectangle is figurate |
| "42 has no filled regular-polygon reading" | **True**, by the record's own degeneracy test |
| "42 is the 6th pronic number" | **True**, and the same file says so at lines 63, 105 and 224 |

**The repair is one qualifier, not a new claim:**

> **Replace** "42 has no regular figurate reading" **with** "42 has no non-degenerate filled regular-polygon reading; it is the 6th pronic number, 6 × 7."

**What this does not do:** it adds no symbolic meaning, removes none, and changes no identity. **The mathematics is unchanged. Only the word "figurate" was doing two jobs.**

### 2.4 Where the repair must go

| Location | State |
| --- | --- |
| `numerical-geometry-foundations.md` lines 154 and 259 | **The false sentence.** Both need the qualifier |
| The same file, lines 63, 105, 224 | Already correct. No change |
| `na-01-relationship-architecture.md` row C8 | **Already carries the corrected wording.** This is the source of the repair |
| `architecture-working-map.md` | To be checked at the next pass. Not read in full for this record |

**The file contradicts itself.** That is the finding, and it is worse than a single wrong sentence.

## 3. `UNRESOLVED SOURCE` — a class, not a status

**My earlier dossier was wrong, and this corrects it.**

| Claim | State |
| --- | --- |
| "`UNRESOLVED SOURCE` is not authorised" | **Wrong.** It is a defined **claim class**, used in five evidence tables |
| "It is being used as a status" | **Right.** Three records put it in the status field |
| The correct repair | **Move it between fields.** Do not delete it |

**The two dimensions, kept apart:**

| Dimension | Question it answers | Its vocabulary |
| --- | --- | --- |
| **Claim class** | What kind of claim is this? | `UNRESOLVED SOURCE`, `ESTABLISHED EXTERNAL`, `RECORDED`, `STRUCTURAL`, `UNAVAILABLE` |
| **Status** | What state is this record in? | `PROVISIONAL`, `NAME ONLY`, `RESERVED`, `NOT YET TRANSFERRED`, `UNKNOWN`, `ESTABLISHED EXTERNAL` |

**`ESTABLISHED EXTERNAL` appears in both lists.** That is a real collision in the authorised vocabulary, and it is not mine to resolve.

**The migration, for the three records:** the status becomes `NOT YET TRANSFERRED — DEFINITION HELD OUTSIDE THE REPOSITORY`, and `UNRESOLVED SOURCE` moves to the evidence field where it already belongs. **The claim does not change. Only the field does.**

## 4. Stale-output impact assessment

**What the agents actually read.** The framework files they used were hash-verified against the branch, so **their reading of the framework is sound.** What they did not have was my seven later research records: the defect ledger, the dossier, the integrity record, the evidence recovery.

| Finding | Depends on the stale corpus? | Class |
| --- | --- | --- |
| 63 domains, 20 with records, 35 absent | **No.** Counted from the framework and package files, all current | **Confirmed unchanged** |
| Every mathematical identity correct, 55 assertions | **No.** Recomputed from definitions | **Confirmed unchanged** |
| 42 has no figurate reading | **No.** It read the file correctly; the file is wrong | **Requires correction** — §2 |
| The five records are five objects, not five cycles | **No.** Read from the five records themselves | **Confirmed unchanged** |
| Only one triad is called "three continuities" | **No.** Grep over the current files | **Confirmed unchanged** |
| `T-01`–`T-04` shown as `UNKNOWN` in the integration register | **Partly.** The register is current; the registry it contradicts is rev 6 | **Requires correction** — already in the dossier |
| The potency "0.29" relay | **Yes.** It did not have `evidence-recovery-01`, which had already resolved it | **Requires correction** — `D-19` |
| `UNRESOLVED SOURCE` unauthorised | **Yes.** It did not have the five evidence tables in view | **Requires correction** — §3 |
| Registry behind the repository (`IR-7`) | **Yes.** It read the stale copy | **Requires fresh investigation** — and §1 answers it |

**Four of nine need correction, one needs fresh investigation, four stand.** The framework reading is not invalidated. **The corrections are all in the status layer, not the knowledge layer** — the same pattern as every previous pass.

## 5. What is not done

- The marker in §1.1 is proposed, not applied.
- The 42 repair is written out, not applied.
- The three status migrations are specified, not applied.
- The freshness check is specified, not built.
- `architecture-working-map.md` was not read in full.
- The relationship records are not yet transferred. They are staged.

## 6. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | Hashes all four registry copies and names the authority; states the four authority rules; settles 42 with the computation shown and writes the exact repair; corrects my own `UNRESOLVED SOURCE` finding; classifies nine agent findings by their dependence on the stale corpus |
