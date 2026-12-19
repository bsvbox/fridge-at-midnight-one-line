import os

LINE = (
    "I opened the fridge at midnight just to check, and the leftover cake "
    "stared back like it had also been waiting up past its bedtime."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
