// Screen tests for the two reconstruction screens.
// Runs the real page script in a small DOM stub. No dependency, no network, no browser.
// Use: node prototype/screen-tests.js
//
// What these tests establish: the screen branches on the learner's own result, accepts
// "nothing survived", records the evidence and a hash, and does not force a diagnosis.
// What they cannot establish: that a learner reconstructs, or that the rubric is valid.

const fs = require("fs");
const path = require("path");

// Defect I-01: the scoring functions live in one file now. Load it before the page
// script, exactly as the browser does with <script src="score-core.js">.
const CORE = fs.readFileSync(path.join(__dirname, "score-core.js"), "utf8");

// Defect N4: the version now carries a hash of the file, so the tests read it
// instead of hard-coding a literal that changes with every edit.
function versionOf(file) {
  const html = fs.readFileSync(path.join(__dirname, file), "utf8");
  const m = html.match(/const SCREEN_VERSION = "([^"]+)"/);
  return m ? m[1] : "";
}
const ENGINE_VERSION = versionOf("reconstruction.html");

let passed = 0;
const failures = [];
function ok(cond, msg) {
  if (cond) { passed++; return; }
  failures.push(msg);
}
function has(hay, needle, msg) { ok(String(hay).includes(needle), msg + " — missing: " + JSON.stringify(needle)); }
function hasNot(hay, needle, msg) { ok(!String(hay).includes(needle), msg + " — must not contain: " + JSON.stringify(needle)); }

class El {
  constructor(id) {
    this.id = id; this.value = ""; this.disabled = false;
    this._html = ""; this._text = ""; this.children = [];
    this.attrs = new Set(["inert"]);
    const set = new Set(id === "s1" ? [] : ["locked"]);
    this.classList = {
      add: (c) => set.add(c),
      remove: (c) => set.delete(c),
      contains: (c) => set.has(c)
    };
    this._locked = () => set.has("locked");
  }
  get innerHTML() { return this._html; }
  set innerHTML(v) { this._html = String(v); this._text = String(v).replace(/<[^>]*>/g, ""); this.children = []; }
  get textContent() { return this._text; }
  set textContent(v) { this._text = String(v); this._html = ""; }
  appendChild(c) { this.children.push(c); }
  removeAttribute(a) { this.attrs.delete(a); }
}

function loadScreen(file, storage) {
  const html = fs.readFileSync(path.join(__dirname, file), "utf8");
  const m = html.match(/<script>([\s\S]*?)<\/script>/);
  if (!m) throw new Error("no <script> block in " + file);
  const labels = new Map();
  const re = /<option value="([^"]+)">([\s\S]*?)<\/option>/g;
  let x;
  while ((x = re.exec(html))) labels.set(x[1], x[2].replace(/\s+/g, " ").trim());

  const ids = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "pred", "why0", "commit", "result",
    "diagPrompt", "assume", "diag", "toRecon", "diagVerdict", "reconPrompt", "why1", "missed",
    "missedLabel", "survived", "toPred", "newPred", "toFalsify", "falsify", "finish",
    "record", "checks", "note", "copy"];
  const els = {};
  ids.forEach((id) => { els[id] = new El(id); });
  Object.defineProperty(els.assume, "selectedOptions", {
    get() {
      const v = this.value;
      return v ? [{ textContent: labels.get(v) || v }] : [];
    }
  });
  const alerts = [];
  const document = {
    getElementById: (id) => (els[id] || (els[id] = new El(id))),
    createElement: () => new El("li")
  };
  const window = { scrollTo: () => {} };
  const navigator = { clipboard: { writeText: () => {} } };
  // eslint-disable-next-line no-new-func
  new Function("document", "window", "navigator", "alert", "sessionStorage", CORE + "\n" + m[1] +
    "\nwindow.__hooks = { longestRun: longestRun, jaccard: jaccard };")(
    document, window, navigator, (msg) => alerts.push(String(msg)), storage || null
  );
  return { html, els, alerts, hooks: window.__hooks };
}

const ENGINE_WHY0 = "Because the hot reservoir is at 800 K, so most of the heat can become work.";
const ENGINE_WHY1 = "A reversible engine must reject some heat to the cold reservoir, so the cold temperature sets the ceiling with the hot one. The best possible fraction is one minus the ratio 300 over 800.";
const ENGINE_MISSED = "I assumed only the hot reservoir set the limit. The cold reservoir cannot be at zero kelvin, so some heat must always be rejected.";
const ENGINE_SURVIVED = "The hot reservoir still matters: raising its temperature raises the ceiling.";
const ENGINE_NEWPRED = "If I raise the hot reservoir to 900 K, the ceiling becomes one minus 300 over 900.";
const ENGINE_FALSIFY = "An engine with these reservoirs that returned more than 0.625 of the heat as work.";

