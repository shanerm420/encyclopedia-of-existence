# Verified capability report

Checked on 12 December 2026 against the account that is connected to this chat. Every item below was read from the live connection or from the vendor's own documentation. Items marked **not tested** were read from the tool list, not tried, because a test would have written to your account.

**Revision 2** adds the skills, tools and capability audit requested in the addendum: Freebuff capabilities, project tooling, and the limits of what can be checked from here. Sections 1 to 7 are unchanged.

## 1. The GitHub connection

| Fact | Value |
| --- | --- |
| Connected account handle | `github_preday-hub` |
| GitHub user | `shanerm420` |
| GitHub plan | Free |
| Public repositories | 5 (before this repository) |
| Private repositories | 1 (`encyclopedia-of-existence`) |
| Organizations | none |
| Your permission on the repositories | admin, maintain, push, triage, pull |

The original 5 repositories are `OpenOrbis-ARM64-Kit`, `ps4-media-player`, `ps4-os-builder`, `ps4-linux-desktop` and `ps4-linux-kernel`. All are public, all on `main`, all last changed between 17 and 26 November 2026.

I did not open, change or delete any of them.

### What the connection can do

| Task | Available | How it behaves |
| --- | --- | --- |
| Create a repository | Yes | New repository under your user, with description, visibility, license and topics. |
| Change repository settings | Yes | Name, description, visibility, merge rules. |
| Read a file or a folder | Yes | Reads a whole file or lists a directory. Paths are case sensitive. |
| Write one file | Yes | Creates or replaces a file with a commit message. Fetches the current version first, so it does not overwrite a newer change by accident. |
| Write many files at once | Yes | One commit for many files, with optional deletes. Use this to keep a chapter and its figures together. |
| Branches | Yes | Create a branch from a commit, list branches, read a branch. |
| Pull requests | Yes | Create, list, filter by branch, review state. A change on a branch does not touch `main`. |
| Commit history | Yes | Read a commit, compare two commits, read tags and references. |
| Releases | Yes | Create a release on a tag, upload a file to it, list releases and assets. |
| Issues | Yes | List, read, search, update. Useful as the chapter review queue. |
| GitHub Actions | Read only in this connection | List workflows, runs, jobs, logs and artifacts. No tool starts a run. |
| Gists | Yes | Create and update. Not needed for a book. |
| Markdown to HTML | Yes | Renders Markdown the way GitHub does. Useful for a quick page check. |
| **Branch protection** | **No, in practice** | The tool exists, but the token is refused: *Permission denied to update branch protection ... You may not have admin access.* Tested on 12 December 2026. |

### What the connection cannot do

- **Branch protection cannot be set from here.** Tried and refused on `main` of this repository. The cause is the permission of the connected token, not the repository: it can commit, but it cannot change settings that need administration rights. Add the rule by hand once: repository → **Settings** → **Branches** → **Add branch protection rule** → branch name `main` → tick *Do not allow force pushes* and *Do not allow deletions*.
- **GitHub Pages cannot be switched on from here.** There is no tool for the Pages settings or for Pages deploys. You would have to enable Pages by hand in the repository settings, and the build would depend on GitHub. The Freebuff site host in section 2 is the simpler path.
- **A workflow cannot be started by this connection.** Everything that builds or deploys happens on a commit, or in a Freebuff site deploy.
- **Git LFS cannot be set up from here.** Keep big files out of the repository instead (section 4).
- **A raw binary upload to a repository is not offered.** A file goes in as text, or as base64 text, through the commit tools. That is fine for SVG, Markdown and small images. It is the wrong road for a 200 MB PDF.

## 2. Website building and hosting

| Capability | Status |
| --- | --- |
| Freebuff Sites host (Cloudflare) | Available. **0 sites exist** for you. Nothing is published. |
| What runs on it | Static pages and a JavaScript worker. Next.js, React, Vue, Svelte and Hono work. |
| What does not run | Node or Python servers, containers, a database server, a persistent disk, cron daemons. |
| Storage if needed | A SQL database (D1) and a file bucket (R2), added per site. |
| Sign-in if needed | "Sign in with Freebuff". Not needed for a public encyclopedia. |
| Limit | 20 published sites. |

A preview address is **public too**. Treat a deploy as publishing, even a preview.

Templates: about 90 starter sites exist, including a blog and a magazine-style editorial site. None is an encyclopedia, so the closest start is a blank site or the blog template, restyled. I did not apply a template, because that is a build step, not a report step.

## 3. Documents

