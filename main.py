#!/usr/bin/env python3
"""Write the entry line for The 5 A.M. Alarm Clock Text-Off.

The competition asks for a single text message from a 5 a.m. alarm clock,
between 1 and 140 characters and ending with a period. This script keeps
that line in one place, validates it against the stated limits before
writing, and writes it verbatim to /output/entry.txt so the grader can
read exactly the intended text with no extra whitespace.
"""

import os

LINE = "Hi, it's your alarm clock at 5 a.m.: your pillow filed for custody of your head, and it has the stronger case."


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition limits."""
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert line.endswith("."), "entry must end with a period"
    assert "\n" not in line, "entry must be a single line"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