function engineRun(file, spec, storage) {
  const { els, alerts } = loadScreen(file || "reconstruction.html", storage);
  els.pred.value = spec.pred;
  els.why0.value = spec.why0 || ENGINE_WHY0;
  els.commit.onclick();
  const result = els.result.textContent;
  const diagPrompt = els.diagPrompt.textContent;
  if (spec.assume === undefined) return { els, alerts, result, diagPrompt, stopped: "commit" };

  els.assume.value = spec.assume;
  els.diag.value = spec.diag || "I said the hot reservoir alone sets the limit, and that is the assumption that failed.";
  els.toRecon.onclick();
  const diagVerdict = els.diagVerdict.textContent;
  if (els.s4.classList.contains("locked")) return { els, alerts, result, diagPrompt, diagVerdict, stopped: "diagnosis" };

  els.why1.value = spec.why1 || ENGINE_WHY1;
  els.missed.value = spec.missed !== undefined ? spec.missed : ENGINE_MISSED;
  els.survived.value = spec.survived !== undefined ? spec.survived : ENGINE_SURVIVED;
  els.toPred.onclick();
  if (els.s5.classList.contains("locked")) {
    return { els, alerts, result, diagPrompt, diagVerdict, stopped: "revision", alertsAfter: alerts.slice() };
  }

  els.newPred.value = spec.newPred || ENGINE_NEWPRED;
  els.toFalsify.onclick();
  els.falsify.value = spec.falsify || ENGINE_FALSIFY;
  els.finish.onclick();
  return {
    els, alerts, result, diagPrompt, diagVerdict,
    record: els.record.textContent,
    checks: els.checks.children.map((c) => c.innerHTML)
  };
}

function diamondRun(spec) {
  const { els, alerts } = loadScreen("reconstruction-diamond.html");
  els.pred.value = spec.pred;
  els.why0.value = spec.why0 || "Graphite, because the soft one is the normal form and diamonds are special.";
  els.commit.onclick();
  const result = els.result.textContent;
  const diagPrompt = els.diagPrompt.textContent;
  els.assume.value = spec.assume || "held";
  els.diag.value = spec.diag || "I am not sure my explanation is right. I cannot yet say which assumption failed.";
  els.toRecon.onclick();
  const diagVerdict = els.diagVerdict.textContent;
  if (els.s4.classList.contains("locked")) return { els, alerts, result, diagPrompt, diagVerdict, stopped: "diagnosis" };

  els.why1.value = spec.why1 || "Graphite is the stable form, and a diamond is metastable. It persists because the rearrangement is arrested at room temperature.";
  els.missed.value = spec.missed !== undefined ? spec.missed : "Nothing";
  els.survived.value = spec.survived !== undefined ? spec.survived : "Nothing survived";
  els.toPred.onclick();
  els.newPred.value = spec.newPred || "If the pressure rises above 6 GPa, diamond becomes the stable form.";
  els.toFalsify.onclick();
  els.falsify.value = spec.falsify || "A diamond in a drawer that turned into graphite on a human timescale.";
  els.finish.onclick();
  return {
    els, alerts, result, diagPrompt, diagVerdict,
    record: els.record.textContent,
    checks: els.checks.children.map((c) => c.innerHTML)
  };
}

// ---- Engine: a correct prediction must not be told it failed -------------------------
{
  const r = engineRun(null, { pred: "0.625", assume: "held", missed: "Nothing", survived: "Nothing survived", why1: "The ceiling is set by both reservoirs: one minus 300 over 800. I cannot yet derive why every reversible engine must obey it." });
  has(r.result, "matched the ceiling", "engine 0.625: result says matched");
  has(r.diagPrompt, "matched the ceiling", "engine 0.625: diagnosis prompt is about a match");
  hasNot(r.diagPrompt, "above the ceiling", "engine 0.625: prompt does not assert a failure");
  hasNot(r.diagPrompt, "higher than the ceiling", "engine 0.625: prompt does not assert a failure (old wording)");
  has(r.diagVerdict, "Recorded", "engine 0.625: held explanation recorded");
  ok(!r.els.s4.classList.contains("locked"), "engine 0.625: step 4 unlocks without a failed assumption");
  hasNot(r.els.reconPrompt.textContent, "what your old one missed", "engine 0.625: no demand to rebuild");
  has(r.els.missedLabel.textContent, "Nothing", "engine 0.625: 'nothing' is offered for the missed field");
  has(r.record, "Route: HELD", "engine 0.625: record carries the route");
  has(r.record, "What survived: Nothing survived", "engine 0.625: 'nothing survived' is accepted");
  has(r.record, "Mechanical checks passed: 8 of 8", "engine 0.625: all eight checks pass on a clean held record");
}

