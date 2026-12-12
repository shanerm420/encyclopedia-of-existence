# Corrections log

| Field | Value |
| --- | --- |
| Kind | Process record. It keeps the correction, not only the corrected text. |
| Status | Recorded on the development branch. Pending approval. Not merged. |
| Rule | Earlier reports are never erased. A correction is appended, so a later reader sees what was said, what was found, and what changed. |
| Revision | 5. Entries C-01 to C-08. |

## Why this file exists

A record that only shows the final version hides how the project learned. These entries show the original statement, the finding that challenged it, and the correction. None of them removes the earlier sentence from history; the earlier commitments and reports remain readable.

## C-01 — "0 of 13 principalities are defined"

| | |
| --- | --- |
| Originally reported | "0 of 13 principalities are defined", in development reports on 12 December 2026. |
| What was wrong | The sentence reads as a claim about the project. It is only a claim about the repository. |
| Discovered | From Shane Marshall's instruction that the three histories stay separate. |
| Corrected in | `framework/record-statuses.md`; `framework/registry.md` revision 2; the front page. |
| Corrected wording | "0 of 13 principalities have a definition recorded in this repository." Their state in project history is unknown to Freebuff. |
| Status | Corrected. |

## C-02 — "the architecture is named but undefined"

| | |
| --- | --- |
| Originally reported | That the thirteen principalities, four transformations, six processes, seven dimensions, 42-intersection matrix, Generative and Recursive Arithmetic, filter, observer, blanket effect and educational universe are "named but undefined". |
| What was wrong | Too generous about what is present. Only four numbers appear, and only as words inside labels: "six foundational processes", "seven foundational dimensions", "thirteen principalities", "42-intersection matrix". **91 and 365 appear nowhere.** No derivation of 6 x 7, 7 x 13 or 91 x 4 + 1 is recorded. No geometry is recorded at all. |
| Discovered | By reading the whole tree on 12 December 2026. |
| Corrected in | `framework/foundational-numbers.md`; this entry. |
| Status | Corrected. The architecture is larger than what this repository holds, in content as well as in detail. |

## C-03 — F-004 title and authorship

| | |
| --- | --- |
| Originally reported | `framework/life-as-exploration.md` stated the title was Shane Marshall's. |
| What was wrong | The title arrived inside an instruction relayed by ChatGPT. The wording may be the assistant's. The attribution is uncertain. |
| Discovered | On review, 12 December 2026. |
| Corrected in | `framework/life-as-exploration.md` revision 2, provenance section. |
| Status | Corrected to uncertain, with the parts that are certainly his named. |

## C-04 — F-004 was missing from the registry

| | |
| --- | --- |
| Originally reported | Nothing. The omission was silent. |
| What was wrong | `F-004` was committed in `e562b14` but the registry was not updated. For that interval the registry was incomplete. |
| Discovered | During the audit that followed the alignment directive. |
| Corrected in | `framework/registry.md` revision 3. |
| Status | Corrected. |

## C-05 — AI material inside framework records

| | |
| --- | --- |
| Originally reported | Framework records presented their content without separating who supplied which part. |
| What was wrong | Some passages are Freebuff's analysis: the scientific explanation of failure mechanisms in `F-004`, the proposed classifications of cross-references, and the open questions. They were not marked as such. |
| Discovered | On review after the alignment directive, 12 December 2026. |
| Corrected in | `framework/life-as-exploration.md` revision 2; `research/hypotheses/consequence-questions.md` revision 2. |
| Status | Corrected. The material is kept, and each part is attributed. |

## C-06 — Provenance of the seven steps, the cycle and the list of relationships in F-004

| | |
| --- | --- |
| Originally reported | `framework/life-as-exploration.md` revision 2 attributed the seven-step sequence, the twelve-step cycle and the list of relationships to Shane Marshall, and described their wording as his. |
| What was wrong | Those parts were conveyed inside an instruction that ChatGPT drafted from his ideas at his direction. The ideas are his. The formulation of the wording is shared. Revision 2 named one side of that and hid the other. |
| Discovered | From Shane Marshall's direction of 12 December 2026: preserve his conceptual authorship and record the wording work accurately. |
| Corrected in | `framework/life-as-exploration.md` revision 3, whose provenance table now splits origin from formulation. `framework/roles-and-authorship.md` states the rule for every record in this repository. |
| Status | Corrected. Origin: Shane Marshall. Formulation: with ChatGPT. File text: Freebuff. |

## C-07 — The matrix cell named principalities, not processes and dimensions

| | |
| --- | --- |
| Originally reported | `framework/registry.md`, revisions 2 to 5: "A cell will be written as `MX-42[P-03|P-07]`", and the element was called the 42-intersection matrix without saying what it intersects. |
| What was wrong | The format implied that the forty-two intersections pair one principality with another. Nothing in the repository supported that reading. The working map states that the matrix is six processes by seven dimensions, so a cell pairs a process with a dimension. |
| Discovered | From `framework/architecture-working-map.md` §3, recorded on 12 December 2026. |
| Corrected in | `framework/registry.md` revision 6, which withdraws the old format and states `MX-42[FP-0n|FD-0n]`. |
| Status | Corrected. No cell exists yet, and no identifier pair is real until both names exist. |

## C-08 — Five defects in the first version of the reference

Found during the structural audit of `framework/master-architecture-of-existence.md` on 12 December 2026. All five are defects of the file, not of the architecture.

| # | Originally reported | What was wrong | Corrected in |
| --- | --- | --- | --- |
| 1 | The reference cited sources as `N1`, `W1`, `I1`, `R1` to `R3` and `F1` to `F4`, in 38 places. | The keys were defined in `framework/master-architecture-source-inventory.md`, not in the reference. A reader of the reference alone could not resolve any citation. | Reference revision 2, which now defines every key it uses. |
| 2 | The class table listed five classes. | The file used a sixth, `WORKING HYPOTHESIS`, in §3, §4 and §5, and never listed it. A reader could not look it up. | Reference revision 2, which adds the class and says where it is used. |
| 3 | The reference said "§4 to §8 each point to §9", twice. | No section pointed to §9. The file contradicted itself. The Thirteenth Principality was therefore not cross-referenced from any structural section. | Reference revision 2, which adds the pointer to §1 and §3 to §8. |
| 4 | The front page said "1 of 13" principalities had a definition recorded. | `F-002` states in its own header that it is "not a definition of the Thirteenth Principality". One provisional clarification is not a definition. The count contradicted the record it counted. | `README.md`, commit `ea41b7f`, which restores "0 of 13" and names the provisional clarification. |
| 5 | The reference said `NA-01` has "no subordinates". | The registry allows subordinate identifiers to be considered later. "No subordinates" reads as a permanent rule, not a present fact. | Reference revision 2, which states that none exists today and that later ones may be considered. |

**Not corrected, and recorded instead:** the pointer now appears in §1 as well as §3 to §8. §1 is a scope section, not a structural one, so the pointer there is broader than needed. It is harmless, and removing it would change nothing about the architecture.

| | |
| --- | --- |
| Discovered | By the audit of 12 December 2026, requested by Shane Marshall. |
| Status | Corrected. No conceptual content was added by any correction. |
