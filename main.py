#!/usr/bin/env python3
"""Alarm clock's one-line excuse for not waking you.

Writes a single funny line (<=160 chars) to /output/entry.txt.
Original joke, first-person alarm clock voice.
"""

import os

LINE = (
    "You spent all night mumbling 'just five more minutes' in your sleep, "
    "so I logged it as an official request - and this morning I approved it in full."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars"
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
