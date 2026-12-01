"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Sorry, missed standup \u2014 the cat sat on my laptop, opened twelve "
    "tabs, and somehow joined a different team's standup before I did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