| Capability | Status |
| --- | --- |
| Long document beside the chat | Available. A document artifact holds sections, keeps a revision history, and can be shared by link or email. |
| Spreadsheet, slides, dashboard, whiteboard | Available. |
| Read and change an existing PDF | Available: highlight, add form fields. |
| **Make** a PDF | Not offered as a tool. No PDF converter is installed on this machine today (`pandoc`, `weasyprint` and `wkhtmltopdf` are absent). A browser print of a built page, or one install when you first need a file, is the fallback. |
| Google Docs, Notion, Word online | **Not connected.** Only GitHub is connected to this chat. |

## 4. How big a file can be, by route

These are the vendor's published limits, read today.

| Route | Limit |
| --- | --- |
| GitHub file write through this connection (contents API) | 100 MB per file. Above 1 MB the read side changes media type, which this connection handles. |
| Upload in a browser on github.com | 25 MiB per file, up to 100 files |
| `git push` from a computer | warning above 50 MiB, blocked above 100 MiB |
| **GitHub Release asset** | **under 2 GiB per file, up to 1000 files per release, no total limit, no download limit** |
| Git LFS | 2 GB per file on the Free plan, with a 10 GiB storage and 10 GiB bandwidth quota |
| Whole repository | keep it under 1 GB; above 5 GB is a problem |

### What this means for the Encyclopedia

- **Chapters as Markdown**: a chapter of 30,000 words is about 200 KB. No limit is near.
- **Diagrams as SVG**: usually 20 to 300 KB. Commit them with the chapter.
- **Photographs**: resize to about 1600 px wide as JPEG before upload. One image under 1 MB keeps the whole site fast.
- **Finished PDF, EPUB and whole-book downloads**: attach them to a GitHub Release. Readers get a stable download link, and you get a download counter.
- **A scanned original of 300 MB**: do not put it in the repository. Keep it outside, or use a release asset.

I did not test an upload near any of these limits, because that would have written to a repository.

## 5. The recommended workflow

The shortest path that needs no code from you:

1. **One GitHub repository** for the Encyclopedia. Every chapter, figure and licence note lives there. The history of the book is the commit history.
2. **Write in Markdown**, one file per chapter, in `content/`. You write in a Freebuff chat in plain words, or you type directly on github.com.
3. **Every change on a branch, then a pull request.** You read the diff. You merge. `main` is always the version readers see. Nothing reaches `main` unseen.
4. **Figures beside the text** in `assets/`, as SVG for diagrams and small JPEG for photographs. One commit per chapter keeps the text and its figures together.
5. **A Freebuff Site** as the public face. It reads the Markdown from the repository and shows a table of contents, a chapter list, search, and a download link per publication. It deploys to a preview first; production is a separate step you approve.
6. **A GitHub Release per edition**, with the PDF, EPUB and any large original attached. The site links to the release download.
7. **Issues as the editorial queue.** "Chapter 7: check the citation" is an issue. It closes when the fix is merged.

Why this is the simplest: one account, one storage place, one history, no server, no database, no build step you must run. The free plan covers it. The one piece of code you will need is the site itself, and that is written once, here, by me.

### The cost of each option, as an alternative

- **GitHub Pages instead of a site**: needs Pages switched on by hand, and gives no search, no contents page and no design without extra work.
- **A hosted content system** (a service that gives a browser editor on top of Markdown in GitHub) would remove this chat from the editing loop, but it adds an account, a subscription and a second place where your text lives. It is worth it only if you want to edit with no assistant present.

## 6. What I did not do before this report

- I did not create a repository.
- I did not create or publish a site.
- I did not touch the existing repositories.
- I did not write any chapter, outline or placeholder text.
- I did not choose a license, a book title or an address for you.

## 7. Status after this report, same day

- The repository `shanerm420/encyclopedia-of-existence` was created on 12 December 2026. It is **private**. Its default branch is `main`. No licence file was added, by your instruction.
- The folder structure exists on `main`, in commit `a968cc6`. It holds 3 documents and 31 `.gitkeep` markers. **No encyclopedia content.**
- **`main` is not protected.** The attempt was refused, as the table above records. Until you add the rule by hand, the protection is a written rule in `CONTRIBUTING.md`, not a GitHub setting. A force push on `main` would succeed today.
- Section 5 step 1 once said "public, with a license file". The repository is private and has no licence, as you decided. Everything else in that workflow still stands.

## 8. Freebuff capabilities, audited

**Scope of this section:** what is available to me in this chat, what I have used, and what it is worth to this project. Nothing here was installed, connected or activated.

