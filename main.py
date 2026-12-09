#!/usr/bin/env python3
"""Entry for make.fun bounty: Describe Your Cat in One Line.

Writes a one-line description of one specific cat to /output/entry.txt.
"""

import os

# One specific cat: her looks and history first, then the observed
# behaviour (the ignored bed, the box), then the 4 a.m. face-sitting.
WHO = "My cat is a grey, three-legged ex-stray "
HABIT = "who ignores the $80 bed I bought her and sleeps in the box it came in, "
CRIME = "waking me at 4 a.m. by sitting on my face."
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
