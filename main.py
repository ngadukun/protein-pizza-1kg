"""Pitch the 1 kg High-Protein Pizza -- make.fun entry.

Prints the pitch to stdout and writes the exact same text to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to an "output"
folder next to this script). Python standard library only.
"""

import os
import sys

TEXT = (
    "A whole kilo of pizza with 120 grams of protein -- no magic, just smart "
    "swaps. The base is Greek-yogurt dough, topped with tomato sauce, grilled "
    "chicken breast, low-fat mozzarella and a cracked egg. Every slice stays "
    "light yet filling, so you can eat the entire kilo and still hit your "
    "protein goal. Bake it once, and pizza night stops feeling like a cheat meal."
)


def main() -> int:
    assert 250 <= len(TEXT) <= 400, (
        f"pitch is {len(TEXT)} characters, want 250-400"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
