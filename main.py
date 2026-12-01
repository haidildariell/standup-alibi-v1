import os

PART_OPEN = "I missed standup because the lift broke between floors with me, "
PART_MIDDLE = "a stranger's saxophone, "
PART_CLOSE = "and a man rehearsing his wedding vows."

EXPECTED_LENGTH = 126


def build_alibi():
    alibi = PART_OPEN + PART_MIDDLE + PART_CLOSE
    if len(alibi) != EXPECTED_LENGTH:
        raise ValueError("alibi length %d != %d" % (len(alibi), EXPECTED_LENGTH))
    return alibi


def main():
    alibi = build_alibi()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(alibi)


if __name__ == "__main__":
    main()
