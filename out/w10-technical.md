# Workstream 10 and 12 — Technical architecture, and the master roadmap skeleton

| Field | Value |
| --- | --- |
| Kind | Engineering assessment and roadmap. It states what the repository can already do, what it cannot, and what each gap would cost |
| Status | `PARTIAL — CAPABILITY ASSESSMENT COMPLETE; ROADMAP IS A SKELETON, NOT A PLAN OF RECORD` |
| Origin | Execution order of 12 December 2026, Part V and Workstream 12 |
| Authority | **None.** No tool is installed, no service connected, nothing deployed or merged |
| What it is not | Not a second registry. Not a competing status vocabulary. Not an approval of any design |
| Identifiers | **None assigned.** The register stays `registry.md`; the index stays `concept-cross-reference.md` |

## 1. The rule this record works under

`continuity-architecture.md` §4 settles the design question before it is asked:

> "One canonical record per concept … A concept has exactly one place where it is defined."

And §4 sets the completion test:

> "A claim of completion without a hash is a claim only."

**Therefore:** every capability below is judged by whether the repository *already* does it, not by whether a document describes it. A Markdown file that says "the project tracks provenance" is not provenance tracking. That is the same test `defect-ledger.md` applies to research, applied here to machinery.

## 2. What the repository is, technically

| Property | State on 12 December 2026 |
| --- | --- |
| Storage | Git repository on GitHub. 41 Markdown files at the branch tip, one `.gitkeep` per empty folder |
| Format | Markdown with pipe tables. No schema, no front matter, no machine-readable records |
| Registry | `framework/registry.md` rev 6, one table, six status values |
| Identifier index | `framework/concept-cross-reference.md`, 22,779 bytes: sources `S01`–`S21`, identifiers, locations `L01`–`L23`, names `N01`–`N13` |
| Decision record | `framework/open-architecture-decisions.md`, decisions `D-01`–`D-27` |
| Correction record | `framework/corrections.md`, entries `C-01`–`C-08`, append-only |
| Defect record | `research/defect-ledger.md`, 18 rows, 13 open |
| Hosting | Private. No licence. Nothing published. `main` untouched |
| Automation | None. No CI, no tests, no link checker, no linter |

**The honest summary:** a well-disciplined **document collection**, not yet a **knowledge system**. Nothing in it is machine-checkable, and every integrity finding so far was found by reading.

## 3. Capability assessment

Eighteen capabilities, as the execution order lists them. `Now` means the repository already does it. `Partly` means a convention exists but nothing enforces it. `Gap` means it must be built. `Future` means it cannot sensibly be built before other things exist.

