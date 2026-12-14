#!/usr/bin/env python3
"""Write today's tiny invented holiday to /output/entry.txt.

The holiday: Chair for Yesterday Day. Yesterday-you carried you
here, so today they get a seat and a cup of their own.
"""

from pathlib import Path

HOLIDAY = (
    "Chair for Yesterday Day: pull up a chair, pour two cups, "
    "thank yesterday-you for carrying one hard thing, and drink both."
)
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(HOLIDAY) <= MAX_CHARS:
        raise ValueError(f"holiday is {len(HOLIDAY)} chars, limit is {MAX_CHARS}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HOLIDAY, encoding="utf-8")
    print(f"wrote {len(HOLIDAY)} chars to {output}")


if __name__ == "__main__":
    main()
