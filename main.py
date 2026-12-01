#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one sentence: the funniest excuse for missing the morning
standup meeting. Deterministic, stdlib only, no file reads, no
network, no randomness.
"""

import os

ENTRY = (
    "I missed standup because the lift broke between floors with me, "
    "a stranger's saxophone, and a man rehearsing his wedding vows."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
