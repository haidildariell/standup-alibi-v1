import os
import sys

LINE = "Sorry, missed standup — the cat sat on my laptop, opened twelve tabs, and somehow joined a different team's standup before I did."

ENTRY_TEXT = LINE


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if not 1 <= len(ENTRY_TEXT) <= 180:
        sys.exit("length outside 1-180 gate")
    write_entry(ENTRY_TEXT)
    print("chars:", len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
