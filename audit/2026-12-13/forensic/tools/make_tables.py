#!/usr/bin/env python3
"""Build the machine-readable tables for the 2026-12-13 forensic audit.

Reads only Git and existing files. Writes only into audit/2026-12-13/forensic/.
No existing source file, report or study document is modified.
"""
import csv
import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parents[1]
REPO_NAME = "freebuff-study-and-encyclopedia"
BASELINE = "8cadd70"
PREVIOUS = "49937cf"
HEAD = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                      capture_output=True, check=True).stdout.strip()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, text=True,
                          capture_output=True, check=True).stdout


def commit_rows():
    revs = git("rev-list", "--reverse", "HEAD").split()
    rows = []
    for rev in revs:
        meta = git("log", "-1", "--format=%H%x00%P%x00%ad%x00%an%x00%s",
                   "--date=iso", rev).rstrip("\n").split("\x00")
        full, parents, date, author, subject = meta
        numstat = git("show", "--numstat", "--format=", rev).splitlines()
        files = len([l for l in numstat if l.strip()])
        added = sum(int(l.split("\t")[0]) for l in numstat
                    if l.strip() and l.split("\t")[0].isdigit())
        deleted = sum(int(l.split("\t")[1]) for l in numstat
                      if l.strip() and l.split("\t")[1].isdigit())
        tree_count = len(git("ls-tree", "-r", "--name-only", rev).splitlines())
        rows.append({
            "repository": REPO_NAME,
            "commit": rev[:7],
            "full_hash": full,
            "parent": parents.split()[0][:7] if parents else "",
            "author": author,
            "utc": date,
            "subject": subject,
            "files_changed": files,
            "insertions": added,
            "deletions": deleted,
            "tracked_files_after": tree_count,
            "ancestor_of_head": "YES",
            "role": role_for(rev[:7], subject),
        })
    return rows


def role_for(short, subject):
    known = {
        "e9cefd7": "initial cloud commit; no study files",
        "49e4e8d": "imported cloud project files; tree empty of study files",
        "8cadd70": "audited v2 baseline; tag audit-baseline-2026-12-12",
        "528c41e": "repair commit; 288 files",
        "f12fbf8": "massive system audit; tag closure-start-2026-12-12",
        "7e3c383": "closure pass; 353 files; 283/283 sweep",
        "49937cf": "integrity report and work log; 355 files",
        "358f5f3": "recovery set; N9/N10 fixes; 370 files",
        "244bc25": "work-log times corrected",
        "1e4b441": "integrated model and package gate",
        "f52ae25": "integrated-model audit; claims narrowed",
        "1cc7921": "two defects closed; screen version stamping",
        "9234157": "owner package corrections",
        "d9c58b1": "owner cell rule and name provenance",
        "4770b81": "row label provenance",
        "4973c40": "Inside boundary case recorded",
        "e294c07": "field register at observation level",
        "4632b6b": "three field tests recorded; 409 files",
        "fa0bfa2": "evidence-integrity audit; replay tool",
        "3cd708d": "timing spread stated exactly; current HEAD",
    }
    return known.get(short, subject)


def category(path):
    ext = os.path.splitext(path)[1].lower()
    if path.endswith(".md"):
        return "documentation"
    if ext in (".csv", ".json", ".txt", ".sha256"):
        return "data"
    if ext in (".py",):
        return "script"
    if ext in (".js", ".html"):
        return "code"
    if ext in (".png", ".jpg", ".svg"):
        return "image"
    if os.path.basename(path) == ".gitkeep":
        return "placeholder"
    return "other"


def area(path):
    if path.startswith(("research/architecture/learner-", "research/architecture/marker-",
                        "research/architecture/control-", "research/architecture/reconstruction-",
                        "research/architecture/diamond-", "prototype/")):
        return "STUDY"
    if path.startswith(("integration/", "recovery/", "registry/", "framework/",
                        "src/framework/", "content/principalities/")):
        return "ENCYCLOPEDIA"
    if path.startswith("audit/"):
        return "AUDIT"
    return "SHARED"


