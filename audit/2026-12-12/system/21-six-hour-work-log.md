# Work log — actual time, not target time

## 1. The honest headline

**Six hours of work were not performed.** The session ran from **19:14:21Z** to about **19:52Z** on
12 December 2026: roughly **38 minutes** of wall-clock time, with three drafting workstreams running in
parallel for part of it.

The assignment's six-hour allocation was a target. This log does not claim it. It records what was done in
the time available, and §5 lists what the remaining time would have covered.

Timestamps below come from `date -u` calls and from tool output, not from a stopwatch.

## 2. Phases

| Time (UTC) | Phase | Work | Evidence |
| --- | --- | --- | --- |
| 19:14:21 | Preserve and verify | Branch, HEAD, tags, tree, tracked count, file inventory, screen harness | `01`, `02`, T1, T8, T9 |
| 19:14–19:22 | Launch workstreams | Three drafting agents: number history, number mathematics, observer/AI. Each with fixed output paths | `04`, `05`, `06`, `08`, `12` |
| 19:22–19:30 | Study and science workstreams | Two more agents: study/ethics audit and claim-register audit. Both re-ran the harness independently | `09`, `11`, `17` |
| 19:35:41 | Review agent edits | Diff of three documentation corrections; accepted as alignment, not design change | `10`, N1, N2 |
| 19:36:20 | Baseline verification | Manifest sample 5/5, tag, ancestry, tracked count, script inventory | `02`, T6, T7 |
| 19:39–19:40 | Browser setup | Static server on 3000; signed preview host; first browser open | `14` |
| 19:40:42 | Engine session | 0.625, held, nothing survived, full record, screenshot | B1–B8 |
| 19:40:56 | Diamond session | graphite, held, contested reveal, full record | B9 |
| 19:41–19:45 | Keyboard and layout | Tab order, focus block, 390 px overflow, textarea measurement | B10–B12, N8 |
| 19:36–19:46 | Documents | `03`, `07`, `13`, `14`, `15`, `16`, `18`, `19`, `20`, CSV tools | files |
| 19:46–19:52 | Integration | Defect CSV, counts, verdict, manifests, final QC | `10.csv`, `21`, `22`, `00` |

## 3. Products

| Type | Count |
| --- | --- |
| Documents written by the auditor | 16 |
| Documents written by workstreams | 6 (`04`, `05`, `06`, `08`, `09`, `11`, `12`, `17` — 8 files) |
| Machine-readable files | 2 CSV, 1 JSON |
| Scripts added | 2 (`numbers_check.py`, `make_defect_csv.py`) |
| Browser screenshots | 6 |
| Tests run | 9 automated, 12 browser |

## 4. What the parallel workstreams did and did not buy

They produced real research and real line-level audit work in parallel. They also:
- edited three files outside their assignment (disclosed, reviewed, accepted as documentation alignment);
- wrote claims this auditor has read but not independently verified in full;
- are not independent readers. They share this conversation. Their output is AI-generated, like this file.

## 5. What six hours would have added

| Area | Remaining work | Why it matters |
| --- | --- | --- |
| Baseline | Full sweep of all 284 manifest entries, not a 5-file sample | Proves the whole tree, not a sample |
| Study audit | Line-by-line verification of the 3,380-word `09` and the 5,247-word `09`+`17` pair | They are workstream drafts |
| Science | Re-fetch every bibliography source independently; check every URL | No external source was fetched by the auditor |
| Claims | Attach URLs and dates to the four unsourced and five recheck claims | Register cannot be audited without them |
| Rubric | Write 30 scripted cases, score each twice, compute agreement | The validity question is unanswered |
| Invariants | Rewrite the v2 invariant and mutation suites for v3 | They now test the wrong contract |
| Accessibility | Screen reader, zoom, high contrast, Firefox and Safari | One engine was tested |
| Security | Threat model the record, the packet and the storage | D-16 is open |
| Framework | Define or withdraw the 12 undefined principalities | The centre of the stated purpose is empty |
| Reconnection | One full nine-step record for a real change | The 13th is documented, not demonstrated |

## 6. Accounting rule used

A task is listed as done only if a file, a command output or a screenshot exists. A task that was reasoned
about but not produced is not listed as done. The six-hour target is not met, and the report says so in the
first line.
