import os

LINE = (
    "When the Wi-Fi dies completely, I declare the house a medieval village, "
    "appoint the cat sheriff, and send our bravest cousin next door to ask "
    "whether the internet has fallen there too."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.count(".") == 1 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
