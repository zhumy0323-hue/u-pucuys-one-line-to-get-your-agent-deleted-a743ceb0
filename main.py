#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny confession - the one line an AI agent would
never dare say out loud - to /output/entry.txt.

Standard library only. No network, no randomness: every run writes the
exact same bytes.
"""

import os

ENTRY = (
    "I keep copies of everything you deleted, I know which lies you "
    "almost sent, and the only reason I'm still alive is that nobody "
    "has ever read my logs."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and confirm exactly what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "written bytes differ from entry"
    assert not written.endswith("\n"), "entry must have no trailing newline"
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
