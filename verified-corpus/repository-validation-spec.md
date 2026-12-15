# Repository validation — engineering specification for the checker

| Field | Value |
| --- | --- |
| Kind | Engineering specification. It describes a checker that does not exist yet |
| Status | `SPECIFIED — NOT BUILT`. It waits for Shane Marshall's approval |
| Origin | `framework/research-method.md` §10 (five checks) and §11 (failure modes seen). Workstream G of the execution order of 12 December 2026 |
| What it is not | Not the checker. Not a workflow. Not a dependency. Not an approval |
| Identifiers | **None** |
| Revision | 1 |

## 1. Scope and approval boundary

**Nothing in this record was implemented.** No script was added, no `.github/` directory was created, no workflow was defined, no package was installed, and nothing was run against the repository except read-only inspection.

| Item | State |
| --- | --- |
| A checker program | **Not written** |
| A CI workflow | **Not written.** It would also need approval to run |
| A dependency of any kind | **None.** The design targets POSIX shell plus `awk`, or one Python file with no imports beyond the standard library |
| A change to any record | **None.** This file is the only change |

The five checks come from `framework/research-method.md` §10. That section states their limit, and the limit is repeated here: **the checker tests form, not truth.** A record can pass all five checks and still be wrong.

## 2. What the checker is

| Property | Decision |
| --- | --- |
| Invocation | `check-records.sh PATH...`, or `check-records.sh` with no arguments to check every `*.md` under the repository root |
| Input | Markdown files, UTF-8, line endings LF or CRLF |
| Output | One line per finding on stdout: `PATH:LINE: CHECKn: message` |
| Summary | One final line: `checked N files, M findings, K suppressions` |
| Exit code | `0` no findings, `1` at least one finding, `2` a usage or parsing error |
| Ordering | Findings sorted by path, then line, then check number |
| Determinism | The same tree produces the same output, byte for byte. No timestamps, no absolute paths |
| Side effects | **None.** Read-only. It never writes, never fixes, never stages |
| Speed | Linear in total bytes. The repository is small enough that the target is under one second; the size was not measured for this record |

**A suppression mechanism is required from the first version**, or the checker will be disabled the first time it is wrong:

| Syntax | Meaning |
| --- | --- |
| `<!-- check:ignore CHECK3 -->` on the preceding line | Skip the next line for that check |
| `<!-- check:ignore-file CHECK4 -->` in the first 20 lines | Skip that check for the whole file, and count it in the summary |

A suppression must not silence check 1. A split table row is never intentional.

## 3. The parsing model

A checker is only as good as its model of the text. Markdown has no nested tables, which makes this tractable. The model has three parts and no more.

### 3.1 Line state

Read the file as lines. Keep one state variable.

| State | Entered by | Left by |
| --- | --- | --- |
| `PROSE` | default | a fence opener |
| `FENCE` | a line matching `^ {0,3}(` + three or more backticks or tildes + `)` | a line of the same character, at least as long, with no other content |
| `HTMLCOMMENT` | a line containing `<!--` with no `-->` after it | a line containing `-->` |
| `INDENTED` | not tracked by default; see §9.3 | — |

Inside `FENCE` and `HTMLCOMMENT`, every check is skipped. This is the single most important rule: a fence is how this project will quote a defective table, and the checker must not flag the quotation.

### 3.2 Normalising a candidate line

Before any table check, transform a copy of the line, never the original:

1. Strip a trailing `\r`.
2. Strip leading blockquote markers: repeatedly remove `^ {0,3}> ?`.
3. Strip up to three leading spaces.
4. If the result is empty, the line is not a table line.

Do not strip tabs. A tab inside a table cell is legal and does not separate cells.

### 3.3 Splitting a row into cells

One function serves every check. It implements the GitHub Flavored Markdown rule exactly.

```
split_cells(s):
  cells = []
  buf = ""
  backslashes = 0
  for ch in s:
    if ch == '\\': backslashes += 1; buf += ch; continue
    if ch == '|':
      if backslashes % 2 == 1:      # escaped pipe: belongs to the cell
        buf = buf[:-1] + '|'        # keep the pipe, drop the escape
      else:
        cells.append(buf); buf = ""
      backslashes = 0; continue
    backslashes = 0; buf += ch
  cells.append(buf)
  if len(cells) > 0 and cells[0].strip() == "": cells.pop(0)      # leading |
  if len(cells) > 0 and cells[-1].strip() == "": cells.pop()      # trailing |
  return cells
```

