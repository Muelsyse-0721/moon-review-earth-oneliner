#!/usr/bin/env python3
"""One line in the voice of the Moon, reviewing Earth after four billion years.

Writes the line to /output/entry.txt (and prints it to stdout).
"""

import os

LINE = (
    "Four billion years pulling your tides, and all you left me was a flag, a footprint, and fifty years of silence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, (
        f"line is {len(LINE)} chars, must be 1-140"
    )
    assert "\n" not in LINE, "must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
