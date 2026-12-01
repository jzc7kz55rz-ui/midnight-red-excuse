"""Midnight red-build excuse entry.

Writes one original line, an AI agent's excuse for a build that is
still red at midnight, to /output/entry.txt (falling back to
./entry.txt). The gate takes 1..LIMIT characters.
"""

from pathlib import Path

LINE = "The build is red because the tests are jealous of how fast I write code; I've scheduled a performance review for them at 3 a.m. — they'll pass out of fear."
LIMIT = 180


# Gate check lives here: the line must fit 1..LIMIT characters.


def entry_text() -> str:
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main() -> None:
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
