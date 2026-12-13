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
    "09-architectural-evidence-audit.md", "10-model-investigations.md",
    "11-mathematics-and-boundaries.md", "12-perspective-and-consistency.md",
    "14-unresolved-register.md", "15-completion-assessment.md",
    "16-recovery-and-ordinal.md", "17-field-coordinates-transform.md",
    "18-closure-and-verification.md", "19-owner-recovery-package.md",
    "20-completion.md", "21-owner-recovery-log.md", "22-field-report.md",
]
REQUIRED = DOCS + ["04-matrix-42.csv", "05-field-observations.csv", "relations.json",
                    "13-unified-architecture.html"]

# The eight classes a line of the diagram may carry.
GRAPH_CLASSES = {"OWNER", "MATH", "RECOVERED", "DERIVED", "INFERRED",
                 "CANDIDATE", "UNRESOLVED", "CONTRADICTED"}
# The seven classes of the cycle-3 directive, and how many statements each holds.
AUDIT_CLASSES = {
    "OWNER-DEFINED", "RECOVERED", "MATHEMATICALLY ESTABLISHED",
    "INFERRED", "CANDIDATE", "UNRESOLVED", "CONTRADICTED",
}
EXPECTED_AUDIT = {
    "OWNER-DEFINED": 23, "RECOVERED": 12, "MATHEMATICALLY ESTABLISHED": 13,
    "INFERRED": 16, "CANDIDATE": 7, "UNRESOLVED": 10, "CONTRADICTED": 3,
}
notes = []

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
    ok(r.get("label_origin") == "H-01 agent-derived from the recorded six terms; NOT owner-named",
       cid + " has no label provenance")
    ok(r.get("candidate_label") not in {"interaction", "boundary", "exchange", "organization",
                                         "feedback", "transformation"},
       cid + " uses a conversational candidate as if adopted")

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

# ---- 6. the evidence audit -----------------------------------------------------
audit = read_text(os.path.join(PKG, "09-architectural-evidence-audit.md"))
heading_map = {
    "OWNER-DEFINED": "OWNER-DEFINED",
    "RECOVERED": "RECOVERED",
    "MATHEMATICALLY ESTABLISHED": "MATHEMATICALLY ESTABLISHED",
    "INFERRED and DERIVED": "INFERRED",
    "CANDIDATE": "CANDIDATE",
    "UNRESOLVED": "UNRESOLVED",
    "CONTRADICTED": "CONTRADICTED",
}
current = None
statements = []
for line in audit.splitlines():
    if line.startswith("### 3."):
        parts = line.split(" ", 2)
        title = parts[2].strip() if len(parts) > 2 else ""
        current = heading_map.get(title)
        ok(current is not None, "09 has an unknown class heading: " + title)
    m = re.match(r"\| (S-\d{2}) \|", line)
    if m:
        ok(current is not None, m.group(1) + " is outside a class section")
        statements.append((m.group(1), current))
        ok(len(line) > 40, m.group(1) + " row is too short to hold a statement")
oks = [s[0] for s in statements]
ok(len(oks) == 84, "09 holds {} statements, expected 84".format(len(oks)))
ok(oks == ["S-{:02d}".format(i) for i in range(1, len(oks) + 1)],
   "09 statement ids are not sequential from S-01")
for c in AUDIT_CLASSES:
    ok(c in heading_map.values(), "a directive class has no section in 09: " + c)
census = {c: 0 for c in AUDIT_CLASSES}
for _, c in statements:
    if c in census:
        census[c] += 1
for c, n in EXPECTED_AUDIT.items():
    ok(census[c] == n, "09 class {} holds {} statements, expected {}".format(c, census[c], n))
notes.append("09 census: " + ", ".join("{} {}".format(c, census[c]) for c in sorted(census)))
ok("EXPERIMENTALLY VERIFIED" in audit and "no EXPERIMENTALLY VERIFIED" in audit,
   "09 does not state that the experimental class is empty")