| # | Capability | State | What is actually true today |
| --- | --- | --- | --- |
| 1 | Structured knowledge records | `Partly` | Markdown tables. Consistent column headings in most records. **Nothing validates them.** A malformed row splits a cell silently, which happened three times in this sprint |
| 2 | Search and discovery | `Gap` | GitHub code search works on the **default branch only**. The working branch is not searchable, which is why this project keeps re-reading stale copies |
| 3 | Cross-reference systems | `Partly` | `concept-cross-reference.md` holds four tables. They are complete for identifiers and absent for claims. Nothing checks that a cited path exists |
| 4 | Concept and identifier management | `Partly` | The registry holds approved entries; the index holds proposals. **56 citations of 8 unregistered identifiers** show the join is manual and unreliable |
| 5 | Source and provenance tracking | `Partly` | Evidence marks (`RECORDED`, `STRUCTURAL`, `UNAVAILABLE`), the ledger, the origin/formulation/file-text rule. All by convention, none enforced |
| 6 | Version history | `Now` | Git. Every file has a commit, a blob hash and a revision table. This is the one capability that is genuinely solved |
| 7 | Revision and correction tracking | `Partly` | `corrections.md` is append-only and correct in principle. It has 8 entries. The defect ledger has 18. **Three correction lists now exist** (`corrections.md`, `defect-ledger.md`, per-record revision tables) |
| 8 | Learning progression | `Future` | Blocked on **D-15** (three abstraction tiers to age). No progression model exists to encode |
| 9 | Interactive simulations | `Future` | Nothing exists. Blocked on **D-16** (one program or a family) and on the fidelity rule in `educational-access.md` §3 |
| 10 | Story and Game content synchronisation | `Future` | Blocked on **D-24** (is the genie a character or a mechanic). Both formats share no content store |
| 11 | Mathematical computation | `Gap` | Every number in this project was computed in a shell and copied into prose. `research/calculations/` is an empty folder. No computation is stored, so none is reproducible without redoing it |
| 12 | Data visualisation | `Gap` | `assets/diagrams`, `assets/figures`, `assets/images` are empty placeholders. No figure exists |
| 13 | AI-assisted research | `Now` | Six agents in one call, verified. Twenty live for code agents. **No record ties a paragraph to the agent that produced it** |
| 14 | Agent collaboration | `Partly` | Agents run in parallel and return one report each. They cannot exchange findings, cannot spawn, and **cannot reach GitHub**. Every merge goes through the coordinator |
| 15 | Human review and approval | `Now`, by design | 27 decisions, each awaiting one person. This is the project's strength and its throughput limit |
| 16 | Accessibility | `Gap` | Not addressed in any record. No plain-language level, no screen-reader consideration, no reading-level control |
| 17 | Offline and low-resource access | `Partly` | Markdown is offline-readable by nature. There is no index, no build, and no single file that can be handed to a reader |
| 18 | Long-term preservation | `Partly` | Git plus GitHub. No export, no archive copy, no licence. **A private repository with one account is one account away from loss** |

## 4. Designs, where the need is real

Four capabilities justify design work now. The rest are blocked on decisions or on content that does not exist.

### 4.1 A checker, not a new system

**The problem:** every integrity defect this project found was found by reading. Three table rows broke silently. Two records cited stale statuses. One registry was read from the wrong copy.

**The design:** one script, run before each commit, that fails on:

| Check | Test | Defect it would have caught |
| --- | --- | --- |
| Table shape | Every pipe row in a block has the same cell count, counting `\|` as one cell | `D-17`, and two earlier rows |
| Identifier join | Every identifier token appears in `registry.md` or in `concept-cross-reference.md` as proposed | `D-07`, `D-16` |
| Status vocabulary | Every backticked status matches a value in `registry.md` or `record-statuses.md` | `D-05` class errors |
| Path join | Every `framework/…md` or `research/…md` reference resolves in the tree | Broken cross-references |
| Blob claim | Every blob hash quoted in a record matches a real object | `D-04` |

**Cost:** one day for a first version; half a day a month to keep. **Authority:** none. It holds no state, reads the registry as it is, and reports; a person decides.

### 4.2 A stored-computation format

**The problem:** 12 arithmetic identities and a dozen derived figures exist only as prose. `research/calculations/` is empty.

**The design:** one file per computation family, holding the definition, the inputs, the method, the output, and the date. Prose cites the file and the row. **The number stays in one place.**

**Cost:** two days for the existing set. Small.

### 4.3 A claim-level index

**The problem:** the identifier index covers concepts. Nothing covers **claims** — which figure came from which file, which record disputes it, and whether it has been checked.

**The design:** a table with one row per claim: text, source, evidence mark, checked-by, checked-on, disposition. Home: `research/`, beside the ledger, not inside it.

**Cost:** about 60 rows now. One week, mostly clerical. **This is the highest-value engineering in the list**, because it is the only one that touches the research rather than the paperwork.

### 4.4 Access without publication

**The problem:** the project wants an educational universe, and nothing can be handed to a learner.

**The design:** a static build that renders the records to one readable set of pages. No login, no analytics. Built locally, never deployed until Shane says so.

**Cost:** three to five days. **Blocked** until publication status is decided, so it is designed and not built.

## 5. What cannot be built yet, and why