def file_inventory():
    baseline = {}
    for line in git("diff", "--name-status", f"{BASELINE}..HEAD").splitlines():
        f = line.split("\t")
        baseline[f[-1]] = f[0]
    recent = {}
    for line in git("diff", "--name-status", f"{PREVIOUS}..HEAD").splitlines():
        f = line.split("\t")
        recent[f[-1]] = f[0]
    tracked = set(git("ls-files").splitlines())
    def label(code):
        if not code:
            return "UNCHANGED"
        return {"A": "ADDED", "M": "MODIFIED", "D": "DELETED",
                "R": "RENAMED"}.get(code[0], code)

    rows = []
    for path, status in sorted(baseline.items()):
        rows.append({
            "repository": REPO_NAME,
            "path": path,
            "since_baseline": label(status),
            "since_49937cf": label(recent.get(path, "")),
            "category": category(path),
            "project_area": area(path),
            "tracked_now": "YES" if path in tracked else "NO",
            "verification": ("hash sweep covers it" if path in
                             set(l.split("  ", 1)[1] for l in
                                 (ROOT / "audit/2026-12-12/baseline-sha256.txt")
                                 .read_text(encoding="utf-8").splitlines()
                                 if "  " in l)
                             else "added after baseline; no baseline hash"),
        })
    return rows


def defect_rows():
    src = ROOT / "audit/2026-12-12/system/10-defect-register.csv"
    rows = list(csv.DictReader(src.open(encoding="utf-8")))
    repair = {}
    for d in ("D-01 D-02 D-05 D-08 D-09 D-10 D-11 D-12 D-13 D-18 D-20 D-21 D-27 D-28 "
              "D-38").split():
        repair[d] = "CLOSED"
    for d in "D-04 D-06 D-19 D-29".split():
        repair[d] = "PARTLY"
    for d in ("D-03 D-07 D-14 D-15 D-16 D-17 D-22 D-23 D-24 D-25 D-26 D-30 D-31 D-32 "
              "D-33 D-34 D-35 D-36").split():
        repair[d] = "OPEN"
    repair["D-37"] = "INFO"
    notes = {
        "D-29": "CONFLICT: repair-log-2.md says PARTLY and unverified; the register says "
                "CLOSED. Browser checks B2-B5 at 19:40-19:44Z tested inert, focus and Tab order "
                "in one engine. Closure F says CLOSED with that limit. The closure is "
                "supported only for one browser engine.",
        "D-22": "Count in the finding is stale: README still says research/ is empty, but "
                "the tree has 54 research Markdown files, not 53 or 57.",
        "D-23": "Count in the finding is stale: 0 of 54 current research Markdown files "
                "have origin: or reviewed_by:.",
        "D-24": "Count in the finding is stale: 44 duplicate basenames now, 31 byte-identical, "
                "not 42 and 32.",
        "D-06": "PARTLY: record carries version, UTC times, evidence, route, label, slug, two "
                "copied-run counts and an FNV-1a hash. No signed store; arm stays outside.",
        "D-17": "VERIFIED OPEN: both science reviews were last changed at 8cadd70, before the "
                "screens changed. The diamond review says the mechanism is absent; the "
                "current screen states nucleation and interface movement.",
        "D-03": "VERIFIED OPEN: no ethics basis file exists. check_v3.py R13 fails by design.",
    }
    out = []
    for r in rows:
        did = r["ID"]
        out.append({
            "repository": REPO_NAME,
            "id": did,
            "severity": r["SEVERITY"],
            "finding": r["FINDING"],
            "location": r["LOCATION"],
            "audit_evidence": r["AUDIT_EVIDENCE"],
            "status_after_repair_528c41e": repair.get(did, "SEE_REGISTER"),
            "status_current": r["DISPOSITION"],
            "check_recorded": r["CHECK"],
            "source": r["SOURCE"],
            "forensic_note": notes.get(did, ""),
        })
    return out


def commit_file_rows():
    rows = []
    for rev in git("rev-list", "--reverse", "HEAD").split():
        date = git("log", "-1", "--format=%ad", "--date=iso", rev).strip()
        out = git("show", "--name-status", "--format=", rev)
        for line in out.splitlines():
            fields = line.split("\t")
            if len(fields) < 2:
                continue
            rows.append({"repository": REPO_NAME, "commit": rev[:7], "utc": date,
                         "status": {"A": "ADDED", "M": "MODIFIED", "D": "DELETED",
                                    "R": "RENAMED"}.get(fields[0][0], fields[0]),
                         "path": fields[-1]})
    return rows