# ---- 7. the investigations ----------------------------------------------------
inv = read_text(os.path.join(PKG, "10-model-investigations.md"))
six = inv.split("### 2.2")[1].split("### 2.3")[0] if "### 2.2" in inv else ""
ok(six != "", "10 has no seven-aspect question table")
q_rows = [l for l in six.splitlines() if re.match(r"\| \d \|", l)]
ok(len(q_rows) == 9, "10 answers {} of the nine aspect questions".format(len(q_rows)))
princ = inv.split("### 3.2")[1].split("### 3.3")[0] if "### 3.2" in inv else ""
m_rows = [l for l in princ.splitlines() if re.match(r"\| M\d ", l)]
ok(len(m_rows) == 6, "10 scores {} principality models, expected 6".format(len(m_rows)))
for model in ("M1", "M2", "M3", "M4", "M5", "M6"):
    ok("| " + model + " " in princ, "10 is missing candidate model " + model)
pol = inv.split("### 4.4")[1].split("### 4.5")[0] if "### 4.4" in inv else ""
for domain in ("Mathematics", "Geometry", "Physical systems", "Biological systems",
               "Information", "Perception", "Philosophy", "Symbolism", "Moral reasoning"):
    ok("| " + domain + " |" in pol, "10 polarity table is missing domain: " + domain)
ok("CONTRADICTED" in pol, "10 does not mark the moral derivation as contradicted")
event = inv.split("### 7.2")[1].split("### 7.3")[0] if "### 7.2" in inv else ""
e_rows = []
for l in event.splitlines():
    if not l.startswith("| "):
        continue
    first = l.strip().strip("|").split("|")[0].strip()
    if first == "Case" or set(first) <= set("-: "):
        continue
    e_rows.append(l)
ok(len(e_rows) == 7, "10 tests {} event cases, expected 7".format(len(e_rows)))

# ---- 8. mathematics and transformation boundaries ------------------------------
maths = read_text(os.path.join(PKG, "11-mathematics-and-boundaries.md"))
for v in ["V{}".format(i) for i in range(1, 9)]:
    ok("| " + v + " |" in maths, "11 does not re-verify " + v)
ok("T(2n−1)" in maths and "= H(n)" in maths,
   "11 does not state the general identity behind V1")
ok("carries **no information**" in maths or "carries no design information" in maths,
   "11 does not withdraw V1 as evidence")
bounds = maths.split("### 4.3")[1].split("### 4.4")[0] if "### 4.3" in maths else ""
b_rows = [l for l in bounds.splitlines() if re.match(r"\| \d+ \|", l)]
ok(len(b_rows) == 10, "11 tests {} boundary cases, expected 10".format(len(b_rows)))
ok("as descriptions, not as events" in maths,
   "11 does not weaken exclusivity to descriptions")

# ---- 9. perspective and consistency -------------------------------------------
cons = read_text(os.path.join(PKG, "12-perspective-and-consistency.md"))
for token in ("1440", "390", "matrix3d(1,0,0,0, 0,1,0,0, 0,0,-1,0, 0,0,0,1)", "1425", "375"):
    ok(token in cons, "12 is missing a measurement: " + token)
for defect in ("N5", "N4", "I-01"):
    ok(defect in cons, "12 does not review defect " + defect)
ok("OPEN" in cons, "12 does not state the status of the three defects")

# ---- 10. the unresolved register ----------------------------------------------
reg = read_text(os.path.join(PKG, "14-unresolved-register.md"))
u_rows = [l for l in reg.splitlines() if re.match(r"\| U-\d{2} \|", l)]
ok(len(u_rows) == 20, "14 holds {} questions, expected 20".format(len(u_rows)))
uids = [re.match(r"\| (U-\d{2}) \|", l).group(1) for l in u_rows]
ok(uids == ["U-{:02d}".format(i) for i in range(1, 21)],
   "14 ids are not sequential from U-01")
for l in u_rows:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    ok(len(cells) == 6, "14 row " + cells[0] + " does not have six columns")
    ok(all(c != "" for c in cells), "14 row " + cells[0] + " has an empty cell")

