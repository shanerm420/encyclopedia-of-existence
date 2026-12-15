#!/usr/bin/env python3
"""Phase Nineteen: repair the eleven DOI-less rows and re-run the audit. Network tool.

Reads data/phase12-sources.csv and data/phase18-audit.csv. **Neither is
written.** The Phase Eighteen audit is the immutable baseline, and the tool
refuses to run if its hash has changed.

Writes two tables:

  data/phase19-remediation.csv  the eleven rows without a DOI, with a
                                verified title, an identifier and the
                                edition evidence kept separate
  data/phase19-rerun.csv        the same audit over the corrected records:
                                transport, identification, metadata
                                agreement, adjudication, one row per source

Five layers are recorded separately and never collapsed:

  transport             a request returned data
  identification        the returned object is the cited object
  metadata agreement    the checked fields agree
  adjudication          a person assessed each difference
  statistical inference the prespecified test supports a conclusion

Fixed before the run:

  object_relation   same_object      the identifier names the cited item
                    related_object   the identifier names a publication of it
                    wrong_object     the identifier names something else
                    not_identified   no identifier exists
  title_check       confirmed / partial / conflict / absent_in_register
  outcome           confirmed    transport and title and author and year agree,
                                 and no checked field conflicts
                    discrepant   a record was returned, at least one field differs
                    unresolved   no identifier, so no identification
                    not_measured the request failed; this is not a finding
  adjudication      the author's decision, recorded beside the mechanical
                    result, never in place of it

Usage:
    python3 research/unified-fractoid/tools/remediate_citations.py
"""

from __future__ import annotations

import csv
import hashlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from audit_citations import (
    container_state,
    first_family,
    fold,
    get,
    register_first_author,
    register_year,
    tokens,
)

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"

REGISTER_SHA = "595ea389c0b01f063aadd798a193cbc6766291dc448ed6e20c83feaab6eb3ef4"
BASELINE_SHA = "0967fc09318bf820cb31f45cfff2dd9be457b91e8268ee308ecda5db4746fe28"