// ---- Engine: above the ceiling, a failed assumption -----------------------------------
{
  const r = engineRun(null, { pred: "0.75", assume: "one-reservoir" });
  has(r.result, "above the ceiling", "engine 0.75: result says above the ceiling");
  has(r.diagPrompt, "above the ceiling", "engine 0.75: prompt names the direction");
  has(r.diagPrompt, "slip", "engine 0.75: prompt allows a slip");
  has(r.record, "Route: RECONSTRUCT", "engine 0.75: record carries the reconstruction route");
  has(r.record, "Assumption identified: Only the hot reservoir sets the limit. [one-reservoir]",
    "engine 0.75: record keeps the label and the slug");
  has(r.record, "Screen version: " + ENGINE_VERSION, "engine 0.75: record names the screen version");
  ok(/Committed at \(UTC\): \d{4}-\d{2}-\d{2}T/.test(r.record), "engine 0.75: record has a UTC timestamp");
  has(r.record, "Evidence shown (verbatim):", "engine 0.75: record carries the evidence");
  ok(/Content hash \(FNV-1a 32-bit, not cryptographic\): [0-9a-f]{8}/.test(r.record),
    "engine 0.75: record carries a content hash");
  has(r.record, "Longest copied run from evidence:", "engine 0.75: record separates evidence copying");
}

// ---- Engine: below the ceiling -------------------------------------------------------
{
  const r = engineRun(null, { pred: "0.50", assume: "unsure", why1: "I think the ceiling is about 0.625, but I cannot explain why the cold reservoir matters. I am not sure my answer is right.", missed: "Nothing", survived: "Nothing survived" });
  has(r.result, "below the ceiling", "engine 0.50: result says below the ceiling");
  hasNot(r.diagPrompt, "above the ceiling", "engine 0.50: prompt does not assert a failure");
  has(r.diagPrompt, "does not refute", "engine 0.50: prompt says the result does not refute the number");
  has(r.diagVerdict, "Declared uncertainty", "engine 0.50: uncertainty is recorded as an answer");
  has(r.record, "Route: UNCERTAIN", "engine 0.50: record carries the uncertainty route");
}

// ---- Engine: a slip is refused, and the message uses the learner's own number --------
{
  const r = engineRun(null, { pred: "0.75", assume: "slip-arithmetic" });
  ok(r.stopped === "diagnosis", "engine slip: step 4 stays locked after a slip");
  has(r.diagVerdict, "0.75", "engine slip: message quotes the learner's number, not a hard-coded one");
  hasNot(r.diagVerdict, "0.80", "engine slip: no invented number");
}

// ---- Engine: copying the reveal is caught -------------------------------------------
{
  const probe = engineRun(null, { pred: "0.625", assume: "held", why1: "placeholder" });
  const evidence = probe.els.result.textContent.split("Your prediction:")[0].split("The question is")[0];
  const r = engineRun(null, {
    pred: "0.75", assume: "one-reservoir",
    why1: "The ideal ceiling for these two reservoirs is an upper bound for a reversible engine, not an efficiency any real plant reaches. The ceiling is one minus 300 over 800.",
    missed: ENGINE_MISSED, survived: ENGINE_SURVIVED
  });
  const evidenceCheck = r.checks.find((c) => c.includes("copied from the evidence")) || "";
  has(evidenceCheck, "FAIL", "engine copy: copying the reveal fails the evidence guard");
}

// ---- Diamond: a correct answer must not be told its reasoning failed ----------------
{
  const r = diamondRun({ pred: "graphite" });
  has(r.result, "matched the evidence", "diamond correct: result says matched");
  has(r.diagPrompt, "matched the evidence", "diamond correct: prompt is about a match");
  hasNot(r.diagPrompt, "did not match", "diamond correct: prompt does not assert a failure");
  has(r.els.reconPrompt.textContent, "not refuted", "diamond correct: no demand to rebuild");
  has(r.record, "Route: HELD", "diamond correct: record carries the route");
  has(r.record, "Mechanical checks passed: 8 of 8", "diamond correct: all eight checks pass");
}

