#!/usr/bin/env python3
"""Full hash sweep of the audited baseline.

Compares every path in audit/2026-12-12/baseline-sha256.txt with the bytes committed
at 8cadd70, and lists files added or removed since. Writes a CSV and prints a summary.

Run from the repository root:
    python3 audit/2026-12-12/closure/tools/hash_sweep.py
"""
import csv
import hashlib
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
MANIFEST = ROOT / "audit/2026-12-12/baseline-sha256.txt"
OUT = ROOT / "audit/2026-12-12/closure/hash-sweep.csv"
BASELINE = "8cadd70"


def git_bytes(path: str, rev: str) -> bytes:
    return subprocess.run(
        ["git", "show", f"{rev}:{path}"],
        cwd=ROOT, check=True, capture_output=True,
    ).stdout


def main() -> int:
    entries = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2:
            continue
        digest, path = parts
        entries.append((path, digest))

    rows = []
    matched = modified = missing = 0
    for path, want in entries:
        try:
            data = git_bytes(path, BASELINE)
        except subprocess.CalledProcessError:
            rows.append({"path": path, "status": "MISSING", "manifest_sha256": want,
                         "baseline_sha256": "", "bytes": 0})
            missing += 1
            continue
        got = hashlib.sha256(data).hexdigest()
        status = "MATCH" if got == want else "MODIFIED"
        if status == "MATCH":
            matched += 1
        else:
            modified += 1
        rows.append({"path": path, "status": status, "manifest_sha256": want,
                     "baseline_sha256": got, "bytes": len(data)})

    out = subprocess.run(
        ["git", "diff", "--name-status", f"{BASELINE}..HEAD"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.strip().splitlines()
    added, removed, changed = [], [], []
    for line in out:
        fields = line.split("\t")
        if len(fields) < 2:
            continue
        code, path = fields[0], fields[-1]
        if code.startswith("A"):
            added.append(path)
        elif code.startswith("D"):
            removed.append(path)
        else:
            changed.append(path)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["path", "status", "manifest_sha256",
                                                "baseline_sha256", "bytes"])
        writer.writeheader()
        writer.writerows(rows)

    baseline_paths = set(subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", BASELINE],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.splitlines())
    manifest_paths = {p for p, _ in entries}
    only_baseline = sorted(baseline_paths - manifest_paths)
    only_manifest = sorted(manifest_paths - baseline_paths)

    print(f"baseline files at {BASELINE}: {len(baseline_paths)}")
    print(f"manifest entries: {len(entries)}")
    print(f"in baseline, not in manifest: {only_baseline}")
    print(f"in manifest, not in baseline: {only_manifest}")
    print(f"match: {matched}  modified: {modified}  missing: {missing}")
    print(f"added since {BASELINE}: {len(added)}  removed: {len(removed)}  changed: {len(changed)}")
    print(f"csv: {OUT.relative_to(ROOT)}")
    if removed:
        print("REMOVED:", ", ".join(removed))
    # The single expected difference is the manifest itself, created after the file list.
    explained = only_baseline == ["audit/2026-12-12/baseline-sha256.txt"] and not only_manifest
    print(f"coverage explained: {explained}")
    return 0 if modified == 0 and missing == 0 and explained else 1


if __name__ == "__main__":
    sys.exit(main())
