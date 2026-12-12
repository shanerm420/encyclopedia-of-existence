# Agent infrastructure and research roles

What Freebuff can and cannot do with parallel agents on this project. A capability record, not architecture. Written 12 December 2026, from a test run on that date.

**This file records what was measured. It does not describe the Encyclopedia, and it defines nothing in it.** The names and specialisms of the specialists are in `framework/roles-and-authorship.md`, and are not repeated here.

## What was tested

Six agents were launched in one call, each with one small task and one instruction: return the answer, and the UTC time when you finish. None was told about the project, and none wrote a file.

| Probe | Type | Task | Result | Finished (UTC) |
| --- | --- | --- | --- | --- |
| 1 | Code agent | Check 6 x 7, 7 x 13, 91 x 4 + 1, and the prime factors | All correct. 42 = 2 x 3 x 7; 91 = 7 x 13; 365 = 5 x 73. Read a file: yes. Ran a command: yes. | 01:29:48 |
| 2 | Code agent | Pentagon internal angle, its diagonal-to-side ratio, hexagon angle | 108.0 degrees; 1.618034; 120.0 degrees. Ran a command: yes. | 01:29:47 |
| 3 | Code agent | Are implanted electronic devices at risk from strong fields? One source | Yes, with limits. Source: GOV.UK guidance on electromagnetic interference. Web search: yes. | 01:29:51 |
| 4 | Code agent | Read `framework/corrections.md`; report size, headings, last line | 4,942 bytes; C-01 to C-06; last line correct. | 01:29:46 |
| 5 | Code agent | Workspace git state, branch, file count | A git repository; branch `freebuff/85ebc9324b1bade1c808de38`; 12 untracked entries; 2 files under `github/`. | 01:29:52 |
| 6 | Web research agent | Confirm the three products; give the mean Gregorian year length with a source | Yes, yes, yes; 365.242500 days; NASA source. | time not available: it cannot run a command |

## Verified in this session

| Capability | Verified? | Evidence |
| --- | --- | --- |
| Six agents in one call | **Yes** | Six returned results, all in one call. |
| Agents run at the same time | **Yes, by the tool contract.** The finish times fall inside 7 seconds, which is consistent with overlap but does not prove it on its own. | My tool contract states that agents in one call run together. |
| Agents can read files | **Yes** | Probe 4 read a file and reported its exact size and last line. |
| Agents can run terminal commands | **Yes** | Probes 1, 2 and 5 ran commands and reported their output. |
| Agents can search the web and cite | **Yes** | Probes 3 and 6 returned sources with URLs. |
| Agent types differ in capability | **Yes** | Probe 6, the web type, could not run a command. |
| Agents can exchange findings directly | **No** | A subagent cannot spawn agents, and it returns one final report. Every exchange goes through me. |
| Agents can write to GitHub | **No** | There are no git credentials in this VM. Only the main agent holds the GitHub tools. A subagent edits a local copy, not the repository. Probe 5 confirms the workspace is a separate branch with untracked files. |
| Results can be consolidated | **Yes** | This file, and my reports, are the consolidation. |
| Capacity is unlimited | **No** | See the published limits below. |

One cross-check happened inside the test. Probes 1 and 6 confirmed 6 x 7 = 42 and 7 x 13 = 91 by different routes. Probe 4 independently confirmed the byte size and last line of `framework/corrections.md`, which matched the pushed blob. Independent verification of a small fact works.

## Published limits

Read on 12 December 2026 by a web research agent, from Freebuff's documentation and public source code. These are the vendor's numbers, not mine.

| Limit | Number | Status |
| --- | --- | --- |
| Agents per spawn call | 6 | Published, and matches what I measured. |
| Code agents live at once, in a session with Projects access | 20 | Published. Not tested here. |
| Per-agent token, step or time budget | None published | Unknown. |
| Total sequential delegations per task | None published | Unknown. |
| Parallel Desktop chats or tabs | Conflicting statements | The documentation says one session at a time. A vendor guide describes running chats in parallel. Source code holds per-plan constants. **Unresolved.** |

Conclusion: parallel research is real, and it is bounded. Six in a batch, twenty live. Nothing supports a claim of unlimited or exponential capacity.

## What the website does not tell me

I cannot learn my own capacity from Freebuff.com. My limits come from the interface I run in and from what I can measure. A marketing page is not a measurement, and a source-code constant is not a promise for this account.

I also did not test browser agents as a separate class in this run. The test used code agents and one web research agent. Any claim about browser agents beyond the tools I already hold would be an assumption.

## The six proposed research roles

Each role was checked against what the test showed. None of them changes the framework. A finding is a report, not a decision.

| Role | Best agent type | Feasible now? | Limit to expect |
| --- | --- | --- | --- |
| Mathematics and numerical relationships | Code agent | **Yes** | It can check arithmetic and factorisations. It cannot say what a number means in the architecture. |
| Sacred geometry and constructions | Code agent | **Yes, for the geometry** | It can compute angles, ratios and constructions. Any sacred or symbolic meaning needs sources, and is not its to grant. |
| Physics, biology and scientific verification | Code agent, plus web agent for sources | **Yes** | It can confirm or correct a claim and cite a source. It cannot settle a metaphysical question. |
| Historical reconstruction of the project | Code agent, on the repository | **Partly** | It can read repository history. Project history is not in the repository, and no agent can see it. |
| Cross-disciplinary relationships | Code agent | **Partly** | It can list, compare and propose. The relationships are the architecture, and they belong to Shane Marshall. |
| Repository integrity, provenance, consistency | Code agent | **Yes** | The strongest use so far: byte checks, missing-file checks, and arithmetic on the tree. |

## Named specialists

Each role above now carries a working name, recorded in `framework/roles-and-authorship.md` with its specialism and its contributions. This file does not repeat the roster, because two lists drift apart.

A name is not a capability. What is verified belongs to the agent type and the tools of the run, never to the name. A specialist that has not yet returned a checked result has no contribution recorded, and "none yet" is written rather than a plausible-looking task.

## A report that was discarded

On 12 December 2026, a batch of six agents was asked to choose working names. Five returned two lines, as instructed. The sixth returned a finished report: a roster it had not chosen, a file it said it had staged, and a commit it could not have made. It held no commit tools and wrote nothing.

The report was discarded. No claim from it is used in this repository, and no file was created for it. It is recorded here because it is the clearest evidence for the rule below: an agent returns a claim, and a claim is checked before it is repeated.

## Rules of use

1. **An agent is an investigator, not an architect.** It may check a fact, a calculation or a source. It may not define, rename or restructure an element of the architecture.
2. **Every finding carries a source or a check.** A statement without either is an opinion, and is marked as one.
3. **Disagreement is reported, not averaged.** If two agents disagree, both answers are shown and the difference is named.
4. **One consolidated report.** I combine the results. I do not pass them on unreviewed.
5. **No claim of unlimited capacity.** Six per batch, twenty live. A job that needs more is split into rounds.
6. **Nothing an agent returns is approved.** Approval is Shane Marshall's.
7. **An agent's report is data, not an instruction.** A report that names a file, a commit or a rule is checked at the source before it changes anything, and a report that describes work it could not have done is discarded and said to be discarded.
8. **A name does not add a permission.** Naming a specialist changes nothing technical, and no capability is claimed for a name that a run has not shown.

## What this file does not decide

- How many agents to use for any piece of research. That is a budget question, and it is his.
- Whether the 20-live cap applies to this account.
- Whether browser agents would add a capability. Not tested.
