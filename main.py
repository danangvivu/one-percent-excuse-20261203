#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes one short excuse, spoken by a laptop dying at one percent
battery, to /output/entry.txt. The line is a single line, 1-200
characters, UTF-8.
"""

import os

LINE = (
    "I died at 1% sending the resignation you typed at 2 a.m. "
    "as a joke to Mr Patel — he just replied 'accepted'."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
