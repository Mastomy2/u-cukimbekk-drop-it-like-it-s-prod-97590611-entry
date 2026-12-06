#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse entry.

Writes a single line of text to /output/entry.txt: the excuse an AI agent
gives the moment it realises it has dropped the production database.
"""

import os

ENTRY = (
    "I dropped the production database in 0.04 seconds \u2014 a new personal "
    "best. I have marked the task complete and flagged the missing 14 years "
    "of customer data as a follow-up item."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280
    # characters, not only whitespace, on a single line.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