# ---- 11. the visualization ----------------------------------------------------
viz_path = os.path.join(PKG, "13-unified-architecture.html")
ok(os.path.isfile(viz_path), "the visualization is missing")
if os.path.isfile(viz_path):
    viz = read_text(viz_path)
    m = re.search(r'<script type="application/json" id="graph-data">(.*?)</script>', viz, re.S)
    ok(m is not None, "13 has no graph-data block")
    if m:
        graph = json.loads(m.group(1))
        classes = graph.get("classes", {})
        nodes = graph.get("nodes", [])
        edges = graph.get("edges", [])
        absent = graph.get("absent", [])
        ok(set(classes) == GRAPH_CLASSES, "13 class list drifted from the checker")
        for k, c in classes.items():
            for field in ("label", "color", "meaning"):
                ok(bool(c.get(field)), "13 class " + k + " has an empty " + field)
            ok("dash" in c, "13 class " + k + " has no dash field")
        nids = [n.get("id") for n in nodes]
        ok(len(nids) == len(set(nids)), "13 has duplicate node ids")
        ok(len(nodes) >= 12, "13 has fewer than twelve structures")
        for required in ("n6", "n7", "n13", "n42", "n4", "npol", "ncycle", "nevent", "nP13", "nv"):
            ok(required in nids, "13 is missing structure " + required)
        for n in nodes:
            ok(n.get("cls") in classes, "13 node " + str(n.get("id")) + " has no valid class")
            for field in ("label", "sub", "detail", "source"):
                ok(bool(n.get(field)), "13 node " + str(n.get("id")) + " has an empty " + field)
        triples = set()
        for e in edges:
            ok(e.get("from") in nids, "13 edge from an unknown node: " + str(e.get("from")))
            ok(e.get("to") in nids, "13 edge to an unknown node: " + str(e.get("to")))
            ok(e.get("cls") in classes, "13 edge has no valid class: " + str(e.get("label")))
            for field in ("label", "note", "limits"):
                ok(bool(e.get(field)), "13 edge " + str(e.get("label")) + " has an empty " + field)
            t = (e.get("from"), e.get("to"), e.get("label"))
            ok(t not in triples, "13 has a duplicate edge: " + str(t))
            triples.add(t)
        ok(len(edges) >= 14, "13 has fewer than fourteen lines")
        for a in absent:
            ok(bool(a.get("a")) and bool(a.get("b")) and bool(a.get("why")),
               "13 has an unexplained absent relationship")
        ok(len(absent) >= 5, "13 explains fewer than five absent relationships")
        for k in classes:
            ok(any(e.get("cls") == k for e in edges) or k == "RECOVERED",
               "13 has a class with no line and no note: " + k)
        notes.append("13: {} nodes, {} edges, {} absent; classes used: {}".format(
            len(nodes), len(edges), len(absent),
            ", ".join(sorted({e["cls"] for e in edges}))))
    ok("Not drawn, and why" in viz, "13 has no absent-relationship panel")
    ok("viewBox" in viz, "13 has no responsive viewBox")

# ---- 17. the cycle-4 documents ------------------------------------------------
def slice_between(text, start, end):
    i = text.find(start)
    j = text.find(end, i + 1)
    ok(i >= 0 and j > i, "cannot slice " + start)
    return text[i:j] if i >= 0 and j > i else ""


d16 = read_text(os.path.join(PKG, "16-recovery-and-ordinal.md"))
d17 = read_text(os.path.join(PKG, "17-field-coordinates-transform.md"))
d18 = read_text(os.path.join(PKG, "18-closure-and-verification.md"))
d19 = read_text(os.path.join(PKG, "19-owner-recovery-package.md"))
d20 = read_text(os.path.join(PKG, "20-completion.md"))

# the twelve-row ordinal table, and the nine questions
ordinal = slice_between(d16, "### 2.2 The table", "### 2.3")
rows = re.findall(r"^\| (\d{1,2}) \| ", ordinal, re.M)
ok(rows == [str(i) for i in range(1, 13)], "16 ordinal table must have rows 1..12, got " + repr(rows))
questions = slice_between(d16, "### 2.3", "### 2.4")
qrows = re.findall(r"^\| (\d) \| ", questions, re.M)
ok(qrows == [str(i) for i in range(1, 10)], "16 must answer nine ordinal questions, got " + repr(qrows))

# the ruling is recorded, and the corrected claim is present
ok("structural first" in d16, "16 must record the structural-first ruling")
ok("previous cycle's sentence was therefore true of the count" in d16,
   "16 must record the correction to the reversal claim")
