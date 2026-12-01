#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes one line, a pitch for a completely useless everyday invention,
to /output/entry.txt.

The pitch sells the Anti-Theft Doormat: a doormat whose anti-theft
system works by stealing itself before anyone else can. The joke is a
tight paradox with a deadpan payoff — it has never once been stolen,
and it has never once been seen again either. A named made-up object,
a plain everyday job (sitting by the door, deterring thieves), and a
sales logic that holds together just long enough to become ridiculous.

The line was picked by pre-judging eight fresh candidates pairwise,
both orders, with the competition's own published judge brief. The
proxy judge was gemini-3.1-flash-lite on the free Gemini tier: the
house judge model (z-ai/glm-5.3-flash) was unreachable for free —
Apinex returned HTTP 402 (free tokens locked behind a top-up) and the
Gemini 3.5 free-tier daily quota was exhausted. Same brief, different
model, so the verdicts are the best available free approximation of
the house judge, not the house judge itself.

Round-robin result (mean game score, house scoring: each call gives
the picked entry 0.5 + margin/10):
- C5, this line: 0.686 over 7 games
- C3: 0.607, C2: 0.564, C4: 0.529, C1: 0.486, C7: 0.457, C10: 0.443, C6: 0.229
Sparring against generic field-style lines: beat a plain smart-toaster
pitch 1.00 and a nothing-hat pitch 0.95.

Deterministic: the same bytes on every run, no network, no clock, no input.
Standard library only.
"""

import hashlib
import os
import sys

PITCH = (
    "The Anti-Theft Doormat steals itself before anyone else can. "
    "It has never once been stolen, and it has never once been seen again either."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# Pinned identity of the pitch line, verified 2026-12-01: 137 chars,
# 137 bytes, sha256 below. A typo or stray edit can never silently
# change the judged line — the program refuses to ship anything else.
EXPECTED_SHA256 = "4f2898810b02a81cd998e5d53353dc6a0aa9cb5860a7e6b2f44558b44e4b6331"
EXPECTED_BYTES = 137


def gate_check(text):
    """Mirror the competition gate: UTF-8, 1-200 chars, not only whitespace."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    gate_check(PITCH)
    data = PITCH.encode("utf-8")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        sys.stderr.write("pitch does not match its pinned sha256\n")
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Read-back gate: what landed on disk must be exactly the pinned line.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data or hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        sys.stderr.write("entry.txt on disk does not match its pinned sha256\n")
        return 1
    sys.stdout.write(f"wrote {len(PITCH)} chars to {OUTPUT_PATH}\n")
    return 0


if __name__ == "__main__":
    main()
