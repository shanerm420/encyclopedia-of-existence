# Diamond scenario — independent science review

Reviewer did not write the screen. Scope: chemistry only. The corpus was read at
`miniature-02.md` §1.6, `sources-02-03.md` lines 44–51, and `claim-register.md`
lines 70–72. **No external source was opened for this review.** Every judgement below is
against the corpus records, which are themselves at abstract level for two of the three
claims.

## Verdict

**SOUND WITH CHANGES.**

The screen's four factual statements are all supported. The load-bearing defect is not an
error — it is an **omission**: the screen never states the mechanism, and the mechanical
checks cannot detect a learner who answers "diamond atoms cannot move". That is precisely
the failure the user asked to prevent, and the screen currently neither prevents it nor
detects it.

## Statement-by-statement check

| Screen text | Line | Register | Verdict |
| --- | --- | --- | --- |
| "At room temperature and ordinary pressure, a diamond sits in a drawer." | 46 | `C-CHEM-001` | **Supported** |
| "One of the two forms of carbon is thermodynamically stable there and the other is not." | 47 | `C-CHEM-001` | **Supported**, scoped to "there" |
| "Graphite is the thermodynamically stable form of carbon at ordinary pressure. Diamond is metastable: its free energy is higher." | 189–190 | `C-CHEM-001` | **Supported**; matches IUPAC wording as quoted in the corpus |
| "A diamond in a drawer does not turn into graphite on any human timescale." | 192 | `C-CHEM-003` mechanism; rate marked `NOT ESTABLISHED` in the corpus | **Supported as a persistence statement.** It asserts no rate, which is correct |
| "The two forms are close in energy, roughly 2 kJ/mol" | 192 | `C-CHEM-002` — `QUOTED` | **Supported but under-caveated; see §3** |
| The mechanism — nucleation, interface migration, low atomic mobility | absent | `C-CHEM-003` — `CONTESTED` | **Absent. Not wrong; missing** |

Nothing on the screen contradicts the corpus. Nothing overstates the mechanism, because the
mechanism is not stated at all.

## 1. Is the mechanism wording accurate?

**There is no mechanism wording.** A search of the file for `nucleation`, `interface`,
`rare start` and `slow atom` returns zero hits in learner-visible text. The only mechanism
sentence in the scenario is in the *result placeholder* for the learner's own answer
("the diamond persists because …"), which is the learner's space, not the screen's.

This matters in three ways.

**First, the user's caution is not met, because there is nothing to meet it with.** The
screen reveals two facts and a number. It never says that the rearrangement must nucleate
and then advance an interface through the crystal, and that low atomic mobility arrests it.
A learner who writes "the atoms cannot move" has produced the forbidden reduction, and the
screen gives them no material with which to do better.

**Second, the checks cannot catch it.** All six mechanical checks are length, overlap and
category tests. "The atoms in diamond are locked in place and cannot move" passes every one.
The screen therefore cannot distinguish the correct mechanism from the reduction the corpus
explicitly corrected in revision 2.

**Third, this is the same defect class as the earlier bulk-bond-breaking error**, one level
up: not a wrong mechanism, but an absent one, which lets the wrong one through unopposed.

## 2. Does the screen overstate the mechanism?

**No**, because it states none. It also correctly avoids asserting a rate: "does not turn
into graphite on any human timescale" is a persistence claim, and the corpus marks the rate
itself `NOT ESTABLISHED`. A screen that said "converts extremely slowly" would be asserting
a rate the corpus does not support. **This screen is safer than the source chapter on that
point**, and the difference should be preserved deliberately rather than by accident.

## 3. Is "roughly 2 kJ/mol" honest in a learner screen?

**Partly.** Three things are right: the word "roughly", the register's `QUOTED` status, and
the corpus's own reason for giving the figure at all — that "metastable" alone wrongly
suggests a large penalty.

One thing is missing. `miniature-02.md` §1.7 says a reader "should not treat any single
number as settled", and the register scopes the value to "source-to-source variation". The
screen presents the number with no such qualification. A learner will remember 2 kJ/mol;
they will not remember that it is contested.

