#!/usr/bin/env python3
"""Resolve a bibliographic citation to Crossref metadata and record the snapshot.

This is a **network** tool, so it is not part of the deterministic suite. It
writes one row per citation and never asserts that a paper supports a claim.

Usage, from the repository root:

    python3 research/unified-fractoid/tools/verify_doi.py
    python3 research/unified-fractoid/tools/verify_doi.py --doi 10.1038/171737a0

What it establishes: that a DOI exists and what its registered title, authors,
container, year, type and update notices are. What it does **not** establish:
that the paper's content is correct, that a passage supports the Encyclopedia's
reading, or that the project has read the full text.

No credential is used. Crossref's public REST API is queried over HTTPS.
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
UA = "unified-fractoid-research/1.0 (mailto:none@example.invalid)"
FIELDS = ("DOI", "title", "author", "issued", "container-title", "type", "score", "update-to")


def get(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.load(response)


def authors(message: dict) -> str:
    names = []
    for person in message.get("author", []) or []:
        family = person.get("family") or person.get("name") or ""
        given = person.get("given") or ""
        names.append(f"{family}, {given}".strip(", "))
    return "; ".join(names) if names else "NONE"


def row_from(item: dict, cid: str, citation: str) -> dict[str, str]:
    title = (item.get("title") or ["NONE"])[0]
    container = (item.get("container-title") or ["NONE"])[0]
    issued = item.get("issued", {}).get("date-parts", [[None]])[0]
    year = str(issued[0]) if issued and issued[0] else "NONE"
    updates = item.get("update-to", []) or []
    return {
        "id": cid,
        "citation": citation,
        "doi": item.get("DOI", "NONE"),
        "title": title,
        "authors": authors(item),
        "container": container,
        "year": year,
        "type": item.get("type", "NONE"),
        "match_score": f"{float(item.get('score', 0.0)):.1f}",
        "has_update_notice": "yes" if updates else "no",
        "status": "resolved",
        "retrieved": "2026-12-14",
        "note": "metadata only; full text not read",
    }


def resolve(doi: str) -> dict[str, str]:
    quoted = urllib.parse.quote(doi, safe="/")
    payload = get(f"https://api.crossref.org/works/{quoted}")["message"]
    return row_from(payload, "direct", doi)


def search(cid: str, citation: str) -> dict[str, str]:
    query = urllib.parse.urlencode(
        {"query.bibliographic": citation, "rows": "1", "select": ",".join(FIELDS)}
    )
    payload = get(f"https://api.crossref.org/works?{query}")["message"]
    items = payload.get("items", [])
    if not items:
        return {
            "id": cid,
            "citation": citation,
            "doi": "NOT_FOUND",
            "title": "NOT_FOUND",
            "authors": "NOT_FOUND",
            "container": "NOT_FOUND",
            "year": "NOT_FOUND",
            "type": "NOT_FOUND",
            "match_score": "0.0",
            "has_update_notice": "no",
            "status": "unresolved",
            "retrieved": "2026-12-14",
            "note": "no Crossref match; absence of a DOI is not absence of a paper",
        }
    return row_from(items[0], cid, citation)


def write(rows: list[dict[str, str]], name: str) -> None:
    path = DATA / name
    columns = [
        "id",
        "citation",
        "doi",
        "title",
        "authors",
        "container",
        "year",
        "type",
        "match_score",
        "has_update_notice",
        "status",
        "retrieved",
        "note",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        import csv

        writer = csv.DictWriter(handle, fieldnames=columns, quoting=1)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {path.relative_to(HERE)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doi", default=None)
    args = parser.parse_args()

    if args.doi:
        write([resolve(args.doi)], "phase17-doi-single.csv")
        return

    import csv

    with (DATA / "phase17-citations.csv").open(encoding="utf-8", newline="") as handle:
        seeds = list(csv.DictReader(handle))

    rows = []
    for seed in seeds:
        try:
            rows.append(search(seed["id"], seed["citation"]))
        except Exception as error:  # network failure is a result, not a crash
            rows.append(
                {
                    "id": seed["id"],
                    "citation": seed["citation"],
                    "doi": "ERROR",
                    "title": "ERROR",
                    "authors": "ERROR",
                    "container": "ERROR",
                    "year": "ERROR",
                    "type": "ERROR",
                    "match_score": "0.0",
                    "has_update_notice": "no",
                    "status": "unresolved",
                    "retrieved": "2026-12-14",
                    "note": f"request failed: {type(error).__name__}",
                }
            )
        time.sleep(0.5)

    write(rows, "phase17-doi.csv")


if __name__ == "__main__":
    main()
