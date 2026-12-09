#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes the phone's one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is a single fixed string: the phone speaks for itself, in its own
voice, about what it has survived at its owner's hands.
"""

import os
import sys

LINE = (
    "You dropped me on concrete, drowned me in the toilet, and abandoned me "
    "at 1% in a snowstorm \u2014 and I'm still the most committed "
    "relationship you've ever had."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
