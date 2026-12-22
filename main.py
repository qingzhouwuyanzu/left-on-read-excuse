#!/usr/bin/env python3
"""Write a one-sentence excuse for leaving someone on read."""

import os

ENTRY = (
    "Sorry — I opened it with toothpaste foam in my mouth, wrote a brilliant "
    "reply in my head, spat, and my brain ticked both off, so I've spent three "
    "days waiting for your answer to a message I never sent."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
