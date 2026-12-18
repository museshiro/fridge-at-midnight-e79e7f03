#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight hoping for leftovers and found only "
    "ingredients, which is just groceries asking me to do unpaid overtime."
)


def main():
    # Primary output location required by the bounty.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass

    # Fallback relative write, also guarded so a read-only
    # working directory never fails the program.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
