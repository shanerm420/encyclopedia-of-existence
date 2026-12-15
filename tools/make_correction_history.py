#!/usr/bin/env python3
"""Build correction-history.md from the pristine baseline (2d8bca8)."""
import os

BASE = "/tmp/base/research/encyclopedia"
OUT = "research/architecture/correction-history.md"

# (file, phrase, occurrence_index, corrected, reason, revision)
ITEMS = [
    ("audit-01.md", "factor of two", 0,
     "the superseded two-fold phrasing, retained as the defect under audit",
     "superseded by C-ENERGY-005: 1.92 C3 and 1.62 C4", "revision 3"),
    ("audit-01.md", "factor of two", 1,
     "the superseded two-fold phrasing",
     "superseded by C-ENERGY-005: 1.92 C3 and 1.62 C4", "revision 3"),
    ("audit-01.md", "\u590d\u6742", 0,
     "U+590D U+6742",
     "accidental CJK characters outside a revision note", "revision 3"),
    ("miniature-01.md", "no one has measured it directly", 0,
     "limited to the literature inspected",
     "universal negative not supported by the sources opened", "revision 4"),
    ("miniature-01.md", "quoted everywhere", 0,
     "withdrawn",
     "no corpus and no frequency analysis exists", "revision 4"),
    ("miniature-02.md", "factor of two", 0,
     "1.92 for C3 and 1.62 for C4",
     "arithmetic on C-ENERGY-003 and C-ENERGY-004", "revision 4"),
    ("miniature-02.md", "[a threshold]", 0,
     "quoted with its value: above 6 GPa at room temperature",
     "hollow quotation replaced by the actual figure", "revision 3"),
    ("miniature-02.md", "breaking a network of strong bonds", 0,
     "nucleation and interface migration, arrested by low atomic mobility",
     "not the mechanism; see C-CHEM-003", "revision 3"),
    ("miniature-02.md", "Established by mechanism; the analogy is a trap", 0,
     "stoichiometry VERIFIED; the analogy is not established",
     "self-contradictory status", "revision 3"),
    ("sources-02-03.md", "[a threshold]", 0,
     "quoted with its value: above 6 GPa at room temperature",
     "hollow quotation replaced by the actual figure", "revision 2"),
    ("miniature-01.md", "A steam plant at 600 K exhausting at 300 K", 0,
     "illustrative 800 K and 300 K pair, ceiling 62.5%, with 37% shown as "
     "25.5 points below it and as fleet-wide",
     "the 600 K example read as plant data; the illustrative framing was missing",
     "revision 5"),
    ("miniature-02.md", "The body turns over about 60 kg of ATP a day", 0,
     "about 48 to 53 kg, with the 36-ATP basis recorded as withdrawn",
     "the 36 ATP per glucose assumption was outdated", "revision 3"),
]


def cell(text, i):
    if "|" in text:
        a = text.rfind("|", 0, i)
        b = text.find("|", i)
        if a != -1 and b != -1:
            return text[a + 1:b].strip()
    a = max(text.rfind(". ", 0, i), text.rfind("\n", 0, i))
    b = text.find(". ", i)
    start = a + 1 if a != -1 else 0
    end = b + 1 if b != -1 else len(text)
    return text[start:end].strip()


def main():
    rows = []
    for n, (f, phrase, occ, corr, reason, rev) in enumerate(ITEMS, 1):
        text = open(os.path.join(BASE, f), encoding="utf-8").read()
        idx = -1
        for _ in range(occ + 1):
            idx = text.find(phrase, idx + 1)
            if idx == -1:
                raise SystemExit(f"missing {phrase!r} #{occ} in {f}")
        rows.append((n, f, text.count("\n", 0, idx) + 1, cell(text, idx),
                     corr, reason, rev))

    def esc(s):
        return s.replace("|", "\\|")
    out = ["# Correction history", "",
           "Append-only record of wording removed from active text.", "",
           "**Rule.** A correction may change active text. The original wording must "
           "survive here, verbatim, with its location and reason. A later correction "
           "adds a new row; it never rewrites an earlier one.", "",
           "**Why this file exists.** `audit-01.md` now reads \"the superseded "
           "two-fold phrasing, retained here as the defect under audit\". That names "
           "the defect but no longer quotes it. The quotation lives here.", "",
           "| ID | Original wording (verbatim) | Corrected wording | Reason | File | "
           "Baseline line | Revision |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for n, f, line, orig, corr, reason, rev in rows:
        quoted = '"' + orig.replace('"', "'").replace("|", "\\|") + '"'
        out.append(f"| `CH-{n:03}` | {quoted} | {esc(corr)} | {esc(reason)} | "
                   f"`{f}` | {line} | {rev} |")
    out += ["", "## Provenance", "",
            "Every original string above was extracted by script from the committed "
            "baseline `2d8bca8`, not from memory and not from the corrected files. "
            "Line numbers are baseline line numbers.", "",
            f"Records: **{len(rows)}**.", ""]
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("records:", len(rows))


if __name__ == "__main__":
    main()
