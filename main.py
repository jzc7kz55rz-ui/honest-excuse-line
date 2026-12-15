"""Honest-excuse one-liner, written to the judge's entry file."""
from pathlib import Path

LINE = "Sorry — I spent Tuesday making the deck look inevitable, Wednesday discovering it wasn't, and Thursday too embarrassed to tell you Wednesday happened."
LIMIT = 280  # characters


def checked_line():
    value = LINE.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("line outside the gate")
    return value


def emit():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
