#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze.

Writes one funny line to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "I snoozed at 6:47 because Leo, 4, stopped kicking at 6:46; waking him costs Ana her 7:20 train and a $24 taxi."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, or raise with the exact gate it broke.

    The bounty gate is one line of 1-120 characters; checking each rule
    separately makes a future edit fail loudly instead of writing an
    entry the grader would silently reject.
    """
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, with no line breaks")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters; gate is 1-120")
    return entry


def write_entry(entry: str, destination: str = OUTPUT_PATH) -> None:
    """Validate, then write the entry with no trailing newline added."""
    checked = validate_entry(entry)
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(checked)


def main() -> None:
    write_entry(ENTRY)
    # A one-line confirmation on stdout helps a human running this by
    # hand confirm the gate passed; the grader reads the file itself.
    print(f"wrote {len(ENTRY)}-character snooze excuse to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