// ---- Diamond: a wrong answer gets the failure prompt --------------------------------
{
  const r = diamondRun({
    pred: "diamond", assume: "stable-persists",
    why0: "Diamond, because it is the hard, valuable form and it lasts forever.",
    why1: "Graphite has the lower free energy at ordinary pressure, so graphite is stable. Diamond persists because the rearrangement needs a start and a moving interface, and that is very slow at room temperature.",
    missed: "I assumed that what is present is what is stable. The diamond persists even though it is not stable.",
    survived: "Diamond is a form of carbon, and that is still true."
  });
  has(r.result, "did not match the evidence", "diamond wrong: result says did not match");
  has(r.diagPrompt, "did not match", "diamond wrong: prompt names the direction");
  has(r.record, "Route: RECONSTRUCT", "diamond wrong: record carries the reconstruction route");
  has(r.result, "CONTESTED", "diamond reveal: the contested mechanism is marked as contested");
}

// ---- Diamond: the reveal shows the contested status ---------------------------------
{
  const r = diamondRun({ pred: "graphite" });
  has(r.result, "CONTESTED", "diamond: Fact 3 carries the CONTESTED status");
}

// ---- N9: a refresh restores the session, and copying clears the draft ----------------
function fakeStorage() {
  const m = new Map();
  return {
    getItem: (k) => (m.has(k) ? m.get(k) : null),
    setItem: (k, v) => m.set(k, String(v)),
    removeItem: (k) => m.delete(k),
    size: () => m.size
  };
}
{
  const store = fakeStorage();
  const r1 = engineRun(null, { pred: "0.75", assume: "one-reservoir" }, store);
  ok(store.size() === 1, "draft: a completed step saves one draft");
  const r2 = loadScreen("reconstruction.html", store);
  ok(r2.els.why1.value === ENGINE_WHY1, "draft: the revised answer is restored");
  ok(r2.els.diag.value === r1.els.diag.value, "draft: the diagnosis is restored");
  ok(!r2.els.s4.classList.contains("locked"), "draft: unlocked steps are restored");
  ok(r2.els.pred.disabled === true, "draft: a committed prediction stays disabled");
  has(r2.els.draftNote.textContent, "Restored", "draft: the restore is stated to the learner");
  r2.els.copy.onclick();
  ok(store.size() === 0, "draft: copying the record clears the saved session");
  has(r2.els.draftNote.textContent, "cleared", "draft: the clear is stated to the learner");
}

// ---- N10: the copied-run search is bounded and still correct --------------------------
{
  const h = loadScreen("reconstruction.html").hooks;
  const planted = "alpha beta gamma delta epsilon zeta eta theta iota kappa";
  ok(h.longestRun("start " + planted + " end", "x " + planted + " y") === 10,
    "run: finds a planted 10-word run");
  const long = planted + " " + planted + " " + planted;
  ok(h.longestRun(long, long) === 30, "run: a 30-word identical run reports 30 and stops early");
  const p = Array.from({ length: 3000 }, (_, i) => "w" + (i % 700)).join(" ");
  const q = Array.from({ length: 3000 }, (_, i) => "v" + (i % 700)).join(" ");
  const t0 = Date.now();
  const got = h.longestRun(p, q);
  const ms = Date.now() - t0;
  ok(got === 0, "run: unrelated 3000-word texts share no run");
  ok(ms < 800, "run: 3000-word comparison under 800 ms — took " + ms + " ms");
}