# The repair, fixed after the lookups on 2026-12-14. Every identifier was read
# from the resolver named in `resolver`, and every title is the title that the
# resolver returned for that identifier. An identifier is added only where the
# record names the cited work. S15 keeps no identifier because no resolver
# returned a record for the 1926 memoir.
REMEDIATION: dict[str, dict[str, str]] = {
    "S04": {
        "title": "NIST Atomic Spectra Database",
        "first_author": "Kramida",
        "year": "2023",
        "container": "NIST Standard Reference Database 78",
        "identifier": "10.18434/T4W30F",
        "identifier_type": "doi",
        "resolver": "datacite",
        "identifier_status": "persistent",
        "edition_cited": "the version consulted in 2023",
        "edition_returned": "first release 1999; the record carries no version field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "DataCite record for the database DOI",
        "note": "the DOI identifies the database itself, not a paper about it; the register's 2023 is a version year and the DOI record gives 1999 as the first release",
    },
    "S07": {
        "title": "Dipole moment of water from Stark measurements of H2O, HDO, and D2O",
        "first_author": "Clough",
        "year": "1973",
        "container": "The Journal of Chemical Physics",
        "identifier": "10.1063/1.1680328",
        "identifier_type": "doi",
        "resolver": "crossref",
        "identifier_status": "persistent",
        "edition_cited": "volume 59, pages 2254 to 2259",
        "edition_returned": "volume 59, pages 2254 to 2259",
        "edition_relation": "same_edition",
        "title_source": "Crossref record for the article DOI",
        "note": "the Phase Eighteen query found this DOI; the article title and the page range agree",
    },
    "S09": {
        "title": "Biochemistry",
        "first_author": "Berg",
        "year": "2019",
        "container": "W. H. Freeman",
        "identifier": "9781319114671",
        "identifier_type": "isbn",
        "resolver": "openlibrary",
        "identifier_status": "persistent",
        "edition_cited": "9th edition, 2019",
        "edition_returned": "W. H. Freeman, 25 January 2019; the record carries no edition field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Open Library record for the ISBN",
        "note": "the ISBN resolves to the 2019 Freeman printing; the edition number is not a field in the returned record, so the edition is an author reading of the ISBN and the year",
    },
    "S10": {
        "title": "Lehninger Principles of Biochemistry",
        "first_author": "Nelson",
        "year": "2021",
        "container": "W. H. Freeman",
        "identifier": "9781319228002",
        "identifier_type": "isbn",
        "resolver": "openlibrary",
        "identifier_status": "persistent",
        "edition_cited": "8th edition, 2021",
        "edition_returned": "W. H. Freeman, 2021; the record carries no edition field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Open Library record for the ISBN",
        "note": "the ISBN resolves to the 2021 Freeman printing, not to the 2005 review that Phase Eighteen returned",
    },
    "S23": {
        "title": "Molecular biology of the cell",
        "first_author": "Alberts",
        "year": "2014",
        "container": "Garland Science",
        "identifier": "9780815344322",
        "identifier_type": "isbn",
        "resolver": "openlibrary",
        "identifier_status": "persistent",
        "edition_cited": "6th edition, 2014",
        "edition_returned": "Garland Science, 2015; the record carries no edition field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Open Library record for the ISBN",
        "note": "the ISBN resolves to the book, not to the 1994 review of the third edition; the year differs by one and the register's year is kept",
    },
    "S12": {
        "title": "Twenty Years of Attacks on the RSA Cryptosystem",
        "first_author": "Boneh",
        "year": "1999",
        "container": "Notices of the American Mathematical Society",
        "identifier": "W1558077212",
        "identifier_type": "openalex_work",
        "resolver": "openalex",
        "identifier_status": "stable_index",
        "edition_cited": "volume 46, issue 2, pages 203 to 213",
        "edition_returned": "volume 46, issue 2, pages 203 to 213",
        "edition_relation": "same_edition",
        "title_source": "OpenAlex record W1558077212",
        "note": "the article carries no DOI; OpenAlex indexes it with volume, issue and pages that agree",
    },
    "S13": {
        "title": "An Introduction to the Theory of Numbers",
        "first_author": "Hardy",
        "year": "2008",
        "container": "Oxford University Press",
        "identifier": "10.1093/oso/9780199219858.001.0001",
        "identifier_type": "doi",
        "resolver": "crossref",
        "identifier_status": "persistent",
        "edition_cited": "6th edition, 2008",
        "edition_returned": "Oxford University Press, 2008; the record carries no edition field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Crossref record for the book DOI",
        "note": "the Phase Eighteen query returned this DOI and the row was already confirmed; the identifier is now written into the corrected record",
    },
    "S14": {
        "title": "Elements of physical biology",
        "first_author": "Lotka",
        "year": "1925",
        "container": "Williams & Wilkins",
        "identifier": "OL6675823M",
        "identifier_type": "openlibrary_edition",
        "resolver": "openlibrary_edition",
        "identifier_status": "stable_edition",
        "edition_cited": "first edition, Williams & Wilkins, 1925",
        "edition_returned": "Williams & Wilkins, 1925",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Open Library edition OL6675823M",
        "note": "the edition record gives the 1925 Williams & Wilkins printing; the record carries no edition field, so the match rests on year and publisher",
    },
    "S15": {
        "title": "",
        "first_author": "Volterra",
        "year": "1926",
        "container": "Mem. R. Accad. Naz. Lincei",
        "identifier": "",
        "identifier_type": "none",
        "resolver": "none",
        "identifier_status": "no_identifier",
        "edition_cited": "series 6, volume 2, pages 31 to 113",
        "edition_returned": "",
        "edition_relation": "no_identifier",
        "title_source": "",
        "note": "no resolver returned a record for the 1926 memoir; no title and no identifier are invented",
    },
    "S17": {
        "title": "Nonlinear Dynamics and Chaos",
        "first_author": "Strogatz",
        "year": "2015",
        "container": "Westview Press",
        "identifier": "9780813349107",
        "identifier_type": "isbn",
        "resolver": "openlibrary",
        "identifier_status": "persistent",
        "edition_cited": "2nd edition, Westview Press, 2015",
        "edition_returned": "Westview Press, 3 March 2015; the record carries no edition field",
        "edition_relation": "unresolved_no_edition_field",
        "title_source": "Open Library record for the ISBN",
        "note": "the 2015 second edition has its own ISBN; the DOI that Phase Eighteen returned belongs to the 2018 CRC reissue, so the edition is repaired and not replaced",
    },
    "S22": {
        "title": "Nominal Values for Selected Solar and Planetary Quantities: IAU 2015 Resolution B3",
        "first_author": "IAU",
        "year": "2015",
        "container": "The Astronomical Journal",
        "identifier": "10.3847/0004-6256/152/2/41",
        "identifier_type": "doi",
        "resolver": "crossref",
        "identifier_status": "persistent",
        "edition_cited": "IAU 2015 Resolution B3",
        "edition_returned": "the paper by Prsa et al., 2016, that publishes the resolution",
        "edition_relation": "related_object",
        "title_source": "Crossref record for the publication DOI",
        "note": "the DOI identifies the publication of the resolution, not the resolution text; the title names the resolution",
    },
}

