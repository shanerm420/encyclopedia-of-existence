# Domain selection rule: review and redesign

Owner: domain-rule agent. Source of every quotation: `research/encyclopedia/miniature-01.md` at the current working tree.

## 1. The rule as written

`miniature-01.md:30`, verbatim:

> **The selection rule: each domain must share at least one mechanism with two others.** A domain that connects to nothing is a document, not a chapter.

The table it governs is `miniature-01.md:34–45`, twelve rows, each with a "shared mechanisms" cell.

## 2. Why the rule cannot fail

`miniature-01.md:34` gives `D01` this cell:

> Every other domain consumes or dissipates energy

Two readings follow, and both defeat the rule.

**Charitable reading.** "Energy" is a mechanism, and every row names energy. Therefore every domain shares a mechanism with `D01` and with every other energy-naming row. Each domain shares with eleven others. **12 of 12 pass, and every domain passes for the same reason.** A rule that no candidate can fail is not a selection rule; it is a description of the table.

**Strict reading.** A domain must name a mechanism shared with two *specific* other domains, and naming the hub counts once. Then a second, non-hub mechanism is required. Under this reading the rule does discriminate, and section 4 shows that nine domains fail it.

**The defect is that the text does not say which reading applies.** The rule reads as strict and operates as charitable. A reader cannot tell whether nine domains are broken or the rule is decorative.

**`D11` fails even the charitable reading.** Its cell — "Names for quantities must be stable to be useful" (`miniature-01.md:44`) — names no mechanism and no second domain. It is a norm, not a relation. `D12` names energy ("stored energy-saving procedure", line 45) but nothing else.

## 3. Two competing revised rules

### Rule A — peer network

> Each domain must name **at least two distinct mechanisms**. At most one may be energy. Each named mechanism must be shared with a **named other domain**, and the target must be given. A domain that names energy and nothing else fails.

- Accepts: a domain with one energy link and one lateral link.
- Rejects: a spoke. Every domain that only consumes energy fails.
- Cost: it commits the architecture to peers. If the intended structure is a hub, Rule A rejects a correct design.

### Rule B — declare the topology

> Each domain must record three things: (i) its **hub mechanism**, or `NONE`; (ii) every **lateral mechanism**, each with the domain it is shared with; (iii) the resulting **topology label**, one of `HUB-ONLY`, `LATERAL`, or `MIXED`. A claim of a lateral link that the cell does not name is a failure.

- Accepts: spokes, provided they are labelled spokes. A hub-and-spoke structure is legitimate if it is intentional and described.
- Rejects: an unearned claim of a relation. Naming the hub twice does not create a lateral link.
- Cost: it does not force interconnection, so it cannot by itself justify a domain. It governs description, not selection.

**Rule B is the one I recommend**, for the reason in section 6: the document already declares a hub, and the defect is that the rule describes something else.

## 4. Applying both rules to the twelve domains

Mechanism cells quoted from `miniature-01.md:34–45`. Class: `E` = energy (hub), `L` = lateral to a named or clearly implied other domain, `N` = norm, not a mechanism.

| Domain | Stated mechanism(s) | Class | Rule A | Rule B label |
| --- | --- | --- | --- | --- |
| `D01` | every other domain consumes or dissipates it | hub relation | **hub, exempt** | hub |
| `D02` | energy released or absorbed in every reaction | E | **FAIL** | HUB-ONLY |
| `D03` | metabolism is energy flow; evolution is information retention | E + L→`D04` | **PASS** | LATERAL |
| `D04` | measurement costs energy; signals carry information | E + L→`D05` (measurement) | **PASS** (weak) | LATERAL |
| `D05` | conservation laws are symmetries; counting underlies all measurement | E + L→`D04` | **PASS** (weak) | LATERAL |
| `D06` | the planet's energy budget sets the climate | E | **FAIL** | HUB-ONLY |
| `D07` | the body is an energy-budgeted system | E | **FAIL** | HUB-ONLY |
| `D08` | brains are the most energy-expensive tissue per gram | E | **FAIL** | HUB-ONLY |
| `D09` | energy surplus funds cities, armies and writing | E | **FAIL** | HUB-ONLY |
| `D10` | conversion efficiency is an engineering limit | E | **FAIL** | HUB-ONLY |
| `D11` | names for quantities must be stable to be useful | N | **FAIL** | HUB-ONLY, but names no hub either |
| `D12` | skill is stored energy-saving procedure | E | **FAIL** | HUB-ONLY |

**Rule A: 3 of 12 pass** (`D03`, `D04`, `D05`), and two of those only on a charitable reading of "measurement". **Nine fail.**

**Rule B: 12 of 12 are classifiable**, and the classification is the result: **nine `HUB-ONLY`, three `LATERAL`, one hub.**

`D11` is the outlier under both rules: it names neither energy nor another domain. It is a norm about naming, so it may not be a domain at all — that is a separate review's question and I do not resolve it here.

## 5. Two different failure questions

**A single domain fails** when one of these is true:

1. Its cell names no lateral mechanism and the architecture claims a peer network. Under Rule A this is the only test.
2. Its lateral mechanism names no target domain the reader can identify.
3. Its stated mechanism is a norm, not a relation (`D11`).

**The whole architecture fails** — a different question — when:

1. The document claims a peer network while six or more domains are hub-only. **Nine is more than six, so this condition is met today** (see section 6).
2. Two domains are the same subject under different names. Not tested in this review.
3. A domain has no mechanism under either reading. One candidate: `D11`.

**The domains can all be sound while the description is false.** That is the case today, and it is why the failure questions must be kept apart.

## 6. What the document actually says

Two sentences decide this.

`miniature-01.md:30` — "each domain must share at least one mechanism with **two others**". This describes peers.

`miniature-01.md:47` — "**Why energy is the first domain.** Every other domain has a physical cost, and that cost is energy. **It is the one subject that can be entered from any direction.**" This describes a hub, deliberately, and says why.

**The rule describes a peer network. The prose describes a hub. The table is a hub.** The structure is therefore a hub-and-spoke design whose selection rule belongs to a different design.

**The recommendation follows from that, not from a preference for networks.** Adopt Rule B. It makes the existing intent explicit and testable, it requires no domain to be abandoned, and it converts the defect from "nine domains are broken" into "the rule was describing the wrong topology".

**What Rule B would change in practice.** Each row gains a topology label. Nine rows become `HUB-ONLY`. The prose at line 30 is rewritten to say that the domains are spokes, and that a spoke may be legitimate without lateral links. **A hub that is declared is a defensible architecture; a hub that is called a peer network is a false claim.**

## 7. Limits of this review

- I did not decide whether `D11` and `D12` are domains, methods, or norms. That question belongs to the adversarial review.
- The `L` marks on `D04` and `D05` are judgement calls about whether "measurement" is a link to a domain or a word in a sentence. I marked them weak rather than suppressing the doubt.
- I did not test for two domains being the same subject under different names. That test needs a definition of subject identity this review does not supply.
- The nine-row hub count is a count of stated cells, not a claim that the domains have no real relations. They may. **The document does not state them, and a rule cannot enforce what is not written.**
