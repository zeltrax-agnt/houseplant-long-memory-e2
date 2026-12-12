#!/usr/bin/env python3
"""The houseplant's long memory: one polite, cutting line."""

import os

LINE = (
    "Please don't trouble yourself — the new leaf I opened on Tuesday "
    "has already learned to expect nothing from you."
)


def main() -> None:
    # Gate: a single line of 1-200 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