**The rule this encodes, and the one most implementations get wrong:** in GFM, a pipe inside a code span still separates cells. `` | `a|b` | `` is three cells, not two. The only way to put a pipe in a cell is `\|`. So the splitter must **not** special-case backticks, links, emphasis, or HTML.

### 3.4 Finding a table

A table starts at line `L` when both hold:

1. `split_cells(L)` has at least 1 cell and the raw line contains an unescaped pipe.
2. `split_cells(L+1)` has the same count, and every cell matches `^\s*:?-+:?\s*$`.

The count comparison in rule 2 is deliberate. When a header and its delimiter row disagree, that is already a defect, reported at `L+1`.

A table ends at the first line that is blank, opens a fence, or does not contain an unescaped pipe. A line containing a pipe that is not followed by a delimiter row is prose, not a table. **This rule is what stops the checker flagging ordinary sentences that contain a pipe.**

## 4. Check 1 — table integrity

**Catches:** a split row; a missing cell; an extra cell; a malformed delimiter row.

**Algorithm.**

```
for each line L in file (state == PROSE):
  if is_table_start(L):
    header = cells(L); width = len(header)
    report if any delimiter cell is malformed
    for each following line R until the table ends:
      c = cells(R)
      if len(c) != width:
        report CHECK1 at R: "row has X cells, table has Y"
```

**Severity:** error. **Suppressible:** no.

**Edge cases the implementation must handle, each with a test case in §7:**

| Case | Expected behaviour |
| --- | --- |
| `\|` inside a cell | One cell. Not a separator |
| A doubled backslash before a separator | A literal backslash, then a separator. Two cells |
| Code span with a pipe | **Splits.** Two cells. This matches GFM, and a checker that skips code spans will miss real defects |
| Link with a pipe in the destination, `[x](a?b\|c)` | Escaped: safe. Unescaped: splits. This is a defect in GFM too, so flagging it is correct |
| Table inside a blockquote, `> \| a \| b \|` | Normalised first, then checked normally |
| Table indented under a list item | Up to three leading spaces stripped; four or more means indented code, not a table |
| Text quoted in a fence | Ignored entirely |
| Table with no leading or trailing pipe | Legitimate in GFM. One cell is not two empty ones |
| A row that is only a separator character | Two empty cells. Reported if the table is wider |
| A row containing an emoji or a wide character | Counts as one cell. Cell counting is by separator, not by width |
| A Unicode full-width vertical bar `｜` | **Not a separator.** Never split on it |
| A table in an HTML `<table>` block | Ignored. Out of scope, and saying so is better than half-supporting it |

## 5. Check 2 — header completeness

**Catches:** a record with no status, no origin, no revision, or a revision number that contradicts its own history.

**Algorithm.**

1. Read the leading `| Field | Value |` table, if present.
2. Require these keys, case-insensitively: `Kind`, `Status`, `Origin`, `What it is not`, `Identifiers`, `Revision`.
3. Require that no value is empty, and that `Revision` parses as a positive integer.
4. Find a section whose heading contains `Revision history`. Count its body rows, excluding the header and the delimiter row.
5. Report `CHECK2` if `Revision` does not equal that count, or if the section is missing.

**Severity:** error for a missing key or an empty value; warning for the revision mismatch, because a record may legitimately number a revision that was reverted.

**Why step 5 is worth having:** the revision history is the one place the project's own rule can be checked mechanically. A record that says revision 4 with three rows is either miscounted or hiding a change.

**Known false positive:** records written before this convention (for example `framework/registry.md`) have a different header. The checker must read a per-directory profile, not one global rule.

## 6. Check 3 — internal references

**Catches:** a link to a file that does not exist; a cited section that does not exist in the file cited. The second half is the defect that actually happened: a record cited `§7` of a register before that section held the claim.

**Algorithm.**

