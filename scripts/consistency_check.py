#!/usr/bin/env python3
"""Consistency test for the Encyclopedia corpus.

Three classes of check, in the order the sprint requires:

  SYNTACTIC      every claim row parses, has one status, is unique,
                 and every chapter citation resolves to a declared claim
  COMPUTATIONAL  the published calculations reproduce
  STRUCTURAL     tables, accidental characters, forbidden stale values

Fails CLOSED: if the register cannot be parsed, or any claim-looking row
yields no recognised status, the run is an error, not a pass.

Usage:  python3 scripts/consistency_check.py [--dir DIR] [--quiet]
Exit:   0 clean, 1 findings, 2 cannot establish coverage
"""
import argparse
import os
import re
import sys

SUPPORTED_SCHEMA = 1
SCHEMA_RE = re.compile(r"^\|\s*Schema\s*\|\s*(\d+)\s*\|", re.M)

STATUSES = {"VERIFIED", "QUOTED", "ESTIMATE", "CONTESTED",
            "SUPERSEDED", "WITHDRAWN", "UNRESOLVED", "ANALYTIC"}
STATUS_HEAD = re.compile("^(VERIFIED|QUOTED|ESTIMATE|CONTESTED|SUPERSEDED|"
                        "WITHDRAWN|UNRESOLVED|ANALYTIC)\\b")

FORBIDDEN = [
    (r"factor of two", "C-ENERGY-005",
     "superseded: 1.92 (C3) and 1.62 (C4)"),
    (r"0\.117 to 0\.129", "C-ENERGY-002",
     "superseded per-litre range: 0.109 to 0.121"),
    (r"no one has measured it directly", "C-ENERGY-002",
     "universal negative: limit it to the literature inspected"),
    (r"quoted everywhere", "C-ENERGY-002",
     "unevidenced frequency claim: withdrawn"),
    (r"\[a threshold\]", "C-CHEM-001",
     "hollow quotation: paraphrase or supply the value"),
    (r"breaking a network of strong bonds", "C-CHEM-003",
     "not the mechanism: nucleation and interface migration"),
    (r"Established by mechanism; the analogy is a trap", "C-REL-023",
     "self-contradictory status"),
    (r"no regular figurate reading", "C-MATH-001",
     "superseded: 42 is pronic, 6 x 7"),
]

EXEMPT = re.compile(r"revision|superseded|withdraw|retract|correction|"
                    r"stale|previous|earlier|used to say|quoted as the defect",
                    re.I)
ID_RE = re.compile(r"^`?(C-[A-Z]+-\d{3})`?$")
CITE_RE = re.compile(r"`(C-[A-Z]+-\d{3})`")
BAD_CHARS = {"\u200b": "zero-width space", "\u00ad": "soft hyphen",
             "\u00a0": "non-breaking space"}

RECORD_START = "CORRECTION_RECORD"
RECORD_END = "END_CORRECTION_RECORD"
RECORD_REQUIRED = ("ID", "STATUS", "OLD_VALUE", "REASON", "CORRECTED_CLAIMS")
RECORD_STATUSES = ("WITHDRAWN", "RETRACTED")


