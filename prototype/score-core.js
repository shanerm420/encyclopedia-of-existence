// Shared scoring for the two reconstruction screens. One copy, one behaviour.
//
// Defect I-01: the two screens used to carry identical copies of these functions,
// so every fix had to be applied twice and a fix to one screen could leave the
// other behind. This file is the single source. Both pages load it with
// <script src="score-core.js"></script> before their own inline script.
//
// What this file does: word normalisation, Jaccard overlap, and the longest run
// of consecutive words copied from the original.
// What it does not do: decide anything. The caller compares the numbers.

const words = (s) => s.toLowerCase().replace(/[^a-z0-9\s]/g, " ").split(/\s+/).filter(Boolean);

function jaccard(a, b) {
  const A = new Set(words(a)), B = new Set(words(b));
  if (!A.size || !B.size) return 0;
  let inter = 0; A.forEach(w => { if (B.has(w)) inter++; });
  return inter / (A.size + B.size - inter);
}

// Longest run of consecutive words copied from the original.
// Padding a copied model with new sentences lowers Jaccard but keeps this run long.
// A run of 25 words is already far past the 6-word threshold, so the SEARCH stops
// there. The reported value is the real length of the run it found: a 26-word run
// reports 26, and a 600-word run reports 600.
// Positions are indexed by word, so only matching starts are compared. This keeps a
// 10,000-character paste under a second instead of comparing every pair of positions.
const MAX_RUN = 25;
function longestRun(a, b) {
  const A = words(a), B = words(b);
  const at = new Map();
  for (let j = 0; j < B.length; j++) {
    if (!at.has(B[j])) at.set(B[j], []);
    const list = at.get(B[j]);
    if (list.length < 500) list.push(j);
  }
  let best = 0;
  for (let i = 0; i < A.length; i++) {
    const js = at.get(A[i]);
    if (!js) continue;
    for (const j of js) {
      let k = 0;
      while (i + k < A.length && j + k < B.length && A[i + k] === B[j + k]) k++;
      if (k > best) { best = k; if (best >= MAX_RUN) return best; }
    }
  }
  return best;
}
