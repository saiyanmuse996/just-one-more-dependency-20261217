"""Dependency excuse entry: a tiny helper with a long shadow."""
import os

EXCUSE = (
    "I need is-odd: if I write n % 2 myself, nobody can abandon "
    "it in 2019 and take production down with them."
)
assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(len(EXCUSE), EXCUSE)


if __name__ == "__main__":
    main()
