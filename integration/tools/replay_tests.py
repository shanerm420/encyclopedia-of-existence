#!/usr/bin/env python3
"""Re-run the four TESTED examinations and write a raw-result log.

Use: python3 integration/tools/replay_tests.py

Why this exists: a row that says TESTED must be traceable to its input, its
procedure, its raw result and its limitation. Before this tool, three rows had
their numbers written into prose and nowhere else, and the negation row had no
stored input at all. This tool holds the inputs, runs the real code, prints the
raw output, and writes it to integration/field-tests/<date>-replay.txt.

The log is an artifact, not a claim. A verdict of REPRODUCED means the run shows
the same kind of outcome the row records. It does not mean the row's wider
reading is right.
"""
import datetime
import difflib
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parent
LOG_DIR = PKG / "field-tests"

# --- fixture for MX-42[FP-03|FD-02] -----------------------------------------
# The original texts were not stored. These are fixed now, before the run, and
# they are reported whatever the result is. B is built from A by one mechanical
# rule: insert "does not " after the third word. C1 and C2 are two hand-written
# denials of A in fresh words. If a reworded denial fails the gate, that is the
# result and it goes in the record as it stands.
A = ("the originality gate measures the meaning of an answer, so a learner who "
     "copies an idea in different words is marked as copying")
B = "the originality gate does not measures the meaning of an answer, so a learner who " \
    "copies an idea in different words is marked as copying"
C1 = ("wording alone decides this check; a learner who restates an idea in fresh "
      "sentences is never flagged as having copied")
C2 = ("the check never looks at meaning; rephrase every sentence and nothing here "
      "will report that you copied")

NODE_PRELUDE = """
const fs = require('fs');
const path = require('path');
const core = fs.readFileSync(path.join(process.argv[2], 'prototype', 'score-core.js'), 'utf8');
eval(core);
const fx = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
"""


def node(script, payload):
    with tempfile.TemporaryDirectory() as td:
        js = Path(td) / "run.js"
        data = Path(td) / "in.json"
        js.write_text(NODE_PRELUDE + script, encoding="utf-8")
        data.write_text(json.dumps(payload), encoding="utf-8")
        out = subprocess.run(["node", str(js), str(ROOT), str(data)],
                             capture_output=True, text=True)
        if out.returncode != 0:
            raise SystemExit("node failed:\n" + out.stderr)
        return json.loads(out.stdout)


def negation():
    script = """
const out = {};
for (const [name, text] of Object.entries(fx)) {
  out[name] = {sim: jaccard(fx.A, text), run: longestRun(fx.A, text)};
}
console.log(JSON.stringify(out));
"""
    res = node(script, {"A": A, "B": B, "C1": C1, "C2": C2})
    gate = lambda r: r["sim"] < 0.6 and r["run"] < 6  # the screen's own test
    lines = [
        "A  (claim)              " + A,
        "B  (not inserted)       " + B,
        "C1 (reworded denial)    " + C1,
        "C2 (reworded denial)    " + C2,
        "",
    ]
    for k in ("B", "C1", "C2"):
        r = res[k]
        lines.append("A-{:<2} overlap {:.4f}  run {:<3} gate {}".format(
            k, r["sim"], r["run"], "FAILS" if not gate(r) else "PASSES"))
    # The row says: the in-place negation is caught, a reworded one is not.
    verdict = (not gate(res["B"])) and (gate(res["C1"]) or gate(res["C2"]))
    lines.append("")
    lines.append("row says: in-place negation caught, reworded denial passes")
    lines.append("verdict: " + ("REPRODUCED" if verdict else "NOT REPRODUCED"))
    return lines, verdict


def identifier():
    spec = importlib.util.spec_from_file_location("sv", ROOT / "prototype" / "stamp-version.py")
    sv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sv)
    src = ROOT / "prototype" / "reconstruction.html"
    t = src.read_text(encoding="utf-8")
    d0 = sv.digest(t)
    t2 = t.replace("<!DOCTYPE html>", "<!DOCTYPE html> ", 1)
    d1 = sv.digest(t2)
    t3 = sv.PATTERN.sub('const SCREEN_VERSION = "reconstruction-3+0000000000";', t, count=1)
    d3 = sv.digest(t3)
    lines = [
        "original                 " + d0,
        "one byte added           {}  changed {}".format(d1, d0 != d1),
        "version line rewritten   {}  unchanged {}".format(d3, d0 == d3),
        "",
        "row says: identifier follows the content, not the stamp",
        "verdict: " + ("REPRODUCED" if (d0 != d1 and d0 == d3) else "NOT REPRODUCED"),
    ]
    return lines, (d0 != d1 and d0 == d3)


