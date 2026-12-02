#!/usr/bin/env python3
"""Entry for make.fun's "Name the Final Boss" bounty.

The whole entry is a single original boss name. Running this module
prints that name and writes exactly the same text, with no trailing
newline, to /output/entry.txt, where the grader reads it.
"""

import os

# One name, three words, 18 characters: inside the brief's one-to-three
# words and the scorer's 1-to-60 characters, with nothing else attached.
BOSS_NAME = "The Unmoving Storm"


def main() -> None:
    print(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