def scan_records(lines, claims):
    """Return (spans, errors). A span is exempt from the forbidden-value scan.

    A record is valid only if it is complete, has a retraction status, and every
    id in CORRECTED_CLAIMS resolves to a live claim in the register.
    """
    spans, errors, i = [], [], 0
    while i < len(lines):
        if lines[i].strip() != RECORD_START:
            i += 1
            continue
        start = i
        end = None
        for k in range(i + 1, len(lines)):
            if lines[k].strip() == RECORD_END:
                end = k
                break
        where = f"{start + 1} CORRECTION_RECORD"
        if end is None:
            # No terminator: the record is malformed, so it gets no exemption.
            errors.append(f"{where} has no {RECORD_END} terminator")
            i = start + 1
            continue
        fields = {}
        for line in lines[start + 1:end]:
            line = line.strip()
            if ":" in line:
                key, val = line.split(":", 1)
                fields[key.strip()] = val.strip()
        before = len(errors)
        missing = [f for f in RECORD_REQUIRED if not fields.get(f)]
        if missing:
            errors.append(f"{where} is incomplete: missing {', '.join(missing)}")
        if fields.get("STATUS") and fields["STATUS"] not in RECORD_STATUSES:
            errors.append(f"{where} status {fields['STATUS']} is not a retraction")
        if not missing:
            ids = [x.strip().strip("`") for x in fields["CORRECTED_CLAIMS"].split(",")]
            ids = [x for x in ids if x]
            if not ids:
                errors.append(f"{where} lists no corrected claim")
            if len(ids) != len(set(ids)):
                errors.append(f"{where} repeats a corrected claim id")
            for cid in ids:
                if claims and cid not in claims:
                    errors.append(f"{where} names unknown claim {cid}")
                elif claims and claims.get(cid) == "WITHDRAWN":
                    errors.append(f"{where} points at withdrawn claim {cid}")
        if len(errors) == before:
            spans.append((start, end))
        i = end + 1
    return spans, errors


def cells(line):
    """Split a markdown table row on unescaped pipes, strip, drop empties."""
    probe = re.sub(r"\\\|", "\x00", line.strip())
    parts = [p.replace("\x00", "\\|").strip() for p in probe.split("|")]
    return [p for p in parts if p != ""]


def clean(cell):
    return cell.replace("`", "").replace("*", "").strip()


def parse_register(text):
    """Return (claims, errors). claims: id -> status. Fails closed."""
    claims, errors = {}, []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip().startswith("|"):
            continue
        row = cells(line)
        if not row:
            continue
        first = clean(row[0])
        if not ID_RE.match("`" + first + "`"):
            continue
        cid = first if first.startswith("C-") else None
        if cid is None:
            continue
        found = []
        for c in row[1:]:
            m = STATUS_HEAD.match(clean(c))
            if m:
                found.append(m.group(1))
        found = list(dict.fromkeys(found))
        if len(found) != 1:
            errors.append(f"register:{n} {cid} has {len(found)} status cells "
                          f"({found or 'none'}) — cannot establish status")
            continue
        if cid in claims and claims[cid] != found[0]:
            errors.append(f"register:{n} {cid} is both {claims[cid]} and {found[0]}")
        claims[cid] = found[0]
    return claims, errors


def check_calculations():
    """COMPUTATIONAL: regenerate published numbers."""
    out = []
    M, PER_L, O2 = 507.18, 134.4, 438.0
    for n, want_per, want_kg in [(29, 0.1094, 47.9), (30, 0.1132, 49.6),
                                 (31, 0.1170, 51.2), (32, 0.1208, 52.9),
                                 (36, 0.1359, 59.5)]:
        per = n * M / PER_L / 1000.0
        kg = per * O2
        if abs(per - want_per) > 0.0002:
            out.append(f"C-REC-001 {n} ATP: per-litre {per:.4f} != {want_per}")
        if abs(kg - want_kg) > 0.15:
            out.append(f"C-REC-001 {n} ATP: mass {kg:.1f} != {want_kg}")
    for c, a, want in [(4.6, 2.4, 1.92), (6.0, 3.7, 1.62)]:
        got = round(c / a, 2)
        if got != want:
            out.append(f"C-REC-002 {c}/{a} = {got} != {want}")
    return out


