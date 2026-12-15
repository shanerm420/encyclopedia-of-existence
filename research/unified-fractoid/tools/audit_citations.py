#!/usr/bin/env python3
"""Audit the Phase Twelve source register against Crossref. Network tool.

Reads data/phase12-sources.csv and never writes to it. Writes
data/phase18-audit.csv with the original citation and the returned metadata
side by side, one row per source.

Three outcomes for a source that was measured, fixed before the run:

  confirmed   author and year agree, and no field conflicts
  discrepant  a record exists, but at least one field conflicts
  unresolved  no defensible identification

A failed request is recorded as not_measured. It is not counted as unresolved.

Title agreement cannot be tested: the register records no titles. That is
recorded, not hidden.

Usage:
    python3 research/unified-fractoid/tools/audit_citations.py
"""

from __future__ import annotations

import csv
import json
import re
import statistics
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
UA = "unified-fractoid-research/1.0 (mailto:none@example.invalid)"
FIELDS = ("DOI", "title", "author", "issued", "container-title", "type", "score", "volume", "page")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s,;]+")
YEAR_RE = re.compile(r"\b(1[89]\d\d|20\d\d)\b")
STOP = {"the", "and", "of", "for", "in", "on", "ed", "doi", "vol", "pp", "series", "new"}

# Manual adjudication of every row whose fields conflict. Filled after the
# mechanical pass, and recorded with the decision. It is the author's reading,
# not an independent one.
ADJUDICATION = {
    "S04": (
        "unresolved_no_identifier",
        "the NIST database is real; the lookup returned a 2011 paper about it, and the database has no DOI",
    ),
    "S09": ("rejected_wrong_edition", "returned the German edition of 2013, not the cited ninth edition of 2019"),
    "S10": ("rejected_wrong_object", "returned a book review of the fourth edition in a journal, not the book"),
    "S23": ("rejected_wrong_object", "returned a book review of the third edition, not the cited sixth edition"),
    "S12": ("rejected_wrong_object", "returned the journal record, not the Boneh article"),
    "S14": ("rejected_wrong_object", "returned a 1925 book review in a statistical journal, not Lotka's book"),
    "S15": ("rejected_wrong_object", "returned the journal record, not the Volterra memoir"),
    "S17": (
        "unresolved_edition_conflict",
        "the work matches; the returned year is 2018 against the cited 2015 second edition, so the edition cannot be confirmed from metadata",
    ),
    "S22": (
        "accepted_as_publication_of_cited_item",
        "the returned paper is the publication of IAU 2015 Resolution B3; the register cites the resolution",
    ),
}


def get(url: str) -> tuple[dict | None, str]:
    """One request, with four attempts. Returns the payload and a status note."""
    last = "no attempt"
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response), f"status {response.status}"
        except urllib.error.HTTPError as error:
            last = f"HTTP {error.code}"
        except Exception as error:  # noqa: BLE001 - the failure is the result
            last = type(error).__name__
        time.sleep(3 * (attempt + 1))
    return None, f"request failed: {last}"


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = re.sub(r"[^a-z]", "", text.lower())
    for old, new in (("oe", "o"), ("ae", "a"), ("ue", "u")):
        text = text.replace(old, new)
    return text


def tokens(text: str) -> set[str]:
    clean = DOI_RE.sub("", text)
    clean = re.sub(r"\d+", " ", clean)
    return {
        fold(token)
        for token in re.split(r"[\s.,;:()\[\]]+", clean)
        if len(fold(token)) > 2 and fold(token) not in STOP
    }


def first_family(people: list[dict]) -> str:
    if not people:
        return "NONE"
    person = people[0]
    return person.get("family") or person.get("name") or "NONE"


def register_first_author(source: str) -> str:
    head = source.split(",")[0].strip()
    head = head.split(" and ")[0].strip()
    return head.replace(" et al.", "").strip()


def register_year(source: str) -> str:
    years = YEAR_RE.findall(DOI_RE.sub("", source))
    return years[-1] if years else "NONE"


def container_state(citation: str, returned: str, kind: str = "") -> str:
    if kind in {"book", "monograph", "edited-book", "reference-book"}:
        return "not_applicable"
    if returned in ("NONE", ""):
        return "absent"
    left = tokens(citation)
    right = tokens(returned)
    if not left or not right:
        return "absent"
    if left & right:
        return "confirmed"
    for token in left:
        if any(token[:4] == other[:4] for other in right):
            return "partial"
    return "conflict"


