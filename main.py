"""Paperweight With a Handle.

Writes one text message from an empty desk mug at 3 PM, begging its
owner for an afternoon coffee refill, to /output/entry.txt with a
local output/entry.txt fallback.
"""

import os

ENTRY = (
    "3 PM. Empty since standup, I've been demoted to paperweight with a "
    "handle and the pens are moving in. Refill me before they sign a lease."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
