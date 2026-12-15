# 02. Form and function specification

**Principle:** form is function and function is form. A form is correct when it performs the function it was
made for, and the function is only known through a form that performs it.

## 1. The loop

The owner's sequence, made operational:

| Step | Question | Evidence produced |
| --- | --- | --- |
| 1. Function | What must this do? | one sentence, testable |
| 2. Success | What counts as doing it? | acceptance criterion with a number or a named observation |
| 3. Form | What shape can do it? | the smallest candidate |
| 4. Implement | Build it | the artefact |
| 5. Test | Does it do it? | input, expected, actual |
| 6. Evidence | Can another person see it? | file, hash, timestamp |
| 7. Deficiency | Where does it fail? | the failing case, not the opinion |
| 8. Regenerate | Change the form, keep the working part | diff and reason |
| 9. Preserve | Do not break what passed | regression run |
| 10. Integrate | Does the whole still work? | integration check |
| 11. Verify | Can a stranger repeat it? | reproduction steps |
| 12. Complete or continue | Is the criterion met? | the completion state |

Steps 1–3 are design. 4–7 are engineering. 8–9 are regeneration. 10–12 are judgement. A project that skips
7 produces decoration; one that skips 9 produces regressions.

## 2. Seven completion states, never merged

| State | Meaning | Test |
| --- | --- | --- |
| **C1 Conceptual** | the function is stated and bounded | a stranger can say what it excludes |
| **C2 Implemented** | a form exists | it runs |
| **C3 Verified** | the form performs the function | tests pass, with inputs and outputs kept |
| **C4 Integrated** | it works with the rest | the whole system runs, not only the part |
| **C5 Independently reviewed** | someone else checked | a named reviewer signed |
| **C6 Educational** | a learner can use it at a stated level | fidelity test passed |
| **C7 Research-authorized** | an ethics body permits it | a written decision |

Current state of the reconstruction screens:

| Component | C1 | C2 | C3 | C4 | C5 | C6 | C7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Engine screen | yes | yes | yes (53 tests, browser) | yes (record, hash, copy) | **no** | **no** | **no** |
| Diamond screen | yes | yes | yes | yes | **no** | **no** | **no** |
| Session durability | yes | yes | yes (restore measured) | yes | **no** | n/a | **no** |
| Study pack | yes | yes | text checks only | partly | **no** | **no** | **no** |
| Architecture | partly | **no** | **no** | **no** | **no** | **no** | **no** |

The architecture has no C2: no form implements it. That is the largest single gap, and it is not a
documentation gap.

## 3. Acceptance criteria, written as tests

A criterion is usable only if it can fail. Examples now in force:

| Function | Criterion | Where |
| --- | --- | --- |
| A wrong prediction does not tell the learner they failed | the 0.625 path says "matched" | `screen-tests.js` |
| "Nothing survived" is accepted | `isNothing` accepts it, no length error | tests |
| A refresh does not destroy the session | fields and unlocked steps return | tests + browser |
| A 10,000-character paste does not freeze the screen | finish under 1 s | measured: 50 ms at 40,000 |
| The screen identifies its form | version and content hash in the record | tests |
| A break in the v3 contract is caught | 20 of 20 mutations fail the checker | `mutate_v3.py` |

## 4. What "done" means for this cycle

The cycle is done when:

1. Every required function has a criterion.
2. Every criterion is tested by something that can fail.
3. The tests are reproducible by a stranger.
4. The known limits are written where a user will see them.
5. No critical contradiction is hidden.

It is **not** done when the thirteen principalities are defined. That is research, and it is blocked on the
owner, not on engineering.

## 5. Stop rule

| Class | Items now |
| --- | --- |
| REQUIRED FOR SAFETY | ethics gates G1–G4; withdrawal recall; privacy wording |
| REQUIRED FOR INTEGRITY | N9 (fixed), N10 (fixed), D-17 science re-review |
| REQUIRED FOR VERIFICATION | one independent reviewer; second browser; screen reader |
| REQUIRED FOR RELEASE | N5 Route C loophole; two markers; 30 rubric cases |
| OPTIONAL | shared module for duplicated screen code (I-01); SCREEN_VERSION from a file hash |
| FUTURE RESEARCH | 12 principality definitions; 6 process names; 7 dimension names; 42 cells; geometry |
| OUT OF SCOPE | new screens, new looks, the 2:1 slope (UNRESOLVED) |

Do not start FUTURE RESEARCH to avoid the safety rows. That is the failure mode this table exists to prevent.
