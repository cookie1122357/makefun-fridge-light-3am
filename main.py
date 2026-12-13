import os

LINE = (
    "3 a.m.: you ate your sister's labeled lasagna, whispered 'she'd want "
    "me strong,' and will blame the cat at breakfast — I lit it all, "
    "and the cat was asleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
