# Audit of the NA-01 structural model, revision 2

| Field | Value |
| --- | --- |
| Kind | Audit report. Records an independent check of a research record. Does not define anything. |
| Subject | `research/na-01-structural-model.md`, revision 2, blob `796f3df`, 32,819 bytes. |
| Date | 12 December 2026. |
| Who checked | Ada (derivations), Hypatia (figures), Norma (document). Atlas consolidated and corrected. |
| Outcome | **12 findings, all accepted.** Revision 3 of the model carries the corrections. |
| What is not checked | The Mermaid diagrams were never rendered. No renderer exists in this session. |

## 1. Why revision 2 needed a check

Revision 1 of the model was audited and corrected. Revision 2 was written quickly after that, and had not been independently checked. This report closes that gap. It is the first audit of the model that was made against a committed file rather than a draft.

Each specialist read the committed text (blob `796f3df`) and worked independently. Their findings were returned separately and are consolidated here. Where two found the same defect, it appears once.

## 2. Findings

### 2.1 High severity: a claim that changes the recommendation

| # | Finding | Who | Correction in revision 3 |
| --- | --- | --- | --- |
| F1 | **The generating-set table in §7.2 had three wrong rows.** Row 3 said `{4, 6, 7}` (size 3) was required when the literal 1 is available. Row 4 said `{7}` (size 1). Row 5 said "none" for addition and multiplication only. All three are wrong: with the literal 1 and addition, **every value is a sum of ones**, so the empty set generates all seven (size **0**); and with addition and multiplication but no literal 1, **`365 = 4 + (6+13)² = 4 + 361`** is reachable from `{4, 6, 7}`, so "none" is wrong. | Ada, Norma | §7.2 rebuilt: literal 1 defined explicitly; rows now give 2, 3, 0, and 3, each with its witness expression. |
| F2 | **"365 has one underlying derivation" overstated.** The refutation of the sixth edge is sound: `13·T(7) = 13·4·7 = 4·91`. But `365 = 4 + (6+13)²` is **not** a regrouping of `4·91 = 364`. It is a different identity, built from nodes only. Revision 2's absolute phrasing contradicts its own §7.2 row. | Ada | §4.3 and §4.4 now say "one derivation **inside L1's five edges**", and the alternative identity is recorded in a new §2.7 with the reason it is not an edge. |
| F3 | **The mixed ELEMENT attribute.** R2 defined ELEMENT as "the architecture names the value", but "names" covers two different facts: named as an architecture element (6 processes, 13 principalities), and named in a holding record (`foundational-numbers.md` holds 91 and 365 in the architect's own words). The §1 table used the first sense and marked 91 and 365 "No", which a reader can read as "no record names them". | Norma | **Resolved by a column split.** §1 now has `Architecture element?` and `Named in a record?`, R2 defines both, and §8.2 Q2 is narrowed to the one decision left: whether a record's naming should ever confer element status. |

### 2.2 Medium severity: representation and classification

| # | Finding | Who | Correction in revision 3 |
| --- | --- | --- | --- |
| F4 | **The rule for including a figurate reading was never stated, and was applied inconsistently.** `7 = C₆(2)` was included while `13 = C₁₂(2)` was omitted; `91 = C₃₀(3)` was omitted although the divisor mechanism is the stated criterion for incidental readings. | Hypatia | A rule is now stated: the index-2 readings of polygonal and centred-polygonal families are **excluded**, because `Cₛ(2) = s+1` gives one for every value. So `7 = C₆(2)` and `13 = C₁₂(2)` are out, and `91 = C₃₀(3)` is in. The set is still 13 readings, by coincidence. |
| F5 | **The "Structural" weight was invalid for 6.** It was defined as "the same product drawn as a figure", but 6's derivation is `7 − 1`, not a product. | Hypatia | 6's two readings are now **incidental**. Structural readings are exactly those that redraw the product in the value's own derivation: 42's `6·7`, 91's `7·13` (twice), 365's `4·7·13` (twice). Five structural, eight incidental. |
| F6 | **The uniqueness claim about 91 was still false.** `13 = C₄(3) = star(2)` and `365 = C₄(14) = C₁₃(8)` also invert through two different functions. | Ada, Hypatia | Rephrased to what is true and narrow: 91 is the only value whose two **structural** indices, 13 and 7, are themselves nodes of the set. |
| F7 | **`42 = 2 × 3 × 7` was misclassified as external.** Since `2·3 = 6`, it is E3 restated, and needs no outside number. | Ada | Moved to the folded-restatement table (§2.6). |
| F8 | **"The whole derivation is one factorisation, 4·7·13" was imprecise.** `42 = 6·7 = 2·3·7` is not in that product. | Ada | Rewritten: 91 and 365 lie in the product `4·7·13`; 42 is `2·3·7`, and the model now says so. |

### 2.3 Low severity: documentation and diagrams

| # | Finding | Who | Correction in revision 3 |
| --- | --- | --- | --- |
| F9 | **The representation diagram (§6.2) was partial but read as complete.** It shows 5 of the 13 readings, and drew figure nodes in the shape reserved for architecture elements. | Ada, Hypatia | Caption now says it shows **structural readings only**, and states that F-nodes are figure objects, not members of the seven-value set. |
| F10 | **T4's evidence overcharged the table.** The column headed "Function", with `T(3)` beside `6`, reads as an equality claim. | Hypatia | Column renamed **Figure**, and entries read "triangle, side 3", "hexagon, 7 dots per side", "centred square, order 14". |
| F11 | **T3's source list was incomplete.** It omitted B6 and allowed only "research ids", while one row cites a named section. | Norma | List now includes B6 and permits "a research id or a named section". |
| F12 | **The document counted its own supersessions wrongly.** §4.4 said the model supersedes "that single cell" of the earlier record, but §1 also corrects the element count. | Norma | §4.4 now says **two** corrections and names both. |

One further note, not a defect of the model: the local working copy had drifted from the committed blob in three lines. The committed text is treated as authoritative, and this audit was made against it.

## 3. What the audit confirms

These were checked and passed, and are not repeated as findings:

- All five derivation edges, every restatement, and both general identities `4·T(n)+1 = n²+(n+1)²` and `T(2n−1) = H(n)`.
- The in-degree and out-degree counts in §1, on the "edges, not arrows" convention.
- The counts: 9 rules, 5 edges, 13 readings, 10 properties, 5 conventions, 8 claim-register entries.
- All 22 tables have a consistent column count.
- The refutation of the sixth edge is sound, and the weights on the structural readings agree with it.
- The geometric values: ring counts, side counts, symmetry groups, constructibility, tiling, the four-triangles-plus-centre construction, the seven rings of the 13-gon.
- Boundary conditions: no meaning assigned to 91, 365, the four or the one; no principality, process, dimension, transformation or intersection defined; no matrix cell filled; no claim-register entry drawn as an edge.
- The claim that revision 2 had not been re-audited was true when it was written, and is superseded by this report.

## 4. The diagram question

**They were not rendered, and I cannot render them here.** There is no Markdown or Mermaid renderer in this session. Three checks were made instead:

1. The block syntax is the plain `graph LR` form with quoted labels.
2. Every node id is unique, and every edge names an id that exists.
3. Every label agrees with the table it summarises.

That is a syntax and consistency check, **not** a rendering check. The unverified status is preserved in the model (§6, §7.5, §9.4) and here. A reader who needs the diagrams verified must open the file on GitHub, where Mermaid renders.

## 5. Outcome

| Question | Answer |
| --- | --- |
| Was revision 2 correct? | **Mostly.** Every number and every geometric value was right. The errors were in the generating-set table, one overstatement, and the mixed attribute. |
| Did any error reach a mathematical conclusion? | **One.** The "one underlying derivation" phrasing. It is corrected without changing the five-edge structure, because the fifth edge was never wrong. |
| Is the ELEMENT ambiguity resolved? | **Yes**, by splitting the attribute. One decision remains for the architect (§8.2 Q2 of the model). |
| Are the diagrams verified? | **No.** Their unverified status is preserved and stated in three places. |
| Were the earlier records changed? | **No.** Both are preserved unchanged. The two corrections to the relationship record live in the model. |

## 6. Limits of this audit

1. The check was made on text, not on a rendered page.
2. The generating-set rows were tested by closure over the seven nodes, not over an infinite expression space. A wider search will always find more identities; that is why §2.7 and rule R10 exist.
3. The specialists checked the model, not the repository. No audit of the whole framework was made.
4. `main` untouched, pull request open and unmerged, nothing published.