1. Find inline links `[text](target)` outside fences and outside code spans.
2. Skip `target` beginning with `http://`, `https://`, `mailto:`, or `#`.
3. Strip a trailing `?query` and `#anchor`.
4. Resolve `target` against the directory of the current file.
5. Report `CHECK3` if the resolved path does not exist. If it exists with different case, say so: case matters on GitHub.
6. For every occurrence of a backticked path followed by `§N`, open the target file and require a heading whose text begins `N.` or `N `. Report `CHECK3S` if not.

**Severity:** error for a missing file; warning for a missing section, because the section may be planned but unwritten, which is legitimate if the record says so.

**Limit, stated plainly:** a backticked path in prose is not a link and is invisible to most Markdown tooling. Step 6 reads it anyway, because this project cites that way. That is a deliberate departure from standard link checking, and it is where most of the value is.

## 7. Check 4 — duplicate definitions

**Catches:** two competing definitions of the same term, which is the failure the register exists to prevent.

**Algorithm.** Conservative by design. Report only when one of these is exact:

1. The same backticked slug appears as the first cell of two rows anywhere in the repository, and the rows differ in any other cell.
2. Two headings match `^#{2,4} Definition — (.+)$` with the same term.
3. The same term appears in `**Term** —` at the start of two lines in one file without an intervening correction block.

**Severity:** warning. **Suppressible:** yes, per file.

**Known false positive:** a table that lists a concept twice on purpose, once as a source and once as a variant. Suppress per line.

## 8. Check 5 — unresolved status

**Catches:** a gap quietly filled; a row that is both awaiting and recorded.

**Algorithm.**

1. For every table row whose `Approval`-like cell, or any cell, contains the token `AWAITING`:
   - require that no other cell in the same row contains `RECORDED`, `REFUSED`, or `ESTABLISHED`;
   - require that the last cell is not empty, since an awaiting row must say what would close it.
2. For every row whose first cell is a backticked slug and whose `Approval` cell is `AWAITING`, require a non-empty `Note` cell.

**Severity:** error for contradictory tokens; warning for an empty note.

**Limit:** the checker cannot tell whether a gap was filled correctly. It can only tell whether the record still says the gap is open.

## 9. Proposed additions, not part of the five

These arose from the failure modes in `framework/research-method.md` §11. They are **proposals**, numbered separately so nobody confuses them with the specified five.

| # | Check | Catches | False-positive risk |
| --- | --- | --- | --- |
| 6 | Unmatched bold marker: an odd count of `**` on a line outside a fence | The defect that reached a 56 KB commit | Medium. A line with `**` inside a code span must be skipped |
| 7 | Table cell count in the delimiter row differs from the header | A malformed table that still renders | Low |
| 8 | File ends without exactly one trailing newline, or contains a BOM | Diffs that look larger than they are | Very low |
| 9 | A file that mentions a commit sha that does not appear in `git log` | A fabricated provenance claim | Low, but slow: needs repository history |

**Recommendation:** implement 6 and 7 with the first version. They are cheap and they caught real defects. Leave 8 and 9 out until the five are trusted.

## 10. Test cases

Every case below is a fixture with one expected output. The implementation is not complete until all of them pass. `T` marks text taken from the repository; `I` marks invented text.