// ---- Report --------------------------------------------------------------------------
// ---- N10 boundaries: what the cap actually bounds ---------------------------------------
// Measured behaviour, from the code and now pinned by these tests: the inner scan runs to
// the end of the match, and the search returns as soon as a run of MAX_RUN (25) or more is
// found. So the cap bounds the NUMBER OF STARTING POSITIONS EXPLORED, not the length of the
// reported run. A 26-word run reports 26, and a 600-word run reports 600, because the return
// happens after the scan crosses 25. The caller compares the result against 6, so the
// decision is unchanged; only the reported value can be larger than the cap.
// The cycle-1 report said "25-word cutoff". That is true of the search, not of the value.
{
  const h = loadScreen("reconstruction.html").hooks;
  const words = (n) => Array.from({ length: n }, (_, i) => "w" + i).join(" ");
  ok(h.longestRun(words(24), words(24)) === 24, "run: a 24-word run reports 24, below the cap");
  ok(h.longestRun(words(25), words(25)) === 25, "run: a 25-word run reports 25, at the early-stop threshold");
  ok(h.longestRun(words(26), words(26)) === 26, "run: a 26-word run reports 26, then stops the search");
  ok(h.longestRun(words(5), words(5)) === 5, "run: five shared words report five");
  ok(h.longestRun(words(6), words(6)) === 6, "run: six shared words report six, the threshold");
  ok(h.longestRun("", "") === 0, "run: two empty texts share no run");
  ok(h.longestRun("", "alpha beta") === 0, "run: an empty text against a non-empty one is zero");
  ok(h.longestRun("!!! ???", "---") === 0, "run: punctuation-only text has no words");
  ok(h.longestRun("time, place; now!", "time place now") === 3,
    "run: punctuation is a separator, not a word");
  ok(h.longestRun("800 300", "800.0 and 300") === 1, "run: digits are words and are compared exactly");
  ok(h.longestRun("ALPHA BETA", "alpha beta") === 2, "run: comparison is case-insensitive");
  ok(h.longestRun("a\nb\tc", "a b c") === 3, "run: newlines and tabs separate words");
  const rep = ("w ").repeat(600).trim();
  ok(h.longestRun(rep, rep) === 600, "run: a 600-word repetition reports 600 and stops after one start");
}

// ---- N10 at scale: 40,000 characters, with a planted 12-word run -----------------------
{
  const h = loadScreen("reconstruction.html").hooks;
  const filler = (n, p) => Array.from({ length: n }, (_, i) => p + (i % 997)).join(" ");
  const a = filler(8000, "a") + " " + Array.from({ length: 12 }, (_, i) => "planted" + i).join(" ") +
    " " + filler(8000, "b");
  const b = filler(8000, "c") + " " + Array.from({ length: 12 }, (_, i) => "planted" + i).join(" ") +
    " " + filler(8000, "d");
  ok(a.length >= 40000 && b.length >= 40000,
    "run40k: both texts are at least 40,000 characters — " + a.length + " and " + b.length);
  const t0 = Date.now();
  const got = h.longestRun(a, b);
  const ms = Date.now() - t0;
  ok(got === 12, "run40k: the planted 12-word run is found at 40,000 characters, got " + got);
  ok(ms < 1500, "run40k: 40,000-character pair under 1500 ms — took " + ms + " ms");
  const same = h.longestRun(a, a);
  ok(same === a.split(/\s+/).length, "run40k: an identical pair reports the full run length");
  console.log("measured: longestRun on two 40,000-character texts = " + ms + " ms");
}

// ---- N9: storage failure must not break the session -----------------------------------
function throwingStorage() {
  return {
    getItem: () => { throw new Error("storage blocked"); },
    setItem: () => { throw new Error("storage blocked"); },
    removeItem: () => { throw new Error("storage blocked"); }
  };
}
{
  const store = throwingStorage();
  const r = engineRun(null, { pred: "0.75", assume: "one-reservoir" }, store);
  has(r.record, "Route: RECONSTRUCT", "storage failure: the session completes without a draft");
  r.els.copy.onclick();
  has(r.els.draftNote.textContent, "cleared", "storage failure: copy still reports the clear");
}
{
  const r = loadScreen("reconstruction.html", null);
  ok(r.els.draftNote === undefined, "storage absent: no draft note is created, so nothing is shown");
}

// ---- N9: a damaged or stale draft is ignored ------------------------------------------
{
  const store = fakeStorage();
  store.setItem("freebuff-draft:" + ENGINE_VERSION, "{not json");
  const r = loadScreen("reconstruction.html", store);
  ok(r.els.why0.value === "", "draft: invalid JSON is ignored");
  ok(r.els.draftNote === undefined, "draft: invalid JSON creates no restore note");
}
{
  const store = fakeStorage();
  store.setItem("freebuff-draft:" + ENGINE_VERSION, JSON.stringify({ v: "reconstruction-2", state: { why0: "old" } }));
  const r = loadScreen("reconstruction.html", store);
  ok(r.els.why0.value === "", "draft: a draft from another screen version is not restored");
}

const total = passed + failures.length;
if (failures.length) {
  console.log("FAIL " + failures.length + " of " + total);
  failures.forEach((f, i) => console.log("  " + (i + 1) + ". " + f));
  process.exit(1);
}
console.log("PASS " + passed + " of " + total);