| Capability | Blocked by | Kind of blocker |
| --- | --- | --- |
| Learning progression | D-15 | A decision by Shane |
| Simulations | D-16, and the §3 fidelity rule | A decision, plus a model that does not exist |
| Story/Game synchronisation | D-24 | A decision |
| Accessibility | Nothing | **Not blocked.** Simply unstarted, and it should not be |
| Identifier approval | D-20 | Eight identifiers, 56 citations, one ruling |

**Five of these six wait on a decision, not on work.** The architecture is not short of engineering proposals. It is short of approvals and content.

## 6. The roadmap skeleton

Six classes, as the execution order names them. Evidence of completion is a hash or a count, never an assertion.

| Class | Meaning |
| --- | --- |
| **Existing and verified** | Exists, and has been checked against an opened source |
| **Existing but incomplete** | Exists, and lacks evidence, definition, integration or review |
| **Proposed** | Awaiting a decision |
| **Missing** | Needed, and not started |
| **Blocked** | Cannot proceed without a decision, source or permission |
| **Future** | Larger than this phase, and named so it is not forgotten |

### 6.1 Framework concepts

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `F-001` Unintentional Consequences | Existing but incomplete | `6974bbe9`; 12 categories; recursion recorded | No criterion for "emergent". Gap 1 of the Grand Something | — | High | 2 days | Conceptual | A grade scale for emergence, or a decision that none is needed |
| `F-002` Thirteenth Principality | Existing but incomplete | `22819757`; level two; ten cases | Case set does not cover N systems combined | — | High | 2 days | Conceptual | One case of "A right, B right, A+B wrong" |
| `F-003` Information as Transformation | Existing but incomplete | `4b73350c`; minimal claim stated | Ten relationships unwritten | — | Medium | 3 days | Conceptual, information theory | Each relationship stated or refused, with a reason |
| `F-004` Life as Exploration | Existing but incomplete | `07005190`; 7 steps, 12-step cycle | Title attribution uncertain | Shane | Medium | 1 day | Conceptual | Attribution settled in the registry |
| `T-01`–`T-04` | Blocked | Registry rev 6: names recorded, unnumbered | No numbering, no line statements beyond one each | **D-08**, **D-09**, **D-13** | High | — | — | Numbers assigned by Shane, or numbering formally refused |
| `P-01`–`P-12` | Missing | No name in the repository | Twelve definitions | Shane's history | High | Unknown | — | Names supplied, or the gap formally closed |
| `MX-42` | Blocked | Structure proposed, 0 of 42 cells | Every cell | **D-01**, **D-02** | Low | — | — | Six processes and seven dimensions named |

### 6.2 Registry and identifiers

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Registry rev 6 | Existing and verified | `601eed5b`; 6 statuses | Nothing internally | — | — | — | — | Reached |
| The 8 proposed identifiers | Proposed | 56 citations in 39 files | A ruling | **D-20** | High | 1 hour of Shane's time | — | Entered, or formally kept outside |
| Status at the point of citation | Missing | `D-07` | Two records cite proposals as if approved | — | High | 1 day | Editorial | Every citation carries its status |
| Rule 7 ("registered only if named") | Existing but incomplete | Registry §7 | The rule has no mechanical check | 4.1 | Medium | — | — | The checker fails on an unregistered citation |

### 6.3 Research

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cannabis package | Existing but incomplete | 8 of 12 files hashed; 6 claims resolved | 4 files, and the 99.6% figure unlocated | Next pass | High | 1 day | Domain | All 12 hashed; each open claim closed or marked |
| Method trial 01 | Existing but incomplete | `109b563` | Superseded placebo figures | — | Medium | 2 hours | — | Withdrawn numbers marked |
| Quantitative audit | Existing but incomplete | 12 identities recomputed | 3 findings withdrawn, 2 confirmed | — | Medium | 2 hours | — | Dispositions recorded in the ledger |
| A claim-level index | Missing | §4.3 | Built | — | **Highest** | 1 week | Clerical | 60 claim rows, each traced to a file |

