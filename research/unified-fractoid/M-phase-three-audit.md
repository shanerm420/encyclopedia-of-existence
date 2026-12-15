# M. Phase Three independent audit

| Field | Value |
| --- | --- |
| Deliverable | Independent review of the Phase Three record |
| Auditor | Read-only auditor agent, 13 December 2026 |
| Scope | Proofs, assumptions, mappings, classifications and counts |
| Status | AUDIT COMPLETE — fixes applied |
| Limit | The audit is independent of the author, but it is not a human peer review |

## 1. What was audited

The auditor read `K-phase-three.md`, `L-formal-proofs.md`, the three Phase Three data tables, the Phase Three lab and its results, and the older `I`, `J`, `G`, `A` and `README` records. It ran the checker and compared every headline count with the CSV files.

The audit did not test the science. It tested whether the record states the science, the model and the inference in the right places, and whether the numbers match the data.

## 2. Verdict

The mathematical core is sound. Forward invariance is the correct condition, the generative theorem is proved, the transfer theorem is proved with its qualification, and the negative external result is real.

The audit found 12 major and 7 minor findings. All 19 are fixed or explicitly dispositioned. Two headline tallies were wrong, one composition verdict contradicted the matrix, and several claims were broader than the evidence. The checker now guards every tally.

Phase Three is audit-clean after the fixes. Phase Four has not started.

## 3. The five owner questions

| Question | Verdict | What the audit found |
| --- | --- | --- |
| 1. Forward versus full invariance | **Pass after correction** | The theorem needs `P(x) implies P(Tx)`, not the biconditional. The proof, the corollaries and the counterexamples now use forward invariance. Full invariance is defined as stronger and is not required. The 4,096 checks are confirmation of the implementation, not the proof. |
| 2. Covering criterion for physical systems | **Partial** | The record does not claim that physical scale changes are coverings or fibrations. The crystal is an ideal lattice; defects are excluded. The graph covering is a graph-theoretic test, not a claim about the topology of space. The question stays open. |
| 3. Independence of the four strong matches | **No** | They are four examples, not four independent mechanisms. The lossless join and the modular program share the projection/interface mechanism. The crystal is a group action. The covering is a topological fibration. The record now says this. |
| 4. Certificate-transfer theorem | **Partial, now qualified** | Order refinement is sufficient for every rule set. It is necessary for every rule set only when the rule class is unrestricted. For one fixed rule set, 1,498 of 5,940 radical pairs transfer, so conservatism is not necessary. The record now says "guaranteed", not "exact". |
| 5. Six revised definitions | **Pass with drift** | No contradiction with Framework A, Framework B, `S-01`/`C-73`, or the canonical/historical matrix. A-12 was overbroad and A-13 was not applied in the transition table; both are fixed. `C-76` to `C-78` no longer claim `TESTED`. |

## 4. Findings and dispositions

### 4.1 Major

| Id | Location | Problem | Disposition |
| --- | --- | --- | --- |
| M1 | `L` C-7 | Stale counts: 19 of 19 and 4 of 19 | Fixed: 19 of 20 and 3 of 20 |
| M2 | `K` §3 | `G` tally said 11 pass, 6 partial, 3 fail | Fixed: 12 pass, 6 partial, 2 fail |
| M3 | `K` §5 | Interior law recorded `S*` pass, contrary to `V-05` | Fixed: `S*` fail |
| M4 | `K` §5 | `S*` verdicts for three composition laws were presented as measured | Fixed: the table states that the first three are inferred |
| M5 | `K` §7.4 | Transfer converse omitted the unrestricted-rule-class hypothesis | Fixed: hypothesis stated |
| M6 | `K` §7.4 | "The tower is finite exactly where..." contradicted the 1,498 transfers | Fixed: "guaranteed finite when order-refining; can also be finite without it" |
| M7 | `K` §9.3, §12 | "No physical case" ignored the ideal crystal | Fixed: "no physics-domain coarse-graining"; the crystal is named |
| M8 | `K` §3.1 | Called all four successes "interface" laws | Fixed: "composition or refinement law" |
| M9 | `K` §9.1, §12 | Called the three invariances independent without "in the model" | Fixed: "in the model" |
| M10 | `K` §4.1 | "Only the crystal has a free group action" ignored the covering space | Fixed: "among the twelve" |
| M11 | Three data tables | No six-class label | Fixed: `class` column added to all three |
| M12 | `C-76`–`C-78` | Status `TESTED` for a theorem, a method and a method | Fixed: `PROPOSED` |

### 4.2 Minor

| Id | Location | Problem | Disposition |
| --- | --- | --- | --- |
| m1 | `K` §4.2 | `001` used for cases with `G` partial | Fixed: "`S*` fail and `O` fail; `G` partial" |
| m2 | `L` §8 | "Checked exhaustively" implied proof | Fixed: "confirmed on 4,096 pairs" |
| m3 | `K` §6.3 | "Invariance on the domain" | Fixed: "Forward invariance on the domain" |
| m4 | `lab` fibration test | A spurious edge was not counted as a fibration failure | Fixed: edges with no coarse image now count |
| m5 | `lab` metric | `false_accepts_total` was the first-step count | Fixed: renamed `first_step_false_accepts_total` |
| m6 | `A-12` | "Every use" needed the refinement and the composition law; `S` needs only the refinement | Fixed: separate wording for `S`, `O` and `G` |
| m7 | `A-13` | Said "report both" while the transition table reports `S*` only | Fixed: "where both are measured" |

## 5. What the audit could not settle

- **Whether any physical coarse-graining is a fibration.** The crystal is a degenerate translation case. The general question stays open (`Q-33`).
- **Whether the four successes are independent in mechanism.** They are not; two share projection/interface. The record now states this, but it does not turn four examples into four witnesses.
- **Whether the external verdicts are correct.** The audit checked internal consistency, not the science. The verdicts are `OBSERVATION`, and another reviewer could grade a mapping differently.
- **Whether the covering criterion is the right criterion for physics.** It is a mathematical test. No physical case beyond the ideal crystal passes it.

## 6. Guards added to the checker

- Every tally in the external matrix and the transition table is asserted: pass, partial and fail for `S*`, `O` and `G`, and pass for `S_weak` and `S**`.
- All three data tables must carry a class label from the required six.
- The spurious-edge case must report one fibration failure.
- The forward/full distinction is asserted in `L`, `K` and `J`.
- The corrected `G` tally and the corrected transition counts in `L` are asserted.

## 7. Conclusion

The audit did not save the framework from a negative result. It made the negative result accurate. The strongest findings remain the limits: weak structural invariance is nearly vacuous, only four of twenty external examples and three of twenty transitions have the full profile under `S*`, polymerisation is `011`, and conservative transfer is sufficient but not necessary.

Phase Four should start from these limits. It should not start from the earlier `111` claims.
