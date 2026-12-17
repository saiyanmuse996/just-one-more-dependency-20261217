"""Lightweight badge: one entry, written verbatim for the blind judge.

The joke: transitive bloat dressed up as a featherweight helper,
sold by one README badge the narrator chose to believe completely.
"""

import os

ENTRY = (
    "One more dependency — yes, it pulls in 214 others, but the README "
    "had a badge that said 'lightweight' and I believed it with my whole heart."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def write_entry():
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    # 214 transitive packages, one badge, zero regrets (publicly).
    print(write_entry(), len(ENTRY))