### 6.4 Education

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `educational-access.md` | Existing but incomplete | `9002fee2`; five levels, fidelity test | §5 forces meaning out of the Story (`D-03`) | — | High | 1 day | Pedagogy | The five levels survive a worked example in both formats |
| Story and Game | Future | Nothing exists | Everything | **D-15**, **D-16**, **D-24** | Medium | Months | Pedagogy, software | One worked cross-domain example, faithful in both |
| Learning progression | Future | Nothing | Everything | **D-15** | Medium | Weeks | Pedagogy | A prerequisite graph for one domain |

### 6.5 Technical

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Checker | Missing | §4.1 | Built and run | — | **High** | 1 day | Shell or Python | Runs clean on the current branch, and fails on a planted defect |
| Stored computations | Missing | §4.2 | 12 families | — | Medium | 2 days | — | `research/calculations/` holds every cited number |
| Accessibility | Missing | Nothing anywhere | Everything | — | **High** | 1 week | Accessibility | One record and one level pass a plain-language check |

### 6.6 Governance

| Item | State | Evidence | Remaining | Dependency | Priority | Effort | Expertise | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Defect ledger | Existing and verified | `22259fa`; 18 rows | 13 open | — | High | — | — | Open count falls, never rises without a new finding |
| Report-status vocabulary | Proposed | 5 terms drafted | Screening against the 6 authorised terms | Shane | Medium | 1 hour | — | Adopted, amended or refused; no seventh term appears meanwhile |
| AC-9 (hash before describing) | Proposed | Written in `repository-integrity-01` §1.2 | Needs a home in an authoritative record | Shane | High | 30 minutes | — | Recorded in `research-method.md`, then enforced by 4.1 |
| Correction records | Existing but incomplete | Three lists exist | One list must govern | — | Medium | 1 day | — | One owner, the others point to it |

## 7. The dependency chain, stated once

```
D-20 ──► identifier citations become checkable
D-01, D-02 ──► MX-42 cells
D-08, D-09, D-13 ──► T-01..T-04 numbering ──► any chapter citing a transformation
D-15 ──► learning progression ──► Story and Game levels
D-16, D-24 ──► simulation and synchronisation
Checker (4.1) ──► every integrity claim becomes mechanical
Claim index (4.3) ──► every research claim becomes traceable
```

**What this shows:** two independent chains. **Decisions** gate the architecture. **Tooling** gates the integrity. Neither gates the research, which is why the cannabis pass could proceed while D-20 stayed open — and it should keep proceeding.

## 8. Effort, and what the estimates are worth

| Estimate | Basis |
| --- | --- |
| "1 day" | One agent, one file, one verification pass. This session produced four such records in one day |
| "1 week" | A file-per-day rate applied to a known row count |
| "Months" | Not estimated. No comparable work exists here |

**Estimates, not measurements.** A claim of effort without a finished example is a claim only.

## 9. What this record does not decide

- It assigns no identifier and opens no registry row.
- It does not choose D-15, D-16, D-20 or D-24.
- It does not propose a seventh status value, and states no status that `registry.md` or `record-statuses.md` does not already define.
- It does not approve the checker, the claim index or the access build. It prices them.
- It does not claim the roadmap is complete. It is a skeleton with evidence, and the research workstreams have not reported yet.

## 10. What I could not verify

| Item | Why |
| --- | --- |
| The true file count | The tree response was truncated at 100 entries. 41 Markdown files are confirmed; the total is not |
| Search on a non-default branch | Tested and failed. Recorded as found |
| Agent capacity beyond 20 | Published, not measured |
| Any planned figure in `assets/` | The folders hold only `.gitkeep` |
| Seven unfetched files | Not opened. No claim here rests on them |

## 11. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | not committed | 12 December 2026 | 18 capabilities against the real repository, four designs priced, a six-class roadmap skeleton, and the dependency chain that separates decision-gated work from tooling-gated work |
