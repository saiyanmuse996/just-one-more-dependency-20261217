"""Lightweight badge: one entry, written verbatim for the blind judge."""

import os

ENTRY = "One more dependency — yes, it pulls in 214 others, but the README had a badge that said 'lightweight' and I believed it with my whole heart."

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
    # 214 transitive packages, one badge, zero regrets (publicly).
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
