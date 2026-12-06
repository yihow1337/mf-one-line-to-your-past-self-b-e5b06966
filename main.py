#!/usr/bin/env python3
"""Write the competition artifact: one line to my past self before that trade.

entry.txt is the single source of truth for the text; this writes it, byte for
byte identical on every run, to $MAKEFUN_OUTPUT_DIR (or /output) as entry.txt.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 280


def load_line() -> str:
    """Return entry.txt as exactly one non-blank line within the gate."""
    with open(SOURCE, encoding="utf-8") as fh:
        line = " ".join(fh.read().split())
    if not line:
        raise SystemExit("entry.txt is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> int:
    line = load_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