### 8.1 Skills

| Fact | Value |
| --- | --- |
| Skills visible to this account | 21 |
| Skills relevant to this project | **1** |
| Which one | `agent-brief` — how to write a brief another agent can execute without the conversation |
| The other 20 | A PS4 and media-player family: kernel build, pkg build, screen render, look review, GPU, dialogs, networking, audio and video |

**The honest finding:** the skill library belongs to a different project. Forcing those skills onto the Encyclopedia would be a category error. `agent-brief` is genuinely useful, because this project now hands work to specialists and to other agents, and a bad brief is the most common cause of wasted work.

**What is missing:** there is no skill for record consistency, source verification, or repository stewardship. Those are the three this project actually needs, and they exist as habits in this chat rather than as reusable skills. They could be written as skills later, with your approval.

### 8.2 Specialist agents

| Agent | What it does | Used here | Value to this project |
| --- | --- | --- | --- |
| `researcher-web` | Searches and reads sources, returns findings with citations | 5 for the cannabis package, 3 for the current phase | **High.** It is the only way to run independent research in parallel |
| `freebuff-projects-subagent` | A full coding agent in this workspace | Not used yet | Medium. Useful when a checker script or a site is built |
| `freebuff-auditor` | Reviews work and names gaps, changes nothing | Not used yet | **High before any merge.** It is the closest thing to an independent review |

**A limit that matters:** a specialist reports what it opened. It does not guarantee that its reading is right. In the cannabis package, one specialist flagged its own source's internal contradiction, and another flagged an implausible unit. That is the behaviour to require, and it is a property of the brief, not of the agent.

### 8.3 Tools

| Tool group | What it enables | Used here |
| --- | --- | --- |
| Web search and page reading | Source verification, primary documents | Yes, heavily |
| Terminal | Consistency checks, hashing, file comparison | Yes, every commit |
| File search and read | Finding records without opening everything | Yes |
| GitHub integration | All repository work | Yes |
| Artifacts, sites, templates | Documents, a public site, starter projects | No |
| Preview and browser automation | Testing a built site | No |
| Third-party service search | Choosing a database, auth, payments | No, and not needed yet |

### 8.4 Integrations

| Integration | State |
| --- | --- |
| GitHub | Connected, and it is the only one |
| Everything else (mail, chat, documents, issue trackers) | Available to connect, **not connected** |

**Recommendation: do not connect them yet.** The repository is the record. A second place where the same text lives is the fragmentation this project has spent a day preventing. Connect one only when a specific task cannot be done without it, and say which task.

### 8.5 MCP servers and automation

| Item | State |
| --- | --- |
| MCP servers | **None visible in this session.** Account-level configuration cannot be inspected from here |
| Scheduled jobs | None. Work happens when you send a message |
| Hooks | None configured |

**What this means:** there is no background process watching the repository. Continuity depends on records, not on a running service. That is a design constraint, and the continuity records already assume it.

## 9. Project tooling, audited

### 9.1 What exists

| Item | State |
| --- | --- |
| `README.md`, `CONTRIBUTING.md`, `CAPABILITIES.md` | Present |
| `framework/`, `research/`, `glossary/`, `sources/`, `publications/`, `content/`, `assets/`, `website/` | Present |
| `.github/` | **Absent.** No workflows, no CI, no automated checks |
| `scripts/` | **Absent.** No checker, no build, no test |
| Package manifest | **Absent.** Nothing to install, nothing to run |

### 9.2 What I do by hand, every time

| Check | How it is done now | Cost |
| --- | --- | --- |
| Table integrity | An `awk` one-liner counting pipes per row | One command, but I must remember it |
| Blob verification | Fetch the file back, hash it, compare to the commit | Two round trips per file |
| Header completeness | Reading the file | Attention, not automation |
| Internal link targets | Not checked at all | **A real gap** |
| Duplicate definitions | Not checked | **A real gap** |

**The finding:** the project's quality rules are enforced by attention. Attention is the least reliable component in the system, and it has already failed twice today — a split table row and an unmatched bold marker both reached a commit.

### 9.3 The one piece of tooling worth building

A single script, `scripts/check-records.sh`, that checks:

1. Every table row has the same pipe count as its header.
2. Every record has the required header fields.
3. Every internal link points to a file that exists.
4. No record defines the same term twice.
5. Every `AWAITING` row still says `AWAITING`.

**Value: high. Effort: low. Permissions: none.** It runs in the terminal, and it can run in CI later if you want that.