def timing():
    script = """
let seed = 0;
function text(n) { const w = []; for (let i = 0; i < n; i++) w.push('w' + (i % 997)); return w.join(' '); }
const out = [];
for (const n of [2000, 4000, 8000]) {
  const a = text(n), b = a + ' extra';
  const ts = [];
  for (let r = 0; r < 3; r++) {
    const t = process.hrtime.bigint();
    longestRun(a, b);
    ts.push(Number(process.hrtime.bigint() - t) / 1e6);
  }
  out.push({chars: a.length, ms: ts});
}
console.log(JSON.stringify(out));
"""
    res = node(script, {})
    lines = []
    values = []
    for r in res:
        values += r["ms"]
        lines.append("{:>7,} characters   {}".format(
            r["chars"], "   ".join("{:.2f}".format(x) for x in r["ms"])))
    lo, hi = min(values), max(values)
    lines += ["", "range {:.2f} to {:.2f} ms".format(lo, hi)]
    lines.append("row says: milliseconds at these sizes, and no stable figure")
    # A timing cannot be reproduced, only re-recorded: the value depends on the
    # machine and on what else is running. The recorded row is compared by eye.
    lines.append("verdict: RECORDED - no verdict; a timing is not reproducible, only re-measurable")
    return lines, None


def rebuild():
    pairs = [
        ("04-matrix-42.csv", "make_matrix.py"),
        ("05-field-observations.csv", "make_observations.py"),
    ]
    lines = []
    good = True
    for name, tool in pairs:
        target = PKG / name
        before = target.read_text(encoding="utf-8").splitlines()
        subprocess.run([sys.executable, str(HERE / tool)], cwd=str(ROOT),
                       capture_output=True, text=True, check=True)
        after = target.read_text(encoding="utf-8").splitlines()
        same = before == after
        good = good and same
        lines.append("{:<32} {}".format(name, "identical after rebuild" if same else "CHANGED"))
        if not same:
            lines += list(difflib.unified_diff(before, after, lineterm=""))[:40]
    lines += ["", "rows {}".format(len((PKG / "05-field-observations.csv").read_text(encoding="utf-8").splitlines()) - 1)]
    lines.append("row says: a rebuild does not alter a location, a question or a stage")
    lines.append("verdict: " + ("REPRODUCED" if good else "NOT REPRODUCED"))
    return lines, good


def main():
    LOG_DIR.mkdir(exist_ok=True)
    # Append-only: a run that overwrote the file would destroy the numbers a row
    # quotes. Each block is kept, with its own timestamp.
    out = ["", "=" * 78,
           datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "  replay of the four TESTED locations",
           "command: python3 integration/tools/replay_tests.py",
           "each block is raw output; the verdict compares it with what the row records",
           ""]
    results = {}
    for cid, fn in [
        ("MX-42[FP-03|FD-02]", negation),
        ("MX-42[FP-03|FD-07]", timing),
        ("MX-42[FP-04|FD-07]", identifier),
        ("MX-42[FP-06|FD-04]", rebuild),
    ]:
        lines, ok = fn()
        results[cid] = ok
        out += ["== " + cid + " =="] + lines + [""]
    reproduced = sum(1 for v in results.values() if v is True)
    recorded = sum(1 for v in results.values() if v is None)
    out.append("summary: {} reproduced, {} recorded (timing), 0 contradicted".format(reproduced, recorded))
    if any(v is False for v in results.values()):
        out[-1] = "summary: {} reproduced, {} recorded, {} CONTRADICTED".format(
            reproduced, recorded, sum(1 for v in results.values() if v is False))
    text = "\n".join(out) + "\n"
    path = LOG_DIR / "replay-log.txt"
    with open(path, "a", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print("written to", path.relative_to(ROOT))
    return 0 if not any(v is False for v in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
