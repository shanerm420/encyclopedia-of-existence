# Cross-project consistency review

**Status:** AI review of the repository and its governance files. Not an independent audit, not an approval.
The study is frozen. No file outside `audit/2026-12-12/` was changed.

**Question:** does the study sit on a project whose own records, rules and descriptions agree with each
other and with the files on disk?

**Method:** read the governance files in full; count the files each claim describes; check the commit the
capability report cites; search for the rules' enforcement. Commands and outputs are in §5. Line numbers
were checked against the files on 12 December 2026.

**How to read each entry.** *Side A* and *Side B* are quoted with their location. *Current* says which side
the evidence supports, or that the conflict cannot be resolved from the repository. No entry resolves a
conflict by guessing what an author meant.

---

## 1. Register

| ID | Contradiction | Severity | Human decision? |
| --- | --- | --- | --- |
| C-01 | README says `research/` is empty; it holds 57 files | HIGH | Yes: which tree is the project? |
| C-02 | README says one framework addition; `framework/` holds six files | MEDIUM | Yes: define "addition" |
| C-03 | README says no chapter exists; `out/` holds 19 module drafts | LOW | Yes: define "chapter" |
| C-04 | Front matter is required on every document; none of 57 research files has it | HIGH | Yes: enforce or narrow the rule |
| C-05 | `sources/` is authoritative and read-only; it holds no source | MEDIUM | No: missing evidence, record it |
| C-06 | Approval and history are required; nothing is committed | CRITICAL | Yes: commit or declare the tree non-canonical |
| C-07 | No duplication; 42 basenames appear in 2+ places, 32 byte-identical | HIGH | Yes: name the canonical copy |
| C-08 | The record checker is "not built"; a checker exists under another name | MEDIUM | Yes: say which checker governs |
| C-09 | Finding a defect grants no edit permission; the coordinator edited three agent files | MEDIUM | Yes: record the owner-instruction route |
| C-10 | One artifact, one owner; 18 artifacts are listed, 57 files exist | HIGH | Yes: complete the ledger |
| C-11 | Two README copies disagree about `research/` | MEDIUM | Yes: name the current one |
| C-12 | The capability report cites commit `a968cc6`; that commit does not exist here | HIGH | Yes: re-issue or mark it superseded |
| C-13 | "Approved" requires `reviewed_by`; no file has it | HIGH | Yes: define the approval record |
| C-14 | Chapters belong in `content/`; no chapter is there | LOW | Yes: where do `out/` drafts belong? |
| C-15 | The audit's own invariant checker fails on the current docs | HIGH | No: both failures are checker bugs |

---

## 2. Detail

### C-01 — `research/` is not empty

**Side A:** `README.md:65` — "`content/`, `assets/`, `publications/`, `sources/`, `glossary/`, `research/`
and `website/` are empty. **No chapter, outline or placeholder text exists.**"

**Side B:** `research/` holds 57 files, 38 of them in `research/architecture/`. `find research -type f`
returns 57.

**Current:** the filesystem is current for the working tree. The README may be current for `main`, which is
a different question (C-06). **The two statements cannot both describe the same tree.**

**Consequence for the audit:** the README cannot be used to infer project state. Every claim about "what
exists" must be re-checked on disk. The study documents themselves live in the directory the README calls
empty.

**Human decision:** is the working tree the project, or is `main`? Until that is answered, no inventory can
be called complete.

### C-02 — the framework count

**Side A:** `README.md:16` — "Framework additions recorded | 1:
`framework/unintentional-consequences.md`".

**Side B:** `framework/` holds six files: `information-as-transformation.md`,
`thirteenth-principality.md`, `unintentional-consequences.md`, `life-as-exploration.md`, `registry.md`,
`record-statuses.md`.

**Current:** unresolved. "Addition" is not defined. `registry.md` and `record-statuses.md` may be tooling
rather than additions; the other three may be additions.

**Consequence:** a reader cannot tell how many framework additions exist, which is the exact fact the
README table exists to record.

**Human decision:** define "framework addition" and reconcile the count.

### C-03 — "no chapter exists"

**Side A:** `README.md:15` — "Chapters written | None".

**Side B:** `out/` holds 19 files whose names read like chapters or modules
(`w6-mathematics.md`, `w8-story-modules.md`, `w11-story-game.md`). `content/` holds 16 files, all
`.gitkeep`.