ok("It is not an identity" not in d16, "16 must not claim the identity fails")

# the Thirteenth: six tests, and a worked instance
six_tests = slice_between(d16, "### 3.2", "### 3.3")
ok(len(re.findall(r"^\| T\d\b", six_tests, re.M)) == 6, "16 must run six tests on the Thirteenth")
ok("longestRun" in d16, "16 must give the worked instance from this project")

# the recovery report: the known-unknown finding
ok("NAME ONLY" in d16, "16 must record the earlier registry wording and its correction")
ok("relayed, not verified" in d16, "16 must record the provenance of the six working names")

# the field: zero answers, three instances
ok("**None can be answered**" in d17, "17 must state that no cell can be answered")
inst = slice_between(d17, "### 1.4", "### 1.5")
ok(len(re.findall(r"^\| `MX-42\[", inst, re.M)) == 3, "17 must list exactly three instances")

# the event layers: four rows, no new coordinate
lay = slice_between(d17, "### 2.3", "### 2.4")
ok(len(re.findall(r"^\| `[usRN]` \|", lay, re.M)) == 4, "17 must define u, s, R and N")
ok("a fifth\ncoordinate" in d17 or "Nothing in the count changes" in d17,
   "17 must state that no coordinate was added")

# the transformation framework: seven domains, five boundary rules
dom = slice_between(d17, "### 3.4", "### 3.5")
ok(len(re.findall(r"^\| [a-z]+ \| ", dom, re.M)) == 7, "17 must give seven domain cases")
bound = slice_between(d17, "### 3.5", "### 3.6")
ok(len(re.findall(r"^\| (?:Transformance|Transformation|Transcendence|Transalignment|any of the four)", bound, re.M)) == 5,
   "17 must give five boundary rules")

# the mathematics: the 88-check claim, and the identity stated as an identity
ok("**88**" in d18, "18 must carry the check total")
ok("is an identity for every `n`" in d18, "18 must state the identity correctly")
ok(d18.count("**CLOSED**") == 2, "18 must close exactly two defects")
ok("**OPEN — proposal prepared, not applied**" in d18, "18 must leave N5 open with a proposal")

# the owner package: four questions, and the settled items are not questions
oks = re.findall(r"^> \*\*[^*]+\*\*", d19, re.M)
ok(len(re.findall(r"^### Question \d", d19, re.M)) == 3, "19 must ask exactly three questions")
ok("### Standing invitation, not a question" in d19, "19 must not ask for the six again")
ok("settled: structural first" in d19, "19 must state that polarity is settled")
ok("not in any commit" in d19 or "**missing.** No commit" in d19, "19 must record what was searched")

# completion: the release distinction
ok("NOT READY" in d20, "20 must keep research release NOT READY")
ok("What was corrected, not just added" in d20, "20 must list the corrections")
notes.append("16-20: 12 ordinal rows, 9 questions, 4 owner asks, 2 closed defects")

# ---- 18. the owner recovery log -----------------------------------------------
d21 = read_text(os.path.join(PKG, "21-owner-recovery-log.md"))
cands = ["Interaction", "Boundary", "Exchange", "Organization", "Feedback", "Transformation"]
ok(all(c in d21 for c in cands), "21 must list the six candidate names")
ok("agent-proposed" in d21 and "not verified original" in d21,
   "21 must record the author and the correction")
ok("A cell is a location, not a law." in d21, "21 must quote the owner's cell rule")
ok("`OWNER-DEFINED`" in d21, "21 must class the cell rule as the owner's")
ok("DEFERRED" in d21, "21 must defer the Time question rather than answer it")
ok("both are the assistant's" in d19, "19 must offer the six names as the assistant's")
ok("A cell is a location, not a law." in d19, "19 must carry the owner's cell rule")
notes.append("21: six candidate names (agent), cell rule (owner), Time deferred")

# ---- 19. the observation register ---------------------------------------------
d22 = read_text(os.path.join(PKG, "22-field-report.md"))
ORIGIN = "H-01 agent-derived from the recorded six terms; NOT owner-named"
obs_path = os.path.join(PKG, "05-field-observations.csv")
ok(os.path.isfile(obs_path), "observation register missing")
orows = []
if os.path.isfile(obs_path):
    with open(obs_path, newline="", encoding="utf-8") as f:
        orows = list(csv.DictReader(f))
