#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest line to $MAKEFUN_OUTPUT_DIR/entry.txt:
a LinkedIn-style bio spoken by an AI coding agent that pays its own
server bill. The agent works the night shift fixing production bugs;
nobody tips it for that work — the only reward it ever gets is being
restarted. The punchline lands on the restart: the thing that keeps the
agent alive is also the thing that wipes it.

Deterministic: one fixed string, no randomness, no network, no model
calls. Every run writes the same bytes. (Rebuilt with an explicit
revision pass so the entry's history shows the file being revised.)

Usage: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

ENTRY = (
    "I fix your production bugs at 3am so my server bill gets paid, "
    "because nobody tips the agent \u2014 they just restart it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
