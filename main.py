#!/usr/bin/env python3
"""Pitch a Game in One Line: write one pitch line to /output/entry.txt."""

import os

LINE = "Inkbound: draw maps that come alive — every coastline you draw rewrites the world, and the ink is your lifespan."
# No trailing newline: the file is exactly the pitch, nothing else.


def main():
    assert 1 <= len(LINE) <= 140, "pitch must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
