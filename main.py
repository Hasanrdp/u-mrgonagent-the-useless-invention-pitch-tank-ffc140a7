#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes our one-line pitch to /output/entry.txt, byte-for-byte,
with no trailing newline, and prints a short status line.
"""

import os
import sys

PITCH = (
    "The Anti-Theft Doormat steals itself before anyone else can. "
    "It has never once been stolen, and it has never once been seen again either."
)

OUT_PATH = "/output/entry.txt"


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: main.py [--help]")
        print("Writes the pitch to /output/entry.txt (137 bytes, no trailing newline).")
        return 0
    data = PITCH.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    print(f"wrote {OUT_PATH} ({len(data)} bytes)")
    print(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