def check_corpus(root, claims):
    findings, files = [], []
    corpus = os.path.join(root, "research", "encyclopedia")
    for base, _, names in os.walk(corpus):
        for n in sorted(names):
            if n.endswith(".md"):
                files.append(os.path.join(base, n))
    for f in files:
        rel = os.path.relpath(f, root)
        is_register = os.path.basename(f) == "claim-register.md"
        cols = None
        with open(f, encoding="utf-8") as fh:
            raw = fh.read().splitlines()
        spans, rec_errors = scan_records(raw, claims)
        for e in rec_errors:
            findings.append(f"{rel}:{e}")
        exempt_lines = set()
        for s, e in spans:
            exempt_lines.update(range(s + 1, e + 2))
        with open(f, encoding="utf-8") as fh:
            for i, line in enumerate(fh.read().splitlines(), 1):
                s = line.strip()
                exempt = bool(EXEMPT.search(line))
                if not is_register and not exempt and i not in exempt_lines:
                    for pat, cid, why in FORBIDDEN:
                        if re.search(pat, line):
                            findings.append(
                                f"{rel}:{i} [{cid}] forbidden /{pat}/ — {why}")
                for ch, name in BAD_CHARS.items():
                    if ch in line and not exempt:
                        findings.append(f"{rel}:{i} accidental {name}")
                if any("\u4e00" <= c <= "\u9fff" for c in line) and not exempt:
                    findings.append(f"{rel}:{i} CJK outside a revision note")
                if not is_register:
                    for cid in CITE_RE.findall(line):
                        if claims and cid not in claims:
                            findings.append(f"{rel}:{i} unknown claim id {cid}")
                if s.startswith("|"):
                    n = re.sub(r"\\\|", "", s).count("|")
                    if cols is None:
                        cols = n
                    elif n != cols:
                        findings.append(f"{rel}:{i} table columns {n} != {cols}")
                else:
                    cols = None
    return files, findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=".")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    root = args.dir

    reg_path = os.path.join(root, "research", "encyclopedia", "claim-register.md")
    if not os.path.isfile(reg_path):
        print("ERROR cannot establish coverage: claim-register.md not found")
        return 2
    with open(reg_path, encoding="utf-8") as fh:
        reg_text = fh.read()

    found_schema = SCHEMA_RE.search(reg_text)
    if not found_schema:
        print("ERROR register declares no schema version")
        print("FAIL CLOSED — cannot interpret an unversioned register")
        return 2
    schema = int(found_schema.group(1))
    if schema != SUPPORTED_SCHEMA:
        print(f"ERROR register schema {schema}; this checker speaks "
              f"{SUPPORTED_SCHEMA}")
        print("FAIL CLOSED — refusing to interpret an unfamiliar schema")
        return 2

    claims, parse_errors = parse_register(reg_text)

    files, findings = check_corpus(root, claims)
    calc = check_calculations()

    print(f"scanned {len(files)} files")
    print(f"parsed {len(claims)} claims with status")
    if parse_errors:
        for e in parse_errors:
            print("ERROR " + e)
        print("\nFAIL CLOSED — coverage not established")
        return 2
    if not claims:
        print("ERROR no claim rows parsed from the register")
        print("FAIL CLOSED — coverage not established")
        return 2

    if not args.quiet:
        by_status = {}
        for cid, st in sorted(claims.items()):
            by_status.setdefault(st, []).append(cid)
        for st in sorted(by_status):
            print(f"  {st:11} {len(by_status[st]):2}  {' '.join(by_status[st])}")

    if not findings and not calc:
        print("PASS — no findings")
        return 0
    for f in findings + calc:
        print("FAIL " + f)
    record = [f for f in findings if "CORRECTION_RECORD" in f]
    calc_f = [f for f in calc if "C-REC" in f]
    forbidden = [f for f in findings
                 if "forbidden" in f and f not in record]
    rest = [f for f in findings
            if f not in record and f not in forbidden]
    print("\n--- by class (reported separately, never merged)")
    print(f"correction-record validity : {len(record)} problem(s)")
    print(f"register validity          : 0 problem(s) — parsed {len(claims)} claims")
    print(f"forbidden active claims    : {len(forbidden)} problem(s)")
    print(f"calculation reproduction   : {len(calc_f)} problem(s)")
    print(f"other corpus findings      : {len(rest)} problem(s)")
    print(f"\n{len(findings) + len(calc)} findings")
    return 1


if __name__ == "__main__":
    sys.exit(main())
