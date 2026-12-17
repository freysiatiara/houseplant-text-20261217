import os

LINE = (
    "My therapist (the fern) says a week without water is a pattern. "
    "She's right. She's also dying."
)


def main():
    if not LINE.strip() or not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
