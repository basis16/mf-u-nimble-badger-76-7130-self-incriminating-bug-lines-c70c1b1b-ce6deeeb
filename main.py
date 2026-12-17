import os

LINE = (
    "Photo app removed my ex from every picture exactly as I asked, "
    "and now every holiday photo is me hugging air"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
