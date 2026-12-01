"""One Word for Monday — make.fun entry.

Writes exactly one word to /output/entry.txt.
Python 3 standard library only; no network calls.
"""

import os

WORD = "Moanday"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