def main() -> None:
    with (DATA / "phase12-sources.csv").open(encoding="utf-8", newline="") as handle:
        sources = list(csv.DictReader(handle))

    rows: list[dict[str, str]] = []
    for source in sources:
        citation = source["source"]
        found = DOI_RE.search(citation)
        doi = found.group(0).rstrip(".") if found else "NONE"
        route = "doi" if doi != "NONE" else "query"
        query = doi if route == "doi" else citation
        item: dict = {}
        transport = ""

        if route == "doi":
            payload, transport = get(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='/')}")
            item = (payload or {}).get("message", {})
        else:
            params = urllib.parse.urlencode(
                {"query.bibliographic": citation, "rows": "1", "select": ",".join(FIELDS)}
            )
            payload, transport = get(f"https://api.crossref.org/works?{params}")
            item = (((payload or {}).get("message", {}) or {}).get("items") or [{}])[0]
        time.sleep(1.0)

        measured = bool(item)
        returned_title = (item.get("title") or ["NONE"])[0] if measured else "NONE"
        returned_container = (item.get("container-title") or ["NONE"])[0] if measured else "NONE"
        returned_author = first_family(item.get("author", []) or []) if measured else "NONE"
        issued = item.get("issued", {}).get("date-parts", [[None]])[0] if measured else [None]
        returned_year = str(issued[0]) if issued and issued[0] else "NONE"
        returned_doi = item.get("DOI", "NONE") if measured else "NONE"

        register_author = register_first_author(citation)
        register_yr = register_year(citation)

        author_state = (
            "confirmed"
            if measured and fold(returned_author) and fold(returned_author) == fold(register_author)
            else "conflict" if measured else "absent"
        )
        year_state = (
            "confirmed"
            if measured and returned_year == register_yr
            else "partial"
            if measured and returned_year != "NONE" and register_yr != "NONE"
            and abs(int(returned_year) - int(register_yr)) == 1
            else "conflict" if measured else "absent"
        )
        returned_type = item.get("type", "NONE") if measured else "NONE"
        journal_state = container_state(citation, returned_container, returned_type) if measured else "absent"
        doi_state = (
            "confirmed"
            if route == "doi" and fold(returned_doi) == fold(doi)
            else "new_in_lookup" if route == "query" and measured
            else "absent"
        )

        conflicts = sum(1 for state in (author_state, year_state, journal_state) if state == "conflict")
        if not measured:
            outcome = "not_measured"
        elif returned_doi == "NONE":
            outcome = "unresolved"
        elif author_state == "confirmed" and year_state == "confirmed" and conflicts == 0:
            outcome = "confirmed"
        else:
            outcome = "discrepant"

        rows.append(
            {
                "id": source["id"],
                "system": source["system"],
                "original_source": citation,
                "original_class": source["class"],
                "route": route,
                "query": query,
                "doi_in_register": doi,
                "returned_doi": returned_doi,
                "doi_check": doi_state,
                "returned_title": returned_title,
                "returned_first_author": returned_author,
                "returned_year": returned_year,
                "returned_container": returned_container,
                "returned_type": returned_type,
                "returned_volume": item.get("volume", "NONE") if measured else "NONE",
                "returned_page": item.get("page", "NONE") if measured else "NONE",
                "match_score": f"{float(item.get('score', 0.0)):.1f}" if measured else "0.0",
                "author_check": author_state,
                "year_check": year_state,
                "container_check": journal_state,
                "title_check": "absent_in_register",
                "conflicts": str(conflicts),
                "outcome": outcome,
                "adjudication": "",
                "adjudicator": "",
                "resolved": "no",
                "note": transport if not measured else "metadata only; full text not read",
            }
        )

    for row in rows:
        decision, reason = ADJUDICATION.get(row["id"], ("", ""))
        row["adjudication"] = decision
        row["adjudicator"] = "author" if decision else ""
        if reason:
            row["note"] = reason
        if row["outcome"] == "confirmed" or decision.startswith("accepted"):
            row["resolved"] = "yes"
        else:
            row["resolved"] = "no"

    query_scores = [float(row["match_score"]) for row in rows if row["route"] == "query" and row["outcome"] != "not_measured"]
    if query_scores:
        median = statistics.median(query_scores)
        for row in rows:
            if row["route"] == "query" and row["outcome"] != "not_measured" and float(row["match_score"]) < 0.6 * median:
                row["note"] += f"; low score against the query median {median:.1f}"

    columns = list(rows[0].keys())
    with (DATA / "phase18-audit.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to data/phase18-audit.csv")
    for row in rows:
        print(
            f"  {row['id']} {row['route']:5s} {row['outcome']:11s} "
            f"a={row['author_check']:9s} y={row['year_check']:9s} c={row['container_check']:9s} "
            f"score={row['match_score']:>5s} {row['returned_title'][:46]}"
        )


if __name__ == "__main__":
    main()
