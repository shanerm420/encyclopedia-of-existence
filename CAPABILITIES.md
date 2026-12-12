# Verified capability report

Checked on 12 December 2026 against the account that is connected to this chat. Every item below was read from the live connection or from the vendor's own documentation. Items marked **not tested** were read from the tool list, not tried, because a test would have written to your account.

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
