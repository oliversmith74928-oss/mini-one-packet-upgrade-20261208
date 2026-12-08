#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun Text Mini entry.

Writes exactly one vivid sentence (at most 180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "Drop in a six-minute egg and let its jammy yolk bleed gold into the "
    "steaming broth, turning every slurp silky, rich and suddenly "
    "restaurant-worthy."
)
# The line above is a single sentence of 147 characters: one concrete,
# kitchen-tested upgrade (a jammy six-minute egg) rendered through
# aroma, texture, heat and taste. It stays well under the 180-char gate.


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
