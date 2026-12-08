#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: XO Sauce.

Writes one vivid sentence (1-180 characters) naming the single best
real-world upgrade for a packet of instant noodles to
/output/entry.txt (or $MAKEFUN_OUTPUT when set for local runs).
"""

import os
import sys

ENTRY = (
    "Stir in a spoon of XO sauce \u2014 dried scallop, shrimp and "
    "chili fried in oil \u2014 and the watery broth turns glossy, "
    "briny and expensive-tasting, each strand slicked with umami."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    if not (1 <= len(text) <= 180):
        print(f"entry is {len(text)} characters, must be 1-180", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
