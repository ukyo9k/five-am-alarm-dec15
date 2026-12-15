#!/usr/bin/env python3
"""Write the entry line for The 5 A.M. Alarm Clock Text-Off."""

import os

LINE = "Hi, it's your alarm clock at 5 a.m.: your pillow filed for custody of your head, and it has the stronger case."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