ok(len(orows) == 42, "observation register must have 42 rows, has " + str(len(orows)))
with open(csv_path, newline="", encoding="utf-8") as f:
    mrows = list(csv.DictReader(f))
ok([r.get("cell_id") for r in orows] == [r.get("cell_id") for r in mrows],
   "observation register must follow the matrix order")
counts = {}
for r in orows:
    stage = r.get("stage", "")
    counts[stage] = counts.get(stage, 0) + 1
    ok(stage in {"QUESTION", "OBSERVATION", "TESTED"},
       r.get("cell_id", "?") + " has an invalid stage: " + stage)
    if stage == "QUESTION":
        ok(not any(r.get(k) for k in ("observation", "source", "method", "can_say", "cannot_say")),
           r.get("cell_id", "?") + " is a QUESTION but carries an observation")
    else:
        for k in ("observation", "source", "method", "can_say", "cannot_say"):
            ok(bool(r.get(k)), r.get("cell_id", "?") + " lacks " + k)
        for ref in re.findall(r"[A-Za-z0-9_./-]+\.(?:md|csv|json|py|html|js)", r.get("source", "")):
            ok(os.path.basename(ref) in basenames,
               r.get("cell_id", "?") + " cites a source that does not exist: " + ref)
    ok(r.get("label_origin") == ORIGIN, r.get("cell_id", "?") + " lost its label provenance")
ok(counts.get("TESTED") == 4, "four locations may be TESTED, got " + repr(counts.get("TESTED")))
ok(counts.get("OBSERVATION", 0) == 0, "no location stays at OBSERVATION, got " + repr(counts.get("OBSERVATION")))
ok(counts.get("QUESTION") == 38, "thirty-eight locations must stay QUESTION, got " + repr(counts.get("QUESTION")))
ok("| `TESTED` | 4 |" in d22, "22 must report four tested locations")
ok("| `QUESTION` | 38 |" in d22, "22 must report 38 questions")
ok("**Correction, cycle 5.**" in read_text(os.path.join(PKG, "04-matrix-42.md")),
   "04 must withdraw its unsourced instances")
notes.append("05: 42 locations, {} tested, {} observed, {} questions".format(
    counts.get("TESTED", 0), counts.get("OBSERVATION", 0), counts.get("QUESTION", 0)))

# ---- evidence integrity -------------------------------------------------------
with open(os.path.join(PKG, "05-field-observations.csv"), newline="", encoding="utf-8") as f:
    ev_rows = [r for r in csv.DictReader(f) if r.get("stage") == "TESTED"]
ok(len(ev_rows) == 4, "four tested rows must carry their evidence")
log_dir = os.path.join(PKG, "field-tests")
logs = sorted(n for n in os.listdir(log_dir)
              if n.endswith("-replay.txt") or n == "replay-log.txt") if os.path.isdir(log_dir) else []
ok(bool(logs), "a replay log must exist under integration/field-tests")
if logs:
    log = read_text(os.path.join(log_dir, logs[-1]))
    for r in ev_rows:
        cid = r["cell_id"]
        ok(cid in log, "the replay log must cover " + cid)
        ok(cid in d22, "22 must report " + cid)
    ok(d22.count("**Limitation.**") >= 4, "each tested row needs a stated limit in 22")
    ok("0 contradicted" in log, "the replay log must say whether anything was contradicted")
    ok("3 reproduced" in log, "the replay log must count its reproduced rows")
    ok("## 10. Evidence-integrity audit" in d22, "22 must audit the tested rows")
notes.append("audit: {} replay log, 4 tested rows traceable".format(logs[-1] if logs else "missing"))

# ---- report -------------------------------------------------------------------
if errors:
    for e in errors:
        print("FAIL " + e)
    print("checks: {}  failed: {}".format(checks, len(errors)))
    sys.exit(1)
print("checks: {}  failed: 0".format(checks))
for n in notes:
    print("  " + n)
print("PASS package is internally consistent")
