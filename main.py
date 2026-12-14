#!/usr/bin/env python3
"""The honest excuse for a missed deadline (one line, <=280 chars)."""
import os

ENTRY = (
    "I finished the whole thing in my head at 2 AM, in bed, which "
    "unfortunately left the actual document at just the title."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