**This is a small fix with real weight**, because the number is doing pedagogical work: it
is the evidence that diamond is *near* stable and *far* from converting.

## 4. Pedagogical traps

| Trap | Status | Why |
| --- | --- | --- |
| Learner concludes diamond will "eventually" become graphite | **Blocked.** "on any human timescale" is explicit | Good |
| Learner concludes diamond is "not really carbon" | **Blocked.** "the two forms of carbon" | Good |
| Learner concludes diamond is never stable anywhere | **Open.** The screen never mentions 6 GPa | **Add the pressure boundary** |
| Learner reduces the mechanism to "atoms cannot move" | **Open, and undetected** | **Add the mechanism** |
| Learner thinks persistence proves stability | **Blocked by the prompt**, which asks for both facts | Good |

The pressure omission is worth naming precisely. The IUPAC sentence the corpus already
holds is that diamond is "thermodynamically stable at pressures **above 6 GPa**". The screen
mentions only ordinary pressure. A learner leaving with "diamond is the unstable form" has
learned half the fact and will meet the other half later as a contradiction.

## 5. Three changes

**Change 1 — state the mechanism in the reveal.** This is the change that matters.

Old (after line 190):

```
ordinary pressure. Diamond is metastable: its free energy is higher.</p>
```

New:

```
ordinary pressure. Diamond is metastable: its free energy is higher.</p>
<p><strong>Why it stays.</strong> Converting would have to start in a small region and then
move a boundary through the crystal, atom by atom. At room temperature the atoms move far
too slowly for that to happen on any human timescale. <strong>The barrier is about the
starting and the moving, not about diamond being hard to break.</strong></p>
```

Reason: without it the required answer cannot be given, and "atoms cannot move" is
unopposed. The wording follows `C-CHEM-003` exactly: nucleation, interface migration, low
atomic mobility. It claims no rate.

**Change 2 — qualify the 2 kJ/mol.**

Old (line 192): `"The two forms are close in energy, roughly 2 kJ/mol, and the diamond "`

New: `"The two forms are close in energy, roughly 2 kJ/mol in the commonly cited figures, " +
"and the diamond "`

Plus one clause: `"The exact figure varies between sources, so treat it as approximate, " +
"not settled."`

Reason: the corpus says a reader should not treat any single number as settled, and the
register marks the value `QUOTED`.

**Change 3 — give the pressure boundary.**

Old (line 189): `"Graphite is the thermodynamically stable form of carbon at ordinary pressure."`

New: `"Graphite is the thermodynamically stable form of carbon at ordinary pressure. " +
"(Diamond is the stable form above about 6 GPa, which is why it forms deep underground.)"`

Reason: prevents half a fact, and the 6 GPa figure is already verified in the corpus from
IUPAC Gold Book `D01671`.

## 6. One check I recommend adding, and its limit

Change 1 does not stop a learner from ignoring the mechanism. No length or overlap test can.
The cheapest honest addition is a **required seven-word mechanism clause** the learner must
copy-and-complete — "the rearrangement starts … and moves …" — and a mark that flags a
revised explanation containing no reference to a start or a boundary.

**I recommend against an automatic keyword pass/fail.** It would encode a preferred answer,
which the project has ruled out. The correct place for this judgement is the marker, reading
two explanations side by side.

## 7. What this review cannot claim

- I opened **no** external source. IUPAC `D01671` and White 2021 are taken from the corpus
  quotation, not inspected.
- `C-CHEM-002` is `QUOTED` from an abstract, and `C-CHEM-003` is `CONTESTED`. A screen built
  on contested mechanism wording should carry that status somewhere visible to an editor,
  even if not to a learner.
- I did not assess the interface, the usability, or the six-step mechanic. Those belong to
  the other reviewers.

**Bottom line:** the science shown is right. The science required is missing. Adding the
mechanism and the pressure boundary makes the scenario teach the correction it was built
from, rather than assuming the learner already knows it.