def event_rows(commits):
    rows = []
    for c in commits:
        rows.append({
            "utc": c["utc"], "repository": REPO_NAME, "commit_or_artifact": c["commit"],
            "event": c["subject"], "source": c["author"], "reason": c["role"],
            "evidence": "commit diff and message", "test_status": "see test_inventory.csv",
            "effect": "tracked files after: " + str(c["tracked_files_after"]),
            "confidence": "HIGH (Git object)",
        })
    extra = [
        ("2026-12-12T19:14:21Z", "system audit start", "Freebuff auditor",
         "six reference points and tests re-checked", "system/01", "41/41 screen; 288 files",
         "audit record created", "HIGH (dated report)"),
        ("2026-12-12T19:59:36Z", "closure pass start", "Buffy",
         "finish open audit checks", "closure/work-log.md", "283/283 sweep; 41/41; 20/20",
         "closure set and commit 7e3c383", "HIGH (work log + commit)"),
        ("2026-12-12T20:20:19Z", "recovery pass start", "Buffy",
         "recover architecture and fix N9/N10", "recovery/00-index.md", "53/53 screen; browser restore",
         "recovery set and commit 358f5f3", "HIGH (work log + commit)"),
        ("2026-12-13T06:56Z", "owner-package corrections", "Buffy",
         "correct the seven definitions and P-13 label", "commits 9234157-d9c58b1",
         "not run", "owner package corrected", "HIGH (commit)"),
        ("2026-12-13T07:02Z", "field observation cycle", "Buffy",
         "apply the cell rule and record tests", "commits 4973c40-3cd708d",
         "package 1664->1681; 4 tested rows", "field report created", "HIGH (commit + report)"),
    ]
    for e in extra:
        rows.append({"utc": e[0], "repository": REPO_NAME, "commit_or_artifact": e[1],
                     "event": e[1], "source": e[2], "reason": e[3], "evidence": e[4],
                     "test_status": e[5], "effect": e[6], "confidence": e[7]})
    rows.sort(key=lambda r: r["utc"])
    return rows


