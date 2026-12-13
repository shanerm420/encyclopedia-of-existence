#!/usr/bin/env python3
"""Stamp each screen with a hash of its own text, and check the stamp.

Closes defect N4: the screen version was a literal string, so an edited screen
kept the same version and an old draft could be restored into a changed page.

How it works: the version line is replaced by a fixed placeholder, the whole file
is hashed, and the first ten hex characters are appended to the version. The line
itself is inside the placeholder, so stamping twice gives the same result.

Use:
    python3 prototype/stamp-version.py            # write the stamps
    python3 prototype/stamp-version.py --check    # exit 1 if a stamp is stale

Run it after any edit to a screen. A stale stamp is not a security problem: it
means the draft check is comparing against an old build, which is exactly what
the defect was about.
"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = ["reconstruction.html", "reconstruction-diamond.html"]
PATTERN = re.compile(r'const SCREEN_VERSION = "([^"]+)";')
PLACEHOLDER = 'const SCREEN_VERSION = "__VERSION__";'


def digest(text: str) -> str:
    """Hash the file with the version line normalised, so the stamp is stable."""
    return hashlib.sha256(PATTERN.sub(PLACEHOLDER, text).encode("utf-8")).hexdigest()[:10]


def read(path: Path):
    text = path.read_text(encoding="utf-8")
    m = PATTERN.search(text)
    if not m:
        raise SystemExit("no SCREEN_VERSION line in " + path.name)
    return text, m


def stamp(path: Path) -> None:
    text, m = read(path)
    base = m.group(1).split("+")[0]
    new_line = 'const SCREEN_VERSION = "{}+{}";'.format(base, digest(text))
    if m.group(0) != new_line:
        path.write_text(PATTERN.sub(new_line, text, count=1), encoding="utf-8")
    print("stamp  {:<32} {}".format(path.name, base + "+" + digest(text)))


def check(path: Path) -> bool:
    text, m = read(path)
    current = m.group(1)
    expected = current.split("+")[0] + "+" + digest(text)
    if current == expected:
        print("ok     {:<32} {}".format(path.name, current))
        return True
    print("STALE  {:<32} is {}  expected {}".format(path.name, current, expected))
    return False


def main() -> int:
    if "--check" in sys.argv:
        good = all(check(HERE / f) for f in FILES)
        print("PASS stamps match" if good else "FAIL a stamp is stale; run this tool without --check")
        return 0 if good else 1
    for f in FILES:
        stamp(HERE / f)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
