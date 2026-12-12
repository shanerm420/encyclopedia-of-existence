# Numbers in the corpus — a dependency map

**Status:** `MAPPED — NOT APPROVED`. Built from the five committed corpus files only.
**Method:** search for 6, 7, 12, 13, 42, 91, 365, the seven foundations, the seven-stage cycle,
`thirteen`, `pronic`, `figurate`; then read every match in context.
**Claim:** nothing here is a new finding about numbers. It records where numbers already appear
in the Encyclopedia, and where they do not.

---

## 0. The headline, stated first

**The seven foundations are absent from the corpus.** The words *Subjectivity*, *Objectivity*,
*Inside*, *Outside*, *Potentiality* and *Actuality* appear **zero times** across all five files.
The word *Time* appears only in ordinary prose and in a physics context (a symmetry of time,
`R04`), never as one of seven foundations.

**There are two different sevens in this project, and they must not be conflated.**

| The seven | Where it lives | What its rows are |
| --- | --- | --- |
| Seven foundations | **Not in the corpus** | Subjectivity, Objectivity, Inside, Outside, Potentiality, Actuality, Time |
| Seven-row framework table | `miniature-01.md:250–262` | Relation as Unit; Continuity; Information as an Agent of Transformation; Unintentional Consequences; The Thirteenth Principality; Fractoid/Fulcrumoid; Universal Frequency |

The corpus's seven is a list of **framework concepts tested against `D01`**. It is not the
foundations list. Three of the seven are refused (`miniature-01.md:262`). Anyone reading
"seven" in the corpus and assuming it means the seven foundations would be wrong.

**The numerical architecture — `13 = 6 + 7`, `42 = 6 × 7`, `91 = 7 × 13`, `365 = 4 × 91 + 1`,
the seven-stage cycle — has no corpus coverage at all**, with one fragment: the row
`| 42 = pronic(6) | index 6 | 6 × 7 = 42 | Match |` at `audit-01.md:46`.
---

## 1. Dependency map

Class: **COVERED** = a claim ID in the register governs it.
**UNCOVERED** = the number appears, no claim governs it.
**ABSENT** = the structure does not appear in the corpus.

| Item | Where it appears | Claim ID | Class |
| --- | --- | --- | --- |
| `6 × 7 = 42`, pronic index 6 | `audit-01.md:46` | **none** | **UNCOVERED** |
| `12` as domain count | `miniature-01.md:6,18,20,21,271`; `miniature-02.md:5,6,315,323`; `case-study-01:182` | none | UNCOVERED |
| `12` as relationship count per installment | `miniature-02.md:5,331` | none | UNCOVERED |
| `12` as water ratio | `case-study-01:15,75`; `claim-register.md:80` (`C-DATA-002`) | `C-DATA-002` | **COVERED — and `WITHDRAWN`** |
| `13` as gas-volume shift, 13% | `miniature-01.md:139` | none | UNCOVERED |
| `13` as "Thirteenth Principality" | `miniature-01.md:258` | none | UNCOVERED — present only as a refusal |
| `13 = 6 + 7` | nowhere | — | **ABSENT** |
| `91 = 7 × 13` | nowhere | — | **ABSENT** |
| `365 = 4 × 91 + 1` | nowhere | — | **ABSENT** |
| Seven foundations | nowhere | — | **ABSENT** |
| Seven-stage cycle (Geometry → … → Time → Geometry) | nowhere | — | **ABSENT** |
| Thirteen-book structure | nowhere | — | **ABSENT** |
| `7` as status vocabulary size | `claim-register.md:145` | none | UNCOVERED (historical: revision 1) |
| `7` as claims inspected | `audit-01.md:137`; `miniature-02.md:311` | none | UNCOVERED |
| `7` as chapter sections (`D01`, `D02`) | `miniature-02.md:311–312` | none | UNCOVERED |
| `7` as framework rows | `miniature-01.md:250–262` | none | UNCOVERED |
| `6` as chapter sections (`D03`) | `miniature-02.md:313` | none | UNCOVERED |
| `6` as relationships dispositioned | `audit-01.md:137` | none | UNCOVERED |

**Counts:** 18 rows mapped. **1 COVERED** (and it is `WITHDRAWN`). **11 UNCOVERED.** **6 ABSENT.**

Of the seven proposed architectural structures — seven foundations, `13 = 6 + 7`, `42`, `91`,
`365`, the seven-stage cycle, the thirteen books — **six are entirely absent** and **one (`42`)
present as a single uncovered audit row. None is covered by a claim.**

---

## 2. The one fragment that does exist, and what it is

`audit-01.md:46` sits in a recalculation table:

```
| 42 = pronic(6) | index 6 | `6 × 7 = 42` | **Match** |
```

Read plainly: the audit checked one arithmetic identity. `6 × 7` is `42`; a pronic number is
`n(n+1)`, so 42 is pronic with index 6. That is true by arithmetic.

**It is not evidence for any architecture.** It is a single correct multiplication, recorded
because an earlier draft had denied that 42 has a regular figurate reading. The register holds
no claim for it, and the audit attaches no interpretation to it.

---

## 3. A live defect found by this mapping

The checker cites a claim that does not exist.

```
scripts/consistency_check.py:45
    (r"no regular figurate reading", "C-MATH-001",
     "superseded: 42 is pronic, 6 x 7"),
```