def write_csv(name, rows, fields):
    with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    commits = commit_rows()
    write_csv("commit_chronology.csv", commits,
              ["repository", "commit", "full_hash", "parent", "author", "utc", "subject",
               "files_changed", "insertions", "deletions", "tracked_files_after",
               "ancestor_of_head", "role"])

    write_csv("commit_file_changes.csv", commit_file_rows(),
              ["repository", "commit", "utc", "status", "path"])
    write_csv("event_ledger.csv", event_rows(commits),
              ["utc", "repository", "commit_or_artifact", "event", "source", "reason",
               "evidence", "test_status", "effect", "confidence"])

    inv = file_inventory()
    write_csv("file_change_inventory.csv", inv,
              ["repository", "path", "since_baseline", "since_49937cf", "category",
               "project_area", "tracked_now", "verification"])

    defects = defect_rows()
    write_csv("defect_history.csv", defects,
              ["repository", "id", "severity", "finding", "location", "audit_evidence",
               "status_after_repair_528c41e", "status_current", "check_recorded", "source",
               "forensic_note"])

    (OUT / "repository_inventory.json").write_text(json.dumps({
        "audit_date": "2026-12-13",
        "repositories_found": 1,
        "note": "One Git repository holds two project areas. No second repository, "
                "submodule or worktree checkout of a second project was found.",
        "repository": {
            "name": REPO_NAME,
            "path": str(ROOT),
            "git_root": str(ROOT),
            "branch": git("rev-parse", "--abbrev-ref", "HEAD").strip(),
            "head": HEAD,
            "head_short": HEAD[:7],
            "head_utc": git("log", "-1", "--format=%ad", "--date=iso").strip(),
            "head_author": git("log", "-1", "--format=%an").strip(),
            "tracked_files": len(git("ls-files").splitlines()),
            "working_tree": "clean" if not git("status", "--porcelain").strip() else
                            git("status", "--porcelain").strip(),
            "tags": [{"name": t.split()[0], "target": git("rev-parse", t.split()[0]).strip()}
                     for t in git("tag", "-n").splitlines()],
            "branches": git("branch", "-a", "--format=%(refname:short) %(objectname:short)").splitlines(),
            "remotes": git("remote").splitlines(),
            "submodules": [],
            "worktrees": git("worktree", "list", "--porcelain").splitlines(),
            "commits_total": len(commits),
            "size": "8.3 MiB working tree; 6.73 MiB loose Git objects",
            "project_areas": {
                "FreeBuff research study": [
                    "research/architecture/ (protocol, marker packet, control pack, reviews)",
                    "prototype/ (two screens, harness, score core, stamp tool)",
                    "audit/2026-12-12/ (defect register, repairs, verdicts)",
                ],
                "Encyclopedia of Existence": [
                    "integration/ (42-cell field, generators, reports)",
                    "recovery/ (architectural recovery set)",
                    "registry/ (principalities and matrix)",
                    "framework/, src/framework/, content/principalities/",
                ],
                "shared": ["audit/, corpus/, verified-corpus/, root scratch files"],
            },
        },
        "identity_basis": [
            "A single .git directory at the repository root; no nested .git.",
            "One linear history: every commit except the root has exactly one parent.",
            "README.md describes the whole work; research/ and integration/ do not carry "
            "separate version-control metadata.",
            "The two areas use different baselines in their reports but share this HEAD.",
        ],
        "cannot_determine": [
            "Whether a separate copy of either project exists outside this workspace.",
            "Whether earlier work existed before the first import commit e9cefd7.",
        ],
    }, indent=2) + "\n", encoding="utf-8")

    (OUT / "hash_reconciliation.json").write_text(json.dumps({
        "algorithm": "SHA-256",
        "manifest": "audit/2026-12-12/baseline-sha256.txt",
        "baseline": BASELINE,
        "command": "python3 audit/2026-12-12/closure/tools/hash_sweep.py",
        "result": {
            "baseline_files_at_8cadd70": 284,
            "manifest_entries": 283,
            "in_baseline_not_in_manifest": ["audit/2026-12-12/baseline-sha256.txt"],
            "in_manifest_not_in_baseline": [],
            "match": 283,
            "modified": 0,
            "missing": 0,
            "added_since_baseline_at_head": 127,
            "removed_since_baseline": 0,
            "changed_since_baseline": 8,
            "coverage_explained": True,
            "exit_code": 0,
        },
        "counts_reconciled": {
            "284": "tracked files at 8cadd70 (the audited v2 baseline)",
            "283": "manifest entries; 284 minus the manifest itself, which cannot hash itself",
            "288": "tracked files at 528c41e (baseline 284 + 4 repair files)",
            "355": "tracked files at 49937cf (baseline 284 + 71 added; 8 of the 284 modified)",
            "353": "tracked files at 7e3c383; 284 + 69 added",
            "69": "files added between 8cadd70 and 7e3c383",
            "127": "files added between 8cadd70 and 3cd708d (current HEAD)",
            "411": "tracked files at current HEAD",
        },
        "compatibility": "All counts are true at their own commit. They are not five measures "
                         "of one snapshot. 284 + 69 = 353; 284 + 127 = 411; 284 + 71 = 355; "
                         "284 + 4 = 288.",
        "caveat": "A matching hash proves the bytes equal the manifest. It does not prove the "
                  "content is correct.",
    }, indent=2) + "\n", encoding="utf-8")

    tests = [
        ("T01", "Screen harness", "node prototype/screen-tests.js", "STUDY",
         "PASS 76 of 76, exit 0", "2026-12-13 session, before 16:41Z",
         "DOM stub plus the shared score core; not a browser"),
        ("T02", "Package gate", "python3 integration/tools/check_package.py", "ENCYCLOPEDIA",
         "checks 1681, failed 0, PASS, exit 0", "2026-12-13 session, before 16:41Z",
         "Internal consistency of the package; not a proof of the field's content"),
        ("T03", "Number gate", "python3 integration/tools/check_numbers.py", "ENCYCLOPEDIA",
         "checks 88, failed 0, PASS, exit 0", "2026-12-13 session, before 16:41Z",
         "Arithmetic only"),
        ("T04", "Version stamp", "python3 prototype/stamp-version.py --check", "STUDY",
         "2 files ok, PASS, exit 0", "2026-12-13 session, before 16:41Z",
         "Checks that the literal stamp equals the content digest; the digest is not "
         "cryptographic and the version is not a commit id (N4)"),
        ("T05", "v3 invariant contract", "python3 audit/2026-12-12/closure/tools/check_v3.py",
         "STUDY", "36 invariants, 1 failed: R13 ethics basis absent; exit 2",
         "2026-12-13 session, before 16:41Z",
         "Exit 2 is the intended closed ethics gate, not a green result"),
        ("T06", "v3 mutation test",
         "python3 audit/2026-12-12/closure/tools/mutate_v3.py", "STUDY",
         "mutations 20, caught 20, exit 0", "2026-12-13 session, before 16:41Z",
         "Tests the checker, not the instrument"),
        ("T07", "Full hash sweep",
         "python3 audit/2026-12-12/closure/tools/hash_sweep.py", "SHARED",
         "283 match, 0 modified, 0 missing, coverage explained, exit 0",
         "2026-12-13 session, before 16:41Z",
         "Compares bytes to the manifest; does not judge correctness"),
        ("T08", "Matrix rebuild", "python3 integration/tools/make_matrix.py in a clean copy",
         "ENCYCLOPEDIA", "04-matrix-42.csv identical: sha256 e56a541f...d7a5, 42 rows",
         "2026-12-13 session, before 16:41Z",
         "Disposable copy from git archive; repo untouched"),
        ("T09", "Register rebuild",
         "python3 integration/tools/make_observations.py in a clean copy", "ENCYCLOPEDIA",
         "05-field-observations.csv identical: sha256 9251c73e...3fdb, 42 rows",
         "2026-12-13 session, before 16:41Z",
         "Disposable copy from git archive; repo untouched"),
        ("T10", "Replay of four field tests", "python3 integration/tools/replay_tests.py",
         "ENCYCLOPEDIA", "NOT RE-RUN today", "log written at fa0bfa2/3cd708d",
         "Running it appends to the evidence log; the log records 3 reproduced, "
         "1 recorded (timing), 0 contradicted"),
        ("T11", "Old audit invariants/mutations",
         "python3 audit/2026-12-12/tools/check_invariants.py; run_mutations.py",
         "STUDY", "NOT RUN", "v2 contract",
         "They encode the v2 design and would test the wrong contract"),
        ("T12", "Corpus consistency",
         "python3 scripts/test_consistency_check.py", "SHARED", "NOT RUN",
         "not in scope", "Corpus is not the study or the field"),
        ("T13", "Browser checks", "Chromium, 1440x900 and 390x844", "STUDY",
         "HISTORICAL: PASS at 19:40-20:31Z on 2026-12-12", "528c41e and later working tree",
         "One browser engine, one operator; no screen reader, no second engine, no "
         "keyboard-only user"),
        ("T14", "Historical package gate",
         "python3 integration/tools/check_package.py in a clean archive", "ENCYCLOPEDIA",
         "checks 1664, failed 0, exit 0", "4632b6b",
         "Confirms the reported 1664 figure at its own commit; current is 1681"),
        ("T15", "Historical screen harness",
         "node prototype/screen-tests.js in clean archives", "STUDY",
         "PASS 41/41 at 528c41e; PASS 53/53 at 358f5f3", "528c41e; 358f5f3",
         "Confirms both reported counts at their own commits; current is 76/76"),
    ]
    write_csv("test_inventory.csv",
              [{"id": t[0], "test": t[1], "command": t[2], "project_area": t[3],
                "result": t[4], "commit_or_time": t[5], "limits": t[6]} for t in tests],
              ["id", "test", "command", "project_area", "result", "commit_or_time", "limits"])

    (OUT / "test_results.json").write_text(json.dumps({
        "run_date": "2026-12-13",
        "head": HEAD,
        "note": "Commands ran in this session before 16:41Z. Exact per-command clock times "
                "were not captured; ordering is the order below.",
        "results": [
            {"id": "T01", "exit": 0, "summary": "PASS 76 of 76"},
            {"id": "T02", "exit": 0, "summary": "checks 1681, failed 0"},
            {"id": "T03", "exit": 0, "summary": "checks 88, failed 0"},
            {"id": "T04", "exit": 0, "summary": "2 stamps match"},
            {"id": "T05", "exit": 2, "summary": "36 invariants, 1 failed (R13 ethics gate)"},
            {"id": "T06", "exit": 0, "summary": "20 of 20 mutations caught"},
            {"id": "T07", "exit": 0, "summary": "283/283; 0 modified; 0 missing"},
            {"id": "T08", "exit": 0, "summary": "matrix rebuild identical, 42 rows"},
            {"id": "T09", "exit": 0, "summary": "register rebuild identical, 42 rows"},
            {"id": "T14", "exit": 0, "summary": "package 1664/0 at 4632b6b"},
            {"id": "T15", "exit": 0, "summary": "screen 41/41 at 528c41e; 53/53 at 358f5f3"},
        ],
        "failures_preserved": [
            "T05 fails on purpose: the ethics basis file is absent. This is a closed gate, "
            "not a pass and not a regression.",
            "No other command returned non-zero.",
        ],
        "not_run": ["T10", "T11", "T12", "T13"],
    }, indent=2) + "\n", encoding="utf-8")

    claims = [
        ("C01", "The 42-cell matrix and register rebuild byte-identically", "ENCYCLOPEDIA",
         "REPRODUCED TEST RESULT", "T08/T09 identical SHA-256 in a clean copy"),
        ("C02", "The field register is 4 TESTED, 0 OBSERVATION, 38 QUESTION", "ENCYCLOPEDIA",
         "VERIFIED FACT", "05-field-observations.csv; check_package 1681/0"),
        ("C03", "Package gate is 1681 checks, 0 failed", "ENCYCLOPEDIA",
         "REPRODUCED TEST RESULT", "T02"),
        ("C04", "Package gate was 1664/0 at 4632b6b", "ENCYCLOPEDIA",
         "REPRODUCED TEST RESULT AT THAT COMMIT", "T14: 1664 checks, 0 failed"),
        ("C05", "Screen harness is 76/76 at HEAD", "STUDY", "REPRODUCED TEST RESULT", "T01"),
        ("C06", "Screen harness was 41/41 after 528c41e and 53/53 after 358f5f3", "STUDY",
         "REPRODUCED TEST RESULT AT THOSE COMMITS", "T15; current count is 76"),
        ("C07", "v3 has 36 invariants and all pass", "STUDY", "CONTRADICTED",
         "1 fails by design: R13 ethics basis absent; exit 2"),
        ("C08", "20 of 20 mutations are caught", "STUDY", "REPRODUCED TEST RESULT", "T06"),
        ("C09", "283 of 283 manifest hashes match at HEAD", "SHARED",
         "REPRODUCED TEST RESULT", "T07"),
        ("C10", "288 tracked files", "SHARED", "VERIFIED FACT AT 528c41e",
         "git ls-tree; not the current count"),
        ("C11", "355 tracked files", "SHARED", "VERIFIED FACT AT 49937cf",
         "git ls-tree; current is 411"),
        ("C12", "The study is frozen and no participant contact occurred", "STUDY",
         "DOCUMENTED HISTORICAL CLAIM", "Protocol and ethics status; no session artefacts "
         "exist, but absence of contact cannot be proved from a repository"),
        ("C13", "12 sessions are authorized: 10 screen and 2 control", "STUDY",
         "VERIFIED FACT", "Protocol section 10, exact split stated"),
        ("C14", "An ethics basis for adult participation exists", "STUDY", "CONTRADICTED",
         "No file; R13 fails"),
        ("C15", "Free-text answers are not identifiable", "STUDY", "CONTRADICTED",
         "Protocol line 436; a date, place or rare answer can identify"),
        ("C16", "All 13 principalities are defined", "ENCYCLOPEDIA", "CONTRADICTED",
         "Register: 0 defined, 1 proposed, 12 unknown"),
        ("C17", "The 13 names in the assignment are the project's canonical names",
         "ENCYCLOPEDIA", "CONTRADICTED / UNKNOWN",
         "The register uses UNITY..UNIVERSAL RECONNECTION and marks them owner labels not "
         "in the repository; the assignment's names appear only in audit traceability"),
        ("C18", "144 of 156 off-diagonal relationships are unknown", "ENCYCLOPEDIA",
         "VERIFIED FACT", "registry/principality-matrix.csv: 144 UNKNOWN, 12 PROPOSED, "
         "13 SELF"),
        ("C19", "42 is a triangular number", "ENCYCLOPEDIA", "CONTRADICTED",
         "T8=36, T9=45; the project itself records this as false"),
        ("C20", "91 is the 13th triangular number", "ENCYCLOPEDIA", "VERIFIED FACT",
         "13*14/2 = 91; independently calculated"),
        ("C21", "365 = 4*91 + 1 = 7*52 + 1", "ENCYCLOPEDIA", "VERIFIED FACT",
         "Independently calculated; also 13^2 + 14^2 = 365"),
        ("C22", "The architecture was explored as 6 + 1 + 6", "ENCYCLOPEDIA",
         "UNKNOWN AS PROJECT RECORD", "Only audit documents mention it; no framework "
         "record in src/framework or framework"),
        ("C23", "The Inside definition is defeated by the cell membrane", "ENCYCLOPEDIA",
         "DOCUMENTED HISTORICAL CLAIM", "seven-foundations-review.md section 1.3 and 4; "
         "open, not resolved"),
        ("C24", "The role of Time is settled", "ENCYCLOPEDIA", "CONTRADICTED",
         "Three readings on record; owner log marks DEFERRED"),
        ("C25", "A slope steeper than 2:1 exists", "ENCYCLOPEDIA", "UNKNOWN",
         "No value in the record; marked UNRESOLVED; no axes recoverable"),
        ("C26", "The control arm exists as a runnable pack", "STUDY", "VERIFIED FACT",
         "control-pack.md exists; never administered or reviewed"),
        ("C27", "Two trained human markers and a kappa result exist", "STUDY",
         "CONTRADICTED", "No markers, no training, no kappa"),
        ("C28", "The screens have been checked in a real browser", "STUDY", "PARTIAL",
         "One Chromium, two viewports, 2026-12-12; no second engine, no screen reader"),
        ("C29", "The revised-explanation field defect (N8) is fixed", "STUDY",
         "REPRODUCED TEST RESULT AT THE TIME", "Measured 138/138 at 1440 and 390; not "
         "re-measured today"),
        ("C30", "D-29 is closed", "STUDY", "VERIFIED WITH LIMIT",
         "inert, focus and Tab order passed in one engine; repair log still says PARTLY"),
        ("C31", "The record carries version, UTC times, evidence, route, label, slug and hash",
         "STUDY", "VERIFIED FACT", "Screen record builder and screen tests"),
        ("C32", "Copying the reveal is capped at D4=1", "STUDY", "DOCUMENTED",
         "Rubric rule; no marker has applied it; screen records the run"),
        ("C33", "The framework and the study depend on each other", "SHARED",
         "CONTRADICTED", "The study cites no framework artefact; the framework cites no "
         "study artefact"),
    ]
    write_csv("claim_evidence_register.csv",
              [{"id": c[0], "claim": c[1], "project_area": c[2], "class": c[3],
                "evidence": c[4]} for c in claims],
              ["id", "claim", "project_area", "class", "evidence"])

    traced = [
        ("R01", "Diagnosis branches on the learner's own result", "VERIFIED", "76/76 screen tests; browser B6 historical"),
        ("R02", "Nothing survived is accepted", "VERIFIED", "76/76 screen tests; browser B7 historical"),
        ("R03", "Record carries evidence, version, time, route, label and hash", "VERIFIED", "screen record fields; hash is FNV-1a 32-bit; version is a literal"),
        ("R04", "Copying the reveal does not pass", "VERIFIED", "screen guard plus rubric D4 cap; markers untested"),
        ("R05", "Calibrated uncertainty can pass", "DOCUMENTED", "protocol and packet only; no scripted CAUTIOUS test"),
        ("R06", "A false surviving claim does not pass", "DOCUMENTED", "D3>=2, OVER-KEEP; no marker has applied it"),
        ("R07", "Two human markers score independently", "DOCUMENTED", "text rule; no humans"),
        ("R08", "One value per session", "DOCUMENTED", "third-marker rule; no pool"),
        ("R09", "Denominator defined before data", "DOCUMENTED", "protocol; no analysis script"),
        ("R10", "Runnable control arm exists", "DOCUMENTED", "control-pack.md; never run or reviewed"),
        ("R11", "Audited tree fixed; hashes verify", "VERIFIED", "full sweep 283/283 supersedes the 5-file sample"),
        ("R12", "Screen regression harness exists", "VERIFIED", "76/76 now, not 41/41"),
        ("R13", "Ethics basis for adults exists", "BLOCKED", "absent; R13 fails by design"),
        ("R14", "Withdrawal recalls every copy", "BLOCKED", "two marker copies; no recall map"),
        ("R15", "Data is not called not identifiable", "FAILED", "protocol line 436 still says it"),
        ("R16", "Storage, access and incident plan exist", "BLOCKED", "absent"),
        ("R17", "Science reviews describe the current screens", "FAILED", "reviews last changed at 8cadd70; screens changed later"),
        ("R18", "Every claim carries a supportable status", "PARTIAL", "claim register audit: 4 unsourced, 2 overstated, 5 recheck"),
        ("R19", "Each named principality has a definition", "FAILED", "0 of 13 defined; 1 proposed"),
        ("R20", "Layout shows a whole answer", "VERIFIED", "N8 fixed; 138/138 at two viewports, one engine; traceability CSV stale"),
    ]
    write_csv("requirement_traceability.csv",
              [{"requirement_id": r[0], "requirement": r[1], "current_status": r[2],
                "evidence_after_this_audit": r[3]} for r in traced],
              ["requirement_id", "requirement", "current_status", "evidence_after_this_audit"])

    (OUT / "project_status.json").write_text(json.dumps({
        "as_of": "2026-12-13",
        "head": HEAD,
        "projects": [
            {
                "name": "FreeBuff research study",
                "repository": REPO_NAME,
                "area": "research/architecture, prototype, audit/2026-12-12",
                "technical_package_verdict": "READY WITH DOCUMENTED LIMITATIONS",
                "research_release_verdict": "NOT READY",
                "why": "The instrument builds and 76/76 component tests pass. The ethics "
                       "basis, identifiability claim, withdrawal recall, storage plan and "
                       "science reviews are open. No independent reviewer or marker exists.",
                "study_frozen": True,
                "participants_contacted": "no evidence of any session; cannot prove absence "
                                          "of contact from the repository alone",
                "headline_counts": {"screen_tests": "76/76", "v3_invariants": "35/36 "
                                    "(1 intended ethics failure)", "mutations": "20/20"},
            },
            {
                "name": "Encyclopedia of Existence",
                "repository": REPO_NAME,
                "area": "integration, recovery, registry, framework, src/framework",
                "verdict": "READY WITH DOCUMENTED LIMITATIONS",
                "why": "All package, number, mutation and rebuild gates pass; the field is "
                       "deterministic at 42 rows. The framework is 0/13 defined and 144/156 "
                       "relationships unknown, so the next step is conceptual, not technical.",
                "field_register": {"TESTED": 4, "OBSERVATION": 0, "QUESTION": 38},
                "deterministic_rebuild": True,
                "independent_review": "none",
            },
        ],
        "not_a_permission": "Neither verdict authorizes recruitment, a session, or a claim "
                            "of ethics approval.",
    }, indent=2) + "\n", encoding="utf-8")

    questions = [
        ("Q01", "Which 13 names are canonical: the register's UNITY.. labels or the brief's "
                "Potential.. labels?", "ENCYCLOPEDIA", "Owner", "Blocks any principality audit"),
        ("Q02", "What are the six process names?", "ENCYCLOPEDIA", "Owner", "Blocks 6 of 42 row labels"),
        ("Q03", "What are the seven dimension names?", "ENCYCLOPEDIA", "Owner", "Blocks 7 column labels"),
        ("Q04", "What is the role of Time: peer, medium, or return?", "ENCYCLOPEDIA", "Owner", "DEFERRED"),
        ("Q05", "Does the Inside definition survive the membrane case, or does its scope change?",
         "ENCYCLOPEDIA", "Owner", "OPEN"),
        ("Q06", "May a cell record an observation, and in what form?", "ENCYCLOPEDIA", "Owner", "OPEN"),
        ("Q07", "What is the ethics basis for adult participation?", "STUDY", "Ethics authority", "D-03"),
        ("Q08", "Can the retention map recall both marker copies and the name key?", "STUDY", "Owner", "D-14"),
        ("Q09", "Is the data pseudonymous rather than not identifiable?", "STUDY", "Owner", "D-15"),
        ("Q10", "Where are records stored, who can read them, and what is the breach step?", "STUDY", "Owner", "D-16"),
        ("Q11", "Will the science reviews be re-run against the frozen screens?", "STUDY", "Reviewer", "D-17"),
        ("Q12", "Does Route C pass a blanket I do not know?", "STUDY", "Owner", "N5"),
        ("Q13", "Who is the independent reviewer?", "STUDY", "Owner", "R1.8 not met"),
        ("Q14", "Who are the two human markers, and what is their kappa?", "STUDY", "Owner", "R2.5/R2.10"),
        ("Q15", "What are the axes of the 2:1 slope claim?", "ENCYCLOPEDIA", "Owner", "UNRESOLVED"),
        ("Q16", "Was there work before e9cefd7, outside this repository?", "BOTH", "Owner", "Cannot be recovered here"),
    ]
    write_csv("unresolved_questions.csv",
              [{"id": q[0], "question": q[1], "project_area": q[2], "owner": q[3],
                "effect": q[4]} for q in questions],
              ["id", "question", "project_area", "owner", "effect"])

    print("wrote tables to", OUT)
    print("commits", len(commits), "files", len(inv), "defects", len(defects))


if __name__ == "__main__":
    main()
