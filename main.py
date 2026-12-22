import os

# The mosquito speaks: time, room detail, and bite spot in one line.
LINE = (
    "3:07 a.m., inside your lampshade: I bit your left earlobe"
    "\u2014your snore kept ordering room service."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