`C-MATH-001` appears **nowhere in `claim-register.md`**. The register defines only
`C-ENERGY-001..010`, `C-CHEM-001..004`, `C-DATA-001..004`, `C-REL-014/023/024/026`,
`C-REC-001/002`. There is no mathematics claim series at all.

So a forbidden-value rule names an authority that was never created. The checker does not
validate that field, so it passes silently. **This is the same class of defect as a chapter
citing a deleted claim, and it sits inside the tool that detects such things.**

I did not fix it. The register is not mine to edit, and adding `C-MATH-001` would be inventing
an identifier.

---

## 4. Refusals already recorded, which constrain the architecture work

These are in the corpus and must not be quietly reversed by new numerical material.

| Refusal | Where | Wording |
| --- | --- | --- |
| The Thirteenth Principality | `miniature-01.md:258` | "**No.** This domain supplies no evidence for or against it" — **Refused. No link invented** |
| Fractoid / Fulcrumoid | `miniature-01.md:259` | "**Cannot be assessed.** Their definitions are not located" — refused, see `V-04` |
| Universal Frequency | `miniature-01.md:260` | "**No.** Frequency is measurable; no framework role is established here" |
| The framework being validated by `D01` | `miniature-01.md:273` | "**False. Three concepts are refused**" |

**Note the tension, not the resolution:** a thirteen-part structure is exactly the kind of claim
the corpus has already refused to connect to a domain. Any new proposal that thirteen is a
structural number must address that refusal head-on, or it contradicts committed text.

---

## 5. What a number change would break

The Story and Game layers are keyed to chapter sections, not to numbers.

| Artifact | Keyed to | Effect if a number claim changed |
| --- | --- | --- |
| Episode 01 | `D01` §3.3, the hum (`miniature-01.md:173–211`) | Text is qualitative; no number to change |
| Episode 02 | the wall between match and sugar (`miniature-02.md:180–216`) | Qualitative |
| Episode 03 | the margin note and the copy (`miniature-02.md:218–252`) | Qualitative |
| Game 01 (spec) | `D01` §3.3 principle 3; episode 01's hum (`audit-01.md:93`) | **Two reservoirs and absolute temperatures** — a temperature change would break it |
| Game 02 (spec) | `D02` §1.3 principle 4; episode 02's wall (`miniature-02.md:269`) | Linked to a principle, not a figure |
| Game 03 (spec) | `D03` §2.3 principles 4 and 5 (`miniature-02.md:288`) | Same |
| Game 04 (spec) | `case-study-01:139–155`; links `D01` §3.3 and this file §§2–6 | **Six weighted dimensions** — a metric change would break it |

**Games 01 and 04 are the fragile ones.** Both carry numeric structure — reservoir temperatures,
weighted dimensions — so a change to `C-ENERGY-006` or to the data-centre metrics forces a
revalidation, not a rewrite of prose. Episodes carry no figures and survive number changes.

---

## 6. The three biggest gaps

1. **The seven foundations have no home.** Not in a chapter, not in a claim, not in a
   framework table. The only seven-row table in the corpus is a different seven. **The
   foundations cannot be checked against anything, because nothing in the corpus mentions them.**
2. **`13`, `91` and `365` do not appear at all.** There is no chapter in which a claim about
   them could even be *wrong*. Their status is not "unverified" — it is **unwritten**.
3. **There is no mathematics claim series.** Domains have `C-ENERGY`, `C-CHEM`, `C-DATA`,
   `C-REL`; mathematics has none, yet the checker already cites `C-MATH-001`. **Any numerical
   architecture must create that series before it can be verified**, which is a register
   decision, not a chapter decision.

---

## 7. Where a chapter and the register disagree

| Location | Disagreement | Severity |
| --- | --- | --- |
| `scripts/consistency_check.py:45` | Cites `C-MATH-001`, absent from the register | **Real.** A tool asserts an authority that does not exist |
| `miniature-02.md:311` | "7 claims" inspected for `D01` | Not a disagreement; matches `audit-01.md:137` |
| `sources-02-03.md:57` | "`D01` about 40 claims identified, 7 inspected, 18%" | **Consistent** with the above |
| `case-study-01:75` | 12:1 water ratio labelled `UNRESOLVED COMPARISON` | **Consistent** with `C-DATA-002` `WITHDRAWN` |
| `miniature-01.md:98` | Photosynthesis ceiling and achieved values in one cell | **Already dispositioned** as defect 2 in `claim-register.md:119` |

**No chapter states a number that contradicts the register.** The one real defect is in the
tooling, not the prose.

---

## 8. What this map does not claim

- It does not claim the numerical relationships are meaningful. **It records that they are
  absent from the corpus**, which is a fact about the corpus, not about the numbers.
- It does not compute `91`, `365` or the seven-stage cycle, and offers no opinion on them.
- It does not treat "12 domains" as evidence for anything. Twelve is the project's own chosen
  count (`miniature-01.md:28`), and a count of one's own artifacts is not a pattern in nature.
- It does not add, rename or reclassify any claim. The register is unchanged by this file.

**One consequence worth stating plainly:** if the numerical architecture is to enter the
Encyclopedia, it must enter as a **hypothesis with its own claim series and its own counterexample
search**. On the present corpus it would be the least supported material in the project — less
supported than the 36-ATP figure that was just withdrawn, because that figure at least had a
source.