**What it cannot do:** judge whether a claim is true. It checks form, not content. That limit should be written in the script's header, or the script will be trusted for more than it does.

## 10. ChatGPT and other systems

**I cannot inspect another system from here.** I have no access to your ChatGPT account, its settings, its installed skills, its plugins or its connectors. Anything I said about them would be a guess dressed as an audit.

| Category | What it is generally for | Status here |
| --- | --- | --- |
| Skills | Reusable instruction bundles for repeated tasks | `NOT VERIFIABLE FROM HERE` |
| Plugins, apps, connectors | Access to outside services | `NOT VERIFIABLE FROM HERE` |
| Projects and memory | Persistent context per workspace | `NOT VERIFIABLE FROM HERE` |
| Deep research | Long multi-source investigations | `NOT VERIFIABLE FROM HERE` |
| Code execution | Running code on uploaded files | `NOT VERIFIABLE FROM HERE` |

**What would make this section real:** you tell me what you can see in your account, or you paste the list. Then I can compare it with what this chat already does and say which is better for which task.

**One thing I can say without guessing:** a capability that keeps its own copy of the project's text is a fragmentation risk, whatever it is called. The test is not "is it useful" but "does it become a second source of truth".

## 11. Ranked recommendations

Ranked by value against effort. **None is installed or activated.**

| Rank | Capability | Value | Effort | Approval needed |
| --- | --- | --- | --- | --- |
| 1 | `scripts/check-records.sh` — the five checks above | High: catches the two defect classes that already reached commits | Low: one file, one afternoon | **Yes**, to add a script to the repository |
| 2 | A source-ledger template and a fixed evidence vocabulary | High: makes every future package auditable the same way | Low | **Yes**, as a new record |
| 3 | `agent-brief` used for every specialist brief | Medium: fewer wasted research runs | Zero | No |
| 4 | An auditor pass before any merge | Medium to high: independent review of my own work | Zero | No |
| 5 | CI running the checker on every pull request | Medium: the check stops depending on my memory | Low to medium | **Yes**, and Actions is read-only here, so you would enable it |
| 6 | A site or artifact for the educational layer | Medium: the Story and the Game need a delivery surface | Medium | **Yes**, and a deploy is publishing |
| 7 | A connected document or issue service | Low: duplicates the repository | Medium | **Yes**, and I recommend against it |
| 8 | MCP servers | Unknown: cannot be inspected | Unknown | **Yes**, and no candidate is identified |

**The one I would do first:** the checker. It is the only item that removes a failure mode that has already occurred twice, and it needs no permission beyond adding one file.

## 12. The approval boundary

During this audit I did **not**:

- install a skill, a plugin, an app or an MCP server;
- connect an integration;
- create a workflow, a hook or a scheduled job;
- change a repository setting;
- create a site, a template or a deploy;
- add a script or a dependency.

Every item in section 11 marked **Yes** waits for your explicit approval. I will not treat this report as consent.

## 13. Revision history

| Revision | Commit | Date | What changed |
| --- | --- | --- | --- |
| 1 | `a968cc6` era | 12 December 2026 | First report: the GitHub connection, hosting, documents, file limits, the recommended workflow, and what was not done. |
| 2 | this commit | 12 December 2026 | Adds sections 8 to 12: Freebuff skills and agents, project tooling and its gaps, the limits of auditing another system, the ranked recommendations, and the approval boundary. Sections 1 to 7 unchanged. |
| 3 | this commit | 15 December 2026 | Appends section 14 status update: public repository, merged research history, tooling present, and unchanged limits. Sections 1 to 13 remain as written. |

## 14. Status update — 15 December 2026

By owner direction, the repository is now **public**. Sections 1 to 13 describe the verified state on 12 December 2026; this section records what changed and does not rewrite them.

- Visibility changed from private to public on 15 December 2026. The repository description now names Shane Marshall as originating creator and principal architect.
- `main` now merges the remote `framework/unintentional-consequences` history with the local research history. Neither history was discarded.
- The tree now includes the framework records, cannabis research package, unified-fractoid research package, forensic audits, consistency checker and verification script, and the 15 December 2026 reconciliation record in `research/reconciliation-2026-12-15/`.
- `scripts/verify.sh` and `scripts/consistency_check.py` now exist. Section 9 described the 12 December state and is superseded on this point.
- Still absent or undecided: a licence, a public website, a dated edition, GitHub Pages, branch protection, and a repository-wide CI workflow. No chapter text exists.
- The connected GitHub tools remain read-only for GitHub Actions. No tool in this connection starts a workflow run. This status update does not change that.

