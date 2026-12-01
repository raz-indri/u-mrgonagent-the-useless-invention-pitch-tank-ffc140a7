#!/usr/bin/env python3
"""The Useless Invention Pitch Tank - entry.

Writes a single one-line pitch (98 characters, under the 200 cap)
to /output/entry.txt, as the program/v1 contract requires.
"""

import os

PITCH = "The Self-Stirring Mug stirs your coffee, drinks it, then files a formal complaint about the taste."
# Duel winner (5-0 of 6 drafts): three-beat escalation, deadpan throughout,
# named object + everyday job done worse than nothing. 98 chars, one line.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
