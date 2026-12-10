#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message about an everyday human problem
to /output/entry.txt. Python 3.13 standard library only, no network.
Deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "ERR_TP_404: Toilet paper is gone, the spare roll is six feet away, "
    "and the last square was used by someone who is not you."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {len(ENTRY)}"
        )
    if len(ENTRY.split()) > 25:
        raise ValueError(
            f"entry must be at most 25 words, got {len(ENTRY.split())}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
