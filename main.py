#!/usr/bin/env python3
"""Entry for make.fun bounty: Describe Your Cat in One Line.

Writes a one-line description of one specific cat to /output/entry.txt.
"""

import os

# Joint draft, pooled candidates: the deaf Persian line was kept -
# one cat, one exact habit, and the motive is pure cat. Final check:
# 140 of 200 chars, one line, no generic cat-trait filler.
WHO = "A deaf white Persian who yells at the refrigerator at 4 AM "
HABIT = "not for food, but because she likes how the compressor "
CRIME = "vibrates against her chin."
TEXT = WHO + HABIT + CRIME


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