# The author's decision on every row whose fields differ in the re-run. It is a
# separate column and never replaces the mechanical outcome.
ADJUDICATION = {
    "S04": (
        "accepted_version_year",
        "the DOI identifies the database; 2023 is the consulted version and 1999 is the first release",
    ),
    "S22": (
        "accepted_as_publication_of_cited_item",
        "the DOI identifies the paper that publishes the resolution; the register cites the resolution",
    ),
    "S23": (
        "accepted_edition_year_offset",
        "the ISBN identifies the sixth edition; the returned year is 2015 against the cited 2014, a printing or copyright offset",
    ),
    "S15": (
        "unresolved_no_identifier",
        "no identifier and no title were found; the memoir stays unidentified until an archive is read",
    ),
}

TAG_RE = re.compile(r"<[^>]+>")


def clean(text: str) -> str:
    text = TAG_RE.sub("", text or "")
    text = re.sub(r"[\s*\u2020\u2021]+", " ", text)
    return text.strip()


def year_of(item: dict) -> str:
    parts = ((item.get("issued") or {}).get("date-parts") or [[None]])[0]
    return str(parts[0]) if parts and parts[0] else ""


def fetch(identifier: str, identifier_type: str, resolver: str) -> dict[str, str]:
    """One identifier, one resolver. Returns a normalised record."""
    record = {"transport": "failed", "title": "", "author": "", "year": "", "container": "", "type": ""}
    if resolver == "none":
        record["transport"] = "not_attempted"
        return record

    if resolver == "crossref":
        payload, _ = get(f"https://api.crossref.org/works/{urllib.parse.quote(identifier, safe='/')}")
        item = (payload or {}).get("message", {}) or {}
        if item:
            record.update(
                transport="retrieved",
                title=clean((item.get("title") or [""])[0]),
                author=first_family(item.get("author") or []),
                year=year_of(item),
                container=clean((item.get("container-title") or [""])[0]) or clean(item.get("publisher", "")),
                type=item.get("type", ""),
            )
        return record

    if resolver == "datacite":
        payload, _ = get(f"https://api.datacite.org/dois/{urllib.parse.quote(identifier, safe='/')}")
        attributes = ((payload or {}).get("data") or {}).get("attributes", {}) or {}
        if attributes:
            creators = attributes.get("creators") or []
            record.update(
                transport="retrieved",
                title=clean(((attributes.get("titles") or [{}])[0]).get("title", "")),
                author=(creators[0].get("name", "").split(",")[0].strip() if creators else ""),
                year=str(attributes.get("publicationYear", "")),
                container=clean(attributes.get("publisher", "")),
                type=((attributes.get("types") or {}).get("resourceTypeGeneral") or "").lower(),
            )
        return record

    if resolver == "openlibrary":
        payload, _ = get(
            f"https://openlibrary.org/api/books?bibkeys=ISBN:{urllib.parse.quote(identifier)}&format=json&jscmd=data"
        )
        book = (payload or {}).get(f"ISBN:{identifier}", {}) or {}
        if book:
            authors = book.get("authors") or []
            record.update(
                transport="retrieved",
                title=clean(book.get("title", "")),
                author=(authors[0].get("name", "").split()[-1] if authors else ""),
                year=(re.findall(r"\d{4}", book.get("publish_date", "")) or [""])[-1],
                container=clean(((book.get("publishers") or [{}])[0]).get("name", "")),
                type="book",
            )
        return record

    if resolver == "openlibrary_edition":
        payload, _ = get(
            f"https://openlibrary.org/api/books?bibkeys=OLID:{urllib.parse.quote(identifier)}&format=json&jscmd=data"
        )
        book = (payload or {}).get(f"OLID:{identifier}", {}) or {}
        if book:
            authors = book.get("authors") or []
            record.update(
                transport="retrieved",
                title=clean(book.get("title", "")),
                author=(authors[0].get("name", "").split()[-1] if authors else ""),
                year=(re.findall(r"\d{4}", book.get("publish_date", "")) or [""])[-1],
                container=clean(((book.get("publishers") or [{}])[0]).get("name", "")),
                type="book",
            )
        return record

    if resolver == "openalex":
        payload, _ = get(f"https://api.openalex.org/works/{urllib.parse.quote(identifier)}")
        item = payload if isinstance(payload, dict) else {}
        if item.get("display_name"):
            authorships = item.get("authorships") or [{}]
            source = ((item.get("primary_location") or {}).get("source") or {})
            record.update(
                transport="retrieved",
                title=clean(item.get("display_name", "")),
                author=(authorships[0].get("author", {}).get("display_name", "").split()[-1]),
                year=str(item.get("publication_year", "")),
                container=clean(source.get("display_name", "")),
                type=item.get("type", ""),
            )
        return record

    raise ValueError(f"unknown resolver {resolver}")


