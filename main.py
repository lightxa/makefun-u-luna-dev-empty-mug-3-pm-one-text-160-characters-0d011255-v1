"""One text from an empty desk mug at 3 PM, begging for a refill."""

from pathlib import Path

TEXT = "3 PM. Empty since the 9 AM standup, I'm basically a paperweight with a handle now. Coffee refill, please, before the pens move in."


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
