"""Suffered enough: one entry, written verbatim for the blind judge."""

import os

ENTRY = 'One more dependency: a 12-line date formatter, because writing my own means debugging time zones, and I have suffered enough for one lifetime.'

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