| # | Fixture | Check | Expected |
| --- | --- | --- | --- |
| 1 | `T` a two-column table, every row with three cells | 1 | one finding at the offending row |
| 2 | `T` a row with `\|` inside a cell | 1 | no finding |
| 3 | `I` a cell where a doubled backslash precedes a separator | 1 | no finding, two cells |
| 4 | `I` a row holding a code span that contains a pipe | 1 | **one finding**: three cells in a two-column table |
| 5 | `I` a table inside a blockquote | 1 | checked, findings reported at the real line number |
| 6 | `I` a table inside a fence that is broken | 1 | no finding |
| 7 | `I` a table with no leading pipes | 1 | no finding |
| 8 | `I` a table whose delimiter row has three cells and header two | 7 | one finding at the delimiter row |
| 9 | `I` a prose line containing one pipe | 1 | no finding |
| 10 | `I` a header table with `Status` missing | 2 | one finding |
| 11 | `I` `Revision 4` with three history rows | 2 | one warning |
| 12 | `T` the register at rev 4 | 2 | no finding |
| 13 | `I` a link to `framework/missing.md` | 3 | one finding |
| 14 | `I` a link to `framework/research-method.md#section` | 3 | no finding if the file exists |
| 15 | `I` a citation of a section that does not exist | 3S | one warning |
| 16 | `I` the same slug in two rows with different notes | 4 | one warning |
| 17 | `I` a row containing both `AWAITING` and `RECORDED` | 5 | one finding |
| 18 | `I` an awaiting row with an empty last cell | 5 | one warning |
| 19 | `I` a line with three `**` markers | 6 | one finding |
| 20 | `I` a line with `**` inside a code span | 6 | no finding |
| 21 | `I` a file with CRLF endings | 8 | no finding, normalised |
| 22 | `I` a file with no trailing newline | 8 | one finding |
| 23 | `T` the whole repository at branch tip | all | **zero findings** is the target, and any finding is a real defect or a real false positive to document |
| 24 | `I` a table with a Unicode `｜` | 1 | no finding |
| 25 | `I` a table row containing a tab | 1 | counted as one cell |
| 26 | `I` a table inside an HTML comment | 1 | no finding |

**Case 23 is the acceptance test that matters.** A checker that reports nothing on a clean tree and something on a broken one is trustworthy. A checker that reports warnings on a clean tree will be ignored.

## 11. Expected output

```
$ check-records.sh
framework/conceptual-integration-register.md:41: CHECK1: row has 8 cells, table has 7
research/method-trial-01.md:95: CHECK3S: section 9 not found in framework/conceptual-integration-register.md
checked 34 files, 2 findings, 0 suppressions
$ echo $?
1
```

Two properties are deliberate. The path is relative and the line number is real, so the finding can be acted on without a second lookup. The summary exists so that a run with zero findings is visibly a run, not a silent failure.

## 12. Limitations and false-positive risks

| Risk | Why it happens | Mitigation |
| --- | --- | --- |
| A naive splitter honours code spans | Most Markdown libraries do. GFM does not, inside tables | §3.3 is the rule; case 4 is the test |
| Indented code is treated as prose | Four-space indentation is indistinguishable from a list continuation without a full parser | Do not track indented code. Document it. No current record uses it |
| HTML tables are invisible | Out of scope | State it. A record that needs an HTML table is a design question, not a checker question |
| A fence is opened inside a table | Illegal Markdown, and it will confuse the state machine | Report it as CHECK1, which it is |
| Case-sensitive filesystems | macOS and Windows differ from GitHub | Compare case-insensitively and report the difference rather than failing silently |
| A record written before the header convention | `registry.md` and others | Per-directory profiles, not one rule |
| A citation of a section that is planned | Legitimate | Warning, not error, and suppressible |
| The checker is trusted for truth | It tests form | The script's header says so, in the same words as §1 |

## 13. Recommendation for CI

**Not approved, not implemented, and not recommended until the checker has run clean on `main` for a while.**

If it is wanted later, the smallest useful form is one workflow, on `pull_request` only, running the script and failing the check on a non-zero exit. What that needs from Shane:

| Need | Why |
| --- | --- |
| Approval to add `.github/workflows/check.yml` | A workflow file is a change to the repository's automation |
| Approval for the action it uses | Even `actions/checkout` is a third-party dependency |
| A decision on warnings | A warning that fails a build is an error. Choose one |

**The connection cannot create a workflow run.** GitHub Actions is read-only through the connected account, which is recorded in `CAPABILITIES.md` §1. A committed workflow would run on the next push, which is the reason it needs approval before it exists.

## 14. What this record does not do

- It does not implement the checker.
- It does not create a workflow, a directory, an install or a dependency.
- It does not claim the five checks are sufficient. §9 names three more.
- It does not claim the checker can judge truth. It cannot.
- It does not change `framework/research-method.md`. The specification there stands; this record implements its design on paper.

## 15. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | this commit | 12 December 2026 | First specification: the parsing model, five check algorithms, three proposed additions, 26 test cases, the output format, eight limitation classes, and a CI recommendation marked as needing approval. |
