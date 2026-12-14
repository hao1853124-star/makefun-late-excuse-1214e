#!/usr/bin/env python3
"""Doorway-blockade audit for the tour-group late excuse.

The joke is pure geometry: a tour group has stopped to photograph
the one doorway the speaker needs to walk through, so the building
itself is being admired directly in the speaker's path.  This
validator keeps the apology first, the tour group second and the
doorway punchline last, bans our earlier late excuses (goose,
bed-retention, GPS goat, spiderweb, dinosaur) so this line stays
fresh, and writes it to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 140
APOLOGY = "Sorry I'm late"
BLOCKADE = "stuck behind a tour group photographing"
PUNCHLINE = "the exact doorway I needed to walk through"
OLD_GAGS = ("goose", "bed", "goat", "spiderweb", "dinosaur", "alarm",
            "traffic", "train", "parking")


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; the tour guide rejects paperwork")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; excuses end cleanly")
    return raw.decode("utf-8")


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only; the group photo is one frame")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    if not line.startswith(APOLOGY):
        problems.append("apology first, tour group second")
    for beat in (BLOCKADE, PUNCHLINE):
        if beat not in line:
            problems.append(f"missing beat: {beat!r}")
    if BLOCKADE in line and PUNCHLINE in line:
        if line.index(BLOCKADE) > line.index(PUNCHLINE):
            problems.append("the doorway must be revealed after the blockade")
    for gag in OLD_GAGS:
        if gag in line.lower():
            problems.append(f"recycled gag banned: {gag}")
    if line.count("doorway") != 1:
        problems.append("exactly one doorway; that is the tragedy")
    if not line.endswith("."):
        problems.append("end with a full stop; the shutter has clicked")
    if "exact doorway" not in line:
        problems.append("'exact' carries the injustice; keep it")
    if not 16 <= len(line.split()) <= 24:
        problems.append("long enough to picture, short enough to blurt at the door")
    if "  " in line or line != line.strip():
        problems.append("no double spaces or stray padding in the queue")
    return problems


def main() -> int:
    line = read_entry()
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, doorway still blocked -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
