#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Writes one plain-text line (<=180 chars) to entry.txt in the output dir.
Deterministic, stdlib only.
"""
import os

LINE = (
    "Crack one egg into sizzling chili crisp, fry till the edges go lacy "
    "and crackling, slide it over hot rice: jammy yolk, crunchy heat, "
    "3 minutes, one pan."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
