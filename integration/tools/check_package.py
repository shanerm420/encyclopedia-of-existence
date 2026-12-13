#!/usr/bin/env python3
"""Gate for the integrated package.

Use: python3 integration/tools/check_package.py
Exit 0 only if every check passes.

What it establishes: the package is internally consistent - every document exists, the
matrix has all 42 cells with valid dependencies, every relation is classified and cites
something that exists, and every file name the package mentions is present in the tree.

What it does not establish: that any claim is true, that the owner approved it, or that an
independent reviewer checked it.
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
REPO = os.path.dirname(PKG)

DOCS = [
    "00-overview.md", "01-unified-model.md", "02-registers.md",
    "03-transformations-mathematics.md", "04-matrix-42.md",
    "05-knowledge-architecture.md", "06-time-perspective-control.md",
    "07-verification-and-release.md", "08-completion.md",
]
REQUIRED = DOCS + ["04-matrix-42.csv", "relations.json"]

CLASSES = {"ORIGINATED", "MATHEMATICAL", "RECOVERED", "DERIVED", "INFERRED",
           "CANDIDATE", "WORKING HYPOTHESIS", "OWNER-STATED"}
STATUSES = {"QUESTION", "PROVISIONAL", "TESTED", "FILLED", "CONTRADICTED"}

errors = []
checks = 0


def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        errors.append(msg)


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


# ---- 1. the documents exist and say what they depend on -----------------------
for name in REQUIRED:
    p = os.path.join(PKG, name)
    ok(os.path.isfile(p), "missing required file: " + name)
    if name.endswith(".md") and os.path.isfile(p) and name != "00-overview.md":
        text = read_text(p)
        ok("**Depends on:**" in text, name + " has no 'Depends on' header")
        ok("**Feeds:**" in text, name + " has no 'Feeds' header")

overview = read_text(os.path.join(PKG, "00-overview.md"))
for n in range(1, 23):
    ok(("| {} |".format(n)) in overview, "00-overview.md has no deliverable row " + str(n))

# ---- 2. the matrix ------------------------------------------------------------
csv_path = os.path.join(PKG, "04-matrix-42.csv")
ok(os.path.isfile(csv_path), "matrix csv missing")
rows = []
if os.path.isfile(csv_path):
    with open(csv_path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

ok(len(rows) == 42, "matrix has {} rows, expected 42".format(len(rows)))
ids = [r.get("cell_id", "") for r in rows]
ok(len(set(ids)) == len(ids), "matrix has duplicate cell ids")
slots = {r.get("process_slot") for r in rows}
dims = {r.get("dimension_id") for r in rows}
ok(slots == {"FP-0{}".format(i) for i in range(1, 7)}, "matrix slots are not FP-01..FP-06")
ok(dims == {"FD-0{}".format(i) for i in range(1, 8)}, "matrix dimensions are not FD-01..FD-07")
ok(len({(r.get("process_slot"), r.get("dimension_id")) for r in rows}) == 42,
   "matrix does not cover every slot-aspect pair exactly once")
for r in rows:
    cid = r.get("cell_id", "?")
    ok(r.get("status") in STATUSES, cid + " has an invalid status")
    ok(r.get("question", "").endswith("?"), cid + " question does not end with '?'")
    ok(len(r.get("if_absent", "")) > 20, cid + " has no failure mode")
    deps = [d.strip() for d in re.split(r"[;,]", r.get("depends_on", "")) if d.strip()]
    ok(len(deps) == 2, cid + " does not have exactly two dependencies")
    for d in deps:
        ok(d in ids, cid + " depends on a cell that does not exist: " + d)
    ok(r.get("candidate_label", "") != "", cid + " has no candidate label")

# ---- 3. the relations ---------------------------------------------------------
rel_path = os.path.join(PKG, "relations.json")
ok(os.path.isfile(rel_path), "relations.json missing")
relations = []
if os.path.isfile(rel_path):
    data = json.loads(read_text(rel_path))
    relations = data.get("relations", [])
    ok(set(data.get("classes", [])) == CLASSES, "relations.json class list drifted from the checker")
ok(len(relations) == 34, "relations.json has {} relations, expected 34".format(len(relations)))
rids = [r.get("id") for r in relations]
ok(len(set(rids)) == len(rids), "relations.json has duplicate ids")
for r in relations:
    rid = r.get("id", "?")
    ok(r.get("class") in CLASSES, rid + " has an invalid class")
    for field in ("subject", "predicate", "object", "evidence"):
        ok(isinstance(r.get(field), str) and r.get(field).strip() != "",
           rid + " has an empty " + field)
    ev = r.get("evidence", "")
    if ev.startswith(("OWNER-INSTRUCTION", "COMPUTED", "DERIVED")):
        continue
    # Evidence may cite a repository file or a file in this package.
    found = any(os.path.isfile(os.path.join(base, ev)) for base in (REPO, PKG))
    ok(found, rid + " cites a file that does not exist: " + ev)

# ---- 4. every cited file name exists somewhere in the tree --------------------
basenames = set()
for root, dirs, files in os.walk(REPO):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "__pycache__")]
    for f in files:
        basenames.add(f)

ref_re = re.compile(r"[A-Za-z0-9_./-]+\.(?:md|csv|json|py|html|js)")
for name in DOCS:
    text = read_text(os.path.join(PKG, name))
    for ref in set(ref_re.findall(text)):
        base = os.path.basename(ref)
        ok(base in basenames, name + " cites a file that does not exist: " + ref)

# ---- 5. the index of relations matches relations.json -------------------------
model = read_text(os.path.join(PKG, "01-unified-model.md"))
for r in relations:
    ok("| " + r["id"] + " |" in model, "01-unified-model.md index is missing " + r["id"])

# ---- report -------------------------------------------------------------------
if errors:
    for e in errors:
        print("FAIL " + e)
    print("checks: {}  failed: {}".format(checks, len(errors)))
    sys.exit(1)
print("checks: {}  failed: 0".format(checks))
print("PASS package is internally consistent")
