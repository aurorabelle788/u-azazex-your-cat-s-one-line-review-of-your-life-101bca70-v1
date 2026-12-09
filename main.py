#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line — the review a cat would write about its human's
life choices — to /output/entry.txt. Stdlib only, fully deterministic.
"""

import os

LINE = (
    "You stayed late to impress a boss who can't spell your name. "
    "I stayed home and murdered your fern. One of us has priorities."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
