#!/usr/bin/env python3
"""Write one funny line: the excuse for forgetting your password again."""

import os

LINE = (
    "Sorry, it was my ex's birthday, then the day she moved out; "
    "my therapist charges $120 an hour to make me forget what my bank asks daily."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