**Current:** Side A is **correct for `content/`**: there are no chapter files there. Whether the `out/`
drafts count as chapters is undefined.

**Consequence:** this is not a proven contradiction. It is a boundary problem, and it matters: if `out/`
holds chapter drafts, the README's headline fact is wrong; if it does not, the project has 19 unclassified
documents.

**Human decision:** define what counts as a chapter and where drafts live.

### C-04 — the provenance rule is not met

**Side A:** `CONTRIBUTING.md:22` — "Every document states its origin in a front matter block", with
`origin:`, `ai_systems:`, `status:`, `reviewed_by:` and `updated:` required at `:22`–`:35`.

**Side B:** 0 of the 57 files under `research/` contain an `origin:` line. None of the three study documents
starts with a front matter block; each starts with `#`.

**Current:** both are current. The rule exists; the practice does not follow it.

**Consequence for the audit:** the project's central distinction — original material versus AI-generated
suggestion — cannot be read from the files. The study's provenance rests on prose statements in
`protocol-revision-plan.md`, not on the mechanism the project says it uses. The audit cannot tell which
research text a human wrote, checked or approved.

**Human decision:** enforce the rule, or narrow it to `content/` and say so. Either way, the study documents
need an explicit origin record before a human reviewer relies on them.

### C-05 — no source can win

**Side A:** `CONTRIBUTING.md:13` — "`sources/` holds the original documents exactly as received"; `:17` —
"When a source and a chapter disagree, the source wins until the chapter is corrected."

**Side B:** `sources/scientific/`, `scientific`, `historical`, `mathematical`, `philosophical` contain four
`.gitkeep` files and no documents.

**Current:** both are current. There is no source in the repository.

**Consequence for the audit:** no science claim in the study can be checked against a primary source inside
the repository. This matches the earlier finding that the Adams footnote is `REPORTED` and IUPAC `D01671`
was quoted but not opened. **Mark it as missing evidence, not as a defect in the study.**

**Human decision:** none. Record the gap.

### C-06 — nothing is committed

**Side A:** `CONTRIBUTING.md:53` — "Nothing substantial reaches `main` without Shane Marshall's approval";
`:55` — "A chapter is `approved` only when … a named person has signed it off"; `README.md:72` — "`main` is
the authoritative branch."

**Side B:** `git ls-files` returns 0 files. `git status --porcelain` returns 43 untracked entries. `HEAD`
(`49e4e8d`) is an empty commit: `git show --stat` lists no files. There is no diff, no branch history and no
approval record for any of the 216 Markdown files.

**Current:** the filesystem holds the work; git holds none of it.

**Consequence for the audit:** the artifact under review is not versioned. A reader cannot tell which
version was audited, and a later change cannot be detected. This directly defeats the project rule that "a
later reader must be able to see what was added, when, by whom, and on what evidence"
(`README.md:20`). It also means the study has no frozen artifact, only a working tree.

**Human decision:** commit the audited tree on a branch, or declare in writing that the working tree is not
canonical. **This is the single most consequential contradiction in this review.**

### C-07 — duplication

**Side A:** `CONTRIBUTING.md:76` — "No duplication: a file lives in one place. Other places link to it."
`README.md:74` repeats it.

**Side B:** 42 Markdown basenames appear in two or more directories; 32 of those are byte-identical in every
copy. Examples: `agent-infrastructure.md` in 4 places; `architecture-working-map.md` in 3;
`README.md` in 2. The trees are `github/` (16 files), `src/` (19), `corpus/` (39), `verified-corpus/` (48),
`out/` (19) and `research/`.

**Current:** both are current. No manifest says which copy is canonical.

**Consequence for the audit:** a citation to a document name is ambiguous. The study documents are not
duplicated, so the protocol itself is safe; but its supporting research may resolve to a stale copy.

**Human decision:** name one canonical tree and mark the others as exports or archives.

### C-08 — two checkers, one status

**Side A:** `research/repository-validation-spec.md:6` — "Status | `SPECIFIED — NOT BUILT`"; `:14` — "No
script was added"; `:18` — "A checker program | **Not written**".

