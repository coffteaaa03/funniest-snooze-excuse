#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze.

Writes one funny line to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "I snoozed at 6:47 because Leo, 4, stopped kicking at 6:46; waking him costs Ana her 7:20 train and a $24 taxi."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1-120 characters):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be one line of 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