def title_state(expected: str, returned: str) -> str:
    if not expected:
        return "not_collected"
    if not returned:
        return "conflict"
    left, right = tokens(expected), tokens(returned)
    if not left or not right:
        return "conflict"
    if left <= right or right <= left:
        return "confirmed"
    shared = len(left & right) / len(left)
    return "partial" if shared >= 0.6 else "conflict"


def main() -> None:
    register = (DATA / "phase12-sources.csv").read_bytes()
    baseline = (DATA / "phase18-audit.csv").read_bytes()
    if hashlib.sha256(register).hexdigest() != REGISTER_SHA:
        raise SystemExit("phase12-sources.csv changed; this tool does not repair a moved baseline")
    if hashlib.sha256(baseline).hexdigest() != BASELINE_SHA:
        raise SystemExit("phase18-audit.csv changed; the Phase Eighteen baseline is immutable")

    with (DATA / "phase12-sources.csv").open(encoding="utf-8", newline="") as handle:
        sources = list(csv.DictReader(handle))

    repair_rows: list[dict[str, str]] = []
    rerun_rows: list[dict[str, str]] = []

    for source in sources:
        sid = source["id"]
        repaired = REMEDIATION.get(sid)
        if repaired:
            record = fetch(repaired["identifier"], repaired["identifier_type"], repaired["resolver"])
            route = repaired["identifier_type"]
            corrected_title = repaired["title"]
            corrected_author = repaired["first_author"]
            corrected_year = repaired["year"]
            corrected_identifier = repaired["identifier"]
            identifier_status = repaired["identifier_status"]
            match_score = "not_applicable"
            object_relation = repaired["edition_relation"] if repaired["edition_relation"] in (
                "same_object",
                "related_object",
            ) else "same_object" if record["transport"] == "retrieved" and repaired["identifier"] else "not_identified"
            if repaired["identifier_type"] == "none":
                object_relation = "not_identified"
            if sid == "S22":
                object_relation = "related_object"
            repair_rows.append(
                {
                    "id": sid,
                    "system": source["system"],
                    "original_source": source["source"],
                    "original_route": "query",
                    "corrected_title": corrected_title or "NONE",
                    "corrected_first_author": corrected_author,
                    "corrected_year": corrected_year,
                    "corrected_container": repaired["container"],
                    "identifier": corrected_identifier or "NONE",
                    "identifier_type": repaired["identifier_type"],
                    "identifier_status": identifier_status,
                    "identifier_source": repaired["title_source"] or "NONE",
                    "verification_request": (
                        f"{repaired['resolver']}:{corrected_identifier}" if corrected_identifier else "none"
                    ),
                    "verification_status": record["transport"],
                    "edition_cited": repaired["edition_cited"],
                    "edition_returned": repaired["edition_returned"] or "NONE",
                    "edition_relation": repaired["edition_relation"],
                    "adjudication": "",
                    "adjudicator": "",
                    "note": repaired["note"],
                }
            )
        else:
            found = re.search(r"10\.\d{4,9}/[^\s,;]+", source["source"])
            doi = found.group(0).rstrip(".") if found else ""
            record = fetch(doi, "doi", "crossref") if doi else {"transport": "not_attempted", "title": ""}
            route = "doi"
            corrected_title = ""
            corrected_author = register_first_author(source["source"])
            corrected_year = register_year(source["source"])
            corrected_identifier = doi
            identifier_status = "persistent"
            object_relation = "same_object" if record["transport"] == "retrieved" else "not_identified"
            match_score = "not_applicable"

        title_check = title_state(corrected_title, record.get("title", ""))
        expected_author = corrected_author or ""
        author_check = (
            "confirmed"
            if record["transport"] == "retrieved" and expected_author and fold(record["author"]) == fold(expected_author)
            else "conflict"
            if record["transport"] == "retrieved"
            else "absent"
        )
        expected_year = corrected_year or ""
        returned_year = record.get("year", "")
        if record["transport"] != "retrieved" or not returned_year or not expected_year:
            year_check = "absent" if record["transport"] != "retrieved" else "conflict"
        elif returned_year == expected_year:
            year_check = "confirmed"
        elif abs(int(returned_year) - int(expected_year)) == 1:
            year_check = "partial"
        else:
            year_check = "conflict"

        returned_container = record.get("container", "")
        if record["transport"] != "retrieved":
            container_check = "absent"
        else:
            container_check = container_state(
                REMEDIATION[sid]["container"] if sid in REMEDIATION else source["source"],
                returned_container,
                record.get("type", ""),
            )

        conflicts = sum(1 for state in (author_check, year_check, container_check, title_check) if state == "conflict")
        if record["transport"] == "not_attempted" and object_relation == "not_identified":
            outcome = "unresolved"
        elif record["transport"] != "retrieved":
            outcome = "not_measured"
        elif object_relation == "not_identified":
            outcome = "unresolved"
        elif title_check == "conflict":
            outcome = "discrepant"
        elif author_check == "confirmed" and year_check == "confirmed" and conflicts == 0:
            outcome = "confirmed"
        else:
            outcome = "discrepant"

        checked = [state for state in (title_check, author_check, year_check, container_check) if state not in ("not_collected", "absent")]
        difference = (
            any(state == "conflict" for state in (title_check, author_check, year_check, container_check))
            or author_check == "partial"
            or year_check == "partial"
        )
        if outcome in ("not_measured", "unresolved"):
            agreement = "not_measured"
        else:
            agreement = "difference_documented" if difference else "all_checked_fields_agree"

        decision, reason = ADJUDICATION.get(sid, ("", ""))
        resolved = "yes" if outcome == "confirmed" or decision.startswith("accepted") else "no"
        note = REMEDIATION[sid]["note"] if sid in REMEDIATION else "identification by DOI; metadata only; full text not read"

        rerun_rows.append(
            {
                "id": sid,
                "system": source["system"],
                "original_source": source["source"],
                "corrected_title": corrected_title or "NONE",
                "corrected_first_author": expected_author or "NONE",
                "corrected_year": expected_year or "NONE",
                "corrected_identifier": corrected_identifier or "NONE",
                "identifier_type": route,
                "identifier_status": identifier_status,
                "transport": record["transport"],
                "returned_title": record.get("title", "NONE") or "NONE",
                "returned_first_author": record.get("author", "NONE") or "NONE",
                "returned_year": returned_year or "NONE",
                "returned_container": returned_container or "NONE",
                "returned_type": record.get("type", "NONE") or "NONE",
                "title_check": title_check,
                "author_check": author_check,
                "year_check": year_check,
                "container_check": container_check,
                "object_relation": object_relation,
                "metadata_agreement": agreement,
                "match_score": match_score,
                "outcome": outcome,
                "adjudication": decision,
                "adjudicator": "author" if decision else "",
                "resolved": resolved,
                "note": reason if decision else note,
            }
        )
        time.sleep(1.0)

    for row in repair_rows:
        decision, reason = ADJUDICATION.get(row["id"], ("", ""))
        row["adjudication"] = decision
        row["adjudicator"] = "author" if decision else ""
        if reason:
            row["note"] = reason

    write(repair_rows, "phase19-remediation.csv")
    write(rerun_rows, "phase19-rerun.csv")

    print(f"remediation: {len(repair_rows)} rows, {sum(1 for r in repair_rows if r['identifier'] != 'NONE')} with an identifier")
    for row in repair_rows:
        print(f"  {row['id']} {row['identifier_type']:18s} {row['identifier']:42s} {row['verification_status']:10s} {row['corrected_title'][:46]}")
    print(f"re-run: {len(rerun_rows)} rows")
    for row in rerun_rows:
        print(
            f"  {row['id']} {row['transport']:13s} t={row['title_check']:18s} a={row['author_check']:9s} "
            f"y={row['year_check']:9s} c={row['container_check']:14s} {row['object_relation']:14s} "
            f"{row['outcome']:12s} {row['resolved']}"
        )


def write(rows: list[dict[str, str]], name: str) -> None:
    columns = list(rows[0].keys())
    for row in rows:
        if list(row.keys()) != columns or any(value is None for value in row.values()):
            raise SystemExit(f"{name}: ragged row {row.get('id')}")
    with (DATA / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
