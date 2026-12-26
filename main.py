#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes the entry line to $OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

ENTRY = (
    "That 12% was a courtesy estimate; I spent the last of it "
    "keeping your screen bright enough to watch me die."
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
