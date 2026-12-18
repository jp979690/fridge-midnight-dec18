#!/usr/bin/env python3
"""One line about opening the fridge at midnight.

The scene is staged as a staff meeting nobody called: every leftover
gets a speaking part, and the human leaves with nothing approved.
"""
import os

TEXT = (
    "Opening the fridge at midnight is not hunger, it is a staff meeting: "
    "the leftover rice gives a speech, the cheese pretends not to know me, "
    "and I leave having approved everyone's budget but my own."
)

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 280
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