**Side B:** `scripts/consistency_check.py` (11,870 B) and `scripts/test_consistency_check.py` exist. The
spec describes a different tool (`check-records.sh`, five Markdown-form checks); the script checks claim
register consistency.

**Current:** both are current. **This is not proof that the spec's sentence is false** — it is true of the
checker the spec describes. The defect is that the repository has two validation efforts and no document
that says which one governs.

**Consequence:** a reader who finds "NOT BUILT" may conclude the repository is unvalidated, and a reader who
finds the script may conclude the spec is stale. Both are wrong.

**Human decision:** add an index that names the checker in force, its scope and its status.

### C-09 — the coordinator's edits

**Side A:** `OWNERSHIP.md:7` — "**Finding a defect does not grant permission to modify the file.**";
`:18`–`:24` — the owner decides; an assignment must name the path.

**Side B:** `OWNERSHIP.md:54`–`:57` records that the coordinator revised `learner-test-protocol.md`,
`learner-recruitment-pack.md` and `marker-packet.md`, and appended errata to `protocol-bias-audit.md`.

**Current:** both are current, and the ledger states the basis: the repository owner instructed the
revision, and the agent owners' assignments had ended.

**Assessment:** this is a **recorded exception, not a violation**. The owner's authority is intact. The
process gap is that no *assignment* named those paths to the coordinator, so the rule as written ("the
permission comes from the assignment, and only from the assignment") was not followed even though the
outcome was authorised.

**Consequence for the audit:** the governance record is honest about the exception, which is better than
most. But the rule now has an unwritten second route — owner instruction — with no required record beyond a
sentence in the ledger.

**Human decision:** define how an owner instruction is recorded, who verifies it, and whether it can
override the assignment rule.

### C-10 — most artifacts have no owner

**Side A:** `OWNERSHIP.md:37` — "One artifact, one owner, one path."

**Side B:** the ledger lists 18 artifacts. `research/` holds 57 files. At least 39 have no named owner.

**Current:** both are current. The ledger is incomplete.

**Consequence:** the absolute rule cannot be applied to most of the corpus. Any agent can edit an unowned
file without breaking a stated ownership rule.

**Human decision:** complete the ledger, or scope the rule to the study documents.

### C-11 — two READMEs

**Side A:** `README.md:65` lists `research/` among the empty directories.

**Side B:** `github/README.md:116` lists `content/`, `assets/`, `publications/`, `sources/`, `glossary/` and
`website/` as empty, and **omits `research/`**. The two texts also differ in the rules list (line 70–74
versus 121–126).

**Current:** unresolved. Neither file says which is canonical. The `github/` copy is the one that matches
the working tree on this point.

**Consequence:** the repository has two different descriptions of itself, and a reader cannot tell which was
approved.

**Human decision:** keep one README and mark the other as an export, or delete it.

### C-12 — the cited commit does not exist

**Side A:** `CAPABILITIES.md:126` — "The folder structure exists on `main`, in commit `a968cc6`. It holds 3
documents and 31 `.gitkeep` markers. **No encyclopedia content.**"

**Side B:** `git cat-file -t a968cc6` returns "fatal: Not a valid object name". The only commits are
`49e4e8d` and `e9cefd7`; `HEAD` is empty.

**Current:** the repository does not contain the commit the report cites.

**Consequence:** the creation record cannot be verified. The report may describe a repository state that
exists elsewhere, or the commit may have been lost. Either way, `CAPABILITIES.md` is not evidence of the
current state, and the audit must not rely on it.

**Human decision:** re-issue the capability report with a commit that exists, or mark it superseded.

### C-13 — "approved" is undefined in practice

**Side A:** `CONTRIBUTING.md:55` — "A chapter is `approved` only when its sources are listed and checked, and
a named person has signed it off in `reviewed_by`."

**Side B:** 0 files contain a `reviewed_by:` line.

**Current:** both are current. The study is honest that human review is still pending
(`learner-test-protocol.md:415`), and that honesty is a point in its favour. But the repository cannot show
which documents, if any, a human has approved.

**Consequence for the audit:** "reviewed" and "unreviewed" look identical on disk. The human reviewer cannot
tell whether they are the first reader.

**Human decision:** define the approval record for research documents, not only chapters.

### C-14 — where chapters go

**Side A:** `CAPABILITIES.md:101` — "Write in Markdown, one file per chapter, in `content/`";
`CONTRIBUTING.md:62` — `content/` holds chapters.

**Side B:** `content/` holds 16 `.gitkeep` files and no chapter. `out/` holds 19 module drafts.

**Current:** both are current. The process says one thing; the drafts are somewhere else.

**Consequence:** if `out/` is the real writing area, the documented structure is not the working structure.
This is a process finding, not a study finding.

**Human decision:** either move drafts to `content/` or document `out/` as the working area.

### C-15 — the audit's own checker produces false failures

**Side A:** the audit uses `audit/2026-12-12/tools/check_invariants.py` to assert cross-document agreement.

**Side B:** on the current documents it prints `38/40 invariants hold` and exits 1. The two failures are:

- `protocol never pools`: the checker requires the literal string `"The two are never added"`, but the
  protocol wraps it as `"The two\nare never added"`. The sentence is present and correct.
- `minimum is 5 screen participants`: the checker requires lowercase `"fewer than 5"` in the marker packet;
  the packet writes `"Fewer than 5"`. The rule is present and correct.

**Current:** both failures are checker defects, not document defects. Verified by reading the two lines.

**Consequence for the audit:** the checker cannot be quoted as "all invariants hold" without a fix, and its
string-matching design will keep producing false failures on case and line wrapping. This is a defect in the
verification layer, not in the study.

**Human decision:** none. The owner of the checker must fix it. **Do not edit the checker from this file.**

---

## 3. What is consistent

Fairness requires naming what holds.

- The three study documents agree with each other on the seven dimensions, the pass condition, the NO RATE
  rule, the two flags, the age gate and the 12-session allocation. I read all three; the points of
  agreement are quoted in `protocol-revision-plan.md` §3.
- The protocol is honest about its own limits (`:415`, §9) and about the authorization (`§10`).
- `OWNERSHIP.md` records its own exceptions and two past failures. That is better practice than silence.
- The README's "Chapters written | None" is **true of `content/`**; the problem is the rest of line 65, not
  the chapter count.
- `sources/` is genuinely empty; the missing evidence is a gap, not a false claim.

---

## 4. What this means for the audit

1. **The study's own documents are the most reliable artifacts in the repository.** The governance layer
   around them is not. A human reviewer should read the three study documents first, then treat every
   project-level claim as unverified until re-checked.
2. **No artifact is versioned.** Every finding in this audit is against a working tree that git does not
   contain. If the tree changes, the audit cannot prove what it reviewed. This is the CRITICAL item.
3. **Provenance is prose, not metadata.** The front-matter rule that would separate human from AI text is
   unmet everywhere, including the study documents.
4. **The validation layer is not yet trustworthy in either direction.** A green run can hide a defect, and
   a red run can be a wording artifact (C-15).

---

## 5. Commands and outputs

| Check | Command | Result |
| --- | --- | --- |
| Markdown count | `find . -name '*.md' -not -path './node_modules/*' \| wc -l` | 216 |
| Research files | `find research -type f \| wc -l` | 57 |
| Architecture files | `find research/architecture -name '*.md' \| wc -l` | 38 |
| Tracked files | `git ls-files \| wc -l` | 0 |
| Untracked entries | `git status --porcelain \| wc -l` | 43 |
| HEAD contents | `git show --stat --oneline HEAD` | subject only, no files |
| Cited commit | `git cat-file -t a968cc6` | `fatal: Not a valid object name` |
| Duplicate basenames | script over all `*.md`, SHA-256 per copy | 42 duplicated, 32 byte-identical |
| Front matter | `grep -l '^origin:' -r research \| wc -l` | 0 |
| Invariant checker | `python3 audit/2026-12-12/tools/check_invariants.py research/architecture` | `38/40`, exit 1; both failures are checker artifacts (C-15) |

---

## 6. Limits

- I did not inspect `main` because this workspace has no tracked files and the cited commit is absent.
- I did not read all 216 Markdown files. I read the governance files, the three study documents and the
  files named in each finding.
- I did not determine whether the `out/`, `src/`, `corpus/` or `verified-corpus/` trees are exports,
  archives or independent work. No document says.
- I did not audit the science. That belongs to the scenario review.
- I did not resolve any contradiction by choosing the more convenient side.
