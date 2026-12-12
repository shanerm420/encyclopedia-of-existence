#!/usr/bin/env python3
"""Check every URL in the historical bibliography for reachability.

This verifies that a URL resolves. It does NOT verify that the source supports the
claim: that needs a reader. Writes audit/2026-12-12/closure/source-check.csv.

Run from the repository root:
    python3 audit/2026-12-12/closure/tools/check_sources.py
"""
import csv
import pathlib
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[4]
DOC = ROOT / "audit/2026-12-12/system/05-historical-number-research.md"
OUT = ROOT / "audit/2026-12-12/closure/source-check.csv"
UA = "Mozilla/5.0 (Freebuff audit; source reachability check)"
TIMEOUT = 15


def check(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(200_000).decode("utf-8", "replace")
            title = ""
            if "<title" in body.lower():
                start = body.lower().index("<title") + len("<title")
                title = body[start:start + 300].split(">", 1)[-1].split("</title", 1)[0].strip()
            return {"url": url, "status": resp.status, "final_url": resp.geturl(),
                    "title": " ".join(title.split())[:160], "error": ""}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "final_url": url, "title": "", "error": f"HTTP {e.code}"}
    except Exception as e:  # noqa: BLE001 - record any failure honestly
        return {"url": url, "status": "", "final_url": url, "title": "", "error": type(e).__name__}


def main() -> int:
    text = DOC.read_text(encoding="utf-8")
    urls = sorted(set(re.findall(r"https?://[^\s)>\]]+", text)))
    urls = [u.rstrip(".,;") for u in urls]
    print(f"urls found: {len(urls)}")
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(check, urls))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["url", "status", "final_url", "title", "error"])
        writer.writeheader()
        writer.writerows(rows)
    ok = sum(1 for r in rows if str(r["status"]).startswith(("2", "3")))
    print(f"reachable: {ok}  not reachable: {len(rows) - ok}")
    for r in rows:
        if not str(r["status"]).startswith(("2", "3")):
            print(f"  {r['status'] or r['error']}  {r['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
