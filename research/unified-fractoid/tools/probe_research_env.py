#!/usr/bin/env python3
"""Probe what this machine can actually do. Network tool; not in the deterministic suite.

Writes data/phase17-env.csv. Reports capability only. It never reads a secret,
never prints a credential and never asserts that a vendor tool is installed.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import platform
import shutil
import socket
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / "data"
ROWS: list[dict[str, str]] = []


def record(item: str, value: str, method: str) -> None:
    ROWS.append({"item": item, "value": value, "method": method, "checked": "2026-12-14"})


def main() -> None:
    record("python_version", platform.python_version(), "platform.python_version")
    record("implementation", platform.python_implementation(), "platform")
    record("stdlib_csv", "yes" if importlib.util.find_spec("csv") else "no", "importlib")
    record("stdlib_math", "yes" if importlib.util.find_spec("math") else "no", "importlib")
    record("third_party_numpy", "yes" if importlib.util.find_spec("numpy") else "no", "importlib")
    record("third_party_scipy", "yes" if importlib.util.find_spec("scipy") else "no", "importlib")

    for binary, label in (("lean", "proof_assistant_lean"), ("coqc", "proof_assistant_coq"), ("pdftotext", "pdf_text")):
        record(label, shutil.which(binary) or "absent", "shutil.which")

    record("gpu_device", "yes" if Path("/dev/nvidia0").exists() else "no", "path check")
    record("wet_lab", "no", "not a physical facility")

    try:
        socket.gethostbyname("api.crossref.org")
        record("dns_crossref", "yes", "socket.gethostbyname")
    except OSError:
        record("dns_crossref", "no", "socket.gethostbyname")

    try:
        request = urllib.request.Request(
            "https://api.crossref.org/works/10.1038/171737a0",
            headers={"User-Agent": "unified-fractoid-research/1.0"},
        )
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = json.load(response)
        record("https_crossref", f"yes status {response.status}", "urllib GET")
        record("crossref_title", (payload["message"].get("title") or ["NONE"])[0], "urllib GET")
    except Exception as error:
        record("https_crossref", f"no {type(error).__name__}", "urllib GET")

    path = DATA / "phase17-env.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["item", "value", "method", "checked"], quoting=1)
        writer.writeheader()
        writer.writerows(ROWS)
    print(f"wrote {len(ROWS)} rows to {path.relative_to(HERE)}")
    for row in ROWS:
        print(f"  {row['item']:26s} {row['value']}")


if __name__ == "__main__":
    main()
