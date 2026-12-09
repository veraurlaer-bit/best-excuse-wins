"""Best Excuse Wins entry: write one killer excuse line to /output/entry.txt."""

import os

LINE = "I missed the deadline because I was busy writing this apology for missing the deadline."


def main():
    if not (1 <= len(LINE) <= 140):
        raise ValueError("excuse line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
