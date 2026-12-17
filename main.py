import os

LINE = (
    "My therapist (the fern) says a week without water is a pattern. "
    "She's right. She's also dying."
)


def main():
    # Gate: one UTF-8 line of 1-160 characters, not only white space.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must be one line of 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
