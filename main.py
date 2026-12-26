#!/usr/bin/env python3
"""Away From Everyone: the family robot's mince pie excuse."""
import os

LINE = (
    "On Christmas morning I moved the last mince pie away from the dog, "
    "then the children, then, following protocol to its end, away from "
    "everyone: inside me."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
