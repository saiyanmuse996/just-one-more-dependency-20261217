"""Just one more dependency: one line, written to /output/entry.txt."""
from pathlib import Path

LINE = 'I need is-odd: if I write n % 2 myself, nobody can abandon it in 2019 and take production down with them.'
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
